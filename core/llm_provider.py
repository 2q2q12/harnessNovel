import os
import threading
from openai import OpenAI
from core.text_utils import normalize_text
from core.prompt_trace import record_prompt

# 不值得重试的 HTTP 状态码（认证/余额等确定性错误）
_NO_RETRY_CODES = {401, 402, 403}


class LLMCallCancelled(RuntimeError):
    """模型请求被用户主动取消。"""


class LLMProvider:
    """支持本地和远程大模型的 OpenAI 兼容接口封装。
    
    支持的本地部署方案：
    - Ollama (http://127.0.0.1:11434/v1)
    - LM Studio (http://127.0.0.1:1234/v1)
    - Text Generation WebUI (http://127.0.0.1:5000/v1)
    - Vllm 等任何 OpenAI 兼容接口
    
    也支持远程 API：
    - OpenAI、Claude、DeepSeek、Qwen 等
    
    只负责真实 API 调用与重试；失败或未配置时返回空串并打印警告。
    """

    def __init__(self, model="mock-model", base_url=None, api_key=None, max_tokens=None):
        self.model = model
        # 默认使用本地 Ollama
        self.base_url = base_url or os.getenv("LLM_BASE_URL", "http://127.0.0.1:11434/v1")
        # 本地模型不需要真实 API Key，使用 dummy key
        self.api_key = api_key or os.getenv("OPENAI_API_KEY", "sk-dummy-local-key")
        self.max_tokens = max_tokens
        self.is_local = self._detect_local()
        
        try:
            self.timeout = max(
                30.0,
                float(os.getenv("HARNESS_NOVEL_LLM_TIMEOUT", "600")),
            )
        except (TypeError, ValueError):
            self.timeout = 600.0
        
        self.client = self._create_client()

    def _detect_local(self) -> bool:
        """检测是否为本地模型。"""
        local_patterns = ["127.0.0.1", "localhost", "0.0.0.0"]
        base_url_str = str(self.base_url or "").lower()
        return any(pattern in base_url_str for pattern in local_patterns)

    def _create_client(self):
        return OpenAI(
            api_key=self.api_key,
            base_url=self.base_url,
            timeout=self.timeout,
            max_retries=0,
        )

    def generate(self, prompt, temperature=0.7, is_json=False, max_retries=2, max_tokens=None):
        """调用大语言模型生成内容。

        成功返回归一化后的文本；未配置或 API 调用失败时返回空字符串并打印警告。
        支持本地模型和远程 API。
        """
        record_prompt(prompt, self.model)
        
        print(f"[LLMProvider] 正在调用模型 {self.model} ...")
        if self.is_local:
            print(f"[LLMProvider] 本地模型服务 @ {self.base_url}")
        
        response_format = {"type": "json_object"} if is_json else None
        messages = [{"role": "user", "content": prompt}]
        kwargs = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
            "max_tokens": max_tokens or self.max_tokens or 8192,
        }
        
        # 本地模型可能不支持 response_format 参数
        if is_json and not self.is_local:
            kwargs["response_format"] = response_format

        for attempt in range(max_retries + 1):
            try:
                response = self.client.chat.completions.create(**kwargs)
                return normalize_text(response.choices[0].message.content)
            except Exception as e:
                status_code = getattr(e, 'status_code', None)
                error_msg = str(e)
                
                # 本地模型连接错误提示
                if self.is_local and ("Connection" in error_msg or "refused" in error_msg):
                    print(f"[LLMProvider] ❌ 本地模型服务未运行或地址错误")
                    print(f"[LLMProvider] 请确保本地 LLM 服务已启动：{self.base_url}")
                    print(f"[LLMProvider] Ollama: ollama serve")
                    print(f"[LLMProvider] LM Studio: 启动 LM Studio 并在 \"Local Server\" 中启用服务")
                    break
                
                if status_code in _NO_RETRY_CODES:
                    print(f"[LLMProvider] API 错误 ({status_code})，不可重试。")
                    break
                
                if attempt < max_retries:
                    print(f"[LLMProvider] API 调用失败（第{attempt+1}次），重试中... 错误: {e}")
                else:
                    print(f"[LLMProvider] API 调用失败，已重试{max_retries}次。错误: {e}")

        print("[LLMProvider] 调用失败，返回空内容。")
        if self.is_local:
            print("[LLMProvider] 💡 提示：检查本地 LLM 服务是否正常运行。")
        return ""

    def generate_cancelable(
        self,
        prompt,
        cancel_event,
        temperature=0.7,
        is_json=False,
        max_tokens=None,
        max_retries=2,
    ):
        """执行可取消、可重试的请求；取消后不会返回未完成内容。"""
        record_prompt(prompt, self.model)
        
        for attempt in range(max_retries + 1):
            if cancel_event is not None and cancel_event.is_set():
                raise LLMCallCancelled("模型请求已取消")
            done = threading.Event()
            outcome = {}
            client = self._create_client()

            def request():
                try:
                    kwargs = {
                        "model": self.model,
                        "messages": [{"role": "user", "content": prompt}],
                        "temperature": temperature,
                        "max_tokens": max_tokens or self.max_tokens or 8192,
                    }
                    if is_json and not self.is_local:
                        kwargs["response_format"] = {"type": "json_object"}
                    response = client.chat.completions.create(**kwargs)
                    outcome["result"] = normalize_text(response.choices[0].message.content)
                except Exception as exc:
                    outcome["error"] = exc
                finally:
                    done.set()

            threading.Thread(target=request, name="llm-cancelable-call", daemon=True).start()
            while not done.wait(0.1):
                if cancel_event is not None and cancel_event.is_set():
                    try:
                        client.close()
                    except Exception:
                        pass
                    raise LLMCallCancelled("模型请求已取消")

            try:
                client.close()
            except Exception:
                pass
            
            if "error" not in outcome:
                return outcome.get("result", "")

            error = outcome["error"]
            status_code = getattr(error, "status_code", None)
            if status_code in _NO_RETRY_CODES or attempt >= max_retries:
                raise error

            wait_seconds = min(4.0, 1.5 * (attempt + 1))
            print(
                f"[LLMProvider] 可取消请求失败（第{attempt + 1}次），"
                f"{wait_seconds:g}秒后重试... 错误: {error}"
            )
            if cancel_event is not None:
                if cancel_event.wait(wait_seconds):
                    raise LLMCallCancelled("模型请求已取消")
            else:
                threading.Event().wait(wait_seconds)

        return ""

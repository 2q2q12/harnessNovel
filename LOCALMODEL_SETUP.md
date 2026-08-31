# harnessNovel 本地模型完整指南

本项目已改造为**完全支持本地部署的 AI 模型**，无需任何付费 API！

## 🎯 快速开始（5 分钟）

### 步骤 1：安装并启动本地模型

#### 方案 A：使用 Ollama（最简单，推荐）

```bash
# 1. 下载 Ollama
# 访问 https://ollama.ai 下载并安装

# 2. 启动 Ollama 服务（在终端运行）
ollama serve

# 3. 在新终端拉取模型
ollama pull mistral
# 或使用其他模型
ollama pull qwen:7b          # 中文优化
ollama pull neural-chat      # 快速推理
ollama pull openchat         # 高质量

# 4. 查看已安装的模型
ollama list
```

#### 方案 B：使用 LM Studio（功能更强）

```bash
# 1. 下载 LM Studio
# 访问 https://lmstudio.ai 下载并安装

# 2. 启动 LM Studio，在主菜单中找到 "Local Server"
# 3. 选择一个模型并启用 "Local Server"
# 4. 服务将运行在 http://127.0.0.1:1234/v1
```

#### 方案 C：使用 Text Generation WebUI

```bash
# 参考：https://github.com/oobabooga/text-generation-webui
# 启动后访问 OpenAI API 兼容端口（默认 5000）
```

### 步骤 2：配置 harnessNovel

```bash
# 1. 初始化配置
novel config

# 2. 编辑配置文件
# Linux/Mac:
nano ~/.harnessNovel/.env
# 或
vi ~/.harnessNovel/.env

# Windows:
# 编辑 %USERPROFILE%\.harnessNovel\.env
```

### 步骤 3：选择配置方案

#### 如果用 Ollama：

```ini
DATA_BUILDER_MODEL=mistral
DATA_BUILDER_BASE_URL=http://127.0.0.1:11434/v1
DATA_BUILDER_API_KEY=dummy

ADAPTIVE_BUILDER_MODEL=mistral
ADAPTIVE_BUILDER_BASE_URL=http://127.0.0.1:11434/v1
ADAPTIVE_BUILDER_API_KEY=dummy

ADAPTIVE_BUILDER_LITE_MODEL=mistral
ADAPTIVE_BUILDER_LITE_BASE_URL=http://127.0.0.1:11434/v1
ADAPTIVE_BUILDER_LITE_API_KEY=dummy
```

#### 如果用 LM Studio：

```ini
DATA_BUILDER_MODEL=mistral
DATA_BUILDER_BASE_URL=http://127.0.0.1:1234/v1
DATA_BUILDER_API_KEY=dummy

ADAPTIVE_BUILDER_MODEL=mistral
ADAPTIVE_BUILDER_BASE_URL=http://127.0.0.1:1234/v1
ADAPTIVE_BUILDER_API_KEY=dummy

ADAPTIVE_BUILDER_LITE_MODEL=mistral
ADAPTIVE_BUILDER_LITE_BASE_URL=http://127.0.0.1:1234/v1
ADAPTIVE_BUILDER_LITE_API_KEY=dummy
```

### 步骤 4：开始使用

```bash
# 启动 Web 界面
novel web
# 访问 http://127.0.0.1:8765

# 或使用命令行
novel init 我的小说 --txt /path/to/novel.txt
novel novel-outline 我的小说 --direction "创意灵感"
novel story-arcs 我的小说 --volume 1
novel chapter-outlines 我的小说 --volume 1
novel write 我的小说 --volume 1 --start 1
```

---

## 📊 模型选择建议

| 模型 | 推荐用途 | 显卡要求 | 中文支持 | 推理速度 |
|------|--------|--------|--------|--------|
| **Mistral 7B** | 通用（推荐） | 4GB+ | 一般 | 快 |
| **Qwen:7B** | 中文优化 | 6GB+ | 优秀 | 快 |
| **Qwen:14B** | 高质量 | 12GB+ | 优秀 | 中等 |
| **Openchat 3.5** | 快速生成 | 4GB+ | 一般 | 非常快 |
| **Neural-chat 7B** | 平衡方案 | 6GB+ | 一般 | 快 |
| **Llama 2 70B** | 最高质量 | 40GB+ | 一般 | 慢 |

**推荐配置**：
- **入门**：Mistral 7B（任何显卡都行）
- **中文优化**：Qwen:7B（推荐）
- **最佳平衡**：Qwen:14B 或 Openchat 3.5

---

## 💾 硬件要求

### 最小要求（CPU 运行）
- 内存：16GB+ RAM
- 速度：非常慢（生成 1 章需要 15-30 分钟）

### 推荐配置（GPU 加速）

| GPU | 支持模型 | 生成速度 |
|-----|--------|--------|
| RTX 4090 | 任何 | 最快（2-3 分钟/章） |
| RTX 4080 | 7B-13B | 快（3-5 分钟/章） |
| RTX 3060 (12GB) | 7B | 中等（5-10 分钟/章） |
| RTX 2060 (6GB) | 3B-7B | 慢（10-20 分钟/章） |
| CPU Only | 3B 以下 | 很慢（20+ 分钟/章） |

---

## 🔧 常见问题

### Q: 如何检查本地模型是否正常运行？

```bash
# 对于 Ollama
curl http://127.0.0.1:11434/api/tags

# 对于 LM Studio
curl http://127.0.0.1:1234/v1/models
```

### Q: 本地模型生成太慢了，怎么办？

**解决方案**：
1. 使用更小的模型（3B/7B 而不是 13B/70B）
2. 启用 GPU 加速
3. 减少 `max_tokens` 参数
4. 使用量化模型（GGUF 格式）

### Q: 模型生成的质量不好，怎么办？

**尝试**：
1. 切换到更大的模型（7B → 13B → 70B）
2. 使用指令微调版本（如 Mistral-Instruct）
3. 增加 prompt 中的参考示例
4. 调整 temperature 参数（降低 → 更一致）

### Q: 可以同时使用本地和远程模型吗？

**可以！** 三个配置组可以用不同的源：

```ini
# 拆书用本地模型（快）
DATA_BUILDER_BASE_URL=http://127.0.0.1:11434/v1
DATA_BUILDER_MODEL=mistral

# 设计用 API（质量好）
ADAPTIVE_BUILDER_BASE_URL=https://api.deepseek.com
ADAPTIVE_BUILDER_MODEL=deepseek-v4-pro
ADAPTIVE_BUILDER_API_KEY=sk-xxx

# 正文生成用本地（节省成本）
ADAPTIVE_BUILDER_LITE_BASE_URL=http://127.0.0.1:11434/v1
ADAPTIVE_BUILDER_LITE_MODEL=mistral
```

### Q: 如何切换模型？

```bash
# 1. 编辑 ~/.harnessNovel/.env
# 2. 修改 DATA_BUILDER_MODEL 和 BASE_URL
# 3. 保存后立即生效（无需重启）
```

---

## 📚 更多资源

- **Ollama 官网**：https://ollama.ai
- **LM Studio 官网**：https://lmstudio.ai
- **模型库（Hugging Face）**：https://huggingface.co/models
- **GGUF 量化模型**：https://huggingface.co/TheBloke

---

## ✨ 功能完全保留

改造后 harnessNovel 的所有功能 100% 保留：

✅ 参考小说拆解  
✅ 大纲生成  
✅ 故事情节单元  
✅ 章纲生成  
✅ 正文生成  
✅ 去 AI 味精修  
✅ Web 界面（8765）  
✅ 命令行工具  
✅ 多轮对话调整  
✅ 断点续写  

**唯一改变**：调用本地模型而不是付费 API！

---

## 🎉 开始创作

```bash
# 启动本地模型
ollama serve

# 启动 harnessNovel Web 界面
novel web

# 打开浏览器访问
http://127.0.0.1:8765

# 开始创作你的小说！
```

**完全免费，不用担心 API 成本！** 💰✨

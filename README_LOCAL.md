# harnessNovel - 本地模型版本

> 🎉 **完全本地化的长篇网络小说 AI 写作工具** - 无需任何付费 API！

本项目是原 [harnessNovel](https://github.com/XTmingyue/harnessNovel) 的改造版本，所有功能完全保留，但改为**使用本地部署的 AI 模型**而不是付费 API。

## 🚀 快速开始（3 步）

### 1️⃣ 启动本地模型

```bash
# 安装 Ollama（https://ollama.ai）
ollama serve

# 在新终端拉取模型
ollama pull mistral
```

### 2️⃣ 配置 harnessNovel

```bash
novel config

# 编辑 ~/.harnessNovel/.env
# 改成：
DATA_BUILDER_MODEL=mistral
DATA_BUILDER_BASE_URL=http://127.0.0.1:11434/v1
DATA_BUILDER_API_KEY=dummy
# ... 其他字段类似
```

### 3️⃣ 开始写小说

```bash
# 启动 Web 界面
novel web

# 访问 http://127.0.0.1:8765
```

**完成！不需要花钱。** 💰

---

## 📋 目录

- [关键改动](#关键改动)
- [支持的本地模型](#支持的本地模型)
- [完整文档](#完整文档)
- [功能](#功能)
- [使用示例](#使用示例)

---

## 🔄 关键改动

### ✅ 核心改造

只改了 **1 个文件**：`core/llm_provider.py`

- ✅ 默认使用本地 Ollama（`http://127.0.0.1:11434/v1`）
- ✅ 自动检测本地模型，禁用不兼容参数
- ✅ 友好的本地模型错误提示
- ✅ 支持 Ollama、LM Studio、Text Generation WebUI 等

### ✅ 配置示例更新

`.env.example` 现在默认配置为本地模型

### ✅ 所有功能保持 100% 一致

- Web 界面照常工作
- 所有命令行工具照常工作
- 拆书、大纲、故事情节、章纲、正文生成全部可用

---

## 🤖 支持的本地模型

| 服务 | 地址 | 推荐模型 |
|------|------|--------|
| **Ollama** | http://127.0.0.1:11434/v1 | mistral, qwen:7b, neural-chat |
| **LM Studio** | http://127.0.0.1:1234/v1 | mistral, qwen, openchat |
| **Text Generation WebUI** | http://127.0.0.1:5000/v1 | any GGUF model |
| **vLLM** | http://127.0.0.1:8000/v1 | any HF model |

---

## 📖 完整文档

👉 **详细的本地部署指南请查看** [LOCALMODEL_SETUP.md](LOCALMODEL_SETUP.md)

包含：
- 详细安装步骤
- 模型选择建议
- 硬件要求
- 常见问题解答
- 性能优化

---

## ✨ 功能

### 原项目的全部功能

**结构化拆书**
- 参考小说整体结构与玩法循环
- 完整世界观设定
- 故事结构与阶段推进规律
- 故事情节单元摘要
- 章节核心摘要
- 关键情节节奏与情感节点

**高质量仿写**
- 核心玩法
- 全书长线主线
- 舞台路线图
- 角色成长线
- 故事情节单元
- 详细章纲
- 正文内容

**文风 & 写作规范**
- 语言风格提炼
- 叙述节奏与视角控制
- 情感表达方式
- 对话风格
- 整体行文规范

**其他特性**
- ✅ 全流程自动化
- ✅ 参考仿写（避免凭空创作）
- ✅ 目标世界资料库（可选）
- ✅ 正文去 AI 味精修
- ✅ 断点续写
- ✅ Web 工作台（8765 端口）
- ✅ 多轮对话调整

---

## 💻 使用示例

### Web 界面（推荐）

```bash
novel web
# 访问 http://127.0.0.1:8765
```

### 命令行

```bash
# 1. 初始化工作区
novel init 我的小说 --txt /path/to/reference.txt

# 2. 生成大纲
novel novel-outline 我的小说 --direction "你的创意灵感"

# 3. 生成故事情节
novel story-arcs 我的小说 --volume 1

# 4. 生成章纲
novel chapter-outlines 我的小说 --volume 1

# 5. 生成正文
novel write 我的小说 --volume 1 --start 1
```

---

## 🎯 对比：本地 vs 付费 API

| 维度 | 本地模型 | 付费 API |
|------|--------|--------|
| 💰 成本 | ✅ 0 元 | ❌ 按 token 计费 |
| 🚀 速度 | ⭐⭐⭐ 中等 | ⭐⭐⭐⭐⭐ 快速 |
| 📊 质量 | ⭐⭐⭐ 不错 | ⭐⭐⭐⭐⭐ 最佳 |
| 🔒 隐私 | ✅ 完全本地 | ❌ 上传到云端 |
| 💻 硬件 | ❌ 需要显卡 | ✅ 无要求 |
| 🎛️ 灵活性 | ✅ 可自定义 | ❌ 受限 |

---

## 🛠️ 原项目信息

- **原项目**：[XTmingyue/harnessNovel](https://github.com/XTmingyue/harnessNovel)
- **许可证**：GPL-3.0
- **原作者**：飞鸟 one the way

---

## 📝 环境要求

- Python 3.9+
- 本地 LLM 服务（Ollama / LM Studio / etc）
- 显卡推荐（CPU 也能跑，但很慢）

---

## 💡 后续计划

- [ ] 支持更多本地推理框架（llama.cpp、vLLM 等）
- [ ] 性能优化指南
- [ ] 模型微调文档
- [ ] 批量生成配置

---

## 📧 反馈

如有问题，欢迎提 Issue！

---

**开始你的免费小说创作之旅吧！** ✨

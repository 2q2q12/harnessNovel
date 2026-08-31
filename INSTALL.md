# harnessNovel 本地模型版 - 安装和使用指南

## 📦 安装

### 方法 1：从 PyPI 安装（推荐）

```bash
# 安装最新版本
pip install harnessNovel

# 或安装特定版本
pip install harnessNovel==2.0.2
```

### 方法 2：从源码安装（开发模式）

```bash
# 克隆仓库
git clone https://github.com/2q2q12/harnessNovel.git
cd harnessNovel

# 安装依赖并在开发模式下安装项目
pip install -e .

# 或直接安装
pip install .
```

### 方法 3：使用 pip 从 GitHub 直接安装

```bash
# 安装最新主分支版本
pip install git+https://github.com/2q2q12/harnessNovel.git

# 安装特定分支
pip install git+https://github.com/2q2q12/harnessNovel.git@main
```

---

## 🔄 更新

### 更新已安装的包

```bash
# 更新到最新版本
pip install --upgrade harnessNovel

# 或简写
pip install -U harnessNovel
```

### 检查当前版本

```bash
# 查看已安装版本
pip show harnessNovel

# 或运行命令检查
novel --version
```

### 从源码重新安装

```bash
# 如果是从源码安装（开发模式）
cd /path/to/harnessNovel
git pull origin main
pip install --upgrade -e .
```

---

## ✅ 验证安装

安装后，验证 `novel` 命令是否可用：

```bash
# 检查命令是否可用
novel --help

# 输出应该显示所有可用命令
```

如果看到帮助信息，说明安装成功！

---

## 🔧 首次配置

安装完成后，需要配置本地模型：

```bash
# 1. 初始化配置文件
novel config

# 2. 编辑配置文件
# Linux/Mac:
nano ~/.harnessNovel/.env
# 或
vi ~/.harnessNovel/.env

# Windows:
# 编辑 %USERPROFILE%\\.harnessNovel\\.env
```

### 配置示例（Ollama）

```ini
# 参考小说拆解模型
DATA_BUILDER_MODEL=mistral
DATA_BUILDER_BASE_URL=http://127.0.0.1:11434/v1
DATA_BUILDER_API_KEY=dummy

# 全书设计与舞台设计模型
ADAPTIVE_BUILDER_MODEL=mistral
ADAPTIVE_BUILDER_BASE_URL=http://127.0.0.1:11434/v1
ADAPTIVE_BUILDER_API_KEY=dummy

# 故事情节、章纲、正文模型
ADAPTIVE_BUILDER_LITE_MODEL=mistral
ADAPTIVE_BUILDER_LITE_BASE_URL=http://127.0.0.1:11434/v1
ADAPTIVE_BUILDER_LITE_API_KEY=dummy
```

---

## 🚀 快速开始

### 前置条件

1. **安装本地 LLM 服务**（选一个）

```bash
# Ollama（推荐）
ollama serve

# 在新终端
ollama pull mistral
```

2. **运行 novel config 配置好本地模型**

### 开始创作

#### 方式 1：Web 界面（推荐）

```bash
# 启动 Web 工作台
novel web

# 打开浏览器访问
# http://127.0.0.1:8765
```

#### 方式 2：命令行

```bash
# 创建工作空间并导入参考小说
novel init 我的小说 --txt /path/to/reference.txt

# 生成大纲
novel novel-outline 我的小说 --direction "你的创意灵感"

# 生成故事情节
novel story-arcs 我的小说 --volume 1

# 生成章纲
novel chapter-outlines 我的小说 --volume 1

# 生成正文
novel write 我的小说 --volume 1 --start 1
```

---

## 🐛 常见问题

### Q: 安装失败显示 "Permission denied"

```bash
# 解决方案：使用 --user 参数
pip install --user harnessNovel

# 或使用虚拟环境（推荐）
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\\Scripts\\activate  # Windows
pip install harnessNovel
```

### Q: 找不到 `novel` 命令

```bash
# 检查 pip 是否安装成功
pip show harnessNovel

# 如果安装了但找不到命令，重新安装
pip uninstall harnessNovel
pip install harnessNovel

# 或指定 Python 可执行文件
python -m novel.cli --help
```

### Q: 更新后出现错误

```bash
# 彻底卸载并重新安装
pip uninstall harnessNovel
pip cache purge  # 清除 pip 缓存
pip install harnessNovel
```

### Q: 本地模型服务未运行

```bash
# 确保 Ollama 已启动
ollama serve

# 测试连接
curl http://127.0.0.1:11434/api/tags

# 如果显示模型列表，说明服务正常
```

---

## 📚 系统要求

### 最小要求

- Python 3.9+
- 本地 LLM 服务（Ollama / LM Studio / 等）
- 4GB+ RAM（建议 8GB+）
- 显卡可选（有显卡会快 10-20 倍）

### 依赖包（自动安装）

```
openai>=1.0.0
charset-normalizer>=3.0
fastapi>=0.110
uvicorn>=0.27
python-multipart>=0.0.9
```

---

## 📖 详细文档

更多信息请参考：

- [本地模型完整部署指南](LOCALMODEL_SETUP.md)
- [项目说明](README_LOCAL.md)
- [原项目文档](README.md)

---

## 💡 提示

- 首次运行会自动创建配置文件和工作目录
- 所有数据都保存在 `~/.harnessNovel/` 下
- Web 界面支持多轮对话调整
- 可以随时暂停和恢复任务

---

**现在开始你的免费小说创作之旅吧！** ✨

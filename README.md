# Python Chatbot API

一个基于FastAPI构建的简单且可扩展的RESTful API服务，用于提供基于GPT的聊天回复，并支持未来的提示工程实验。

## 项目概述

**项目名称:** Python Chatbot API  
**目标:** 构建一个使用FastAPI和OpenAI Python SDK的RESTful API服务，提供GPT聊天回复功能

## 核心特性

- 🧠 **GPT API集成**: 通过官方Python SDK集成OpenAI GPT API
- 🔁 **端点**: POST `/api/chat` - 接受 `{"message": "...", "history": [...]}` 并返回GPT响应
- 🔒 **API密钥认证**: 从环境变量读取OpenAI API密钥；如果缺失则拒绝请求
- 📜 **系统提示**: 可在`.env`中配置系统提示
- 📂 **日志记录**: 将请求/响应保存到SQLite或本地文件以供后续分析
- 🧱 **框架**: FastAPI + Pydantic + Uvicorn
- ☁️ **部署**: 提供Dockerfile和`docker-compose.yml`（用于本地运行或服务器部署）

## 技术栈

- 语言: Python 3.11
- 框架: FastAPI
- LLM SDK: openai (pypi)
- 服务器: Uvicorn
- 存储: SQLite (通过SQLAlchemy)
- 部署: Docker / docker-compose

## 文件结构

```
/app
├─ main.py # FastAPI应用和路由
├─ models.py # Pydantic请求/响应模型
├─ openai_client.py # GPT请求包装器
├─ db.py # SQLite日志记录
└─ config.py # 设置(.env包装器)
/Dockerfile
/docker-compose.yml
/README.md
/.env.example
```

## 快速开始

### 1. 克隆项目

```bash
git clone <your-repo-url>
cd python-chatbot-api
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置环境变量

复制示例环境文件并填写您的OpenAI API密钥：

```bash
cp .env.example .env
# 编辑 .env 文件，填入您的OpenAI API密钥
```

### 4. 运行应用

#### 方式一：直接运行
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

#### 方式二：使用Docker
```bash
docker build -t chatbot-api .
docker run -p 8000:8000 chatbot-api
```

#### 方式三：使用docker-compose
```bash
docker-compose up
```

## API使用

### POST `/api/chat`

**请求体:**
```json
{
  "message": "你好，你能帮我写个Python函数吗？",
  "history": [
    {
      "role": "user",
      "content": "你好"
    },
    {
      "role": "assistant",
      "content": "你好！有什么我可以帮助你的吗？"
    }
  ]
}
```

**响应:**
```json
{
  "response": "当然可以！请告诉我你需要什么样的Python函数，我会为你编写。"
}
```

## 部署

### Docker部署

项目包含完整的Docker支持：

1. 构建镜像：
```bash
docker build -t chatbot-api .
```

2. 运行容器：
```bash
docker run -p 8000:8000 chatbot-api
```

### Docker Compose部署

```bash
docker-compose up
```

## 日志记录

所有请求和响应都会自动记录到SQLite数据库中，文件名为`chat_logs.db`。

## 配置选项

在`.env`文件中可以配置以下选项：

- `OPENAI_API_KEY`: OpenAI API密钥
- `OPENAI_MODEL`: 使用的GPT模型（默认: gpt-3.5-turbo）
- `SYSTEM_PROMPT`: 系统提示（可选）
- `TEMPERATURE`: 生成文本的随机性（0.0-1.0，默认: 0.7）
- `MAX_TOKENS`: 最大生成token数（默认: 1000）

## 安全注意事项

- 请不要在代码中硬编码API密钥
- 建议在生产环境中使用更严格的CORS策略
- 建议添加速率限制以防止滥用

## 贡献

欢迎提交issue和pull request来改进这个项目！

## 许可证

MIT License
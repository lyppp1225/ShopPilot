# ShopPilot

ShopPilot 是一个面向电商售后场景的 RAG 与 Agent 项目。

项目将实现售后政策检索、订单查询、退货资格判断和退货申请等功能，用于学习大模型 API、RAG、工具调用、状态管理和项目测试。

## 当前进度

- [x] 创建项目目录
- [x] 创建 Python 3.11 虚拟环境
- [x] 安装项目依赖
- [x] 配置环境变量
- [ ] 实现基础大模型调用
- [ ] 实现多轮对话
- [ ] 构建售后政策知识库
- [ ] 实现订单查询
- [ ] 实现退货申请
- [ ] 完成项目评测

## 技术栈

- Python 3.11
- OpenAI Python SDK
- python-dotenv
- SQLite
- Chroma
- Streamlit

> SQLite、Chroma 和 Streamlit 将在后续开发中加入。

## 项目结构

```text
ShopPilot/
├── .env.example
├── .gitignore
├── llm.py
├── main.py
├── README.md
└── requirements.txt
```

说明：

- `main.py`：程序入口，负责用户输入和输出。
- `llm.py`：封装大模型接口调用。
- `.env.example`：环境变量配置示例。
- `requirements.txt`：项目依赖及其版本。
- `README.md`：项目说明文档。

## 环境要求

- Windows 11
- Python 3.11
- Git

## 安装方法

### 1. 创建虚拟环境

```powershell
py -3.11 -m venv .venv
```

### 2. 激活虚拟环境

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. 安装项目依赖

```powershell
python -m pip install -r requirements.txt
```

## 配置环境变量

复制 `.env.example` 并命名为 `.env`：

```powershell
Copy-Item .env.example .env
```

然后在 `.env` 中填写自己的模型配置：

```dotenv
LLM_API_KEY=your_api_key_here
LLM_BASE_URL=https://example.com/v1
LLM_MODEL=your_model_name
```

不要将包含真实 API Key 的 `.env` 文件提交到 GitHub。

## 运行项目

```powershell
python main.py
```

> 当前项目仍在开发中，基础对话功能将在下一步实现。

## 学习目标

通过本项目掌握：

1. 大模型 API 调用；
2. 多轮对话上下文管理；
3. RAG 文档检索；
4. Agent 工具调用；
5. SQLite 业务数据查询；
6. 状态管理与重复提交控制；
7. 测试、评测和错误分析。
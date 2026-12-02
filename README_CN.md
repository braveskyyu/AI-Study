<p align="right"><b>中文</b> | <a href="README.md">English</a></p>

# AI 动手学习示例：从机器学习到大模型 Agent

一组可以动手运行的 AI 示例，**从零开始**，一路走到大模型应用（RAG、Agent）。每个示例都附带测试数据、带注释的代码，以及一份写明运行命令和**真实运行结果**的 README。

```
00 起步 ─► 01 机器学习 ─► 02 深度学习 ─► 03 大模型基础 ─► 04 RAG ─► 05 Agent
（Python）  （scikit-learn）  （PyTorch）     （调用 LLM）    （读你的文档）（调用工具）
```

本项目是独立的：一条 `docker compose` 命令就能启动所有需要的组件，包括一个在本机 CPU 上运行的大模型，**不需要 GPU、不需要 API key、不花钱**。

## 从哪里开始

| 文档 | 作用 |
|---|---|
| **[AI 学习路线](LEARNING_ROADMAP.md)** | **先看这个。** 12 周从零开始的学习计划：每个阶段看什么、做哪些 case、怎么自测 |
| [AI 术语表](GLOSSARY.md) | 遇到看不懂的名词就查，每个词都链接到第一次用到它的 case |
| 本页 | 环境安装、所有 case 的目录 |

建议**按章节顺序**学，每一章都用到前一章的概念。

## AI 是什么：几个词的关系

```
人工智能 AI
└── 机器学习 Machine Learning：从数据中学规律，而不是人写规则          ← 第 1 章
    └── 深度学习 Deep Learning：用多层神经网络来学                    ← 第 2 章
        └── 大语言模型 LLM：在海量文本上训练的超大神经网络（Transformer） ← 第 3 章
            └── LLM 应用：RAG（给模型资料）、Agent（让模型用工具）       ← 第 4、5 章
```

| 层次 | 你在做什么 | 典型工具 | 本项目 |
|---|---|---|---|
| 基础工具 | 写 Python、处理数字和表格 | Python、NumPy、pandas | [00](00.%20Getting%20Started/README_CN.md) |
| 机器学习 | 准备数据、选模型、训练、评估 | scikit-learn、XGBoost | [01](01.%20Machine%20Learning/README_CN.md) |
| 深度学习 | 设计网络、训练、调参 | PyTorch | [02](02.%20Deep%20Learning/README_CN.md) |
| 大模型应用 | **不训练模型**，而是调用现成的大模型 API，写提示词、接数据、接工具 | OpenAI 兼容 API、Ollama、各家 SDK | [03](03.%20LLM%20Basics/README_CN.md)、[04](04.%20RAG/README_CN.md)、[05](05.%20Agents/README_CN.md) |

现在大部分开发者接触 AI 的方式是第三层。但前两层的概念（训练/测试、过拟合、评估指标、向量和相似度）在第三层随处可见，所以本项目从头讲起。

### 一次 LLM 调用长什么样

```python
from openai import OpenAI
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")   # 本机的 Ollama

resp = client.chat.completions.create(
    model="qwen2.5:1.5b",
    messages=[{"role": "system", "content": "你是理财助手，回答不超过两句话。"},
              {"role": "user", "content": "定期存款和活期存款有什么区别？"}],
)
print(resp.choices[0].message.content)
```

第 3~5 章所有的东西，都是在这几行的基础上加东西：加更好的提示词、加检索到的资料（RAG）、加工具（Agent）、加校验和评测。

## 安装

### 前提条件

- **Docker Desktop**（带 Docker Compose v2）
- 给 Docker 分配**至少 4 GB 内存**（Docker Desktop → Settings → Resources）
- 大约 **10 GB 磁盘空间**：Ollama 镜像约 6 GB、Python 镜像约 2 GB、两个模型约 2.2 GB
- 可选：一个能渲染 Markdown 的工具来读 README，比如 **VS Code**（自带预览）、Typora、Obsidian

所有命令都在**本文件夹**（包含 `docker-compose.yml` 的目录）执行。命令按 **Windows PowerShell** 编写，在 macOS / Linux 的终端里同样可以直接运行。

### 启动环境

```powershell
docker compose up -d --build
```

第一次启动要做三件事，需要 10~20 分钟（取决于网速）：

1. 构建 `lab` 镜像（Python 3.12 + numpy、pandas、scikit-learn、PyTorch CPU 版、openai）
2. 下载 Ollama 镜像
3. `ollama-init` 容器下载两个模型：对话模型 `qwen2.5:1.5b`（约 1 GB）和 embedding 模型 `bge-m3`（约 1.2 GB）

### 确认环境正常

```powershell
docker compose ps -a
```

应该看到 `ollama`、`lab` 在运行，`ollama-init` 是 `Exited (0)`。再确认两个模型都下载好了：

```powershell
docker exec ollama ollama list
```

```
NAME             ID              SIZE      MODIFIED
bge-m3:latest    790764642607    1.2 GB    ...
qwen2.5:1.5b     65ec06548149    986 MB    ...
```

> 只做第 0~2 章的话，不需要等模型下载完。

### 停止或删除环境

停止容器（模型保留）：

```powershell
docker compose stop
```

删除容器**和下载的模型**：

```powershell
docker compose down -v
```

### 各个容器的作用

| 容器 | 用途 |
|---|---|
| `ollama` | 在本机运行大模型，提供 OpenAI 兼容 API。容器内地址 `http://ollama:11434/v1`，本机 `http://localhost:11434/v1` |
| `ollama-init` | 一次性任务：下载模型后退出 |
| `lab` | Python 环境，本文件夹挂载在 `/labs`，所有 case 都在这里运行 |

## 包含哪些示例

| 章节 | 学什么 |
|---|---|
| [00 – Getting Started](00.%20Getting%20Started/README_CN.md) | 够用的 Python、NumPy、pandas；什么是“从数据中学习” |
| [01 – Machine Learning](01.%20Machine%20Learning/README_CN.md) | 回归、分类、不平衡数据、聚类；训练集/测试集和评估指标 |
| [02 – Deep Learning](02.%20Deep%20Learning/README_CN.md) | 梯度下降、神经网络、过拟合 |
| [03 – LLM Basics](03.%20LLM%20Basics/README_CN.md) | 调用大模型、token 与上下文、提示词工程、结构化输出 |
| [04 – RAG](04.%20RAG/README_CN.md) | embedding、语义搜索、基于文档的问答、RAG 评测 |
| [05 – Agents](05.%20Agents/README_CN.md) | 工具调用、Agent 循环与人工确认、提示词注入 |

**00 – Getting Started**

| Case | 学什么 |
|---|---|
| [01 – Python](00.%20Getting%20Started/01-python/README_CN.md) | 够用的语法；和 Java 对照 |
| [02 – NumPy](00.%20Getting%20Started/02-numpy/README_CN.md) | 数组、向量、余弦相似度、矩阵乘法 |
| [03 – pandas](00.%20Getting%20Started/03-pandas/README_CN.md) | 读 CSV、筛选、分组汇总；和 SQL 对照 |
| [04 – 人写规则 vs 从数据中学](00.%20Getting%20Started/04-rules-vs-learning/README_CN.md) | **第一课**：数据、模型、参数、训练、评估 |

**01 – Machine Learning**

| Case | 学什么 |
|---|---|
| [01 – 线性回归](01.%20Machine%20Learning/01-linear-regression/README_CN.md) | 特征和标签、训练集/测试集、权重、MAE 和 R² |
| [02 – 分类](01.%20Machine%20Learning/02-classification/README_CN.md) | 逻辑回归 vs 决策树、混淆矩阵、精确率/召回率 |
| [03 – 不平衡数据](01.%20Machine%20Learning/03-imbalanced-fraud/README_CN.md) | 99% 准确率的陷阱、`class_weight`、调阈值 |
| [04 – 聚类](01.%20Machine%20Learning/04-clustering/README_CN.md) | 无监督学习、特征缩放、选 k |

**02 – Deep Learning**

| Case | 学什么 |
|---|---|
| [01 – 梯度下降](02.%20Deep%20Learning/01-gradient-descent/README_CN.md) | loss、梯度、学习率；手写 vs PyTorch；训练循环的 4 行骨架 |
| [02 – 神经网络](02.%20Deep%20Learning/02-neural-network/README_CN.md) | 多层网络、ReLU、Adam、和逻辑回归对比 |
| [03 – 过拟合](02.%20Deep%20Learning/03-overfitting/README_CN.md) | train vs val loss、Dropout、weight decay、early stopping |

**03 – LLM Basics**

| Case | 学什么 |
|---|---|
| [01 – 第一次调用](03.%20LLM%20Basics/01-first-chat/README_CN.md) | messages 和角色、system prompt、temperature、流式输出 |
| [02 – Token 与上下文](03.%20LLM%20Basics/02-tokens-and-context/README_CN.md) | token 是什么、模型没有记忆、上下文窗口 |
| [03 – 提示词工程](03.%20LLM%20Basics/03-prompt-engineering/README_CN.md) | 模糊 vs 清晰 vs few-shot，用标注数据量化对比 |
| [04 – 结构化输出](03.%20LLM%20Basics/04-structured-output/README_CN.md) | 从文本抽取 JSON、JSON Schema、Pydantic 校验 |

**04 – RAG**

| Case | 学什么 |
|---|---|
| [01 – Embedding](04.%20RAG/01-embeddings/README_CN.md) | 文本变向量、余弦相似度、跨语言 |
| [02 – 语义搜索](04.%20RAG/02-semantic-search/README_CN.md) | 关键词搜索 vs 向量搜索 |
| [03 – RAG 问答](04.%20RAG/03-rag-qa/README_CN.md) | 切分 → 索引 → 检索 → 生成；引用来源；不知道就说不知道 |
| [04 – RAG 评测](04.%20RAG/04-rag-evaluation/README_CN.md) | Hit@k、端到端正确率、对比两种切分方式 |

**05 – Agents**

| Case | 学什么 |
|---|---|
| [01 – 工具调用](05.%20Agents/01-tool-calling/README_CN.md) | 模型不执行代码，而是请你的程序调用函数 |
| [02 – Agent 循环](05.%20Agents/02-agent-loop/README_CN.md) | 多步调用、步数上限、危险操作需要人工确认 |
| [03 – 提示词注入](05.%20Agents/03-prompt-injection/README_CN.md) | 外部数据里藏着指令；真正的防护在程序里 |

## 目录结构

```
AI/
├── README.md                 # 英文版首页（GitHub 默认显示）
├── README_CN.md              # 本文件（中文版）
├── LEARNING_ROADMAP.md       # 12 周从零开始的学习计划
├── GLOSSARY.md               # 名词解释
├── docker-compose.yml        # Ollama + Python lab
├── docker/lab/               # lab 镜像的 Dockerfile 和 requirements.txt
├── common/llm.py             # 第 3~5 章共用的 LLM 客户端（chat、embed）
├── tools/generate_data.py    # 生成第 1、2 章的模拟数据
├── 00. Getting Started/
├── 01. Machine Learning/
├── 02. Deep Learning/
├── 03. LLM Basics/
├── 04. RAG/
└── 05. Agents/
```

每个 case 文件夹里有 `main.py`（代码）、`data/`（测试数据，如果需要）和它的中文 README（`README_CN.md`）、英文 README（`README.md`）。

## 每个示例的运行方式

所有 case 的运行方式都一样：在 `lab` 容器里运行它的 `main.py`。

```powershell
docker compose exec lab python "01. Machine Learning/01-linear-regression/main.py"
```

想自己试代码，可以打开容器里的 Python 交互环境（`common/` 已经在 `PYTHONPATH` 里）：

```powershell
docker compose exec lab python
```

```python
>>> from llm import chat
>>> chat([{"role": "user", "content": "你好"}])
```

改了 `main.py` 不需要重新构建，文件夹是挂载进容器的，保存后直接再跑一次即可。

## 换成云端模型（可选）

本机的 1.5B 小模型适合学习原理，但能力有限。想看看同样的代码在强模型上的效果，只要服务商提供 **OpenAI 兼容 API**（DeepSeek、通义千问、Kimi、智谱、OpenAI 等都提供），改 [docker-compose.yml](docker-compose.yml) 里 `lab` 的环境变量就行，代码不用动：

```yaml
    environment:
      LLM_BASE_URL: https://api.deepseek.com/v1      # 服务商的 OpenAI 兼容地址
      LLM_API_KEY: ${LLM_API_KEY}                     # 从本机环境变量读取，不要把 key 写进文件
      CHAT_MODEL: deepseek-chat
```

然后 `docker compose up -d lab` 重建容器。注意：

- embedding（第 4 章）走的是单独的 `EMBED_BASE_URL`，默认仍是本地 Ollama 的 `bge-m3`，所以换了对话模型，第 4 章照样能跑。
- 调用云端 API 会产生费用，数据会发到服务商。

## 版本

| 组件 | 版本 |
|---|---|
| Ollama | 0.13.0 |
| 对话模型 | qwen2.5:1.5b |
| Embedding 模型 | bge-m3 |
| Python | 3.12 |
| PyTorch | 2.5.1（CPU） |
| scikit-learn | 1.5.2 |
| openai（Python 客户端） | 1.57.0 |

## 延伸阅读

见 [AI 学习路线](LEARNING_ROADMAP.md#五推荐资料汇总)。

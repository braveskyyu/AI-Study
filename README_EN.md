<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# Hands-On AI Examples: From Machine Learning to LLM Agents

A set of runnable AI examples that start **from zero** and go all the way to LLM applications (RAG and Agents). Every example comes with test data, commented code, and a README with the exact commands and the **real output** they produce.

> **Language note:** every chapter and case README has an English version (`README_EN.md`, linked below). The learning roadmap and the glossary are in Chinese only. Code, comments and commands are in English; the programs' prompts and printed output are in Chinese, and each README explains the output in English.

```
00 Start ─► 01 Machine Learning ─► 02 Deep Learning ─► 03 LLM Basics ─► 04 RAG ─► 05 Agents
(Python)     (scikit-learn)          (PyTorch)           (calling LLMs)   (your docs) (tools)
```

The project is self-contained: one `docker compose` command starts everything it needs, including an LLM that runs on your own CPU. **No GPU, no API key, no cost.**

## Where to start

| Document | What it is |
|---|---|
| **[AI learning roadmap](AI_学习路线.md)** (Chinese) | **Read this first.** A 12-week plan from zero: what to watch, which cases to run, and how to check yourself at each stage |
| [AI glossary](AI_术语表.md) (Chinese) | Look up any term you don't know; each term links to the case where it first appears |
| This page | Environment setup and the list of all cases |

Work through the chapters **in order**: each one builds on the concepts of the previous one.

## What is AI: how the terms relate

```
Artificial Intelligence (AI)
└── Machine Learning: learn patterns from data instead of writing rules by hand   ← Chapter 1
    └── Deep Learning: learn with multi-layer neural networks                     ← Chapter 2
        └── Large Language Models (LLMs): huge neural networks (Transformers)
            trained on massive amounts of text                                    ← Chapter 3
            └── LLM applications: RAG (give the model your documents),
                Agents (let the model use tools)                                  ← Chapters 4, 5
```

| Layer | What you do | Typical tools | In this project |
|---|---|---|---|
| Foundations | Write Python, work with numbers and tables | Python, NumPy, pandas | [00](00.%20Getting%20Started/README_EN.md) |
| Machine learning | Prepare data, choose a model, train, evaluate | scikit-learn, XGBoost | [01](01.%20Machine%20Learning/README_EN.md) |
| Deep learning | Design networks, train, tune | PyTorch | [02](02.%20Deep%20Learning/README_EN.md) |
| LLM applications | **No training.** Call an existing LLM through an API; write prompts, connect data and tools | OpenAI-compatible APIs, Ollama, vendor SDKs | [03](03.%20LLM%20Basics/README_EN.md), [04](04.%20RAG/README_EN.md), [05](05.%20Agents/README_EN.md) |

Today most developers meet AI at the third layer. But the ideas from the first two layers (train/test splits, overfitting, evaluation metrics, vectors and similarity) show up everywhere in the third, so this project starts from the beginning.

### What an LLM call looks like

```python
from openai import OpenAI
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")   # local Ollama

resp = client.chat.completions.create(
    model="qwen2.5:1.5b",
    messages=[{"role": "system", "content": "You are a personal finance assistant. Answer in at most two sentences."},
              {"role": "user", "content": "What is the difference between a fixed deposit and a savings account?"}],
)
print(resp.choices[0].message.content)
```

Everything in chapters 3–5 builds on these few lines: better prompts, retrieved documents (RAG), tools (Agents), plus validation and evaluation.

## Setup

### Prerequisites

- **Docker Desktop** (with Docker Compose v2)
- **At least 4 GB of memory** for Docker (Docker Desktop → Settings → Resources)
- About **10 GB of disk space**: Ollama image ~6 GB, Python image ~2 GB, two models ~2.2 GB
- Optional: a Markdown viewer for the READMEs, e.g. **VS Code** (built-in preview), Typora, Obsidian

Run all commands from **this folder** (the one containing `docker-compose.yml`). The commands are written for **Windows PowerShell** and work as-is in a macOS / Linux terminal.

### Start the environment

```powershell
docker compose up -d --build
```

The first start does three things and takes 10–20 minutes depending on your network:

1. Builds the `lab` image (Python 3.12 + numpy, pandas, scikit-learn, PyTorch CPU, openai)
2. Downloads the Ollama image
3. The `ollama-init` container downloads two models: the chat model `qwen2.5:1.5b` (~1 GB) and the embedding model `bge-m3` (~1.2 GB)

You only need this command the first time. Afterwards use `docker compose stop` / `docker compose start`.

### Check that it works

```powershell
docker compose ps -a
```

`ollama` and `lab` should be running, and `ollama-init` should show `Exited (0)`. Then check that both models are downloaded:

```powershell
docker exec ollama ollama list
```

```
NAME             ID              SIZE      MODIFIED
bge-m3:latest    790764642607    1.2 GB    ...
qwen2.5:1.5b     65ec06548149    986 MB    ...
```

> Chapters 0–2 don't need the models, so you can start on them while the download finishes.

### Stop or remove the environment

Stop the containers (models are kept):

```powershell
docker compose stop
```

Remove the containers **and the downloaded models**:

```powershell
docker compose down -v
```

### What each container does

| Container | Purpose |
|---|---|
| `ollama` | Runs the LLMs locally behind an OpenAI-compatible API. Inside Docker: `http://ollama:11434/v1`; from your machine: `http://localhost:11434/v1` |
| `ollama-init` | One-off job: downloads the models, then exits |
| `lab` | Python environment. This folder is mounted at `/labs`; every case runs here |

## The examples

| Chapter | What you learn |
|---|---|
| [00 – Getting Started](00.%20Getting%20Started/README_EN.md) | Just enough Python, NumPy and pandas; what "learning from data" means |
| [01 – Machine Learning](01.%20Machine%20Learning/README_EN.md) | Regression, classification, imbalanced data, clustering; train/test splits and evaluation metrics |
| [02 – Deep Learning](02.%20Deep%20Learning/README_EN.md) | Gradient descent, neural networks, overfitting |
| [03 – LLM Basics](03.%20LLM%20Basics/README_EN.md) | Calling an LLM, tokens and context, prompt engineering, structured output |
| [04 – RAG](04.%20RAG/README_EN.md) | Embeddings, semantic search, question answering over documents, evaluating RAG |
| [05 – Agents](05.%20Agents/README_EN.md) | Tool calling, the agent loop with human confirmation, prompt injection |

**00 – Getting Started**

| Case | What you learn |
|---|---|
| [01 – Python](00.%20Getting%20Started/01-python/README_EN.md) | Just enough syntax, compared with Java |
| [02 – NumPy](00.%20Getting%20Started/02-numpy/README_EN.md) | Arrays, vectors, cosine similarity, matrix multiplication |
| [03 – pandas](00.%20Getting%20Started/03-pandas/README_EN.md) | Reading CSV, filtering, group-by; compared with SQL |
| [04 – Rules vs learning](00.%20Getting%20Started/04-rules-vs-learning/README_EN.md) | **Lesson one**: data, model, parameters, training, evaluation |

**01 – Machine Learning**

| Case | What you learn |
|---|---|
| [01 – Linear regression](01.%20Machine%20Learning/01-linear-regression/README_EN.md) | Features and labels, train/test split, weights, MAE and R² |
| [02 – Classification](01.%20Machine%20Learning/02-classification/README_EN.md) | Logistic regression vs decision tree, confusion matrix, precision/recall |
| [03 – Imbalanced data](01.%20Machine%20Learning/03-imbalanced-fraud/README_EN.md) | The 99%-accuracy trap, `class_weight`, choosing a threshold |
| [04 – Clustering](01.%20Machine%20Learning/04-clustering/README_EN.md) | Unsupervised learning, feature scaling, choosing k |

**02 – Deep Learning**

| Case | What you learn |
|---|---|
| [01 – Gradient descent](02.%20Deep%20Learning/01-gradient-descent/README_EN.md) | Loss, gradients, learning rate; by hand vs PyTorch; the 4-line training loop |
| [02 – Neural network](02.%20Deep%20Learning/02-neural-network/README_EN.md) | Multi-layer networks, ReLU, Adam, comparison with logistic regression |
| [03 – Overfitting](02.%20Deep%20Learning/03-overfitting/README_EN.md) | Train vs validation loss, dropout, weight decay, early stopping |

**03 – LLM Basics**

| Case | What you learn |
|---|---|
| [01 – First chat](03.%20LLM%20Basics/01-first-chat/README_EN.md) | Messages and roles, system prompt, temperature, streaming |
| [02 – Tokens and context](03.%20LLM%20Basics/02-tokens-and-context/README_EN.md) | What tokens are, why the model has no memory, the context window |
| [03 – Prompt engineering](03.%20LLM%20Basics/03-prompt-engineering/README_EN.md) | Vague vs clear vs few-shot prompts, measured on labelled data |
| [04 – Structured output](03.%20LLM%20Basics/04-structured-output/README_EN.md) | Extracting JSON from text, JSON Schema, Pydantic validation |

**04 – RAG**

| Case | What you learn |
|---|---|
| [01 – Embeddings](04.%20RAG/01-embeddings/README_EN.md) | Text to vectors, cosine similarity, cross-language matching |
| [02 – Semantic search](04.%20RAG/02-semantic-search/README_EN.md) | Keyword search vs vector search |
| [03 – RAG QA](04.%20RAG/03-rag-qa/README_EN.md) | Chunk → index → retrieve → generate; citing sources; saying "I don't know" |
| [04 – RAG evaluation](04.%20RAG/04-rag-evaluation/README_EN.md) | Hit@k, end-to-end accuracy, comparing two chunking strategies |

**05 – Agents**

| Case | What you learn |
|---|---|
| [01 – Tool calling](05.%20Agents/01-tool-calling/README_EN.md) | The model doesn't run code; it asks your program to call a function |
| [02 – Agent loop](05.%20Agents/02-agent-loop/README_EN.md) | Multi-step calls, a step limit, human confirmation for risky actions |
| [03 – Prompt injection](05.%20Agents/03-prompt-injection/README_EN.md) | Instructions hidden in external data; the real defence lives in your code |

## Folder structure

```
AI/
├── README.md                 # Overview (Chinese)
├── README_EN.md              # This file
├── AI_学习路线.md             # 12-week learning roadmap from zero (Chinese)
├── AI_术语表.md               # Glossary (Chinese)
├── docker-compose.yml        # Ollama + Python lab
├── docker/lab/               # Dockerfile and requirements.txt for the lab image
├── common/llm.py             # LLM client shared by chapters 3–5 (chat, embed)
├── tools/generate_data.py    # Generates the synthetic data for chapters 1 and 2
├── 00. Getting Started/
├── 01. Machine Learning/
├── 02. Deep Learning/
├── 03. LLM Basics/
├── 04. RAG/
└── 05. Agents/
```

Each case folder contains `main.py` (the code), `data/` (test data, where needed) and its README in Chinese (`README.md`) and English (`README_EN.md`).

## How to run a case

Every case runs the same way: execute its `main.py` in the `lab` container.

```powershell
docker compose exec lab python "01. Machine Learning/01-linear-regression/main.py"
```

To experiment, open a Python shell in the container (`common/` is already on `PYTHONPATH`):

```powershell
docker compose exec lab python
```

```python
>>> from llm import chat
>>> chat([{"role": "user", "content": "Hello"}])
```

No rebuild is needed after editing `main.py`: the folder is mounted into the container, so just save and run again.

## Using a cloud model (optional)

The local 1.5B model is good for learning how things work, but its abilities are limited. To see the same code with a stronger model, use any provider with an **OpenAI-compatible API** (DeepSeek, Qwen, Kimi, Zhipu, OpenAI and others) and change the `lab` environment variables in [docker-compose.yml](docker-compose.yml). No code changes are needed:

```yaml
    environment:
      LLM_BASE_URL: https://api.deepseek.com/v1      # the provider's OpenAI-compatible endpoint
      LLM_API_KEY: ${LLM_API_KEY}                     # read from your environment; never write keys into files
      CHAT_MODEL: deepseek-chat
```

Then recreate the container with `docker compose up -d lab`. Notes:

- Embeddings (chapter 4) use a separate `EMBED_BASE_URL`, which still points to the local `bge-m3` in Ollama, so chapter 4 keeps working after you switch the chat model.
- Cloud APIs cost money, and your data is sent to the provider.

## Versions

| Component | Version |
|---|---|
| Ollama | 0.13.0 |
| Chat model | qwen2.5:1.5b |
| Embedding model | bge-m3 |
| Python | 3.12 |
| PyTorch | 2.5.1 (CPU) |
| scikit-learn | 1.5.2 |
| openai (Python client) | 1.57.0 |

## Further reading

See the resource list in the [AI learning roadmap](AI_学习路线.md#五推荐资料汇总) (Chinese). Most of the courses and articles listed there are in English.

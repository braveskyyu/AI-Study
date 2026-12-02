<p align="right"><b>中文</b> | <a href="README.md">English</a></p>

# 03. LLM Basics（大语言模型基础）

[⬆ 返回首页](../README_CN.md)

大语言模型（LLM）是一个超大的神经网络（[第 2 章](../02.%20Deep%20Learning/README_CN.md)那种，只是有几十亿到上万亿个参数），用海量文本训练出一个本事：**给一段文字，预测下一个词（token）**。一个词一个词地接着写下去，就成了回答。

作为开发者，你不需要自己训练它，而是**通过 API 调用它**。这一章学的就是怎么调用、怎么写提示词、怎么拿到程序能用的结果。

```
你的程序 ──messages（JSON）──► LLM API ──► 回复文本 / JSON / 工具调用
              ▲                                    │
              └────────────── 下一轮 ───────────────┘
```

## 4 个 case

| # | 文件夹 | 学什么 |
|---|---|---|
| 1 | [01-first-chat](01-first-chat/README_CN.md) | `messages` 和 3 种角色；system prompt；`temperature`；流式输出 |
| 2 | [02-tokens-and-context](02-tokens-and-context/README_CN.md) | token 是什么；模型没有记忆；多轮对话 = 每次重发历史；上下文窗口 |
| 3 | [03-prompt-engineering](03-prompt-engineering/README_CN.md) | 模糊提示 vs 清晰提示 vs few-shot，用 12 条标注数据**量化**对比 |
| 4 | [04-structured-output](04-structured-output/README_CN.md) | 从自由文本里抽取 JSON；JSON Schema 约束；Pydantic 校验 |

## 用的是哪个模型

默认用 [Ollama](https://ollama.com/) 在本机运行的 **qwen2.5:1.5b**（阿里通义千问，15 亿参数，约 1 GB）。选它是因为：

- 免费、不需要 API key、数据不出本机；
- 中文好，支持工具调用和 JSON 输出；
- 小到可以在普通笔记本的 CPU 上跑。

代价是它**远不如** Claude、GPT、DeepSeek、Qwen-Max 这些大模型聪明：指令经常不完全遵守、偶尔答非所问。这在学习时反而是好事，问题会暴露得更明显，你会更清楚为什么需要好的提示词、校验和评测。

所有代码都通过 **OpenAI 兼容 API** 调用（[common/llm.py](../common/llm.py)），这是目前几乎所有模型服务商都支持的接口。想换成更强的模型，只改环境变量，见首页[换成云端模型](../README_CN.md#换成云端模型可选)。

## 开始之前

环境需要已经启动，并且 `ollama-init` 已经把模型下载完（见首页的[安装](../README_CN.md#安装)）。CPU 上推理比较慢，每个 case 大约运行 30 秒到 3 分钟。

模型输出带有随机性，代码里固定了 `temperature=0` 和 `seed=42`，同一台机器上结果基本可复现，但换了 Ollama 版本或 CPU，结果可能和 README 里的有些出入，这是正常的。

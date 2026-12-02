<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 03. LLM Basics

[⬆ Home](../README_EN.md)

A large language model (LLM) is a huge neural network (like the ones in [chapter 2](../02.%20Deep%20Learning/README_EN.md), but with billions to trillions of parameters), trained on massive amounts of text to do one thing: **given some text, predict the next word (token)**. Keep writing one word at a time and you get an answer.

As a developer you don't train it yourself; you **call it through an API**. This chapter is about how to call it, how to write prompts, and how to get results a program can use.

```
your program ──messages (JSON)──► LLM API ──► reply text / JSON / tool call
     ▲                                              │
     └──────────────────── next turn ───────────────┘
```

> The programs and prompts are in Chinese, so the model answers in Chinese. The READMEs show that real output and explain what it means.

## 4 cases

| # | Folder | What you learn |
|---|---|---|
| 1 | [01-first-chat](01-first-chat/README_EN.md) | `messages` and the 3 roles; system prompt; `temperature`; streaming |
| 2 | [02-tokens-and-context](02-tokens-and-context/README_EN.md) | What a token is; the model has no memory; multi-turn chat = resending the history; the context window |
| 3 | [03-prompt-engineering](03-prompt-engineering/README_EN.md) | Vague prompt vs clear prompt vs few-shot, compared **quantitatively** on 12 labelled examples |
| 4 | [04-structured-output](04-structured-output/README_EN.md) | Extracting JSON from free text; JSON Schema constraints; Pydantic validation |

## Which model

By default the cases use **qwen2.5:1.5b** (Alibaba's Qwen, 1.5 billion parameters, about 1 GB) running locally in [Ollama](https://ollama.com/). It was chosen because it is:

- free, needs no API key, and your data never leaves your machine;
- good at Chinese, and supports tool calling and JSON output;
- small enough to run on an ordinary laptop CPU.

The trade-off is that it is **far less capable** than large models like Claude, GPT, DeepSeek or Qwen-Max: it often follows instructions only partly and sometimes misses the point. For learning that is actually useful, because the problems show up more clearly, and you'll see why good prompts, validation and evaluation are needed.

All code calls the model through the **OpenAI-compatible API** ([common/llm.py](../common/llm.py)), the interface almost every model provider supports today. To use a stronger model you only change environment variables; see [Using a cloud model](../README_EN.md#using-a-cloud-model-optional) on the home page.

## Before you start

The environment must be running and `ollama-init` must have finished downloading the models (see [Setup](../README_EN.md#setup) on the home page). Inference on a CPU is slow; each case takes roughly 30 seconds to 3 minutes.

Model output is random. The code fixes `temperature=0` and `seed=42`, so results are mostly reproducible on the same machine, but with a different Ollama version or CPU your output may differ somewhat from the READMEs. That is normal.

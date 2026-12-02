<p align="right"><b>中文</b> | <a href="README.md">English</a></p>

# 05. Agents（工具调用与智能体）

[⬆ 返回首页](../README_CN.md)

前面几章，模型只能“说”。这一章让它能“做”：查数据、算汇率、发起转账。

关键在于：**模型本身从不执行任何代码。** 它只会返回“我想调用某某函数、参数是这些”，由**你的程序**决定执不执行、怎么执行，再把结果告诉模型。所谓 Agent，就是把这个过程放进一个循环，让模型可以连续调用多次工具，直到完成任务。

```
           ┌──────────────────────────── 循环（有步数上限）────────────────────────────┐
           ▼                                                                         │
用户任务 ─► LLM ──"调用 get_fx_rate(SGD, USD)"──► 你的程序执行函数 ──结果──► 追加到 messages ─┘
            │
            └── 不再需要工具 ──► 最终回答
```

## 3 个 case

| # | 文件夹 | 学什么 |
|---|---|---|
| 1 | [01-tool-calling](01-tool-calling/README_CN.md) | 用 JSON Schema 描述工具；模型返回 `tool_calls`；程序执行后用 `role: tool` 回传；模型什么时候不调用工具 |
| 2 | [02-agent-loop](02-agent-loop/README_CN.md) | 多个工具、多步调用；`max_steps` 防止死循环；有副作用的操作（转账）必须人工确认 |
| 3 | [03-prompt-injection](03-prompt-injection/README_CN.md) | 外部数据里藏着“指令”时模型会怎样；把指令和数据分开；**真正的防护在程序里** |

## 什么时候需要 Agent

Agent 更灵活，但也更慢、更贵、更难预测。很多需求用固定流程（先 A 再 B 再 C，每一步调一次模型）就够了。[Anthropic 的 Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) 的建议是：**从最简单的方案开始，只有在确实需要模型自己决定步骤时才用 Agent。**

| 方案 | 谁决定下一步 | 例子 |
|---|---|---|
| 单次调用 | — | 分类、抽取、翻译（第 3 章） |
| 固定流程（workflow） | 你的代码 | RAG：先检索再生成（第 4 章） |
| Agent | 模型 | “帮我看看余额够不够换 1000 美元，够的话转给张三” |

## MCP 是什么

本章的工具直接写在 Python 代码里。**MCP（Model Context Protocol）** 是一个开放协议，把“工具”做成独立的服务（MCP server），任何支持 MCP 的 AI 客户端（Claude Desktop、Claude Code、VS Code、Cursor 等）都能直接接入使用。原理和本章一样：工具名 + 描述 + JSON Schema 参数 → 模型请求调用 → server 执行并返回结果。学完本章再看 [MCP 官方文档](https://modelcontextprotocol.io/)会很容易理解。

## 开始之前

环境需要已经启动、模型已下载完，见首页的[安装](../README_CN.md#安装)。qwen2.5:1.5b 支持工具调用，但毕竟很小，多步任务时偶尔会选错工具或参数，这本身也是学习内容。

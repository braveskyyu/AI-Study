<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 05. Agents (tool calling and agents)

[⬆ Home](../README_EN.md)

In the earlier chapters the model could only "talk". This chapter lets it "act": look up data, convert currencies, start a transfer.

The key point: **the model itself never runs any code.** It only returns "I'd like to call this function with these arguments"; **your program** decides whether and how to run it, then tells the model the result. An agent is simply this process in a loop, so the model can call tools several times until the task is done.

```
            ┌────────────────────────────── loop (with a step limit) ───────────────────────────────┐
            ▼                                                                                        │
user task ─► LLM ──"call get_fx_rate(SGD, USD)"──► your program runs the function ──result──► appended to messages ─┘
             │
             └── no more tools needed ──► final answer
```

> The prompts and program output are in Chinese. The READMEs show that real output and explain what it means.

## 3 cases

| # | Folder | What you learn |
|---|---|---|
| 1 | [01-tool-calling](01-tool-calling/README_EN.md) | Describing tools with JSON Schema; the model returns `tool_calls`; the program runs them and sends results back as `role: tool`; when the model doesn't call a tool |
| 2 | [02-agent-loop](02-agent-loop/README_EN.md) | Several tools, multi-step calls; `max_steps` against endless loops; actions with side effects (transfers) need human confirmation |
| 3 | [03-prompt-injection](03-prompt-injection/README_EN.md) | What the model does when external data hides "instructions"; separating instructions from data; **the real defence lives in your code** |

## When do you need an agent?

Agents are more flexible, but also slower, more expensive and less predictable. Many needs are met by a fixed workflow (do A, then B, then C, one model call per step). The advice in [Anthropic's Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) is: **start with the simplest solution, and use an agent only when the model really needs to decide the steps itself.**

| Approach | Who decides the next step | Example |
|---|---|---|
| Single call | — | Classification, extraction, translation (chapter 3) |
| Fixed workflow | Your code | RAG: retrieve first, then generate (chapter 4) |
| Agent | The model | "Check whether my balance is enough to buy 1000 USD, and if so transfer it to Zhang San" |

## What is MCP?

In this chapter the tools are written directly in Python. **MCP (Model Context Protocol)** is an open protocol that turns "tools" into standalone services (MCP servers) that any MCP-capable AI client (Claude Desktop, Claude Code, VS Code, Cursor and others) can plug into. The principle is the same as in this chapter: tool name + description + JSON Schema parameters → the model requests a call → the server runs it and returns the result. After this chapter, the [official MCP documentation](https://modelcontextprotocol.io/) is easy to follow.

## Before you start

The environment must be running and the models downloaded; see [Setup](../README_EN.md#setup) on the home page. qwen2.5:1.5b supports tool calling, but it is very small and sometimes picks the wrong tool or arguments in multi-step tasks. That is part of what there is to learn.

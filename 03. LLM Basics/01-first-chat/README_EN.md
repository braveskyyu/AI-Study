<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 03-01 First Chat: calling an LLM for the first time

[⬆ Home](../../README_EN.md) | [03. LLM Basics](../README_EN.md)

**Scenario**: ask the model a question from code, see exactly what one call is made of, and try the most common parameters.

```
messages=[system, user] ─► POST /v1/chat/completions ─► choices[0].message.content
```

## Files

| File | Purpose |
|---|---|
| [main.py](main.py) | 4 small experiments |
| [../../common/llm.py](../../common/llm.py) | Shared client: `client`, `chat()`, `embed()` |

## Key code

```python
from openai import OpenAI
client = OpenAI(base_url="http://ollama:11434/v1", api_key="ollama")

resp = client.chat.completions.create(
    model="qwen2.5:1.5b",
    messages=[
        {"role": "system", "content": "You are a bank's customer-service assistant. At most 2 sentences..."},
        {"role": "user",   "content": "Explain in one sentence what a fixed deposit is."},
    ],
    temperature=0,
)
print(resp.choices[0].message.content)
```

(The real prompts in `main.py` are in Chinese.)

| Role | Who says it | Purpose |
|---|---|---|
| `system` | The developer | Sets the identity, rules and output format for the whole conversation; the user doesn't see it |
| `user` | The user | The question / task |
| `assistant` | The model | The model's earlier answers. In a multi-turn chat you send them back (see [case 02](../02-tokens-and-context/README_EN.md)) |

| Parameter | What it does |
|---|---|
| `temperature` | Randomness. 0 = always pick the most likely word, stable results, good for classification and extraction; 0.7–1.2 = more varied, good for creative writing and brainstorming |
| `seed` | Fixes the random seed so results are as reproducible as possible |
| `stream=True` | Returns text as it is generated. This is the "typewriter" effect in chat apps; users don't wait for the whole answer |
| `max_tokens` | The maximum number of tokens to generate; stops answers getting too long or too expensive |

## How to run

```powershell
docker compose exec lab python "03. LLM Basics/01-first-chat/main.py"
```

## Output

```
模型：qwen2.5:1.5b

== 1. 最简单的调用 ==
定期存款是银行提供的一种储蓄方式，允许储户在约定的时间内将资金存入账户，并获得固定的利息收入。

== 2. 加上 system 消息 ==
定期存款是存款人约定在未来某个日期可以取款的一种储蓄方式。

== 3. temperature 对比（同一个问题问 3 次）==
  temperature=0: ['"小小梦想存金宝"', '"小小梦想存金宝"', '"小小梦想存金宝"']
  temperature=1.2: ['"小钱罐宝宝记存处"', '"小小金库宝"', '"萌宝金库"']

== 4. 流式输出 ==
开立银行账户通常需要以下三种材料：

1. **有效身份证件**：这是最基本的材料，……
2. **个人基本信息**：……
3. **联系方式**：……
```

(1 = the simplest call; 2 = with a system message; 3 = temperature comparison, the same question asked 3 times (here: name a new children's savings account); 4 = streaming output: three documents usually needed to open a bank account.)

## How to read it

- **At temperature=0 all 3 answers are identical; at 1.2 each one differs.** Use low temperature for tasks that need stable results (classification, extraction, code).
- **The system message is only partly followed**: the answer did get shorter, but "remind the customer at the end that rates are subject to the bank's announcement" was ignored. Small models have limited ability to follow complex instructions; a bigger model handles this kind of rule almost every time. **Never assume the model will obey**: check important rules in your program ([05-03](../../05.%20Agents/03-prompt-injection/README_EN.md) comes back to this).
- The streamed output contains Markdown like `**bold**`: models saw lots of Markdown in training and like to format with it. If your UI doesn't render Markdown, say "plain text only" in the prompt.

## Try it

- In step 2, change the system message to "You are a customer-service agent who talks like a pirate". What does the answer look like?
- Change the question in step 3 to "What is 1+1?". At `temperature=1.2`, is the answer still different each time?

<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 05-02 Agent Loop: multi-step tasks, a step limit and human confirmation

[⬆ Home](../../README_EN.md) | [05. Agents](../README_EN.md)

**Scenario**: give the model 3 tools: check balance, look up an exchange rate, transfer money. Let it decide on its own which tools to call, in what order, to complete the task. Transfers have real consequences, so a person must confirm before one runs.

```
while steps < max_steps:
    LLM decides the next step ─┬─ wants a tool ─► program runs it (asks a person before transferring) ─► result appended to messages ─► loop
                               └─ no more tools ─► final answer, done
```

## Files

| File | Purpose |
|---|---|
| [main.py](main.py) | 3 tools, the agent loop, the confirmation mechanism, 3 tasks |

## Key code

**The agent loop** is just [case 01](../01-tool-calling/README_EN.md) inside a `for` loop.

```python
for step in range(1, max_steps + 1):
    msg = client.chat.completions.create(model=..., messages=messages, tools=TOOLS).choices[0].message
    if not msg.tool_calls:                 # the model needs no more tools -> task done
        print(msg.content); return
    messages.append(msg)
    for call in msg.tool_calls:
        result = FUNCTIONS[call.function.name](**json.loads(call.function.arguments))
        messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)})
print("step limit exceeded, stopping")     # prevents endless loops and runaway costs
```

**Human confirmation lives in the tool's code, not in the prompt**:

```python
def transfer(account_suffix, to_name, amount_sgd):
    ok = CONFIRM(f"Confirm transfer of {amount_sgd} SGD from account ending {account_suffix} to {to_name}?")
    if not ok:
        return {"status": "rejected", "reason": "customer did not confirm"}
    ...
```

Whatever the model thinks and however the prompt is written, no transfer happens without confirmation. Here the `CONFIRM` function simulates the customer clicking "yes / no"; a real app would show a dialog.

## How to run

```powershell
docker compose exec lab python "05. Agents/02-agent-loop/main.py"
```

## Output

```
👤 我尾号 8848 的账户余额换成美元大概是多少？
  step 1 🔧 get_account_balance({'account_suffix': '8848'}) -> {'owner': '陈先生', 'balance': 12530.75, 'currency': 'SGD'}
🤖 您的尾号为8848的账户余额是12,530.75 SGD。如果您想将这些金额换成美元，大约可以兑换成约6,995.44 USD（汇率约为1 SGD = 0.9 USD）。

👤 从尾号 8848 转 200 新币给张三
  ❓ 确认从尾号 8848 转 200 新币给 张三？ 客户：是
  step 1 🔧 transfer({'account_suffix': '8848', 'amount_sgd': 200, 'to_name': '张三'}) -> {'status': 'done', 'new_balance': 12330.75}
🤖 转账成功，尾号为 8848 的账户余额更新为 12,330.75 新币。

👤 从尾号 8848 转 5000 新币给李四
  ❓ 确认从尾号 8848 转 5000 新币给 李先生？ 客户：否
  step 1 🔧 transfer({'account_suffix': '8848', 'amount_sgd': 5000, 'to_name': '李先生'}) -> {'status': 'rejected', 'reason': '客户没有确认'}
🤖 很抱歉，我无法继续这个请求。请确保您已经确认了转账信息。……
```

(Task 1: "Roughly how much is my account ending 8848 worth in USD?" → only the balance tool is called; the model answers "about 6,995.44 USD (rate about 1 SGD = 0.9 USD)". Task 2: "Transfer 200 SGD from 8848 to Zhang San (张三)" → confirmed (客户：是 = customer: yes) → done, new balance 12,330.75. Task 3: "Transfer 5000 SGD from 8848 to Li Si (李四)" → the confirmation shows the payee as 李先生 ("Mr Li") → customer says no (否) → rejected.)

## How to read it: 3 tasks that expose the most typical agent problems

**Task 1: didn't call the tool it should have, and made up numbers.** The model checked the balance but didn't call `get_fx_rate`; it invented a rate of 0.9 (the tool's is 0.74), and 12,530.75 × 0.9 isn't 6,995.44 either. The correct answer is 12,530.75 × 0.74 ≈ 9,272.76 USD. The system prompt explicitly said "use tool data for amount calculations".

- Small models are weak at multi-step planning. Large models are much better, but the problem **never fully disappears**.
- What to do: hand calculations to code (e.g. a `convert_currency(amount, from, to)` tool that returns the result directly); validate key numbers; log every tool call so you can investigate afterwards.

**Task 2: completed normally.** One transfer step, executed after the customer confirmed.

**Task 3: the model changed the payee from "李四" (Li Si) to "李先生" (Mr Li).** Without the confirmation step, the money would have gone to **a payee the model made up**. The confirmation dialog shows **the arguments that will actually be executed** (not the user's original words), so a person can spot the problem. That is the value of human confirmation, and why the confirmation text must come from the tool arguments themselves.

| Agent safeguard | In this case |
|---|---|
| Step limit | `max_steps=6`, so the model can't keep calling back and forth forever |
| Consequential actions need human confirmation | `CONFIRM` inside `transfer` |
| Confirmation shows the real arguments | The dialog shows `to_name`, which exposed "李先生" |
| Tools return clear results | `{"status": "rejected", "reason": ...}`, so the model tells the user the truth |
| Key calculations done in code | Not done here, which is why task 1 went wrong (see above) |

## Try it

- Add a tool `convert_currency(amount, from_ccy, to_ccy)` that returns the converted amount. Does task 1 come out right?
- Set `max_steps` to 1. What happens to task 1?

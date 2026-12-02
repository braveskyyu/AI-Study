<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 05-01 Tool Calling: letting the model call your functions

[⬆ Home](../../README_EN.md) | [05. Agents](../README_EN.md)

**Scenario**: a user asks "how much money is left in my account?". The model can't possibly know, but your system has a balance-lookup function. How do you let the model "use" that function when it needs to?

```
① user question + tool descriptions ─► LLM ─► "please call get_account_balance(account_suffix='8848')"
② your program runs the function ─► {"balance": 12530.75, ...}
③ send the result back as a role=tool message ─► LLM ─► "Your balance is 12,530.75 SGD"
```

## Files

| File | Purpose |
|---|---|
| [main.py](main.py) | One tool, 3 questions, the full "call → run → send back" cycle |

## Key code

**1. Describe the tool with JSON Schema**: name, purpose, parameters. The model decides when to call it and what to pass based purely on this text, so **write the descriptions clearly**.

```python
TOOLS = [{
    "type": "function",
    "function": {
        "name": "get_account_balance",
        "description": "Look up the current balance of a customer's account",
        "parameters": {
            "type": "object",
            "properties": {"account_suffix": {"type": "string", "description": "last 4 digits of the account"}},
            "required": ["account_suffix"],
        },
    },
}]
```

(The real descriptions in `main.py` are in Chinese.)

**2. The model returns a "call request", not a result**:

```python
msg = client.chat.completions.create(model=..., messages=messages, tools=TOOLS).choices[0].message
msg.tool_calls[0].function.name        # "get_account_balance"
msg.tool_calls[0].function.arguments   # '{"account_suffix": "8848"}'  ← a JSON string
```

**3. Your program runs it and sends the result back**:

```python
result = get_account_balance(**json.loads(call.function.arguments))
messages.append(msg)                                                    # the model's call request
messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)})  # the result
final = client.chat.completions.create(model=..., messages=messages)  # the model writes the final answer from it
```

## How to run

```powershell
docker compose exec lab python "05. Agents/01-tool-calling/main.py"
```

## Output

```
👤 帮我查一下尾号 8848 的账户还有多少钱
  🔧 模型要求调用 get_account_balance({'account_suffix': '8848'}) -> {'owner': '陈先生', 'balance': 12530.75, 'currency': 'SGD'}
🤖 尾号为 8848 的账户是属于陈先生的，他的余额为 12530.75 新加坡元。

👤 尾号 9999 的账户余额是多少？
  🔧 模型要求调用 get_account_balance({'account_suffix': '9999'}) -> {'error': '找不到尾号为 9999 的账户'}
🤖 很抱歉，我无法找到尾号为 9999 的账户信息。请检查您的输入是否有误或尝试其他查询。

👤 什么是定期存款？
  (没有调用工具)
🤖 定期存款是一种银行储蓄产品，……
```

(1: "How much is left in the account ending 8848?" → tool called → "The account ending 8848 belongs to Mr Chen; the balance is 12,530.75 SGD". 2: "Balance of the account ending 9999?" → tool returns "no account ending 9999" → "Sorry, I couldn't find that account". 3: "What is a fixed deposit?" → no tool called, the model answers directly.)

## How to read it

- **Question 1**: the model correctly extracts the argument `"8848"` from "ending 8848" and answers with the tool's real data.
- **Question 2**: the tool returned an error and the model told the user truthfully. **Return clear error messages from tools**: far better than throwing an exception that crashes the program, and the model can adjust its wording or retry.
- **Question 3**: the question has nothing to do with accounts, so the model decides on its own not to call a tool and answers directly. "Whether to call, and which tool" is a judgement the model makes from the tool descriptions.
- **The model never runs any code** and can't touch your database. The power to execute stays entirely with your program. This is the foundation of agent safety: you can check arguments, verify permissions and require confirmation before executing (see [case 02](../02-agent-loop/README_EN.md)).

## Try it

- Add a tool `get_recent_transactions(account_suffix, n)` and ask "what were my last 3 transactions?". Does the model pick the right tool?
- Change the `description` to something vague like "tool 1". Does the model still call it for question 1?

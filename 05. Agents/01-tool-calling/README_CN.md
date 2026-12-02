<p align="right"><b>中文</b> | <a href="README.md">English</a></p>

# 05-01 Tool Calling：让模型调用你的函数

[⬆ 返回首页](../../README_CN.md) | [05. Agents](../README_CN.md)

**场景**：用户问“我的账户还有多少钱”。模型不可能知道答案，但你的系统里有一个查余额的函数。怎么让模型在需要的时候“用”这个函数？

```
① 用户问题 + 工具说明 ─► LLM ─► "请调用 get_account_balance(account_suffix='8848')"
② 你的程序执行函数 ─► {"balance": 12530.75, ...}
③ 把结果作为 role=tool 的消息发回 ─► LLM ─► "您的余额是 12530.75 新币"
```

## 文件说明

| 文件 | 作用 |
|---|---|
| [main.py](main.py) | 一个工具、3 个问题，完整的“调用 → 执行 → 回传”过程 |

## 关键代码

**1. 用 JSON Schema 描述工具**：名字、用途、参数。模型就是根据这些文字决定什么时候调用、传什么参数，所以**描述要写清楚**。

```python
TOOLS = [{
    "type": "function",
    "function": {
        "name": "get_account_balance",
        "description": "查询客户账户的当前余额",
        "parameters": {
            "type": "object",
            "properties": {"account_suffix": {"type": "string", "description": "账户尾号，4 位数字"}},
            "required": ["account_suffix"],
        },
    },
}]
```

**2. 模型返回的是“调用请求”，不是结果**：

```python
msg = client.chat.completions.create(model=..., messages=messages, tools=TOOLS).choices[0].message
msg.tool_calls[0].function.name        # "get_account_balance"
msg.tool_calls[0].function.arguments   # '{"account_suffix": "8848"}'  ← JSON 字符串
```

**3. 你的程序执行，并把结果发回去**：

```python
result = get_account_balance(**json.loads(call.function.arguments))
messages.append(msg)                                                    # 模型的调用请求
messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)})  # 执行结果
final = client.chat.completions.create(model=..., messages=messages)  # 模型据此写最终回答
```

## 运行步骤

```powershell
docker compose exec lab python "05. Agents/01-tool-calling/main.py"
```

## 运行结果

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

## 怎么读

- **第 1 题**：模型从“尾号 8848”里正确提取出参数 `"8848"`，并用工具返回的真实数据回答。
- **第 2 题**：工具返回了错误信息，模型据此如实告诉用户。**工具出错时返回清楚的错误信息**，比抛异常让程序崩掉好得多，模型能据此调整说法或重试。
- **第 3 题**：问题和账户无关，模型自己决定不调用工具，直接回答。“要不要调用、调用哪个”是模型根据工具描述做的判断。
- **模型从头到尾没有执行任何代码**，也碰不到你的数据库。执行权完全在你的程序手里。这一点是 Agent 安全的基础：你可以在执行前检查参数、校验权限、要求确认（见 [case 02](../02-agent-loop/README_CN.md)）。

## 想一想

- 再加一个工具 `get_recent_transactions(account_suffix, n)`，问“我最近 3 笔交易是什么”，模型会选对工具吗？
- 把 `description` 改成很模糊的“工具 1”，模型还会在第 1 题调用它吗？

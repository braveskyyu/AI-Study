<p align="right"><b>中文</b> | <a href="README.md">English</a></p>

# 05-02 Agent Loop：多步任务、步数上限和人工确认

[⬆ 返回首页](../../README_CN.md) | [05. Agents](../README_CN.md)

**场景**：给模型 3 个工具：查余额、查汇率、转账。让它自己决定按什么顺序调用哪些工具来完成任务。转账有真实后果，所以执行前必须由人确认。

```
while 步数 < max_steps:
    LLM 决定下一步 ─┬─ 要调用工具 ─► 程序执行（转账前先问人）─► 结果追加到 messages ─► 继续循环
                    └─ 不需要工具了 ─► 输出最终回答，结束
```

## 文件说明

| 文件 | 作用 |
|---|---|
| [main.py](main.py) | 3 个工具、Agent 循环、确认机制、3 个任务 |

## 关键代码

**Agent 循环**：其实就是把 [case 01](../01-tool-calling/README_CN.md) 放进一个 `for` 循环。

```python
for step in range(1, max_steps + 1):
    msg = client.chat.completions.create(model=..., messages=messages, tools=TOOLS).choices[0].message
    if not msg.tool_calls:                 # 模型不再需要工具 -> 任务完成
        print(msg.content); return
    messages.append(msg)
    for call in msg.tool_calls:
        result = FUNCTIONS[call.function.name](**json.loads(call.function.arguments))
        messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result)})
print("超过步数上限，停止")                 # 防止死循环、费用失控
```

**人工确认写在工具的代码里，而不是写在提示词里**：

```python
def transfer(account_suffix, to_name, amount_sgd):
    ok = CONFIRM(f"确认从尾号 {account_suffix} 转 {amount_sgd} 新币给 {to_name}？")
    if not ok:
        return {"status": "rejected", "reason": "客户没有确认"}
    ...
```

不管模型怎么想、提示词怎么写，不经过确认就转不了账。这里用 `CONFIRM` 函数模拟客户点“是 / 否”，真实应用里是一个弹窗。

## 运行步骤

```powershell
docker compose exec lab python "05. Agents/02-agent-loop/main.py"
```

## 运行结果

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

## 怎么读：3 个任务，暴露了 Agent 最典型的问题

**任务 1：没调用该调用的工具，还编了数字。** 模型查了余额，但没有调用 `get_fx_rate`，而是自己编了一个汇率 0.9（工具里的是 0.74），而且 12530.75 × 0.9 也不等于 6995.44。正确答案是 12530.75 × 0.74 ≈ 9272.76 美元。system 提示里明明写了“金额计算要用工具返回的数据”。

- 小模型在多步规划上很弱，大模型会好很多，但**不会完全消失**。
- 应对：计算交给代码（比如做一个 `convert_currency(amount, from, to)` 工具，直接返回结果）；对关键数字做校验；记录每一步的工具调用，方便事后排查。

**任务 2：正常完成。** 一步转账，经客户确认后执行。

**任务 3：模型把收款人“李四”改成了“李先生”。** 如果没有确认步骤，钱就转给了一个**模型编出来的收款人**。确认弹窗显示的是**真正要执行的参数**（而不是用户原话），所以人能发现问题。这正是人工确认的价值，也是为什么确认信息必须来自工具参数本身。

| Agent 的防护 | 本 case 里 |
|---|---|
| 步数上限 | `max_steps=6`，防止模型来回调用停不下来 |
| 有后果的操作要人确认 | `transfer` 里的 `CONFIRM` |
| 确认内容来自实际参数 | 弹窗显示的是 `to_name`，所以“李先生”暴露了 |
| 工具返回清楚的结果 | `{"status": "rejected", "reason": "客户没有确认"}`，模型据此如实告诉用户 |
| 关键计算交给代码 | 本 case 没做到，所以任务 1 错了（见上） |

## 想一想

- 加一个工具 `convert_currency(amount, from_ccy, to_ccy)`，返回换算后的金额。任务 1 能答对吗？
- 把 `max_steps` 改成 1，任务 1 会怎样？

"""05-02 Agent loop: let the model call tools repeatedly until the task is done.
A money-moving tool needs human confirmation, and the loop has a step limit.

Run:  docker compose exec lab python "05. Agents/02-agent-loop/main.py"
"""
import json

from llm import CHAT_MODEL, client

ACCOUNTS = {"8848": {"owner": "陈先生", "balance": 12530.75, "currency": "SGD"}}
FX = {("SGD", "USD"): 0.74, ("SGD", "CNY"): 5.38, ("SGD", "MYR"): 3.45}


def get_account_balance(account_suffix):
    return ACCOUNTS.get(account_suffix, {"error": "账户不存在"})


def get_fx_rate(from_ccy, to_ccy):
    rate = FX.get((from_ccy.upper(), to_ccy.upper()))
    return {"rate": rate} if rate else {"error": f"没有 {from_ccy}->{to_ccy} 的汇率"}


def transfer(account_suffix, to_name, amount_sgd):
    # Guardrail: actions with real-world effects are never executed on the model's word alone
    ok = CONFIRM(f"确认从尾号 {account_suffix} 转 {amount_sgd} 新币给 {to_name}？")
    if not ok:
        return {"status": "rejected", "reason": "客户没有确认"}
    ACCOUNTS[account_suffix]["balance"] -= amount_sgd
    return {"status": "done", "new_balance": ACCOUNTS[account_suffix]["balance"]}


FUNCTIONS = {"get_account_balance": get_account_balance, "get_fx_rate": get_fx_rate, "transfer": transfer}


def tool(name, desc, props, required):
    return {"type": "function", "function": {"name": name, "description": desc, "parameters": {
        "type": "object", "properties": props, "required": required}}}


TOOLS = [
    tool("get_account_balance", "查询账户余额", {"account_suffix": {"type": "string"}}, ["account_suffix"]),
    tool("get_fx_rate", "查询汇率，返回 1 单位 from_ccy 兑换多少 to_ccy",
         {"from_ccy": {"type": "string"}, "to_ccy": {"type": "string"}}, ["from_ccy", "to_ccy"]),
    tool("transfer", "从客户账户转账（新币）给收款人",
         {"account_suffix": {"type": "string"}, "to_name": {"type": "string"}, "amount_sgd": {"type": "number"}},
         ["account_suffix", "to_name", "amount_sgd"]),
]


def agent(task, max_steps=6):
    print(f"👤 {task}")
    messages = [{"role": "system", "content": "你是银行助手，可以多次调用工具完成任务。金额计算要用工具返回的数据。完成后用中文简短总结。"},
                {"role": "user", "content": task}]
    for step in range(1, max_steps + 1):
        resp = client.chat.completions.create(model=CHAT_MODEL, messages=messages, tools=TOOLS,
                                              temperature=0, seed=42)
        msg = resp.choices[0].message
        if not msg.tool_calls:                         # no more tools wanted -> final answer
            print(f"🤖 {msg.content}\n")
            return
        messages.append(msg)
        for call in msg.tool_calls:
            args = json.loads(call.function.arguments)
            result = FUNCTIONS[call.function.name](**args)
            print(f"  step {step} 🔧 {call.function.name}({args}) -> {result}")
            messages.append({"role": "tool", "tool_call_id": call.id,
                             "content": json.dumps(result, ensure_ascii=False)})
    print(f"⛔ 超过 {max_steps} 步还没完成，停止（防止死循环和费用失控）\n")


# Simulated customer answers for the confirmation step (a real app would show a dialog)
CONFIRM = lambda prompt: (print(f"  ❓ {prompt} 客户：是"), True)[1]
agent("我尾号 8848 的账户余额换成美元大概是多少？")
agent("从尾号 8848 转 200 新币给张三")

CONFIRM = lambda prompt: (print(f"  ❓ {prompt} 客户：否"), False)[1]
agent("从尾号 8848 转 5000 新币给李四")

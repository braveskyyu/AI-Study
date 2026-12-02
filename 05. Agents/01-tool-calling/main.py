"""05-01 Tool calling: the model does not run code. It ASKS your program to call a function,
your program runs it, and sends the result back.

Run:  docker compose exec lab python "05. Agents/01-tool-calling/main.py"
"""
import json

from llm import CHAT_MODEL, client

# A fake core-banking lookup. In real life this would call an internal API.
ACCOUNTS = {"8848": {"owner": "陈先生", "balance": 12530.75, "currency": "SGD"},
            "1234": {"owner": "李女士", "balance": 980.00, "currency": "SGD"}}


def get_account_balance(account_suffix: str) -> dict:
    acct = ACCOUNTS.get(account_suffix)
    return acct if acct else {"error": f"找不到尾号为 {account_suffix} 的账户"}


# 1. Describe the tool to the model: name, what it does, and its parameters as JSON Schema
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


def run(question):
    print(f"👤 {question}")
    messages = [{"role": "system", "content": "你是银行助手。需要账户数据时调用工具，不要猜。用中文回答。"},
                {"role": "user", "content": question}]

    # 2. First call: the model decides whether it needs a tool
    resp = client.chat.completions.create(model=CHAT_MODEL, messages=messages, tools=TOOLS, temperature=0, seed=42)
    msg = resp.choices[0].message
    if not msg.tool_calls:
        print(f"  (没有调用工具)\n🤖 {msg.content}\n")
        return

    # 3. The model returned a tool call (name + JSON arguments). OUR code runs the function.
    messages.append(msg)
    for call in msg.tool_calls:
        args = json.loads(call.function.arguments)
        result = get_account_balance(**args)
        print(f"  🔧 模型要求调用 {call.function.name}({args}) -> {result}")
        messages.append({"role": "tool", "tool_call_id": call.id, "content": json.dumps(result, ensure_ascii=False)})

    # 4. Second call: the model writes the final answer using the tool result
    final = client.chat.completions.create(model=CHAT_MODEL, messages=messages, temperature=0, seed=42)
    print(f"🤖 {final.choices[0].message.content}\n")


run("帮我查一下尾号 8848 的账户还有多少钱")
run("尾号 9999 的账户余额是多少？")
run("什么是定期存款？")

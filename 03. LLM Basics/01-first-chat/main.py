"""03-01 First chat: messages and roles, system prompt, temperature, streaming.

Run:  docker compose exec lab python "03. LLM Basics/01-first-chat/main.py"
"""
from llm import CHAT_MODEL, chat, client

print(f"模型：{CHAT_MODEL}\n")

# 1. The simplest call: one user message
print("== 1. 最简单的调用 ==")
print(chat([{"role": "user", "content": "用一句话解释什么是定期存款。"}]), "\n")

# 2. A system message sets the role / rules for the whole conversation
print("== 2. 加上 system 消息 ==")
messages = [
    {"role": "system", "content": "你是银行的客服助手。回答不超过 2 句话，语气亲切，最后提醒客户利率以银行公布为准。"},
    {"role": "user", "content": "用一句话解释什么是定期存款。"},
]
print(chat(messages), "\n")

# 3. temperature: 0 = always pick the most likely word, higher = more random / creative
print("== 3. temperature 对比（同一个问题问 3 次）==")
q = [{"role": "user", "content": "给一款新的儿童储蓄账户起一个名字，只输出名字。"}]
for t in (0, 1.2):
    answers = [chat(q, temperature=t, seed=None).strip() for _ in range(3)]
    print(f"  temperature={t}: {answers}")

# 4. Streaming: print the answer token by token while it is generated (what chat UIs do)
print("\n== 4. 流式输出 ==")
stream = client.chat.completions.create(
    model=CHAT_MODEL, temperature=0, stream=True,
    messages=[{"role": "user", "content": "列出开立银行账户通常需要的 3 种材料。"}],
)
for chunk in stream:
    print(chunk.choices[0].delta.content or "", end="", flush=True)
print()

"""03-02 Tokens and context: what the model actually counts, and why it has no memory.

Run:  docker compose exec lab python "03. LLM Basics/02-tokens-and-context/main.py"
"""
from llm import CHAT_MODEL, client


def ask(messages, **kwargs):
    resp = client.chat.completions.create(model=CHAT_MODEL, messages=messages, temperature=0, seed=42, **kwargs)
    return resp.choices[0].message.content, resp.usage


def count_tokens(text):
    # max_tokens=1: we only want usage.prompt_tokens, no need to wait for a full answer
    _, usage = ask([{"role": "user", "content": text}], max_tokens=1)
    return usage.prompt_tokens


# 1. Tokens: models read and write tokens (pieces of words), and you pay / wait per token
print("== 1. token 数量 ==")
overhead = count_tokens("")          # the chat template adds tokens around every message
print(f"  空消息也有 {overhead} 个 token：这是模型的对话模板（默认 system 提示、角色标记）\n")
for text in ["Fixed deposit", "定期存款", "Please transfer 500 SGD to account 123-456-789 tomorrow.",
             "请明天转账 500 新币到账户 123-456-789。", "supercalifragilisticexpialidocious"]:
    n = count_tokens(text) - overhead
    print(f"  {n:>3} 个 token，{len(text):>3} 个字符  <- {text!r}")
print()

# 2. The model is stateless: each call only sees the messages you send in THAT call
print("== 2. 模型没有记忆 ==")
first, _ = ask([{"role": "user", "content": "我叫陈先生，我的账户尾号是 8848。请记住。"}])
print(f"  第 1 次调用 -> {first.strip()[:60]}")
second, _ = ask([{"role": "user", "content": "我的账户尾号是多少？"}])
print(f"  第 2 次调用（没带历史）-> {second.strip()[:80]}\n")

# 3. "Memory" in a chatbot = the program re-sends the whole history every time
print("== 3. 把历史一起发过去，就『记住』了 ==")
history = [
    {"role": "user", "content": "我叫陈先生，我的账户尾号是 8848。请记住。"},
    {"role": "assistant", "content": first},
    {"role": "user", "content": "我的账户尾号是多少？"},
]
third, usage = ask(history)
print(f"  第 3 次调用（带历史）-> {third.strip()[:60]}")
print(f"  这次输入 token = {usage.prompt_tokens}：历史越长，每次调用越贵、越慢，"
      f"超过模型的上下文窗口（context window）后最早的内容会被截掉。")

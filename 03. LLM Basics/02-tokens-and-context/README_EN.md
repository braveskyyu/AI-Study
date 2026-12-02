<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 03-02 Tokens and Context: tokens, context and "memory"

[⬆ Home](../../README_EN.md) | [03. LLM Basics](../README_EN.md)

**Scenario**: two of the most misunderstood questions. How does a model measure the length of text? And why can it "remember" what you said in the previous message?

```
text ─► tokenizer ─► sequence of tokens ─► model ─► generates new tokens one by one
```

## Files

| File | Purpose |
|---|---|
| [main.py](main.py) | 3 small experiments: count tokens, ask without history, ask with history |

## Key code

```python
# Only want to know the input token count: max_tokens=1, no need to wait for a full answer
resp = client.chat.completions.create(model=..., messages=[...], max_tokens=1)
resp.usage.prompt_tokens        # input tokens
resp.usage.completion_tokens    # output tokens

# Multi-turn chat = the program keeps the history and sends all of it every time
history = [
    {"role": "user",      "content": "My name is Mr Chen, my account ends in 8848. Please remember."},
    {"role": "assistant", "content": first},          # the model's previous answer
    {"role": "user",      "content": "What does my account number end in?"},
]
```

| Concept | Meaning |
|---|---|
| Token | The smallest unit a model processes. In English roughly a word or half a word; in Chinese roughly one or two characters. **Cost, speed and length limits are all counted in tokens** |
| Tokenizer | The program that splits text into tokens. Each model has its own, so the same text gives different token counts in different models |
| Context window | The maximum number of input + output tokens in one call. Thousands for small models, hundreds of thousands to over a million for large ones |
| Stateless | Every API call is independent; the model does not remember earlier calls by itself |

## How to run

```powershell
docker compose exec lab python "03. LLM Basics/02-tokens-and-context/main.py"
```

## Output

```
== 1. token 数量 ==
  空消息也有 29 个 token：这是模型的对话模板（默认 system 提示、角色标记）

    2 个 token， 13 个字符  <- 'Fixed deposit'
    2 个 token，  4 个字符  <- '定期存款'
   23 个 token， 56 个字符  <- 'Please transfer 500 SGD to account 123-456-789 tomorrow.'
   24 个 token， 28 个字符  <- '请明天转账 500 新币到账户 123-456-789。'
   11 个 token， 34 个字符  <- 'supercalifragilisticexpialidocious'

== 2. 模型没有记忆 ==
  第 1 次调用 -> 好的，我会记住你的信息的。如果你有任何问题或需要帮助，请随时告诉我。
  第 2 次调用（没带历史）-> 很抱歉，我无法获取您的账户信息。……

== 3. 把历史一起发过去，就『记住』了 ==
  第 3 次调用（带历史）-> 您的账户尾号是8848。如果您需要进一步的帮助或者有其他问题，请随时告诉我。
  这次输入 token = 82：历史越长，每次调用越贵、越慢，……
```

(Section 1: an empty message already costs 29 tokens (the chat template); then "x tokens, y characters" per text. Section 2: call 1 → "OK, I'll remember your information"; call 2 without history → "Sorry, I can't access your account information". Section 3: call 3 with history → "Your account ends in 8848"; this call used 82 input tokens.)

## How to read it

- **Even an empty message costs 29 tokens**: on every call the model's chat template adds a default system prompt and role markers. You pay for more tokens than you write.
- **Common words are cheap**: "Fixed deposit" and "定期存款" are both just 2 tokens. A rare long word is split into many small pieces (34 letters → 11 tokens). Numbers, account numbers and dashes also cost a lot of tokens.
- **On call 1 the model says "I'll remember", and on call 2 it has forgotten.** It isn't lying; it simply produced a "reasonable-sounding reply", but it has no ability to remember at all.
- **A chat product's "memory" is done by the program**: it resends the entire history. So the longer the conversation, the more input tokens per call (here from about 30 up to 82): more expensive, slower, and eventually beyond the context window. Common approaches for long conversations: keep only the last N turns, summarise old turns, or store important facts and retrieve them when needed (that is chapter 4's RAG).

## Try it

- Write a loop that lets the user keep chatting on the command line, appending each Q&A to `history` and printing `prompt_tokens` every time. What is it after 10 turns?

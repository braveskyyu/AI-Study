<p align="right"><b>中文</b> | <a href="README.md">English</a></p>

# 03-02 Tokens and Context：token、上下文和“记忆”

[⬆ 返回首页](../../README_CN.md) | [03. LLM Basics](../README_CN.md)

**场景**：两个最常被误解的问题：模型按什么计算文字的长度？它为什么能“记住”你上一句说了什么？

```
文字 ─► 分词器 tokenizer ─► token 序列 ─► 模型 ─► 一个一个地生成新 token
```

## 文件说明

| 文件 | 作用 |
|---|---|
| [main.py](main.py) | 3 个小实验：数 token、不带历史提问、带历史提问 |

## 关键代码

```python
# 只想知道输入有多少 token：max_tokens=1，不用等模型写完整的回答
resp = client.chat.completions.create(model=..., messages=[...], max_tokens=1)
resp.usage.prompt_tokens        # 输入 token 数
resp.usage.completion_tokens    # 输出 token 数

# 多轮对话 = 程序自己保存历史，每次全部发过去
history = [
    {"role": "user",      "content": "我叫陈先生，我的账户尾号是 8848。请记住。"},
    {"role": "assistant", "content": first},          # 模型上一轮的回答
    {"role": "user",      "content": "我的账户尾号是多少？"},
]
```

| 概念 | 意思 |
|---|---|
| token | 模型处理文字的最小单位。英文大约一个词或半个词，中文大约一两个汉字。**计费、速度、长度限制都按 token 算** |
| 分词器 tokenizer | 把文字切成 token 的程序。每个模型有自己的分词器，同一段文字在不同模型里 token 数不同 |
| 上下文窗口 context window | 一次调用里输入 + 输出加起来最多多少 token。小模型几千，大模型几十万到上百万 |
| 无状态 stateless | 每次 API 调用都是独立的，模型不会自己记住上一次调用的内容 |

## 运行步骤

```powershell
docker compose exec lab python "03. LLM Basics/02-tokens-and-context/main.py"
```

## 运行结果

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

## 怎么读

- **空消息也有 29 个 token**：每次调用，模型的对话模板都会加上默认的 system 提示和角色标记。你付费的 token 比你写的字多。
- **常见词很省 token**：“Fixed deposit”和“定期存款”都只有 2 个。生僻的长单词会被切成很多小块（34 个字母 → 11 个 token）。数字、账号、横线也很费 token。
- **第 1 次模型说“我会记住”，第 2 次就忘了。** 它不是在骗你，它只是生成了一句“合理的回答”，但它根本没有记忆的能力。
- **聊天产品的“记忆”是程序做的**：把历史消息全部重发。所以对话越长，每次调用的输入 token 越多（这里从 30 多涨到 82），越贵、越慢，最终会超出上下文窗口。长对话的常见做法：只保留最近 N 轮、把旧对话总结成一段摘要、或者把重要信息存起来需要时再检索（就是第 4 章的 RAG）。

## 想一想

- 写一个循环，让用户在命令行里一直聊天，每轮都把问答追加到 `history`，打印每次的 `prompt_tokens`。聊 10 轮后是多少？

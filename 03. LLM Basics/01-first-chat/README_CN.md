<p align="right"><b>中文</b> | <a href="README.md">English</a></p>

# 03-01 First Chat：第一次调用大模型

[⬆ 返回首页](../../README_CN.md) | [03. LLM Basics](../README_CN.md)

**场景**：用代码向模型提问，看清楚一次调用由哪几部分组成，以及几个最常用的参数。

```
messages=[system, user] ─► POST /v1/chat/completions ─► choices[0].message.content
```

## 文件说明

| 文件 | 作用 |
|---|---|
| [main.py](main.py) | 4 个小实验 |
| [../../common/llm.py](../../common/llm.py) | 共用的客户端：`client`、`chat()`、`embed()` |

## 关键代码

```python
from openai import OpenAI
client = OpenAI(base_url="http://ollama:11434/v1", api_key="ollama")

resp = client.chat.completions.create(
    model="qwen2.5:1.5b",
    messages=[
        {"role": "system", "content": "你是银行的客服助手。回答不超过 2 句话……"},
        {"role": "user",   "content": "用一句话解释什么是定期存款。"},
    ],
    temperature=0,
)
print(resp.choices[0].message.content)
```

| 角色 role | 谁说的 | 作用 |
|---|---|---|
| `system` | 开发者 | 设定身份、规则、输出格式。对整段对话生效，用户看不到 |
| `user` | 用户 | 问题 / 任务 |
| `assistant` | 模型 | 模型之前的回答。多轮对话时要把它发回去（见 [case 02](../02-tokens-and-context/README_CN.md)） |

| 参数 | 作用 |
|---|---|
| `temperature` | 随机程度。0 = 每次挑概率最高的词，结果稳定，适合分类、抽取；0.7~1.2 = 更多样，适合创作、头脑风暴 |
| `seed` | 固定随机种子，让结果尽量可复现 |
| `stream=True` | 边生成边返回。聊天界面“打字机”效果就是这样做的，用户不用等整段写完 |
| `max_tokens` | 最多生成多少 token，防止回答太长、费用太高 |

## 运行步骤

```powershell
docker compose exec lab python "03. LLM Basics/01-first-chat/main.py"
```

## 运行结果

```
模型：qwen2.5:1.5b

== 1. 最简单的调用 ==
定期存款是银行提供的一种储蓄方式，允许储户在约定的时间内将资金存入账户，并获得固定的利息收入。

== 2. 加上 system 消息 ==
定期存款是存款人约定在未来某个日期可以取款的一种储蓄方式。

== 3. temperature 对比（同一个问题问 3 次）==
  temperature=0: ['"小小梦想存金宝"', '"小小梦想存金宝"', '"小小梦想存金宝"']
  temperature=1.2: ['"小钱罐宝宝记存处"', '"小小金库宝"', '"萌宝金库"']

== 4. 流式输出 ==
开立银行账户通常需要以下三种材料：

1. **有效身份证件**：这是最基本的材料，……
2. **个人基本信息**：……
3. **联系方式**：……
```

## 怎么读

- **temperature=0 时 3 次完全一样，1.2 时每次都不同。** 需要稳定结果的任务（分类、抽取、写代码）用低温度。
- **system 消息只被部分遵守**：回答确实变短了，但“最后提醒客户利率以银行公布为准”被模型忽略了。小模型遵守复杂指令的能力有限，换成更大的模型这类规则基本都能做到。**不要假设模型一定会听话**，重要的规则要在程序里检查（[05-03](../../05.%20Agents/03-prompt-injection/README_CN.md) 会再讲）。
- 流式输出里能看到 `**粗体**` 这样的 Markdown：模型训练时见过大量 Markdown，默认就爱用它排版。如果你的界面不渲染 Markdown，要在提示词里说“输出纯文本”。

## 想一想

- 第 2 步把 system 消息改成“你是一个说话像海盗的客服”，回答会变成什么样？
- 把第 3 步的问题改成“1+1 等于几”，`temperature=1.2` 时还会每次不同吗？

<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 03-03 Prompt Engineering: measuring prompts with data

[⬆ Home](../../README_EN.md) | [03. LLM Basics](../README_EN.md)

**Scenario**: automatically sort customer messages into 5 categories (卡片挂失 lost card, 转账问题 transfer issue, 贷款咨询 loan enquiry, 投诉 complaint, 其他 other). Same model, same 12 messages, only the prompt changes. How much does accuracy differ?

```
messages.jsonl (12 messages, correct category labelled) ─► 3 prompts ─► model output ─► compare with labels ─► accuracy
```

## Files

| File | Purpose |
|---|---|
| [main.py](main.py) | The 3 prompts and the evaluation |
| [data/messages.jsonl](data/messages.jsonl) | 12 customer messages + correct category (labelled by hand) |

## The 3 prompts

(The real prompts are in Chinese; English translations below.)

**A, vague prompt**: what most people write first.

```
What type is this customer message?

{text}
```

**B, clear prompt**: states the identity, the allowed categories, what each one means, and the output format.

```
You are a bank customer-service ticket classifier. Put the customer message into one of these 5 categories:
- Lost card: card lost or stolen, wants it frozen or replaced
- Transfer issue: transfers or remittances not arrived, failed, arrival time
- Loan enquiry: rates, limits, repayment, documents for any loan
- Complaint: the customer expresses dissatisfaction or explicitly wants to complain
- Other: none of the above
Output only the category name and nothing else.

Customer message: {text}
```

**C, few-shot**: B's instructions go into the system message, followed by 5 "example Q&As" as user / assistant messages, and finally the real message to classify.

```python
messages = [{"role": "system", "content": B's instructions}]
for q, a in FEW_SHOT:                                      # examples must not come from the test set
    messages += [{"role": "user", "content": q}, {"role": "assistant", "content": a}]
messages.append({"role": "user", "content": text})
```

## How to run

```powershell
docker compose exec lab python "03. LLM Basics/03-prompt-engineering/main.py"
```

## Output

```
== A 模糊的提示 ==
  ❌ 期望 卡片挂失  模型输出: 这条客户消息是关于紧急情况的请求，通常被称为“紧急求助”或“紧急问题”。在这种情
  ❌ 期望 转账问题  模型输出: 这条客户消息是询问性质的。
  ❌ 期望 贷款咨询  模型输出: 这条客户消息是关于询问当前房贷利率的信息。
  ❌ 期望 投诉    模型输出: 这条客户消息是负面的投诉或不满。它表达了对某家店铺或服务人员态度不佳的强烈不满，
  ...
  准确率 0/12

== B 清晰的提示 ==
  ✅ 期望 卡片挂失  模型输出: 卡片挂失
  ✅ 期望 转账问题  模型输出: 转账问题
  ...
  ❌ 期望 其他    模型输出: 转账问题
  ...
  准确率 11/12

== C few-shot ==
  ...
  ❌ 期望 其他    模型输出: 转账问题
  ...
  准确率 11/12
```

(期望 = expected; 模型输出 = model output; 准确率 = accuracy. Under A the model writes free-form descriptions such as "this message is an enquiry about current mortgage rates".)

## How to read it

- **A's 0/12 isn't because the model is dumb; it's because nobody said what was wanted.** The model mostly understood correctly ("an enquiry about mortgage rates"), but it didn't know the categories or the format, so the program can't use its output. Treat the model as **a very smart new colleague on their first day who knows nothing about the context**: if you don't say it, they don't know it.
- **B jumps straight to 11/12.** Almost all of the gain from prompt engineering comes from this step: the task, the options, the definitions, the output format.
- **C is no better than B**; both get the same one wrong: "How do I change my mobile-banking login password?" is classified as "transfer issue". Few-shot isn't magic: it helps most with **format** and less with edge cases the model fundamentally doesn't get. Try writing in the definition of "Other": "including account settings, passwords, opening hours, etc."
- The most important thing is the **method**: prepare a small labelled dataset first, and every time you change the prompt, run it and look at the score. This is the same thing as evaluating a model on a test set in [chapter 1](../../01.%20Machine%20Learning/README_EN.md). Without it, fixing one case while changing a prompt may quietly break three others.

## Common prompting techniques

| Technique | Example |
|---|---|
| Give an identity and context | "You are a bank ticket classifier; your result goes straight into the ticketing system" |
| List the options and their definitions | Prompt B in this case |
| Specify the output format | "Output only the category name", "output JSON" (a more reliable way is in [case 04](../04-structured-output/README_EN.md)) |
| Few-shot examples | Prompt C; examples should cover every category and look like real data |
| Let the model think before answering | "First analyse the customer's main request, then give the category" (step-by-step reasoning helps complex tasks, but output is longer and slower) |
| Wrap data in delimiters | `<message>…</message>`, so data and instructions don't mix (see [05-03](../../05.%20Agents/03-prompt-injection/README_EN.md)) |

## Try it

- Change the definition of "Other" as suggested above. Can you reach 12/12? Does anything else break?
- Write 10 harder messages (e.g. "Lost my card, and your customer service is terrible" — lost card or complaint?). In cases like this, what you usually need to **change first is the category definitions**, not the prompt.

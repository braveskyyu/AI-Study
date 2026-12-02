<p align="right"><a href="README_CN.md">中文</a> | <b>English</b></p>

# 04-03 RAG QA: answering questions from documents

[⬆ Home](../../README.md) | [04. RAG](../README.md)

**Scenario**: 4 fictional "Demo Bank" product descriptions. Users ask specific questions (rates, fees, arrival times); answers must be accurate and cite their source, and anything not in the documents should be stated as such. We also compare what the model says without RAG.

```
data/docs/*.md ─► split by ## headings into 17 chunks ─► index with bge-m3
question ─► retrieve the 3 most relevant chunks ─► prompt (rules + 3 chunks + question) ─► qwen2.5 ─► answer + [source]
```

## Files

| File | Purpose |
|---|---|
| [rag.py](rag.py) | A complete RAG in about 60 lines: `load_chunks` splits, `Index` indexes and retrieves, `answer` generates. [Case 04](../04-rag-evaluation/README.md) reuses it |
| [main.py](main.py) | 5 questions, each answered with and without RAG |
| [data/docs/](data/docs/) | 4 product descriptions (Markdown, Chinese) |

## Key code

**Chunking**: one chunk per `## ` section, with the document title and section heading prepended so that every chunk **makes sense on its own**.

```python
for part in text.split("\n## ")[1:]:
    heading, _, body = part.partition("\n")
    chunks.append({"source": f"{path.stem}#{heading}", "text": f"{title} - {heading}\n{body}"})
```

**Retrieve + generate**:

```python
hits = index.search(question, k=3)
context = "\n\n".join(f"[{h['source']}]\n{h['text']}" for h in hits)
chat([{"role": "system", "content": SYSTEM},
      {"role": "user", "content": f"【参考资料】\n{context}\n\n【问题】{question}"}])   # [Reference material] ... [Question]
```

**Three rules in the prompt** (`SYSTEM` in [rag.py](rag.py)): answer only from the material; cite the [source]; if the material doesn't contain the answer, say so and don't make anything up.

## How to run

```powershell
docker compose exec lab python "04. RAG/03-rag-qa/main.py"
```

## Output

```
4 份文档切成了 17 个 chunk

❓ 12 个月定期存款的利率是多少？
  不用 RAG：示例银行的12个月定期存款利率通常在0.75%到1.25%之间，具体取决于银行和所在国家/地区的政策。
  检索到：fixed-deposit#存期和利率(0.72), fixed-deposit#提前支取(0.65), personal-loan#利率和费用(0.62)
  用 RAG ：示例银行新币定期存款提供 3 个月、6 个月、12 个月和 24 个月四种存期。其中，12 月份的促销年利率为 2.60%。

[来源] fixed-deposit#存期和利率

❓ 信用卡最低还款额怎么算？
  不用 RAG：信用卡的最低还款额通常是根据你上期账单未还部分的一定比例来计算，具体比例和金额会因银行而异。
  检索到：credit-card#账单与还款(0.72), credit-card#积分与返现(0.61), personal-loan#额度和期限(0.59)
  用 RAG ：示例银行 白金信用卡说明 - 账单与还款

最低还款额为账单金额的 3% 或 50 新币，取较高者。

❓ 我下午 4 点在 app 上汇款到马来西亚，什么时候到账？
  不用 RAG：通常情况下，从中国通过手机应用向马来西亚的银行账户转账大约需要1-2个工作日才能到账。……
  检索到：cross-border-remittance#到账时间(0.79), credit-card#账单与还款(0.59), cross-border-remittance#费用(0.58)
  用 RAG ：通常情况下，通过手机银行汇款到马来西亚的款项大约需要 1 个工作日。[来源] 示例银行 跨境汇款服务 - 到账时间

❓ 个人贷款可以部分提前还款吗？
  不用 RAG：是的，个人贷款可以部分提前还款。
  检索到：personal-loan#提前还款(0.84), fixed-deposit#提前支取(0.68), credit-card#账单与还款(0.63)
  用 RAG ：抱歉，资料中没有这个信息，请联系客服 1800-000-0000。

❓ 你们银行有没有黄金投资账户？
  不用 RAG：我目前没有具体关于黄金投资账户的信息，建议直接咨询您的银行客服获取最准确的解答。
  检索到：fixed-deposit#存期和利率(0.51), credit-card#挂失(0.51), fixed-deposit#到期处理(0.48)
  用 RAG ：抱歉，资料中没有这个信息，请联系客服 1800-000-0000。
```

(不用 RAG = without RAG; 检索到 = retrieved (with similarity scores); 用 RAG = with RAG. The questions are summarised in the table below.)

## How to read it: both the good and the bad are typical

| Question | Without RAG | With RAG | Notes |
|---|---|---|---|
| 12-month fixed-deposit rate | ❌ Invented 0.75%–1.25% | ✅ 2.60%, with source | **Hallucination**: the model didn't know but sounded convincing. RAG fixed it |
| How the credit-card minimum payment is calculated | Generic answer | ✅ Content correct ("3% of the statement or SGD 50, whichever is higher"), but no source tag in the requested format; it copied the document title instead | Small models follow format rules inconsistently |
| Remit to Malaysia at 4 pm, when does it arrive? | Generic answer | ⚠️ "About 1 working day" | The document says transfers after 3 pm are **processed** the next working day, then take 1 working day to arrive. That needs two reasoning steps; the small model did one |
| Can a personal loan be partly prepaid? | ❌ Invented "yes" | ❌ Retrieval was **correct** (0.84), but the model said it's not in the material | The document explicitly says "partial prepayment is not supported". The problem is generation, not retrieval |
| Is there a gold investment account? | Says it doesn't know | ✅ Refuses | All retrieval scores are only about 0.5; the documents really don't cover it |

Lessons:

1. **RAG mainly solves "making things up when it doesn't know"**: question 1 shows an instant improvement.
2. **When RAG is wrong, check the two halves separately**: first whether the retrieved chunks are right (a retrieval problem), then whether the model used them well (a generation problem). In question 4 retrieval was perfect and generation failed. So **always print / log the retrieval results** in your program.
3. **Small models have limited reading comprehension and reasoning.** With a large model, questions 2–4 are basically all answered correctly. Try it via [Using a cloud model](../../README.md#using-a-cloud-model-optional) on the home page.
4. **"Saying I don't know" needs deliberate design**: specify the refusal wording in the prompt; you can also add a rule in code: if the top retrieval score is below a threshold, refuse directly without calling the model.

## Try it

- Change `k=3` to `k=1`. What happens to question 3? And `k=6`? Is more material always better?
- Question 4: relax or reword the refusal rule in SYSTEM. Can you get the model to answer correctly? Does question 5 then start making things up?

<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 04-02 Semantic Search: keyword search vs vector search

[⬆ Home](../../README_EN.md) | [04. RAG](../README_EN.md)

**Scenario**: 12 frequently asked questions (FAQ). Customers ask in their own words ("礼拜六开门吗" "open on Saturdays?", "户口很久没用了会扣钱吗" "will I be charged if my account is unused for a long time?") and you need to find the matching FAQ entry.

```
faq.jsonl (12 entries) ─► embed all questions (build the index, once)
customer question ─► embed ─► similarity with the 12 vectors ─► take the highest
```

## Files

| File | Purpose |
|---|---|
| [main.py](main.py) | Compares the two search methods |
| [data/faq.jsonl](data/faq.jsonl) | 12 FAQ entries (question + answer) |

## Key code

```python
# Keyword search: count shared characters (a simplified version of a database LIKE '%..%')
def keyword_score(query, question):
    return len(set(query) & set(question))

# Vector search
faq_vecs = embed([f["q"] for f in faq])          # index: embed all FAQ entries once
best = (faq_vecs @ embed([query])[0]).argmax()   # query: similarity with each, take the max
```

In a real system `faq_vecs` lives in a **vector database** (pgvector, Milvus, Qdrant, Elasticsearch, …). With lots of data it uses approximate nearest neighbour (ANN) algorithms for speed, but the principle is the same as these two lines.

## How to run

```powershell
docker compose exec lab python "04. RAG/02-semantic-search/main.py"
```

## Output

```
客户问题                   关键词搜索              向量搜索
钱包被偷了，卡怎么办           ❌ 转账失败但钱被扣了怎么办   ✅ 银行卡丢失后如何挂失？
忘了 app 的密码想换一个       ✅ 如何修改手机银行登录密码   ✅ 如何修改手机银行登录密码
寄钱去国外几天能收到           ✅ 跨境汇款需要多久到账？    ✅ 跨境汇款需要多久到账？
存了一年的定存现在急用钱能取吗      ✅ 定期存款可以提前支取吗？   ✅ 定期存款可以提前支取吗？
刷卡的钱最晚哪天要还           ✅ 信用卡账单日和还款日是什   ✅ 信用卡账单日和还款日是什
额度不够用了               ✅ 如何申请提高信用卡额度？   ✅ 如何申请提高信用卡额度？
礼拜六开门吗               ❌ 定期存款可以提前支取吗？   ✅ 网点营业时间是什么？
扣款成功但对方没收到，钱去哪了      ✅ 转账失败但钱被扣了怎么办   ✅ 转账失败但钱被扣了怎么办
户口很久没用了会扣钱吗          ✅ 账户长期不用会被收费吗？   ✅ 账户长期不用会被收费吗？

命中率：关键词 7/9，向量 9/9
```

(Columns: customer question, keyword-search result, vector-search result. Final line: hit rate, keyword 7/9, vector 9/9.)

## How to read it

- "礼拜六开门吗" ("open on Saturdays?") and "网点营业时间是什么？" ("what are the branch opening hours?") **share not a single character**. Keyword search can only guess; vector search knows "open on Saturday" is a question about opening hours.
- In "钱包被偷了，卡怎么办" ("wallet stolen, what about my card?"), the phrase "怎么办" ("what to do") also appears in the wrong FAQ ("…money deducted, what to do?"), and keyword search was led astray.
- Keyword search isn't useless: for **exact things** (product codes, order numbers, names, error codes) it is more reliable than vector search. Real projects often use **hybrid search**: run both and merge the rankings.

| | Keyword search (BM25 etc.) | Vector search |
|---|---|---|
| Matches on | The same words | Similar meaning |
| Good at | IDs, proper nouns, exact phrases | Synonyms, casual wording, cross-language |
| Weak at | Rephrased questions | Exact IDs, negation |

## Try it

- Add the query "A12345 号订单的状态" ("status of order A12345") and an FAQ entry containing "A12345". Which search finds it?

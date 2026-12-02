<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 04-04 RAG Evaluation: measuring RAG with data

[⬆ Home](../../README_EN.md) | [04. RAG](../README_EN.md)

**Scenario**: [case 03](../03-rag-qa/README_EN.md) tried 5 questions, some right and some wrong. After changing the chunking, the model or the prompt, did things get better or worse? Impressions from a few questions can't tell you; you need an **eval set**.

```
eval.jsonl (16 questions, each labelled with: the correct source + a keyword the answer must contain)
   ├─► retrieval only: is the correct source among the retrieved chunks? (Hit@1, Hit@3)   × 2 chunking strategies
   └─► end to end: does the final answer contain that key number?
```

## Files

| File | Purpose |
|---|---|
| [main.py](main.py) | Evaluates retrieval and answers. Reuses [../03-rag-qa/rag.py](../03-rag-qa/rag.py) |
| [data/eval.jsonl](data/eval.jsonl) | 16 questions, each with `question`, `source` (the correct chunk) and `must_contain` (what the answer must include) |

One line of the eval set:

```json
{"question": "定期存款提前取出要付多少手续费？", "source": "定期存款#提前支取", "must_contain": "30"}
```

("What fee do I pay to take money out of a fixed deposit early?") Note how the questions are written: they deliberately **don't copy** the document wording (the document says "提前支取", the question says "提前取出"), which is closer to real users.

## Key code

```python
# Retrieval eval: no LLM call, so it is fast, cheap and deterministic
hits = index.search(e["question"], k=3)
got = [h["source"] for h in hits]
hit1 += got[0] == want        # the correct chunk is ranked first
hit3 += want in got           # the correct chunk is in the top 3

# End-to-end eval: the simplest automatic grading, check for the keyword
ok = e["must_contain"] in reply
```

| Metric | What it measures |
|---|---|
| Hit@k (hit rate) | Whether the right material made it into the top k. **If retrieval misses, no model can answer correctly** |
| End-to-end accuracy | Whether the final answer is right. Judged here by "contains the keyword": simple but crude. More sophisticated options are using another LLM as the judge (LLM-as-a-judge) or human spot checks |

## How to run

```powershell
docker compose exec lab python "04. RAG/04-rag-evaluation/main.py"
```

About 10–15 minutes on a CPU (all 16 questions call the model to generate an answer).

## Output

```
评测集：16 个问题，每个都标注了正确出处和答案里必须出现的关键数字/词

== 切分方式 document：4 个 chunk ==
  检索 Hit@1 = 15/16   Hit@3 = 16/16
== 切分方式 section：17 个 chunk ==
  检索 Hit@1 = 16/16   Hit@3 = 16/16

== 端到端：section 切分 + 生成答案 ==
  ✅ 24 个月定期的年利率是多少？        期望含「2.45」 -> 24 个月定期存款的年利率是 2.45%。[来源] 示例银行 定期存款产品说明……
  ✅ 定存起存金额是多少？             期望含「5,000」 -> 起存金额为 5,000 新币。
  ✅ 定期存款提前取出要付多少手续费？       期望含「30」 -> 提前支取定期存款需要支付30新币的手续费。……
  ...
  ✅ 个人贷款手续费怎么收？            期望含「1%」 -> 手续费为贷款金额的1%，从放款金额中扣除。
  ✅ 提前还清贷款要提前多少天通知？        期望含「30」 -> 提前还款需要提前 30 天书面通知。[来源：个人分期贷款 - 提前还款]

答案正确率 16/16
```

(切分方式 = chunking strategy; 检索 = retrieval; 端到端 = end to end; 期望含 = expected to contain; 答案正确率 = answer accuracy.)

## How to read it

- **Section chunking is better**: across 17 chunks it ranks the right one first every time. Document chunking only has to pick the right 1 of 4 documents (much easier than picking 1 of 17 chunks), yet it still got 1 wrong: a whole document covers too many topics, so its vector is "averaged out" and doesn't match specific questions well. Long chunks have another cost: more irrelevant text in the prompt, which costs tokens and can distract the model.
- **16/16 all correct, yet the same model got several wrong in [case 03](../03-rag-qa/README_EN.md).** That means this eval set is too easy: every question is "find one number in one passage". The questions that failed in case 03 needed reasoning ("when does a 4 pm transfer arrive?") and understanding negation ("partial prepayment is not supported"). **An eval set must cover hard, realistic questions**; otherwise the score looks good but means nothing.
- Keyword grading has holes too: for "how much is the late-payment penalty?", the answer counts as correct if "100" appears anywhere. Real projects combine it with human spot checks.

## What an eval set should include

| Type | Example |
|---|---|
| Direct lookup | The 16 questions here |
| Needs reasoning / calculation | "Remit to Malaysia at 4 pm, when does it arrive?" |
| Negation and constraints | "Can I partly prepay?" (no) |
| Not in the material | "Is there a gold investment account?" (should refuse) |
| Needs several passages combined | "What fees in total do I pay to repay a loan early?" |
| How real users actually ask | Casual language, typos, mixed Chinese and English |

## Try it

- Add the 5 questions from case 03 to `eval.jsonl` (for question 5, `must_contain` can be "没有", "not available") and run again. What is the accuracy?
- Switch to a cloud model (see [Using a cloud model](../../README_EN.md#using-a-cloud-model-optional)). What is the accuracy with the hard questions included?

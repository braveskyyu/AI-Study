<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 04-01 Embeddings: turning text into vectors

[⬆ Home](../../README_EN.md) | [04. RAG](../README_EN.md)

**Scenario**: 5 sentences. Some mean the same thing in completely different words, one is even in English. How does a computer know which ones "mean something similar"?

```
"我的银行卡丢了" (I lost my bank card) ─► bge-m3 ─► [-0.011, 0.02, -0.082, …] (1024 numbers)
"I lost my bank card"                  ─► bge-m3 ─► [ … ]
                                                    └─► the smaller the angle between the vectors, the closer the meaning
```

## Files

| File | Purpose |
|---|---|
| [main.py](main.py) | Computes the similarity between every pair of the 5 sentences |
| [../../common/llm.py](../../common/llm.py) | `embed()`: calls the embedding API and normalises the vectors |

## Key code

```python
resp = client.embeddings.create(model="bge-m3", input=sentences)
vecs = np.array([d.embedding for d in resp.data])
vecs = vecs / np.linalg.norm(vecs, axis=1, keepdims=True)   # normalise: every vector has length 1
sim = vecs @ vecs.T                                         # after normalising, dot product = cosine similarity
```

| Concept | Meaning |
|---|---|
| Embedding | A neural network turns a piece of text into a fixed-length list of numbers. It is trained so that texts with similar meaning get similar vectors |
| Dimension | How many numbers are in the vector. bge-m3 uses 1024; other models differ, and **vectors from different models can't be mixed** |
| Cosine similarity | The cosine of the angle between two vectors: 1 = exactly the same direction, 0 = unrelated. The most common way to compare embeddings |

An embedding model and a chat model (qwen2.5) are **two different kinds of models**: the first only outputs vectors and can't talk; it is small and fast, which suits indexing thousands of document passages.

## How to run

```powershell
docker compose exec lab python "04. RAG/01-embeddings/main.py"
```

## Output

```
模型 bge-m3：每句话变成一个 1024 维的向量
第 0 句的前 5 个数：[-0.011  0.02  -0.082 -0.023 -0.016]

== 余弦相似度矩阵 ==
        [0]   [1]   [2]   [3]   [4]
  [0]   1.00  0.88  0.94  0.51  0.45   我的银行卡丢了
  [1]   0.88  1.00  0.82  0.47  0.39   借记卡遗失了怎么办
  [2]   0.94  0.82  1.00  0.48  0.45   I lost my bank card
  [3]   0.51  0.47  0.48  1.00  0.41   定期存款的利率是多少
  [4]   0.45  0.39  0.45  0.41  1.00   今天天气真不错

== 和『我的银行卡丢了』最像的句子（从高到低）==
  0.94  I lost my bank card
  0.88  借记卡遗失了怎么办
  0.51  定期存款的利率是多少
  0.45  今天天气真不错
```

(The sentences: [0] "I lost my bank card", [1] "I've lost my debit card, what should I do?", [2] the English sentence, [3] "What is the fixed-deposit interest rate?", [4] "The weather is nice today". The matrix is the cosine similarity of every pair; the last section lists sentences by similarity to [0].)

## How to read it

- [0] and [1] share almost no characters (only 卡, "card"), yet their similarity is 0.88. That is the value of embeddings: **matching by meaning, not by characters**.
- The English sentence is the most similar of all (0.94): a multilingual embedding model maps the same meaning in different languages to nearby positions. A Chinese question can find English documents.
- Unrelated sentences still score 0.4–0.5, not 0. **There is no universal scale for the absolute value**; look at relative ranking, and find thresholds by testing on your own data.

## Try it

- Add the sentence "我的银行卡没丢" ("I did NOT lose my bank card"). What is its similarity to [0]? (Embeddings are often insensitive to negation; this is a known weakness.)

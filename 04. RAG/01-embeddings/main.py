"""04-01 Embeddings: turn text into vectors so that "similar meaning" = "close vectors".

Run:  docker compose exec lab python "04. RAG/01-embeddings/main.py"
"""
from llm import EMBED_MODEL, embed

sentences = [
    "我的银行卡丢了",          # 0
    "借记卡遗失了怎么办",      # 1  same meaning as 0, almost no shared words
    "I lost my bank card",     # 2  same meaning, different language
    "定期存款的利率是多少",    # 3  banking, different topic
    "今天天气真不错",          # 4  unrelated
]

vecs = embed(sentences)
print(f"模型 {EMBED_MODEL}：每句话变成一个 {vecs.shape[1]} 维的向量")
print(f"第 0 句的前 5 个数：{vecs[0][:5].round(3)}\n")

# Vectors are normalised, so the dot product is the cosine similarity (1 = same direction)
sim = vecs @ vecs.T
print("== 余弦相似度矩阵 ==")
print("      " + "".join(f"  [{j}] " for j in range(len(sentences))))
for i, s in enumerate(sentences):
    print(f"  [{i}] " + "".join(f"{sim[i, j]:6.2f}" for j in range(len(sentences))) + f"   {s}")

print("\n== 和『我的银行卡丢了』最像的句子（从高到低）==")
for j in sim[0].argsort()[::-1][1:]:
    print(f"  {sim[0, j]:.2f}  {sentences[j]}")

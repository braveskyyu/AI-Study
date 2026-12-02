"""04-02 Semantic search: find the right FAQ even when the customer uses different words.
Keyword matching vs embedding search.

Run:  docker compose exec lab python "04. RAG/02-semantic-search/main.py"
"""
import json
from pathlib import Path

from llm import embed

HERE = Path(__file__).parent
faq = [json.loads(l) for l in (HERE / "data/faq.jsonl").read_text(encoding="utf-8").splitlines()]

# Customer queries and the FAQ index (0-based) that should answer them
queries = [
    ("钱包被偷了，卡怎么办", 0),
    ("忘了 app 的密码想换一个", 1),
    ("寄钱去国外几天能收到", 2),
    ("存了一年的定存现在急用钱能取吗", 3),
    ("刷卡的钱最晚哪天要还", 4),
    ("额度不够用了", 5),
    ("礼拜六开门吗", 6),
    ("扣款成功但对方没收到，钱去哪了", 8),
    ("户口很久没用了会扣钱吗", 11),
]


def keyword_score(query, question):
    """Very simple keyword search: count shared characters (what a naive LIKE '%...%' search does)."""
    return len(set(query) & set(question))


# Embed all FAQ questions ONCE (in a real system this is the "index", stored in a vector database)
faq_vecs = embed([f["q"] for f in faq])
query_vecs = embed([q for q, _ in queries])

kw_hits = emb_hits = 0
print(f"{'客户问题':<22} {'关键词搜索':<18} {'向量搜索':<18}")
for (query, expected), qv in zip(queries, query_vecs):
    kw = max(range(len(faq)), key=lambda i: keyword_score(query, faq[i]["q"]))
    em = int((faq_vecs @ qv).argmax())
    kw_hits += kw == expected
    emb_hits += em == expected
    print(f"{query:<20} {'✅' if kw == expected else '❌'} {faq[kw]['q'][:12]:<14} "
          f"{'✅' if em == expected else '❌'} {faq[em]['q'][:12]}")

print(f"\n命中率：关键词 {kw_hits}/{len(queries)}，向量 {emb_hits}/{len(queries)}")

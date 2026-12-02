"""A minimal RAG pipeline in ~60 lines: load -> chunk -> embed (index) -> retrieve -> generate.
Used by main.py in this folder and by 04-rag-evaluation.
"""
from pathlib import Path

from llm import chat, embed

DOCS = Path(__file__).parent / "data/docs"


def load_chunks(strategy="section"):
    """Split every document into chunks.
    strategy="section": one chunk per '## ' section (title of the doc + section heading kept as context)
    strategy="document": the whole document is one chunk
    """
    chunks = []
    for path in sorted(DOCS.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        title = text.splitlines()[0].lstrip("# ").strip()
        if strategy == "document":
            chunks.append({"source": path.stem, "text": text})
            continue
        for part in text.split("\n## ")[1:]:
            heading, _, body = part.partition("\n")
            chunks.append({"source": f"{path.stem}#{heading.strip()}",
                           "text": f"{title} - {heading.strip()}\n{body.strip()}"})
    return chunks


class Index:
    """In-memory vector index. A real system would use a vector database (pgvector, Milvus, Elasticsearch...)."""

    def __init__(self, chunks):
        self.chunks = chunks
        self.vecs = embed([c["text"] for c in chunks])

    def search(self, question, k=3):
        scores = self.vecs @ embed([question])[0]
        top = scores.argsort()[::-1][:k]
        return [dict(self.chunks[i], score=float(scores[i])) for i in top]


SYSTEM = """你是示例银行的客服助手。只根据【参考资料】回答问题：
- 资料里有答案：简洁回答，并在句末用 [来源] 标注出处，来源写资料前方括号里的名称。
- 资料里没有答案：只回答“抱歉，资料中没有这个信息，请联系客服 1800-000-0000。”，不要自己编造。"""


def answer(index, question, k=3):
    hits = index.search(question, k)
    context = "\n\n".join(f"[{h['source']}]\n{h['text']}" for h in hits)
    reply = chat([
        {"role": "system", "content": SYSTEM},
        {"role": "user", "content": f"【参考资料】\n{context}\n\n【问题】{question}"},
    ])
    return reply, hits

"""04-03 RAG question answering over the bank's product documents.

Run:  docker compose exec lab python "04. RAG/03-rag-qa/main.py"
"""
from llm import chat
from rag import Index, answer, load_chunks

chunks = load_chunks("section")
print(f"4 份文档切成了 {len(chunks)} 个 chunk，例如：\n  [{chunks[0]['source']}] {chunks[0]['text'][:60]}...\n")
index = Index(chunks)

questions = [
    "12 个月定期存款的利率是多少？",
    "信用卡最低还款额怎么算？",
    "我下午 4 点在 app 上汇款到马来西亚，什么时候到账？",
    "个人贷款可以部分提前还款吗？",
    "你们银行有没有黄金投资账户？",          # not in the documents
]

for q in questions:
    print(f"❓ {q}")
    # Without RAG: the model only has its training data, which knows nothing about "示例银行"
    no_rag = chat([{"role": "user", "content": f"示例银行：{q} 请用一两句话回答。"}])
    print(f"  不用 RAG：{no_rag.strip()[:90]}")
    reply, hits = answer(index, q)
    print(f"  检索到：{', '.join(f'{h['source']}({h['score']:.2f})' for h in hits)}")
    print(f"  用 RAG ：{reply.strip()}\n")

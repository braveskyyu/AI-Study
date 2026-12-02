"""04-04 Evaluating RAG: measure retrieval and answers on a labelled question set, compare two chunking
strategies. "It looked fine on 3 questions" is not an evaluation.

Run:  docker compose exec lab python "04. RAG/04-rag-evaluation/main.py"
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "03-rag-qa"))       # reuse the pipeline from case 03
from rag import Index, answer, load_chunks  # noqa: E402

evals = [json.loads(l) for l in (HERE / "data/eval.jsonl").read_text(encoding="utf-8").splitlines()]
print(f"评测集：{len(evals)} 个问题，每个都标注了正确出处和答案里必须出现的关键数字/词\n")


def doc_of(source):
    return source.split("#")[0]


for strategy in ["document", "section"]:
    index = Index(load_chunks(strategy))
    hit1 = hit3 = 0
    for e in evals:
        hits = index.search(e["question"], k=3)
        # "document" chunks can only be matched at document level; "section" chunks at section level
        want = doc_of(e["source"]) if strategy == "document" else e["source"]
        got = [h["source"] for h in hits]
        hit1 += got[0] == want
        hit3 += want in got
    print(f"== 切分方式 {strategy}：{len(index.chunks)} 个 chunk ==")
    print(f"  检索 Hit@1 = {hit1}/{len(evals)}   Hit@3 = {hit3}/{len(evals)}")

# End-to-end: does the final answer contain the key fact? (only for the section strategy)
print("\n== 端到端：section 切分 + 生成答案 ==")
index = Index(load_chunks("section"))
correct = 0
for e in evals:
    reply, _ = answer(index, e["question"])
    ok = e["must_contain"] in reply
    correct += ok
    print(f"  {'✅' if ok else '❌'} {e['question']:<22} 期望含「{e['must_contain']}」 -> {reply.strip()[:50]}")
print(f"\n答案正确率 {correct}/{len(evals)}")

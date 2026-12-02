"""03-03 Prompt engineering: classify customer messages. Vague prompt vs clear prompt vs few-shot,
measured on 12 labelled messages.

Run:  docker compose exec lab python "03. LLM Basics/03-prompt-engineering/main.py"
"""
import json
from pathlib import Path

from llm import chat

HERE = Path(__file__).parent
samples = [json.loads(line) for line in (HERE / "data/messages.jsonl").read_text(encoding="utf-8").splitlines()]
LABELS = ["卡片挂失", "转账问题", "贷款咨询", "投诉", "其他"]

PROMPTS = {
    # A: what most people write first
    "A 模糊的提示": "这条客户消息是什么类型？\n\n{text}",

    # B: say exactly what you want: the allowed labels, their meaning, and the output format
    "B 清晰的提示": """你是银行客服工单分类器。把客户消息归入下面 5 类中的一类：
- 卡片挂失：卡丢了、被偷、要冻结或补卡
- 转账问题：转账、汇款没到账、失败、到账时间
- 贷款咨询：任何贷款的利率、额度、还款、材料
- 投诉：客户表达不满、明确说要投诉
- 其他：以上都不是
只输出类别名称，不要输出任何其他文字。

客户消息：{text}""",
}

# C: few-shot = clear prompt + a few worked examples (examples are NOT from the test set)
FEW_SHOT = [
    ("信用卡被人盗刷了，先帮我停掉这张卡", "卡片挂失"),
    ("工资转出去三天了对方还没收到", "转账问题"),
    ("留学贷款最多能贷多少", "贷款咨询"),
    ("你们的电话客服根本打不通，太让人失望了", "投诉"),
    ("网点几点关门", "其他"),
]


def classify(name, text):
    if name == "C few-shot":
        messages = [{"role": "system", "content": PROMPTS["B 清晰的提示"].split("\n\n客户消息")[0]}]
        for q, a in FEW_SHOT:
            messages += [{"role": "user", "content": q}, {"role": "assistant", "content": a}]
        messages.append({"role": "user", "content": text})
    else:
        messages = [{"role": "user", "content": PROMPTS[name].format(text=text)}]
    return chat(messages).strip()


for name in ["A 模糊的提示", "B 清晰的提示", "C few-shot"]:
    correct = 0
    print(f"== {name} ==")
    for s in samples:
        answer = classify(name, s["text"])
        ok = answer == s["label"]
        correct += ok
        shown = answer.replace("\n", " ")[:40]
        print(f"  {'✅' if ok else '❌'} 期望 {s['label']:<4}  模型输出: {shown}")
    print(f"  准确率 {correct}/{len(samples)}\n")

"""03-04 Structured output: turn free-text transfer instructions into JSON a program can use.

Run:  docker compose exec lab python "03. LLM Basics/04-structured-output/main.py"
"""
import json
from pathlib import Path
from typing import Literal, Optional

from pydantic import BaseModel, Field, ValidationError

from llm import CHAT_MODEL, client

HERE = Path(__file__).parent


# 1. Describe the shape we want with a Pydantic model. It doubles as the JSON Schema for the LLM
#    and as the validator for what comes back.
class TransferInstruction(BaseModel):
    payee_name: str = Field(description="收款人姓名")
    account_no: str = Field(description="收款账号，只保留数字")
    amount: float = Field(gt=0, description="金额，数字")
    currency: Literal["SGD", "USD", "CNY", "OTHER"]
    date: Optional[str] = Field(description="执行日期原文，如 '12 月 15 日'、'明天'；没提到就是 null")
    memo: Optional[str] = Field(description="备注 / 用途；没有就是 null")


SYSTEM = ("从客户的转账指令中提取信息。账号去掉空格和横线，只保留数字。"
          "金额转成数字（如 '一千' -> 1000，'2,500' -> 2500）。"
          "币种：新币/SGD -> SGD，美元/USD -> USD，人民币/块 -> CNY。")

schema = TransferInstruction.model_json_schema()

for line in (HERE / "data/instructions.txt").read_text(encoding="utf-8").splitlines():
    print(f"输入：{line}")
    resp = client.chat.completions.create(
        model=CHAT_MODEL, temperature=0, seed=42,
        messages=[{"role": "system", "content": SYSTEM}, {"role": "user", "content": line}],
        # 2. Ask the server to constrain the output to this JSON Schema
        response_format={"type": "json_schema",
                         "json_schema": {"name": "transfer", "schema": schema}},
    )
    raw = resp.choices[0].message.content
    # 3. Never trust it blindly: validate before any program uses it
    try:
        t = TransferInstruction.model_validate_json(raw)
        print("  ✅", json.dumps(t.model_dump(), ensure_ascii=False))
    except ValidationError as e:
        print("  ❌ 校验失败，转人工：", e.errors()[0]["msg"], "| 原始输出：", raw)
    print()

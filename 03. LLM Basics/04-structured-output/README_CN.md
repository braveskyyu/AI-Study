<p align="right"><b>中文</b> | <a href="README.md">English</a></p>

# 03-04 Structured Output：让模型输出程序能用的 JSON

[⬆ 返回首页](../../README_CN.md) | [03. LLM Basics](../README_CN.md)

**场景**：用户用自然语言写转账指令（中英文混杂、格式随意），要把它变成结构化的数据交给后续系统。这类“从文本里抽取信息”是 LLM 在实际项目里最常见、最有价值的用法之一。

```
"请在 12 月 15 日转 2,500 新币给 Tan Ah Kow…" ─► LLM（受 JSON Schema 约束）─► JSON ─► Pydantic 校验 ─► 程序使用 / 转人工
```

## 文件说明

| 文件 | 作用 |
|---|---|
| [main.py](main.py) | 定义数据结构、调用模型、校验 |
| [data/instructions.txt](data/instructions.txt) | 4 条转账指令 |

## 关键代码

**1. 用 Pydantic 定义想要的结构**。它同时有两个用途：生成给模型的 JSON Schema，以及校验模型返回的结果。

```python
class TransferInstruction(BaseModel):
    payee_name: str = Field(description="收款人姓名")
    account_no: str = Field(description="收款账号，只保留数字")
    amount: float = Field(gt=0, description="金额，数字")
    currency: Literal["SGD", "USD", "CNY", "OTHER"]
    date: Optional[str] = Field(description="执行日期原文……；没提到就是 null")
    memo: Optional[str] = Field(description="备注 / 用途；没有就是 null")
```

**2. 让服务端按 Schema 约束输出**。模型生成每个 token 时，不符合 Schema 的 token 会被直接排除，所以返回的一定是**格式合法**的 JSON。

```python
response_format={"type": "json_schema",
                 "json_schema": {"name": "transfer", "schema": TransferInstruction.model_json_schema()}}
```

**3. 永远校验**：

```python
t = TransferInstruction.model_validate_json(raw)     # 失败就抛 ValidationError -> 转人工
```

| 做法 | 可靠程度 |
|---|---|
| 只在提示词里写“请输出 JSON” | 低。可能多一句“好的，以下是 JSON：”，或者字段名不一样 |
| `response_format={"type": "json_object"}` | 中。保证是合法 JSON，但字段不保证 |
| `response_format` + JSON Schema（本 case） | 高。保证字段和类型，但**内容对不对仍然不保证** |

## 运行步骤

```powershell
docker compose exec lab python "03. LLM Basics/04-structured-output/main.py"
```

## 运行结果

```
输入：请在 12 月 15 日转 2,500 新币给 Tan Ah Kow，账号 123-456789-0，备注：房租
  ✅ {"payee_name": "Tan Ah Kow", "account_no": "123-4567890", "amount": 2500.0, "currency": "SGD", "date": "2022-12-15", "memo": "房租"}

输入：麻烦明天帮我汇 800 美元到 Lim Mei Ling 的账户 987654321，用于学费
  ✅ {"payee_name": "Lim Mei Ling", "account_no": "987654321", "amount": 800.0, "currency": "USD", "date": "", "memo": "用于学费"}

输入：Transfer SGD 120.50 to John Lee, account 555-12345-6, today, ref: dinner
  ✅ {"payee_name": "John Lee", "account_no": "555-12345-6", "amount": 120.5, "currency": "SGD", "date": "today", "memo": "dinner"}

输入：给王小明转一千块人民币，账号 6222 0000 1111 2222
  ✅ {"payee_name": "王小明", "account_no": "6222000011112222", "amount": 1000.0, "currency": "CNY", "date": "未知", "memo": ""}
```

## 怎么读：4 条全部“通过校验”，但仔细看有不少错

| 问题 | 出现在 | 说明 |
|---|---|---|
| 金额、币种、姓名都对 | 全部 | “一千块人民币” → 1000 / CNY，“2,500 新币” → 2500 / SGD。这部分做得很好 |
| 账号没有按要求去掉横线 | 第 1、3 条 | 而且第 1 条还**吞掉了一个横线的位置**（`123-456789-0` → `123-4567890`） |
| **编造了年份** | 第 1 条 | 原文只有“12 月 15 日”，模型写成了 `2022-12-15` |
| 该是 null 的地方写成了 `""`、`"未知"` | 第 2、4 条 | 第 2 条原文明明有“明天”，模型却给了空字符串 |

**JSON Schema 保证的是“形状”，不是“内容”。** 这是把 LLM 接进系统时最重要的一课。应对方法：

1. **能用代码做的就别交给模型**：账号去掉非数字字符，一行 `re.sub(r"\D", "", s)` 就百分之百正确。可以在 Pydantic 里加 `field_validator` 自动处理。
2. **Schema 收紧**：比如 `account_no` 加 `pattern="^[0-9]+$"`，日期要求 `YYYY-MM-DD` 并在提示词里给出今天的日期。
3. **和原文交叉核对**：抽出来的金额、账号是否真的出现在原文里？不在就转人工。
4. **有后果的操作要人确认**：转账前把解析结果展示给用户确认（见 [05-02](../../05.%20Agents/02-agent-loop/README_CN.md)）。
5. **换更强的模型**：大模型在这类细节上明显更好，但上面 1~4 依然需要。

## 想一想

- 给 `TransferInstruction` 加一个 `field_validator`，把 `account_no` 里的非数字字符去掉，再跑一次。
- 在 system 里加上“今天是 2026-12-02”，并要求 `date` 输出 `YYYY-MM-DD`，“明天”能被正确换算吗？

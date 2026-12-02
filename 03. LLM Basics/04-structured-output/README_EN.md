<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 03-04 Structured Output: getting JSON a program can use

[⬆ Home](../../README_EN.md) | [03. LLM Basics](../README_EN.md)

**Scenario**: users write transfer instructions in natural language (mixing Chinese and English, any format), and you need to turn them into structured data for downstream systems. "Extracting information from text" like this is one of the most common and most valuable uses of LLMs in real projects.

```
"请在 12 月 15 日转 2,500 新币给 Tan Ah Kow…" ─► LLM (constrained by JSON Schema) ─► JSON ─► Pydantic validation ─► used by the program / sent to a human
```

## Files

| File | Purpose |
|---|---|
| [main.py](main.py) | Defines the data structure, calls the model, validates |
| [data/instructions.txt](data/instructions.txt) | 4 transfer instructions |

## Key code

**1. Define the structure you want with Pydantic.** It serves two purposes: it generates the JSON Schema for the model, and it validates what comes back.

```python
class TransferInstruction(BaseModel):
    payee_name: str = Field(description="payee name")
    account_no: str = Field(description="payee account number, digits only")
    amount: float = Field(gt=0, description="amount, as a number")
    currency: Literal["SGD", "USD", "CNY", "OTHER"]
    date: Optional[str] = Field(description="execution date as written ...; null if not mentioned")
    memo: Optional[str] = Field(description="memo / purpose; null if none")
```

(The real descriptions in `main.py` are in Chinese.)

**2. Ask the server to constrain the output to the schema.** While generating each token, tokens that would break the schema are excluded, so what comes back is always **valid-format** JSON.

```python
response_format={"type": "json_schema",
                 "json_schema": {"name": "transfer", "schema": TransferInstruction.model_json_schema()}}
```

**3. Always validate**:

```python
t = TransferInstruction.model_validate_json(raw)     # raises ValidationError on failure -> send to a human
```

| Approach | Reliability |
|---|---|
| Only writing "please output JSON" in the prompt | Low. It may add "Sure, here is the JSON:", or use different field names |
| `response_format={"type": "json_object"}` | Medium. Guaranteed valid JSON, but the fields aren't guaranteed |
| `response_format` + JSON Schema (this case) | High. Fields and types are guaranteed, but **whether the content is correct still is not** |

## How to run

```powershell
docker compose exec lab python "03. LLM Basics/04-structured-output/main.py"
```

## Output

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

(The inputs, translated: 1. "On 15 Dec transfer 2,500 SGD to Tan Ah Kow, account 123-456789-0, memo: rent". 2. "Please remit 800 USD tomorrow to Lim Mei Ling's account 987654321, for tuition". 4. "Transfer one thousand yuan RMB to Wang Xiaoming, account 6222 0000 1111 2222". "未知" = unknown.)

## How to read it: all 4 "passed validation", but look closely and there are plenty of mistakes

| Issue | Where | Notes |
|---|---|---|
| Amount, currency and name all correct | All | "一千块人民币" (one thousand RMB) → 1000 / CNY, "2,500 新币" → 2500 / SGD. This part is done well |
| Dashes not removed from account numbers as instructed | #1, #3 | And #1 even **moved a dash** (`123-456789-0` → `123-4567890`) |
| **Invented a year** | #1 | The text only says "15 Dec"; the model wrote `2022-12-15` |
| `""` or `"未知"` where it should be null | #2, #4 | #2's text clearly says "tomorrow", yet the model returned an empty string |

**JSON Schema guarantees the "shape", not the "content".** This is the most important lesson when wiring an LLM into a system. What to do:

1. **Don't give the model anything code can do**: stripping non-digits from an account number with one line, `re.sub(r"\D", "", s)`, is 100% correct. Add a `field_validator` in Pydantic to do it automatically.
2. **Tighten the schema**: e.g. add `pattern="^[0-9]+$"` to `account_no`, require dates as `YYYY-MM-DD` and give today's date in the prompt.
3. **Cross-check against the source text**: does the extracted amount / account number actually appear in the original? If not, send it to a human.
4. **Actions with consequences need human confirmation**: show the parsed result to the user before transferring (see [05-02](../../05.%20Agents/02-agent-loop/README_EN.md)).
5. **Use a stronger model**: large models are clearly better at these details, but you still need 1–4.

## Try it

- Add a `field_validator` to `TransferInstruction` that strips non-digit characters from `account_no`, and run again.
- Add "Today is 2026-12-02" to the system message and require `date` as `YYYY-MM-DD`. Is "tomorrow" converted correctly?

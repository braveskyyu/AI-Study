<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 00-01 Python: just enough syntax in 10 minutes

[⬆ Home](../../README_EN.md) | [00. Getting Started](../README_EN.md)

**Goal**: be able to read every `main.py` in this project. Not complete coverage, only what is used.

## Files

| File | Purpose |
|---|---|
| [main.py](main.py) | 10 short sections, one topic each. Just read the code and comments |

## Python vs Java

| What you want | Java | Python |
|---|---|---|
| Declare a variable | `int age = 30;` | `age = 30` (no type, no semicolon) |
| Code block | `{ ... }` | **Indentation** (4 spaces). Wrong indentation is a syntax error |
| Growable array | `List<Integer> a = new ArrayList<>();` | `a = [1, 2, 3]` (list) |
| Key-value map | `Map<String, Object> m = new HashMap<>();` | `m = {"name": "Bob", "age": 25}` (dict) |
| Loop | `for (int s : scores)` | `for s in scores:` |
| String formatting | `"Hi " + name` / `String.format` | `f"Hi {name}"` (f-string) |
| Null | `null` | `None` |
| Booleans | `true` / `false` | `True` / `False` |
| Import | `import java.util.*;` | `import json` / `from pathlib import Path` |
| Constructor | `public Account(String owner)` | `def __init__(self, owner):` |
| `this` | `this.owner` | `self.owner` |

## The 3 patterns you'll see most

```python
# 1. List comprehension: build one list from another (like Java's stream().filter().map())
passed = [s for s in scores if s >= 75]

# 2. A list of dicts: the most common data shape. The "messages" sent to an LLM look exactly like this
messages = [{"role": "user", "content": "Hello"}]

# 3. Default and keyword arguments: most library functions are called this way
model = LogisticRegression(class_weight="balanced")
```

## How to run

```powershell
docker compose exec lab python "00. Getting Started/01-python/main.py"
```

## Output

```
1. 变量: Alice 30 1234.5 True <class 'float'>
2. f-string: Alice 今年 30 岁，余额 1234.50，余额的两倍 2469.0
3. list: [88, 92, 75, 60] 长度 4 第一个 88 最后一个 60 前两个 [88, 92]
4. dict: Bob 没有 email ['name', 'age', 'skills', 'city']
5. for/if: 88 -> B
5. for/if: 92 -> A
5. for/if: 75 -> B
5. for/if: 60 -> C
6. 列表推导式: [88, 92, 75] [176, 184, 150, 120]
7. 函数: Carol: 通过 | Dave: 未通过
8. system     你是助手
8. user       你好
8. assistant  你好！有什么可以帮你？
9. JSON: {"name": "Bob", "age": 25, "skills": ["SQL", "Java"], "city": "Singapore"} | 读回来: ['SQL', 'Java']
10. 类: Eve 的余额 100.0
```

A few things that may surprise you: `scores[-1]` is the **last** element; `scores[:2]` is the first two (slicing excludes the end position); `person.get("email", "default")` does not raise an error when the key is missing.

## Try it

- Edit `main.py`: write a function `average(nums)` that returns the mean, and use a list comprehension to compute the average of all passing scores.

To learn Python properly: the [official Python tutorial](https://docs.python.org/3/tutorial/index.html). The first 5 chapters are enough.

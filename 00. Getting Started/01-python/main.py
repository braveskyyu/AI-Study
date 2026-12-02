"""00-01 Python in 10 minutes: just the parts the later cases use.

Run:  docker compose exec lab python "00. Getting Started/01-python/main.py"
"""

# ---- 1. Variables: no type declarations, no semicolons; indentation (4 spaces) replaces { }
name = "Alice"
age = 30
balance = 1234.5
is_vip = True
print("1. 变量:", name, age, balance, is_vip, type(balance))

# ---- 2. f-string: put variables inside a string
print(f"2. f-string: {name} 今年 {age} 岁，余额 {balance:.2f}，余额的两倍 {balance * 2}")

# ---- 3. list: an ordered, growable array (like Java ArrayList)
scores = [88, 92, 75]
scores.append(60)
print("3. list:", scores, "长度", len(scores), "第一个", scores[0], "最后一个", scores[-1], "前两个", scores[:2])

# ---- 4. dict: key -> value (like Java HashMap). JSON maps directly to dict + list
person = {"name": "Bob", "age": 25, "skills": ["SQL", "Java"]}
person["city"] = "Singapore"
print("4. dict:", person["name"], person.get("email", "没有 email"), list(person.keys()))

# ---- 5. if / for
for s in scores:
    if s >= 90:
        level = "A"
    elif s >= 75:
        level = "B"
    else:
        level = "C"
    print(f"5. for/if: {s} -> {level}")

for i, s in enumerate(scores):          # index + value
    pass
for key, value in person.items():       # loop over a dict
    pass

# ---- 6. List comprehension: build a new list in one line (used everywhere in AI code)
passed = [s for s in scores if s >= 75]
doubled = [s * 2 for s in scores]
print("6. 列表推导式:", passed, doubled)


# ---- 7. Functions: default values and keyword arguments
def describe(person_name, score, passing=60):
    """Docstring: what the function does."""
    return f"{person_name}: {'通过' if score >= passing else '未通过'}"


print("7. 函数:", describe("Carol", 70), "|", describe("Dave", 70, passing=80))

# ---- 8. A list of dicts = a "table": the most common data shape you will see
messages = [
    {"role": "system", "content": "你是助手"},
    {"role": "user", "content": "你好"},
]
messages.append({"role": "assistant", "content": "你好！有什么可以帮你？"})
for m in messages:
    print(f"8. {m['role']:<10} {m['content']}")

# ---- 9. JSON <-> dict
import json

text = json.dumps(person, ensure_ascii=False)        # dict -> JSON string
back = json.loads(text)                              # JSON string -> dict
print("9. JSON:", text, "| 读回来:", back["skills"])

# ---- 10. Classes (you will mostly USE classes from libraries, rarely write them)
class Account:
    def __init__(self, owner, balance=0.0):          # constructor; self = this
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        return self.balance


acct = Account("Eve")
acct.deposit(100)
print(f"10. 类: {acct.owner} 的余额 {acct.balance}")

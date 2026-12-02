"""00-04 Rules vs learning: the one idea behind all of machine learning, in plain Python.

Task: decide whether an email is spam, using one number: how many times "free / 免费 / 中奖" appears.
Traditional programming: a human picks the rule.  Machine learning: the program picks the rule from examples.

Run:  docker compose exec lab python "00. Getting Started/04-rules-vs-learning/main.py"
"""

# Labelled examples: (number of suspicious words, is it spam?)
# In real life these come from users clicking "report spam".
train = [(0, False), (1, False), (0, False), (2, False), (1, False), (3, False), (2, False),
         (3, False), (1, False), (2, False),
         (4, True), (5, True), (6, True), (7, True), (5, True), (4, True), (3, True)]
test = [(0, False), (2, False), (3, False), (5, True), (4, True), (1, False), (6, True), (3, True)]


def accuracy(threshold, data):
    """Rule: spam if count >= threshold. Return the share of examples the rule gets right."""
    correct = sum((count >= threshold) == is_spam for count, is_spam in data)
    return correct / len(data)


# ---- Way 1: a human writes the rule
human_threshold = 2           # "2 or more suspicious words looks like spam to me"
print(f"方式 1 人写规则：阈值 = {human_threshold}")
print(f"  训练数据准确率 {accuracy(human_threshold, train):.0%}，新数据准确率 {accuracy(human_threshold, test):.0%}\n")

# ---- Way 2: the program LEARNS the rule: try every threshold, keep the one that fits the examples best
print("方式 2 从数据中学：把每个阈值都试一遍")
best_threshold, best_acc = None, -1
for t in range(0, 9):
    acc = accuracy(t, train)
    print(f"  阈值 {t}: 训练数据准确率 {acc:.0%}")
    if acc > best_acc:
        best_threshold, best_acc = t, acc
print(f"\n  学到的规则：阈值 = {best_threshold}")
print(f"  训练数据准确率 {accuracy(best_threshold, train):.0%}，新数据准确率 {accuracy(best_threshold, test):.0%}")

print("""
这就是机器学习：
  - 数据（带答案的例子）       -> train
  - 模型（规则的形状）         -> "count >= 阈值"，只有 1 个参数
  - 训练（找最好的参数）       -> for 循环把阈值都试一遍
  - 评估（在没见过的数据上测） -> test
真实的模型有成千上万到几千亿个参数，不能一个个试，所以用『梯度下降』来找（第 2 章）。""")

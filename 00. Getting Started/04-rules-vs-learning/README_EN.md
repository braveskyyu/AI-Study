<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 00-04 Rules vs Learning: what "machine learning" means

[⬆ Home](../../README_EN.md) | [00. Getting Started](../README_EN.md)

**This is the first lesson of the whole project.** Everything that follows, from linear regression to large language models, is a scaled-up version of this one idea.

**Scenario**: decide whether an email is spam. To keep it simple, look at a single number: how many suspicious words ("free", "you've won", …) the email contains. The rule is "suspicious words ≥ threshold → spam". What should the threshold be?

```
Traditional programming:  a person ──writes the rule──► program ──► result
Machine learning:         data (examples with answers) ──► the program finds the rule ──► apply it to new data
```

## Files

| File | Purpose |
|---|---|
| [main.py](main.py) | Plain Python, no AI libraries. 17 training examples and 8 test examples are written directly in the code |

## Key code

```python
def accuracy(threshold, data):
    correct = sum((count >= threshold) == is_spam for count, is_spam in data)
    return correct / len(data)

# Way 1: a person picks the rule by gut feeling
human_threshold = 2

# Way 2: the program learns it from examples: try every threshold, keep the most accurate on the training data
for t in range(0, 9):
    acc = accuracy(t, train)
    if acc > best_acc:
        best_threshold, best_acc = t, acc
```

## How to run

```powershell
docker compose exec lab python "00. Getting Started/04-rules-vs-learning/main.py"
```

## Output

```
方式 1 人写规则：阈值 = 2
  训练数据准确率 71%，新数据准确率 75%

方式 2 从数据中学：把每个阈值都试一遍
  阈值 0: 训练数据准确率 41%
  阈值 1: 训练数据准确率 53%
  阈值 2: 训练数据准确率 71%
  阈值 3: 训练数据准确率 88%
  阈值 4: 训练数据准确率 94%
  阈值 5: 训练数据准确率 82%
  阈值 6: 训练数据准确率 71%
  阈值 7: 训练数据准确率 65%
  阈值 8: 训练数据准确率 59%

  学到的规则：阈值 = 4
  训练数据准确率 94%，新数据准确率 88%
```

In English: way 1 (a person writes the rule, threshold 2) gets 71% on the training data and 75% on new data. Way 2 tries every threshold, learns threshold 4, and gets 94% on the training data and 88% on new data.

## How to read it: the 5 basic words of machine learning

Mapping these 30 lines onto machine-learning terms:

| Term | In this example | In later chapters |
|---|---|---|
| **Data** (labelled samples) | `train`: each email's suspicious-word count + whether it is spam | 1000 loan records (chapter 1); huge amounts of internet text (LLMs) |
| **Model** | The shape of the rule: `count >= threshold` | A formula, a decision tree, a neural network |
| **Parameters** | The threshold; just 1 | 4 in linear regression; about 1.5 billion in the LLM this project uses |
| **Training** | A `for` loop tries every threshold and keeps the best | Gradient descent ([02-01](../../02.%20Deep%20Learning/01-gradient-descent/README_EN.md)): too many parameters to try one by one, so nudge them step by step in the direction that reduces the error |
| **Evaluation** | Accuracy on the unseen `test` set | Test sets and eval sets ([04-04](../../04.%20RAG/04-rag-evaluation/README_EN.md)) |

Worth noticing:

- The person's guess of 2 isn't crazy, but the data says 4 is clearly better. With more data and more complex rules, gut feeling gets even worse. That is the value of machine learning.
- The learned rule scores 94% on the training data and 88% on new data. **The score on new data is what counts**, because the training data has already been "seen". [02-03 Overfitting](../../02.%20Deep%20Learning/03-overfitting/README_EN.md) shows this gap at its most extreme.
- Large language models have the same structure: the data is huge amounts of text, the model is a giant neural network, the task is "guess the next word", and training keeps adjusting the parameters so the guesses get better.

## Try it

- Add 5 spam emails with 3 suspicious words each to `train`. Does the learned threshold change?
- Add a second feature, "is the sender in my contacts?". What should the rule look like now? Is "try every combination" still practical?

<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 01-02 Classification: predicting yes / no

[⬆ Home](../../README_EN.md) | [01. Machine Learning](../README_EN.md)

**Scenario**: from an applicant's age, income, loan amount, debt ratio, number of late payments in the last 12 months and years employed, predict whether the loan will default. There are only two possible answers (0 / 1), so this is a **classification** problem.

```
loan_default.csv (1000 loans, 22.8% default) ─► 75% train / 25% test ─► logistic regression / decision tree ─► confusion matrix, precision, recall
```

## Files

| File | Purpose |
|---|---|
| [main.py](main.py) | Trains two models and compares them |
| [data/loan_default.csv](data/loan_default.csv) | 1000 rows of synthetic data; the `default` column is the label. [Chapter 2](../../02.%20Deep%20Learning/README_EN.md) uses it too |

## Key code

```python
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)

models = {
    "logistic regression": make_pipeline(StandardScaler(), LogisticRegression()),
    "decision tree":       DecisionTreeClassifier(max_depth=3, random_state=42),
}
```

| Code | Why |
|---|---|
| `stratify=y` | Keeps the same default rate (22.8%) in both train and test sets; otherwise the test set might happen to have very few defaults |
| `StandardScaler()` | Rescales each feature to mean 0, standard deviation 1. Logistic regression is sensitive to feature scale (age is in the tens, debt ratio below 1) |
| `make_pipeline` | Bundles "scale + model" into one object, so `fit` / `predict` always scale first and you can't forget |
| `max_depth=3` | The tree may ask at most 3 levels of questions. Without a limit it grows until it memorises the training set (overfitting) |

## How to evaluate a classifier

The **confusion matrix** splits predictions into 4 cells:

| | Predicted no default | Predicted default |
|---|---|---|
| **Actually no default** | TN, true negative ✅ | FP, false alarm ❌ (good customer rejected) |
| **Actually default** | FN, miss ❌ (bad loan approved) | TP, true positive ✅ |

| Metric | Formula | Question it answers |
|---|---|---|
| Accuracy | (TP+TN) / all | How many did I get right overall? |
| Precision | TP / (TP+FP) | Of the people I said "will default", how many actually did? |
| Recall | TP / (TP+FN) | Of the people who actually defaulted, how many did I catch? |

Which metric matters depends on **which mistake is more expensive**. Approving a bad loan usually costs more than rejecting a good customer, so lending cares more about recall.

## How to run

```powershell
docker compose exec lab python "01. Machine Learning/02-classification/main.py"
```

## Output

```
共 1000 笔贷款，违约 228 笔（22.8%）

== 逻辑回归 LogisticRegression ==
  准确率 accuracy  = 0.844
  精确率 precision = 0.737   (预测会违约的人里，真的违约的比例)
  召回率 recall    = 0.491   (真正违约的人里，被抓出来的比例)
  混淆矩阵：
                 预测不违约  预测违约
    实际不违约       183         10
    实际违约          29         28

== 决策树 DecisionTree(max_depth=3) ==
  准确率 accuracy  = 0.804
  精确率 precision = 0.700
  召回率 recall    = 0.246
  ...

== 决策树学到的规则 ==
|--- late_payments_12m <= 0.50
|   |--- loan_amount_k <= 148.30
...
|--- late_payments_12m >  0.50
|   |--- monthly_income_k <= 7.55
|   |   |--- debt_ratio <= 0.36
|   |   |   |--- class: 0
|   |   |--- debt_ratio >  0.36
|   |   |   |--- class: 1
...

新申请人（负债率 0.6，过去 12 个月逾期 3 次）的违约概率：91.8%
```

(The last line: a new applicant with debt ratio 0.6 and 3 late payments in 12 months has a 91.8% predicted probability of default.)

How to read it:

- 84.4% accuracy sounds good, but **recall is only 49%**: of 57 people who actually defaulted, only 28 were caught. Predicting "no default" for everyone would already give 77% accuracy (193/250). So **accuracy alone is not enough**; the next case pushes this problem to the extreme.
- The decision tree is slightly less accurate, but its rules can be printed for a person to read: "late payment in the last year, monthly income below 7.55k, debt ratio above 0.36 → default". When you must explain decisions to customers or regulators, **interpretability** has value of its own.
- Logistic regression gives a **probability** (91.8%), not just 0/1. With a probability you can decide where to draw the line yourself; see [case 03](../03-imbalanced-fraud/README_EN.md).

## Try it

- Set the decision tree's `max_depth` to `None` (no limit). What happens to the accuracy on the training set and on the test set?
- Remove `StandardScaler()` and run logistic regression again. Does the result change?

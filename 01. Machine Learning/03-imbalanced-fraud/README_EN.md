<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 01-03 Imbalanced Data: the 99%-accuracy trap

[⬆ Home](../../README_EN.md) | [01. Machine Learning](../README_EN.md)

**Scenario**: detect credit-card fraud. Out of 5000 transactions only 78 are fraud (1.56%). Problems with very few positive examples are common: fraud, equipment failure, rare diseases, spam reviews.

```
card_txn.csv (5000 txns, 1.56% fraud) ─► feature engineering (log amount, is-night) ─► compare 4 approaches
```

## Files

| File | Purpose |
|---|---|
| [main.py](main.py) | Compares 4 approaches |
| [data/card_txn.csv](data/card_txn.csv) | `amount`, `hour`, `is_foreign`, `txn_count_1h` (transactions in the last hour), `merchant_risk`; label `is_fraud` |

## Key code

```python
# Feature engineering: turn raw data into something easier to learn
df["log_amount"] = np.log1p(df["amount"])                          # amounts vary hugely: take the log
df["is_night"] = df["hour"].isin([0, 1, 2, 3, 4, 23]).astype(int)  # hours 23 and 0 are close in time but 23 apart as numbers

# A: learn nothing, always say "not fraud"
DummyClassifier(strategy="most_frequent")
# C: during training, make "missing a fraud" cost more (auto-computed from class ratio, about 65x)
LogisticRegression(class_weight="balanced")
# D: same model, just move the decision line: alert when probability >= t
(plain.predict_proba(X_test)[:, 1] >= t)
```

## How to run

```powershell
docker compose exec lab python "01. Machine Learning/03-imbalanced-fraud/main.py"
```

## Output

```
共 5000 笔交易，欺诈 78 笔（1.56%）
测试集 1500 笔，其中欺诈 23 笔

A 永远说『不是欺诈』          accuracy=0.985  recall=0.00  precision=0.00  抓到 0/23 笔欺诈，共报警 0 次
B 普通逻辑回归                accuracy=0.997  recall=0.87  precision=0.95  抓到 20/23 笔欺诈，共报警 21 次
C class_weight='balanced'     accuracy=0.987  recall=1.00  precision=0.53  抓到 23/23 笔欺诈，共报警 43 次

== 同一个模型 B，调整阈值 ==
D 阈值 0.5                    accuracy=0.997  recall=0.87  precision=0.95  抓到 20/23 笔欺诈，共报警 21 次
D 阈值 0.3                    accuracy=0.999  recall=0.96  precision=0.96  抓到 22/23 笔欺诈，共报警 23 次
D 阈值 0.1                    accuracy=0.995  recall=1.00  precision=0.74  抓到 23/23 笔欺诈，共报警 31 次
D 阈值 0.05                   accuracy=0.992  recall=1.00  precision=0.66  抓到 23/23 笔欺诈，共报警 35 次
```

(A = always say "not fraud"; B = plain logistic regression; D = model B with threshold 0.5 / 0.3 / 0.1 / 0.05. "抓到 x/23 笔欺诈，共报警 y 次" = caught x of 23 frauds with y alerts in total.)

## How to read it

1. **A is a "model" that learned nothing, yet it has 98.5% accuracy** and catches zero fraud. On imbalanced data accuracy is almost meaningless; look at recall and precision.
2. **C has lower accuracy than B but catches all 23 frauds**, at the cost of 22 more false alarms. Lower accuracy is actually good here, because the business goal is catching fraud, not "being right most often".
3. **D: the same model, only the threshold moves**, and you slide between "misses" and "false alarms". The lower the threshold, the more you catch and the more false alarms you get. Which threshold to pick is a **business decision**: which costs more, a false alarm (a call to the customer, a worse experience) or a miss (the lost amount)?

| Approach | What changes | When to use |
|---|---|---|
| `class_weight="balanced"` | Training: errors on the minority class are penalised more | You want the model itself to care more about the minority class |
| Moving the threshold | The decision line after training | Most flexible: no retraining, can be adjusted to business needs after going live |
| Over/under-sampling (SMOTE etc.) | The training data itself | Good to know about; library `imbalanced-learn` |

> The fraud signals in this synthetic data are fairly obvious, so plain logistic regression already does well. Real data is much harder, but "accuracy alone will fool you" and "the threshold is a business decision" stay true.

## Try it

- If each false alarm costs 5 to check manually and each missed fraud loses 2000 on average, which threshold above has the lowest total cost?

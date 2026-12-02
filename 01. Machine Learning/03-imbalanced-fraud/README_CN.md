<p align="right"><b>中文</b> | <a href="README.md">English</a></p>

# 01-03 Imbalanced Data：99% 准确率的陷阱

[⬆ 返回首页](../../README_CN.md) | [01. Machine Learning](../README_CN.md)

**场景**：识别信用卡盗刷。5000 笔交易里只有 78 笔是欺诈（1.56%）。正例极少的问题很常见：欺诈、设备故障、罕见病诊断、垃圾评论。

```
card_txn.csv（5000 笔，欺诈 1.56%）─► 特征工程（log 金额、是否深夜）─► 4 种做法对比
```

## 文件说明

| 文件 | 作用 |
|---|---|
| [main.py](main.py) | 4 种做法的对比 |
| [data/card_txn.csv](data/card_txn.csv) | `amount`、`hour`、`is_foreign`、`txn_count_1h`（1 小时内交易次数）、`merchant_risk`，标签 `is_fraud` |

## 关键代码

```python
# 特征工程：把原始数据变成更好学的形式
df["log_amount"] = np.log1p(df["amount"])                        # 金额差距太大，取对数
df["is_night"] = df["hour"].isin([0, 1, 2, 3, 4, 23]).astype(int)  # 小时 23 和 0 很近，但数字上差 23

# A: 什么都不学，永远说“不是欺诈”
DummyClassifier(strategy="most_frequent")
# C: 训练时让“漏掉一笔欺诈”的惩罚变大（按类别比例自动算，约 65 倍）
LogisticRegression(class_weight="balanced")
# D: 模型不变，只改判定线：概率 >= t 就报警
(plain.predict_proba(X_test)[:, 1] >= t)
```

## 运行步骤

```powershell
docker compose exec lab python "01. Machine Learning/03-imbalanced-fraud/main.py"
```

## 运行结果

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

## 怎么读

1. **A 是一个什么都没学的“模型”，准确率却有 98.5%**，一笔欺诈都没抓到。不平衡数据上，准确率几乎没有意义，要看 recall 和 precision。
2. **C 的 accuracy 比 B 还低，但抓到了全部 23 笔**，代价是多了 22 次误报。准确率下降反而是好事，因为业务目标是抓欺诈，不是“判对得多”。
3. **D：同一个模型，只是移动阈值**，就能在“漏报”和“误报”之间滑动。阈值越低，抓得越全，误报越多。选哪个阈值是**业务决定**：一次误报的成本（打电话确认、客户体验）和一次漏报的成本（损失金额）哪个更大。

| 做法 | 改了什么 | 什么时候用 |
|---|---|---|
| `class_weight="balanced"` | 训练过程：少数类的错误惩罚更重 | 想让模型本身更重视少数类 |
| 调阈值 | 训练后的判定线 | 最灵活，不用重新训练，上线后也能按业务调整 |
| 过采样 / 欠采样（SMOTE 等） | 训练数据本身 | 了解即可，可选库 `imbalanced-learn` |

> 这份模拟数据里欺诈特征比较明显，所以普通逻辑回归已经表现不错。真实数据要难得多，但“只看准确率会被骗”“阈值是业务决定”这两点不会变。

## 想一想

- 如果每次误报的人工核查成本是 5 元，每次漏报平均损失 2000 元，上面哪个阈值的总成本最低？

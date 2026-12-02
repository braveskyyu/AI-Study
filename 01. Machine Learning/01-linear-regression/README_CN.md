<p align="right"><b>中文</b> | <a href="README.md">English</a></p>

# 01-01 Linear Regression：预测一个数字

[⬆ 返回首页](../../README_CN.md) | [01. Machine Learning](../README_CN.md)

**场景**：根据一个人的月收入、工作年限和现有负债，预测银行会给他多少信用额度。目标是一个**连续的数字**，这类问题叫**回归**。

```
credit_limit.csv（200 人）─► 80% 训练 / 20% 测试 ─► LinearRegression ─► 学到公式 ─► 预测新客户
```

## 文件说明

| 文件 | 作用 |
|---|---|
| [main.py](main.py) | 完整代码，约 40 行 |
| [data/credit_limit.csv](data/credit_limit.csv) | 200 行模拟数据：`monthly_income_k`、`years_employed`、`existing_debt_k` → `credit_limit_k`（单位：千） |

## 关键代码

```python
X = df[["monthly_income_k", "years_employed", "existing_debt_k"]]   # 特征（输入）
y = df["credit_limit_k"]                                             # 标签（要预测的答案）

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)          # 训练
pred = model.predict(X_test)         # 预测
```

几乎所有 scikit-learn 模型都是这个形状：**`fit` 训练、`predict` 预测**。换一个模型只需要换 `LinearRegression()` 这一行。

## 几个核心概念

| 概念 | 意思 |
|---|---|
| 特征 feature（X） | 模型的输入，表格里的列 |
| 标签 label（y） | 正确答案。有标签的学习叫**监督学习** |
| 训练集 / 测试集 | 用训练集学习，用**模型从没见过的**测试集打分。只在训练集上打分等于让学生考做过的原题 |
| 权重 weight / 截距 bias | 线性回归学的就是 `y = w1·x1 + w2·x2 + w3·x3 + b` 里的 w 和 b |
| MAE | 平均绝对误差：预测平均差多少，单位和 y 一样，最直观 |
| R² | 模型解释了 y 的多少变化。1 = 完美，0 = 和直接猜平均值一样 |

## 运行步骤

```powershell
docker compose exec lab python "01. Machine Learning/01-linear-regression/main.py"
```

## 运行结果

```
== 模型学到的公式 ==
  monthly_income_k   权重 +3.002
  years_employed     权重 +0.415
  existing_debt_k    权重 -0.203
  bias (截距)               +4.731

== 在测试集上的表现 ==
  MAE (平均绝对误差) = 1.92 千新币
  R²  (解释了多少变化，1 最好) = 0.983

== 新客户：月收入 8k、工作 5 年、负债 10k ==
  预测额度 = 28.8 千新币
```

对照 [tools/generate_data.py](../../tools/generate_data.py)，数据是按 `3.0×收入 + 0.4×年限 − 0.2×负债 + 5 + 噪声` 生成的。模型**只看了数据**，学到的权重 3.002 / 0.415 / −0.203 / 4.731 和真实值几乎一样。这就是“从数据中学习规律”。

权重还有**可解释性**：月收入每多 1k，额度多约 3k；负债每多 1k，额度少约 0.2k。

## 想一想

- 真实世界里关系往往不是直线（比如收入很高后额度封顶）。线性回归会怎样？可以试试把模型换成 `from sklearn.ensemble import RandomForestRegressor`。
- 把 `test_size` 改成 0.9（只用 20 行训练），MAE 和权重会变成什么样？

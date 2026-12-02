<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 01-01 Linear Regression: predicting a number

[⬆ Home](../../README_EN.md) | [01. Machine Learning](../README_EN.md)

**Scenario**: predict how much credit limit a bank will give someone, based on their monthly income, years employed and existing debt. The target is a **continuous number**, so this kind of problem is called **regression**.

```
credit_limit.csv (200 people) ─► 80% train / 20% test ─► LinearRegression ─► learned formula ─► predict a new customer
```

## Files

| File | Purpose |
|---|---|
| [main.py](main.py) | The full code, about 40 lines |
| [data/credit_limit.csv](data/credit_limit.csv) | 200 rows of synthetic data: `monthly_income_k`, `years_employed`, `existing_debt_k` → `credit_limit_k` (in thousands) |

## Key code

```python
X = df[["monthly_income_k", "years_employed", "existing_debt_k"]]   # features (inputs)
y = df["credit_limit_k"]                                             # label (the answer to predict)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = LinearRegression()
model.fit(X_train, y_train)          # train
pred = model.predict(X_test)         # predict
```

Almost every scikit-learn model has this shape: **`fit` to train, `predict` to predict**. Swapping models means changing only the `LinearRegression()` line.

## Core concepts

| Concept | Meaning |
|---|---|
| Feature (X) | The model's input; a column in the table |
| Label (y) | The correct answer. Learning with labels is **supervised learning** |
| Train / test set | Learn on the training set, score on the test set the model **has never seen**. Scoring on the training set is like testing a student on questions they already practised |
| Weight / bias | Linear regression learns the w's and b in `y = w1·x1 + w2·x2 + w3·x3 + b` |
| MAE | Mean absolute error: how far off the predictions are on average, in the same unit as y. The most intuitive metric |
| R² | How much of the variation in y the model explains. 1 = perfect, 0 = no better than always guessing the mean |

## How to run

```powershell
docker compose exec lab python "01. Machine Learning/01-linear-regression/main.py"
```

## Output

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

(The learned formula: weight per feature; test-set MAE = 1.92 thousand SGD, R² = 0.983; a new customer with 8k monthly income, 5 years employed and 10k debt is predicted a 28.8k limit.)

Looking at [tools/generate_data.py](../../tools/generate_data.py), the data was generated as `3.0 × income + 0.4 × years − 0.2 × debt + 5 + noise`. The model **only saw the data**, yet the weights it learned (3.002 / 0.415 / −0.203 / 4.731) are almost exactly the true values. That is "learning a pattern from data".

The weights are also **interpretable**: every extra 1k of monthly income adds about 3k of limit; every extra 1k of debt removes about 0.2k.

## Try it

- Real-world relationships are often not straight lines (e.g. the limit caps out at high incomes). What happens to linear regression then? Try swapping the model for `from sklearn.ensemble import RandomForestRegressor`.
- Change `test_size` to 0.9 (train on only 20 rows). What happens to the MAE and the weights?

<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 00-03 pandas: working with tables in code

[⬆ Home](../../README_EN.md) | [00. Getting Started](../README_EN.md)

**Why learn it**: most machine-learning data is tabular (CSV files, database tables). Before training any model, **look at the data**: how many rows, the range of each column, missing values, whether the labels are balanced. pandas is Excel / SQL for Python.

The data is the 1000 loan records from [chapter 1](../../01.%20Machine%20Learning/02-classification/README_EN.md); `default` = 1 means the loan defaulted.

## Files

| File | Purpose |
|---|---|
| [main.py](main.py) | 7 common operations |

## pandas vs SQL

| What you want | SQL | pandas |
|---|---|---|
| Read a table | `SELECT * FROM t` | `df = pd.read_csv("t.csv")` |
| First few rows | `... LIMIT 5` | `df.head()` |
| Select + filter | `SELECT age, debt_ratio FROM t WHERE debt_ratio > 0.7` | `df.loc[df["debt_ratio"] > 0.7, ["age", "debt_ratio"]]` |
| Computed column | `SELECT loan / income AS ratio` | `df["ratio"] = df["loan"] / df["income"]` |
| Group and aggregate | `SELECT k, COUNT(*), AVG(v) FROM t GROUP BY k` | `df.groupby("k")["v"].agg(["count", "mean"])` |
| Count values | `SELECT v, COUNT(*) GROUP BY v` | `df["v"].value_counts()` |
| Nulls | `WHERE x IS NULL` / `COALESCE` | `df["x"].isna()` / `df["x"].fillna(...)` |

A table is a **DataFrame**; one column is a **Series**.

## How to run

```powershell
docker compose exec lab python "00. Getting Started/03-pandas/main.py"
```

## Output (excerpt)

```
1. 大小: (1000, 7) (行, 列)

2. describe():
           age  monthly_income_k  loan_amount_k  debt_ratio  late_payments_12m  years_employed  default
count  1000.00           1000.00        1000.00     1000.00            1000.00         1000.00  1000.00
mean     42.63             11.26          76.13        0.40               0.82           14.26     0.23
min      21.00              2.00           5.20        0.00               0.00            0.00     0.00
max      64.00             20.00         149.90        0.80               5.00           29.00     1.00

3. 负债率 > 0.7 的有 134 人

5. 按过去 12 个月逾期次数分组，看违约率：
                    人数   违约率
late_payments_12m
0                  437  0.11
1                  370  0.25
2                  141  0.43
3                   42  0.48
4                    8  0.88
5                    2  1.00

6. 标签分布: {0: 772, 1: 228}
7. 缺失值个数: 2 -> 用中位数填补: 11.3
```

(人数 = count, 违约率 = default rate, 标签分布 = label distribution, 缺失值个数 = number of missing values.)

## How to read it: the data tells you a lot before any model is trained

- **Step 2 `describe()`**: the range of every column at a glance. Age 21–64, debt ratio 0–0.8: the columns are on very different scales, which is why the later cases "scale" the features ([01-02](../../01.%20Machine%20Learning/02-classification/README_EN.md)). The mean of `default` is 0.23 = a 23% default rate.
- **Step 5**: people with 0 late payments default 11% of the time; with 2 late payments it is already 43%. "Late payments" is clearly a useful feature. This step is called **exploratory data analysis (EDA)**, and it often pays off more than trying another model.
- But only 2 people had 5 late payments, so that 100% default rate is not reliable. **Don't trust conclusions from groups with very few samples.**
- **Step 6**: 772 vs 228, the labels are somewhat imbalanced. At 990 vs 10 you would need the methods from [01-03](../../01.%20Machine%20Learning/03-imbalanced-fraud/README_EN.md).

## Try it

- Group by age band (20–29, 30–39, …) and look at the default rate. Hint: `df["age_group"] = df["age"] // 10 * 10`.

<p align="right"><b>中文</b> | <a href="README.md">English</a></p>

# 00-03 pandas：用代码处理表格

[⬆ 返回首页](../../README_CN.md) | [00. Getting Started](../README_CN.md)

**为什么要学**：机器学习的数据大多是表格（CSV、数据库表）。训练任何模型之前，都要先**看数据**：有多少行、每列是什么范围、有没有缺失、标签是否均衡。pandas 就是 Python 里的 Excel / SQL。

用的数据是[第 1 章](../../01.%20Machine%20Learning/02-classification/README_CN.md)的 1000 笔贷款记录，`default` = 1 表示违约。

## 文件说明

| 文件 | 作用 |
|---|---|
| [main.py](main.py) | 7 个常用操作 |

## 和 SQL 的对照

| 想做的事 | SQL | pandas |
|---|---|---|
| 读表 | `SELECT * FROM t` | `df = pd.read_csv("t.csv")` |
| 看前几行 | `... LIMIT 5` | `df.head()` |
| 选列 + 过滤 | `SELECT age, debt_ratio FROM t WHERE debt_ratio > 0.7` | `df.loc[df["debt_ratio"] > 0.7, ["age", "debt_ratio"]]` |
| 新增计算列 | `SELECT loan / income AS ratio` | `df["ratio"] = df["loan"] / df["income"]` |
| 分组汇总 | `SELECT k, COUNT(*), AVG(v) FROM t GROUP BY k` | `df.groupby("k")["v"].agg(["count", "mean"])` |
| 计数 | `SELECT v, COUNT(*) GROUP BY v` | `df["v"].value_counts()` |
| 空值 | `WHERE x IS NULL` / `COALESCE` | `df["x"].isna()` / `df["x"].fillna(...)` |

一张表叫 **DataFrame**，其中一列叫 **Series**。

## 运行步骤

```powershell
docker compose exec lab python "00. Getting Started/03-pandas/main.py"
```

## 运行结果（节选）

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

## 怎么读：训练模型前，数据已经告诉了你很多

- **第 2 步 `describe()`**：一眼看出每列的范围。年龄 21~64，负债率 0~0.8，各列数值大小差很多，所以后面训练时要做“缩放”（[01-02](../../01.%20Machine%20Learning/02-classification/README_CN.md)）。`default` 的平均值 0.23 = 违约率 23%。
- **第 5 步**：逾期 0 次的人违约率 11%，逾期 2 次就到了 43%。“逾期次数”显然是很有用的特征。这一步叫**探索性数据分析（EDA）**，经常比换模型更有收获。
- 但逾期 5 次的只有 2 个人，违约率 100% 不可靠。**样本太少的分组，结论不能当真。**
- **第 6 步**：772 vs 228，标签不太均衡。如果是 990 vs 10，就要用 [01-03](../../01.%20Machine%20Learning/03-imbalanced-fraud/README_CN.md) 的方法。

## 想一想

- 按年龄段（20~29、30~39……）分组看违约率。提示：`df["age_group"] = df["age"] // 10 * 10`。

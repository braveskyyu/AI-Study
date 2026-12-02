"""00-03 pandas: tables in Python (think: SQL / Excel in code). Look at data BEFORE training anything.

Run:  docker compose exec lab python "00. Getting Started/03-pandas/main.py"
"""
from pathlib import Path

import pandas as pd

pd.set_option("display.width", 160)
pd.set_option("display.max_columns", None)
DATA = Path(__file__).parent.parent.parent / "01. Machine Learning/02-classification/data/loan_default.csv"

# ---- 1. Read a CSV into a DataFrame (a table)
df = pd.read_csv(DATA)
print("1. 大小:", df.shape, "(行, 列)")
print(df.head(3), "\n")

# ---- 2. Summary statistics of every column: the first thing to look at
print("2. describe():")
print(df.describe().round(2), "\n")

# ---- 3. Select columns / filter rows     SQL: SELECT age, debt_ratio FROM df WHERE debt_ratio > 0.7
risky = df.loc[df["debt_ratio"] > 0.7, ["age", "debt_ratio", "default"]]
print(f"3. 负债率 > 0.7 的有 {len(risky)} 人，前 3 个：")
print(risky.head(3), "\n")

# ---- 4. New column computed from others
df["loan_to_income"] = (df["loan_amount_k"] / df["monthly_income_k"]).round(1)
print("4. 新列 loan_to_income:", df["loan_to_income"].head(5).tolist(), "\n")

# ---- 5. Group and aggregate     SQL: SELECT late_payments_12m, COUNT(*), AVG(default) ... GROUP BY
print("5. 按过去 12 个月逾期次数分组，看违约率：")
print(df.groupby("late_payments_12m")["default"].agg(人数="count", 违约率="mean").round(2), "\n")

# ---- 6. Count values
print("6. 标签分布:", df["default"].value_counts().to_dict())

# ---- 7. Missing values: real data always has some
df.loc[[0, 5], "monthly_income_k"] = None
print("7. 缺失值个数:", df.isna().sum()["monthly_income_k"],
      "-> 用中位数填补:", df["monthly_income_k"].fillna(df["monthly_income_k"].median()).iloc[0])

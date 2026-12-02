"""01-01 Linear regression: predict a customer's credit limit from income, years employed and debt.

Run:  docker compose exec lab python "01. Machine Learning/01-linear-regression/main.py"
"""
from pathlib import Path

import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

HERE = Path(__file__).parent

# 1. Load data: each row is one customer. X = features (inputs), y = label (what we want to predict)
df = pd.read_csv(HERE / "data/credit_limit.csv")
print("== 数据前 5 行 ==")
print(df.head(), "\n")

X = df[["monthly_income_k", "years_employed", "existing_debt_k"]]
y = df["credit_limit_k"]

# 2. Split: train on 80 %, keep 20 % the model never sees, to test it honestly
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(f"训练集 {len(X_train)} 行，测试集 {len(X_test)} 行\n")

# 3. Train ("fit"): find the weights w and bias b in  y = w1*x1 + w2*x2 + w3*x3 + b
model = LinearRegression()
model.fit(X_train, y_train)

print("== 模型学到的公式 ==")
for name, w in zip(X.columns, model.coef_):
    print(f"  {name:<18} 权重 {w:+.3f}")
print(f"  {'bias (截距)':<18}      {model.intercept_:+.3f}\n")

# 4. Evaluate on the test set
pred = model.predict(X_test)
print("== 在测试集上的表现 ==")
print(f"  MAE (平均绝对误差) = {mean_absolute_error(y_test, pred):.2f} 千新币")
print(f"  R²  (解释了多少变化，1 最好) = {r2_score(y_test, pred):.3f}\n")

# 5. Use the model on a new customer
new = pd.DataFrame([{"monthly_income_k": 8.0, "years_employed": 5, "existing_debt_k": 10.0}])
print("== 新客户：月收入 8k、工作 5 年、负债 10k ==")
print(f"  预测额度 = {model.predict(new)[0]:.1f} 千新币")

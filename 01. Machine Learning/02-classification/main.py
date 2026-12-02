"""01-02 Classification: predict whether a personal loan will default. Logistic regression vs decision tree.

Run:  docker compose exec lab python "01. Machine Learning/02-classification/main.py"
"""
from pathlib import Path

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier, export_text

HERE = Path(__file__).parent

df = pd.read_csv(HERE / "data/loan_default.csv")
print(f"共 {len(df)} 笔贷款，违约 {df['default'].sum()} 笔（{df['default'].mean():.1%}）\n")

features = ["age", "monthly_income_k", "loan_amount_k", "debt_ratio", "late_payments_12m", "years_employed"]
X, y = df[features], df["default"]
# stratify=y keeps the same default rate in train and test
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)

models = {
    # Features have very different scales (age ~40, debt_ratio ~0.3), so scale them first
    "逻辑回归 LogisticRegression": make_pipeline(StandardScaler(), LogisticRegression()),
    "决策树 DecisionTree(max_depth=3)": DecisionTreeClassifier(max_depth=3, random_state=42),
}

for name, model in models.items():
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    tn, fp, fn, tp = confusion_matrix(y_test, pred).ravel()
    print(f"== {name} ==")
    print(f"  准确率 accuracy  = {accuracy_score(y_test, pred):.3f}")
    print(f"  精确率 precision = {precision_score(y_test, pred):.3f}   (预测会违约的人里，真的违约的比例)")
    print(f"  召回率 recall    = {recall_score(y_test, pred):.3f}   (真正违约的人里，被抓出来的比例)")
    print("  混淆矩阵：")
    print(f"                 预测不违约  预测违约")
    print(f"    实际不违约     {tn:>5}      {fp:>5}")
    print(f"    实际违约       {fn:>5}      {tp:>5}\n")

# A decision tree can be printed as rules - easy to explain to a credit officer
print("== 决策树学到的规则 ==")
print(export_text(models["决策树 DecisionTree(max_depth=3)"], feature_names=features))

# Logistic regression gives a probability, not just yes/no
applicant = pd.DataFrame([{"age": 35, "monthly_income_k": 6.0, "loan_amount_k": 80.0,
                           "debt_ratio": 0.6, "late_payments_12m": 3, "years_employed": 4}])
p = models["逻辑回归 LogisticRegression"].predict_proba(applicant)[0, 1]
print(f"新申请人（负债率 0.6，过去 12 个月逾期 3 次）的违约概率：{p:.1%}")

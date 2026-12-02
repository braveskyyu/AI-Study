"""01-03 Imbalanced data: card fraud is ~1.5 % of transactions. Why accuracy lies, and how to fix it.

Run:  docker compose exec lab python "01. Machine Learning/03-imbalanced-fraud/main.py"
"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

HERE = Path(__file__).parent

df = pd.read_csv(HERE / "data/card_txn.csv")
df["log_amount"] = np.log1p(df["amount"])          # amounts are skewed; log makes them easier to learn
df["is_night"] = df["hour"].isin([0, 1, 2, 3, 4, 23]).astype(int)
print(f"共 {len(df)} 笔交易，欺诈 {df['is_fraud'].sum()} 笔（{df['is_fraud'].mean():.2%}）\n")

features = ["log_amount", "is_night", "is_foreign", "txn_count_1h", "merchant_risk"]
X, y = df[features], df["is_fraud"]
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42, stratify=y)
print(f"测试集 {len(y_test)} 笔，其中欺诈 {y_test.sum()} 笔\n")


def report(name, pred):
    caught = int(((pred == 1) & (y_test == 1)).sum())
    alerts = int(pred.sum())
    print(f"{name:<34} accuracy={accuracy_score(y_test, pred):.3f}  "
          f"recall={recall_score(y_test, pred, zero_division=0):.2f}  "
          f"precision={precision_score(y_test, pred, zero_division=0):.2f}  "
          f"抓到 {caught}/{int(y_test.sum())} 笔欺诈，共报警 {alerts} 次")


# A: a "model" that always says "not fraud"
dummy = DummyClassifier(strategy="most_frequent").fit(X_train, y_train)
report("A 永远说『不是欺诈』", dummy.predict(X_test))

# B: plain logistic regression
plain = make_pipeline(StandardScaler(), LogisticRegression()).fit(X_train, y_train)
report("B 普通逻辑回归", plain.predict(X_test))

# C: class_weight="balanced" - a missed fraud costs ~65x more than a false alarm during training
balanced = make_pipeline(StandardScaler(), LogisticRegression(class_weight="balanced")).fit(X_train, y_train)
report("C class_weight='balanced'", balanced.predict(X_test))

# D: keep model B but move the decision threshold (default is 0.5)
proba = plain.predict_proba(X_test)[:, 1]
print("\n== 同一个模型 B，调整阈值 ==")
for t in [0.5, 0.3, 0.1, 0.05]:
    report(f"D 阈值 {t}", (proba >= t).astype(int))

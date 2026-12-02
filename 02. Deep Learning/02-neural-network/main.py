"""02-02 Neural network: a small multi-layer perceptron (MLP) for the 01-02 loan default data.

Run:  docker compose exec lab python "02. Deep Learning/02-neural-network/main.py"
"""
from pathlib import Path

import pandas as pd
import torch
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from torch import nn

torch.manual_seed(42)
DATA = Path(__file__).parent.parent.parent / "01. Machine Learning/02-classification/data/loan_default.csv"
df = pd.read_csv(DATA)
features = ["age", "monthly_income_k", "loan_amount_k", "debt_ratio", "late_payments_12m", "years_employed"]
X_train, X_test, y_train, y_test = train_test_split(
    df[features], df["default"], test_size=0.25, random_state=42, stratify=df["default"])

scaler = StandardScaler().fit(X_train)                       # fit on train only
Xtr = torch.tensor(scaler.transform(X_train), dtype=torch.float32)
Xte = torch.tensor(scaler.transform(X_test), dtype=torch.float32)
ytr = torch.tensor(y_train.to_numpy(), dtype=torch.float32).unsqueeze(1)

# 6 inputs -> 16 hidden -> 8 hidden -> 1 output (a score; sigmoid turns it into a probability)
model = nn.Sequential(
    nn.Linear(6, 16), nn.ReLU(),
    nn.Linear(16, 8), nn.ReLU(),
    nn.Linear(8, 1),
)
print(model)
print(f"参数总数：{sum(p.numel() for p in model.parameters())}\n")

loss_fn = nn.BCEWithLogitsLoss()                             # binary cross-entropy for yes/no labels
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)    # Adam: the default optimizer in practice

for epoch in range(1, 201):                                  # epoch = one pass over the training data
    optimizer.zero_grad()
    loss = loss_fn(model(Xtr), ytr)
    loss.backward()
    optimizer.step()
    if epoch in (1, 20, 50, 100, 200):
        print(f"  epoch {epoch:>3}  train loss = {loss.item():.4f}")

model.eval()
with torch.no_grad():
    nn_pred = (torch.sigmoid(model(Xte)) >= 0.5).int().squeeze().numpy()

lr_pred = LogisticRegression().fit(scaler.transform(X_train), y_train).predict(scaler.transform(X_test))

print("\n== 测试集对比 ==")
print(f"  逻辑回归   accuracy={accuracy_score(y_test, lr_pred):.3f}  recall={recall_score(y_test, lr_pred):.3f}")
print(f"  神经网络   accuracy={accuracy_score(y_test, nn_pred):.3f}  recall={recall_score(y_test, nn_pred):.3f}")

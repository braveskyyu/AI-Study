"""02-03 Overfitting: a big network on little data memorises the training set. Then: how to stop it.

Run:  docker compose exec lab python "02. Deep Learning/03-overfitting/main.py"
"""
from pathlib import Path

import pandas as pd
import torch
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from torch import nn

DATA = Path(__file__).parent.parent.parent / "01. Machine Learning/02-classification/data/loan_default.csv"
df = pd.read_csv(DATA)
features = ["age", "monthly_income_k", "loan_amount_k", "debt_ratio", "late_payments_12m", "years_employed"]

# Only 150 rows for training (small data makes overfitting easy to see); 400 rows for validation
train, rest = train_test_split(df, train_size=150, random_state=1, stratify=df["default"])
val = rest.sample(400, random_state=1)
scaler = StandardScaler().fit(train[features])


def tensors(d):
    return (torch.tensor(scaler.transform(d[features]), dtype=torch.float32),
            torch.tensor(d["default"].to_numpy(), dtype=torch.float32).unsqueeze(1))


Xtr, ytr = tensors(train)
Xva, yva = tensors(val)
loss_fn = nn.BCEWithLogitsLoss()


def accuracy(model, X, y):
    with torch.no_grad():
        return ((model(X) > 0).float() == y).float().mean().item()


def run(title, dropout=0.0, weight_decay=0.0, early_stopping=False):
    torch.manual_seed(0)
    model = nn.Sequential(nn.Linear(6, 256), nn.ReLU(), nn.Dropout(dropout),
                          nn.Linear(256, 256), nn.ReLU(), nn.Dropout(dropout),
                          nn.Linear(256, 1))
    opt = torch.optim.Adam(model.parameters(), lr=0.003, weight_decay=weight_decay)
    best_val, best_state, best_epoch, patience = float("inf"), None, 0, 0
    print(f"== {title} ==")
    print("  epoch  train_loss  val_loss  train_acc  val_acc")
    for epoch in range(1, 1001):
        model.train()
        opt.zero_grad()
        loss = loss_fn(model(Xtr), ytr)
        loss.backward()
        opt.step()
        model.eval()
        with torch.no_grad():
            val_loss = loss_fn(model(Xva), yva).item()
        if epoch in (1, 50, 100, 200, 500, 1000):
            print(f"  {epoch:>5}  {loss.item():>10.3f}  {val_loss:>8.3f}  "
                  f"{accuracy(model, Xtr, ytr):>9.3f}  {accuracy(model, Xva, yva):>7.3f}")
        if early_stopping:
            if val_loss < best_val:
                best_val, best_epoch, patience = val_loss, epoch, 0
                best_state = {k: v.clone() for k, v in model.state_dict().items()}
            else:
                patience += 1
                if patience >= 30:       # val loss has not improved for 30 epochs: stop
                    print(f"  -> epoch {epoch} 提前停止，回到验证集最好的 epoch {best_epoch}")
                    model.load_state_dict(best_state)
                    break
    model.eval()
    print(f"  最终：train_acc={accuracy(model, Xtr, ytr):.3f}  val_acc={accuracy(model, Xva, yva):.3f}\n")


run("A 大网络 + 小数据，训练 1000 轮")
run("B 加 Dropout(0.3) + weight_decay(1e-3) + early stopping",
    dropout=0.3, weight_decay=1e-3, early_stopping=True)

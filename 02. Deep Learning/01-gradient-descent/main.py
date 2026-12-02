"""02-01 Gradient descent: how a model "learns". First by hand with numpy, then with PyTorch autograd.

Task: learn  credit_limit = w * monthly_income + b  from the 01-01 data.
Run:  docker compose exec lab python "02. Deep Learning/01-gradient-descent/main.py"
"""
from pathlib import Path

import numpy as np
import pandas as pd
import torch

DATA = Path(__file__).parent.parent.parent / "01. Machine Learning/01-linear-regression/data/credit_limit.csv"
df = pd.read_csv(DATA)
x = df["monthly_income_k"].to_numpy(dtype=np.float32)
y = df["credit_limit_k"].to_numpy(dtype=np.float32)

# ---------------------------------------------------------------- Part 1: by hand
print("== 第 1 部分：手写梯度下降（numpy）==")
w, b = 0.0, 0.0          # start from a bad guess
lr = 0.005               # learning rate: how big each step is
for step in range(1, 2001):
    pred = w * x + b
    error = pred - y
    loss = (error ** 2).mean()                 # MSE: mean squared error
    # derivatives of the loss w.r.t. w and b (the "gradient"): which direction makes the loss bigger
    grad_w = 2 * (error * x).mean()
    grad_b = 2 * error.mean()
    # step the OPPOSITE way of the gradient
    w -= lr * grad_w
    b -= lr * grad_b
    if step in (1, 10, 100, 500, 1000, 2000):
        print(f"  step {step:>4}  loss={loss:8.2f}  w={w:.3f}  b={b:.3f}")

# ---------------------------------------------------------------- Part 2: PyTorch
print("\n== 第 2 部分：同样的事，用 PyTorch 自动求导 ==")
torch.manual_seed(0)
X_t = torch.tensor(x).unsqueeze(1)             # shape (200, 1)
Y_t = torch.tensor(y).unsqueeze(1)

model = torch.nn.Linear(1, 1)                  # holds w and b
optimizer = torch.optim.SGD(model.parameters(), lr=0.005)
loss_fn = torch.nn.MSELoss()

for step in range(1, 2001):
    optimizer.zero_grad()                      # clear the gradients from the previous step
    loss = loss_fn(model(X_t), Y_t)            # forward pass
    loss.backward()                            # backward pass: PyTorch computes all gradients for us
    optimizer.step()                           # w -= lr * grad, for every parameter
    if step in (1, 10, 100, 500, 1000, 2000):
        print(f"  step {step:>4}  loss={loss.item():8.2f}  "
              f"w={model.weight.item():.3f}  b={model.bias.item():.3f}")

print("\n这 4 行（zero_grad → forward → backward → step）就是所有深度学习训练循环的骨架，"
      "包括训练大语言模型。")

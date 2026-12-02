<p align="right"><b>中文</b> | <a href="README.md">English</a></p>

# 02-01 Gradient Descent：模型是怎么“学”的

[⬆ 返回首页](../../README_CN.md) | [02. Deep Learning](../README_CN.md)

**场景**：还是 [01-01](../../01.%20Machine%20Learning/01-linear-regression/README_CN.md) 的额度数据，只用月收入一个特征，学 `额度 = w × 收入 + b`。这次不调用现成的 `LinearRegression`，而是自己一步一步把 w 和 b 调出来。

```
随便猜 w=0, b=0 ─► 算预测 ─► 算 loss ─► 算梯度（往哪边调 loss 会变大）─► 往反方向走一小步 ─► 重复 2000 次
```

## 文件说明

| 文件 | 作用 |
|---|---|
| [main.py](main.py) | 第 1 部分用 numpy 手写；第 2 部分用 PyTorch 做同样的事 |

## 关键代码

**手写版**：

```python
pred  = w * x + b
loss  = ((pred - y) ** 2).mean()          # MSE：误差平方的平均
grad_w = 2 * ((pred - y) * x).mean()      # loss 对 w 的导数
grad_b = 2 * (pred - y).mean()            # loss 对 b 的导数
w -= lr * grad_w                          # 往梯度的反方向走
b -= lr * grad_b
```

**PyTorch 版**：导数不用自己推，`loss.backward()` 自动算。

```python
optimizer.zero_grad()            # 1. 清掉上一步的梯度
loss = loss_fn(model(X), Y)      # 2. 前向：算预测和 loss
loss.backward()                  # 3. 反向：自动算出每个参数的梯度
optimizer.step()                 # 4. 更新：参数 -= 学习率 × 梯度
```

**这 4 行是所有深度学习训练的骨架**，包括训练 GPT 这样的大模型，区别只是模型更大、数据更多、用 GPU。

| 概念 | 比喻 |
|---|---|
| loss（损失） | 你离山谷底部有多高。越小越好 |
| 梯度 gradient | 脚下哪个方向最陡（往上） |
| 学习率 learning rate | 每一步迈多大。太大会跨过谷底来回震荡甚至发散；太小走得很慢 |
| 训练 | 蒙着眼睛下山：每次感受一下坡度，往下迈一小步 |

## 运行步骤

```powershell
docker compose exec lab python "02. Deep Learning/01-gradient-descent/main.py"
```

## 运行结果

```
== 第 1 部分：手写梯度下降（numpy）==
  step    1  loss= 1767.74  w=5.094  b=0.389
  step   10  loss=   31.12  w=3.380  b=0.338
  step  100  loss=   29.98  w=3.331  b=1.047
  step  500  loss=   27.62  w=3.172  b=3.172
  step 1000  loss=   26.94  w=3.078  b=4.433
  step 2000  loss=   26.79  w=3.020  b=5.213

== 第 2 部分：同样的事，用 PyTorch 自动求导 ==
  step    1  loss= 1733.84  w=5.038  b=0.921
  step   10  loss=   30.26  w=3.341  b=0.864
  ...
  step 2000  loss=   26.79  w=3.018  b=5.231
```

怎么读：

- 前 10 步 loss 从 1767 掉到 31，大方向很快找到；之后 b 慢慢从 0.3 爬到 5.2。这种“先快后慢”是梯度下降的典型曲线。
- 最后 w≈3.0。b 停在 5.2 左右，因为这里只用了收入一个特征，工作年限和负债的影响被平均进了截距里。
- 两种写法结果几乎一样（PyTorch 的 w、b 初始值是随机的，所以开头不同）。

## 想一想

- 把 `lr` 改成 `0.02`，再跑手写版，loss 会怎样？（提示：会发散成 `inf` / `nan`。）
- 改成 `0.0005` 呢？2000 步够不够？

<p align="right"><b>中文</b> | <a href="README.md">English</a></p>

# 02-02 Neural Network：搭一个小神经网络

[⬆ 返回首页](../../README_CN.md) | [02. Deep Learning](../README_CN.md)

**场景**：用 [01-02](../../01.%20Machine%20Learning/02-classification/README_CN.md) 的贷款违约数据，训练一个 3 层的神经网络，和逻辑回归比一比。

```
6 个特征 ─► Linear(6→16) ─► ReLU ─► Linear(16→8) ─► ReLU ─► Linear(8→1) ─► sigmoid ─► 违约概率
```

## 文件说明

| 文件 | 作用 |
|---|---|
| [main.py](main.py) | 定义网络、训练 200 个 epoch、和逻辑回归对比 |

## 关键代码

```python
model = nn.Sequential(
    nn.Linear(6, 16), nn.ReLU(),
    nn.Linear(16, 8), nn.ReLU(),
    nn.Linear(8, 1),
)
loss_fn = nn.BCEWithLogitsLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
```

| 组件 | 作用 |
|---|---|
| `nn.Linear(6, 16)` | 全连接层：16 个“神经元”，每个都是 6 个输入的加权和 + 偏置。参数 6×16+16 = 112 个 |
| `nn.ReLU()` | 激活函数：负数变 0。**没有它，叠多少层线性层都等于一层线性层**，网络就学不了曲线关系 |
| 最后输出 1 个数 | 叫 logit，经过 sigmoid 变成 0~1 的概率 |
| `BCEWithLogitsLoss` | 二分类的标准 loss（交叉熵）：真实是 1 而预测概率很低时，惩罚很大 |
| `Adam` | 比纯梯度下降更聪明的优化器，会给每个参数自动调步长。实际项目的默认选择 |
| epoch | 把全部训练数据过一遍叫一个 epoch |
| `model.eval()` + `torch.no_grad()` | 预测时关掉训练专用的行为（如 Dropout）和梯度计算 |

## 运行步骤

```powershell
docker compose exec lab python "02. Deep Learning/02-neural-network/main.py"
```

## 运行结果

```
Sequential(
  (0): Linear(in_features=6, out_features=16, bias=True)
  (1): ReLU()
  (2): Linear(in_features=16, out_features=8, bias=True)
  (3): ReLU()
  (4): Linear(in_features=8, out_features=1, bias=True)
)
参数总数：257

  epoch   1  train loss = 0.7510
  epoch  20  train loss = 0.4928
  epoch  50  train loss = 0.4196
  epoch 100  train loss = 0.3993
  epoch 200  train loss = 0.3330

== 测试集对比 ==
  逻辑回归   accuracy=0.844  recall=0.491
  神经网络   accuracy=0.848  recall=0.596
```

怎么读：

- 257 个参数，CPU 上不到一秒训练完。作为对比，本项目第 3 章用的 qwen2.5:1.5b 有约 15 亿个参数。
- 神经网络的召回率比逻辑回归高（0.596 vs 0.491）：数据里有一条非线性规则（负债率 > 0.5 **且** 逾期 ≥ 2 次时风险额外升高，见 [generate_data.py](../../tools/generate_data.py)），逻辑回归只能画直线，学不到“且”。
- 但差距并不大。表格数据上神经网络通常不会碾压传统模型，这也是为什么表格数据的工业界首选仍然是树模型。
- train loss 一直在降，但这不代表测试集也一直变好，下一个 case 专门看这个。

## 想一想

- 把隐藏层改成 `nn.Linear(6, 64)` / `nn.Linear(64, 32)`，测试集结果会更好吗？
- 删掉两个 `nn.ReLU()`，结果和逻辑回归比如何？为什么？

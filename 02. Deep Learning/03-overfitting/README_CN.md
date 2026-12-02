<p align="right"><b>中文</b> | <a href="README.md">English</a></p>

# 02-03 Overfitting：背答案 vs 学规律

[⬆ 返回首页](../../README_CN.md) | [02. Deep Learning](../README_CN.md)

**场景**：只拿 150 条贷款数据训练一个有 6.8 万个参数的大网络。参数比数据多得多，网络完全可以把每条训练数据“背下来”。看看会发生什么，以及怎么防止。

```
150 条训练 ─► 大网络（256×256）训练 1000 轮 ─► 每隔一段看 train 和 val 的 loss / 准确率
400 条验证 ─┘
```

## 文件说明

| 文件 | 作用 |
|---|---|
| [main.py](main.py) | 同一个网络训练两次：A 不加防护，B 加 Dropout + weight decay + early stopping |

## 关键代码

```python
nn.Sequential(nn.Linear(6, 256), nn.ReLU(), nn.Dropout(dropout),
              nn.Linear(256, 256), nn.ReLU(), nn.Dropout(dropout),
              nn.Linear(256, 1))
torch.optim.Adam(model.parameters(), lr=0.003, weight_decay=weight_decay)

# early stopping：验证集 loss 连续 30 轮没变好就停，并回到最好的那一轮
if val_loss < best_val: best_val, best_state = val_loss, copy_of_weights
elif patience >= 30:   model.load_state_dict(best_state); break
```

| 防过拟合手段 | 做法 | 直觉 |
|---|---|---|
| **更多数据** | — | 最有效。背 150 道题容易，背 15 万道就只能找规律 |
| **Dropout** | 训练时随机让 30% 的神经元输出 0 | 不能依赖某几个神经元死记，逼网络学更稳的特征 |
| **Weight decay**（L2 正则） | 惩罚过大的权重 | 让模型更“简单”、更平滑 |
| **Early stopping** | 验证集变差就停 | 在开始背答案之前停下 |
| **更小的模型** | 减少层数 / 神经元 | 容量小就背不下来 |

## 三份数据

| | 用途 |
|---|---|
| 训练集 train | 用来更新参数 |
| 验证集 validation | 训练过程中**监控**、调参、决定何时停（本 case 用的） |
| 测试集 test | 全部做完后**只用一次**，报告最终成绩 |

## 运行步骤

```powershell
docker compose exec lab python "02. Deep Learning/03-overfitting/main.py"
```

## 运行结果

```
== A 大网络 + 小数据，训练 1000 轮 ==
  epoch  train_loss  val_loss  train_acc  val_acc
      1       0.736     0.556      0.773    0.775
     50       0.129     0.761      0.967    0.775
    100       0.005     1.830      1.000    0.765
    200       0.001     2.425      1.000    0.770
    500       0.000     2.999      1.000    0.770
   1000       0.000     3.411      1.000    0.767
  最终：train_acc=1.000  val_acc=0.767

== B 加 Dropout(0.3) + weight_decay(1e-3) + early stopping ==
  epoch  train_loss  val_loss  train_acc  val_acc
      1       0.735     0.555      0.773    0.775
  -> epoch 38 提前停止，回到验证集最好的 epoch 8
  最终：train_acc=0.853  val_acc=0.785
```

## 怎么读

- **A 是教科书式的过拟合**：train_loss 降到 0、训练集准确率 100%，但 val_loss 从 0.556 一路涨到 3.411。模型对训练数据“确信无疑”，对新数据却越来越自信地犯错。val_acc 停在 0.77，和“全部猜不违约”差不多。
- **B 在第 8 轮就达到了验证集最好的状态**，后面 30 轮都没变好，于是停下并回到第 8 轮。训练集准确率只有 85%，但验证集反而更好。
- 结论：**训练集上的成绩不说明任何问题，只有没见过的数据上的成绩才算数。** 这一点对大模型同样成立：评测题如果混进了训练数据（“数据污染”），分数就不可信。

## 想一想

- 把训练集从 150 改成 700（`train_size=700`，验证集相应调小），A 的过拟合还会这么严重吗？

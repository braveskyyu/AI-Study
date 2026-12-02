<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 02-02 Neural Network: building a small network

[⬆ Home](../../README_EN.md) | [02. Deep Learning](../README_EN.md)

**Scenario**: train a 3-layer neural network on the loan-default data from [01-02](../../01.%20Machine%20Learning/02-classification/README_EN.md) and compare it with logistic regression.

```
6 features ─► Linear(6→16) ─► ReLU ─► Linear(16→8) ─► ReLU ─► Linear(8→1) ─► sigmoid ─► default probability
```

## Files

| File | Purpose |
|---|---|
| [main.py](main.py) | Defines the network, trains 200 epochs, compares with logistic regression |

## Key code

```python
model = nn.Sequential(
    nn.Linear(6, 16), nn.ReLU(),
    nn.Linear(16, 8), nn.ReLU(),
    nn.Linear(8, 1),
)
loss_fn = nn.BCEWithLogitsLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.01)
```

| Component | What it does |
|---|---|
| `nn.Linear(6, 16)` | Fully connected layer: 16 "neurons", each a weighted sum of the 6 inputs plus a bias. 6×16+16 = 112 parameters |
| `nn.ReLU()` | Activation function: negative numbers become 0. **Without it, any stack of linear layers equals a single linear layer**, and the network can't learn curved relationships |
| A single output number | Called a logit; sigmoid turns it into a probability between 0 and 1 |
| `BCEWithLogitsLoss` | The standard loss for binary classification (cross-entropy): a big penalty when the true label is 1 but the predicted probability is low |
| `Adam` | A smarter optimizer than plain gradient descent that adapts the step size per parameter. The default choice in practice |
| Epoch | One pass over all the training data |
| `model.eval()` + `torch.no_grad()` | Turn off training-only behaviour (like dropout) and gradient tracking when predicting |

## How to run

```powershell
docker compose exec lab python "02. Deep Learning/02-neural-network/main.py"
```

## Output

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

(参数总数 = total parameters; 测试集对比 = test-set comparison; 逻辑回归 = logistic regression; 神经网络 = neural network.)

How to read it:

- 257 parameters, trained in under a second on a CPU. For comparison, qwen2.5:1.5b used from chapter 3 has about 1.5 billion.
- The network's recall is higher than logistic regression's (0.596 vs 0.491): the data contains a non-linear rule (risk jumps when debt ratio > 0.5 **and** late payments ≥ 2; see [generate_data.py](../../tools/generate_data.py)). Logistic regression can only draw straight lines and can't learn the "and".
- But the gap is small. On tabular data neural networks usually don't crush classic models, which is why tree models remain the industry's first choice for tabular data.
- The train loss keeps falling, but that doesn't mean the test set keeps improving. The next case looks at exactly this.

## Try it

- Change the hidden layers to `nn.Linear(6, 64)` / `nn.Linear(64, 32)`. Does the test result improve?
- Delete both `nn.ReLU()` lines. How does the result compare with logistic regression? Why?

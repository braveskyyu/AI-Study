<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 02-03 Overfitting: memorising answers vs learning patterns

[⬆ Home](../../README_EN.md) | [02. Deep Learning](../README_EN.md)

**Scenario**: train a large network with 68,000 parameters on only 150 loan records. There are far more parameters than data, so the network can easily "memorise" every training example. See what happens, and how to prevent it.

```
150 training rows ─► big network (256×256) trained for 1000 epochs ─► check train and val loss / accuracy along the way
400 validation rows ─┘
```

## Files

| File | Purpose |
|---|---|
| [main.py](main.py) | Trains the same network twice: A with no protection, B with dropout + weight decay + early stopping |

## Key code

```python
nn.Sequential(nn.Linear(6, 256), nn.ReLU(), nn.Dropout(dropout),
              nn.Linear(256, 256), nn.ReLU(), nn.Dropout(dropout),
              nn.Linear(256, 1))
torch.optim.Adam(model.parameters(), lr=0.003, weight_decay=weight_decay)

# Early stopping: stop when the validation loss hasn't improved for 30 epochs, and go back to the best epoch
if val_loss < best_val: best_val, best_state = val_loss, copy_of_weights
elif patience >= 30:   model.load_state_dict(best_state); break
```

| Defence against overfitting | How | Intuition |
|---|---|---|
| **More data** | — | The most effective. Memorising 150 questions is easy; with 150,000 you have to find the pattern |
| **Dropout** | During training, randomly zero 30% of neuron outputs | Can't rely on a few neurons to memorise; forces sturdier features |
| **Weight decay** (L2 regularisation) | Penalise large weights | Keeps the model "simpler" and smoother |
| **Early stopping** | Stop when validation gets worse | Stop before it starts memorising |
| **Smaller model** | Fewer layers / neurons | Too little capacity to memorise |

## Three datasets

| | Used for |
|---|---|
| Training set | Updating the parameters |
| Validation set | **Monitoring** during training, tuning, deciding when to stop (used in this case) |
| Test set | Used **only once** at the very end to report the final score |

## How to run

```powershell
docker compose exec lab python "02. Deep Learning/03-overfitting/main.py"
```

## Output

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

(A = big network + small data, 1000 epochs. B = with dropout, weight decay and early stopping: stopped at epoch 38 and went back to the best validation epoch, 8. 最终 = final.)

## How to read it

- **A is textbook overfitting**: train loss falls to 0 and training accuracy hits 100%, but val loss climbs from 0.556 all the way to 3.411. The model is "certain" about the training data and makes ever more confident mistakes on new data. val_acc sits at 0.77, about the same as "always guess no default".
- **B reached its best validation state at epoch 8**, didn't improve for the next 30 epochs, so it stopped and went back to epoch 8. Training accuracy is only 85%, but validation is actually better.
- Conclusion: **the score on the training set proves nothing; only the score on unseen data counts.** This holds for LLMs too: if benchmark questions leak into the training data ("data contamination"), the scores can't be trusted.

## Try it

- Increase the training set from 150 to 700 (`train_size=700`, shrinking the validation set accordingly). Is A's overfitting still this severe?

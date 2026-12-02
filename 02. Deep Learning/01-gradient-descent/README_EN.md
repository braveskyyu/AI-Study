<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 02-01 Gradient Descent: how a model "learns"

[⬆ Home](../../README_EN.md) | [02. Deep Learning](../README_EN.md)

**Scenario**: the credit-limit data from [01-01](../../01.%20Machine%20Learning/01-linear-regression/README_EN.md), using only monthly income, to learn `limit = w × income + b`. This time we don't call a ready-made `LinearRegression`; we tune w and b ourselves, one step at a time.

```
start with a guess w=0, b=0 ─► predict ─► compute loss ─► compute gradient (which way makes the loss bigger) ─► take a small step the other way ─► repeat 2000 times
```

## Files

| File | Purpose |
|---|---|
| [main.py](main.py) | Part 1 by hand with numpy; part 2 does the same with PyTorch |

## Key code

**By hand**:

```python
pred  = w * x + b
loss  = ((pred - y) ** 2).mean()          # MSE: mean squared error
grad_w = 2 * ((pred - y) * x).mean()      # derivative of the loss w.r.t. w
grad_b = 2 * (pred - y).mean()            # derivative of the loss w.r.t. b
w -= lr * grad_w                          # step against the gradient
b -= lr * grad_b
```

**PyTorch**: no need to derive the derivatives; `loss.backward()` computes them automatically.

```python
optimizer.zero_grad()            # 1. clear the gradients from the previous step
loss = loss_fn(model(X), Y)      # 2. forward: compute prediction and loss
loss.backward()                  # 3. backward: compute every parameter's gradient automatically
optimizer.step()                 # 4. update: parameter -= learning rate × gradient
```

**These 4 lines are the skeleton of all deep-learning training**, including training large models like GPT. The difference is only a bigger model, more data and GPUs.

| Concept | Analogy |
|---|---|
| Loss | How high above the valley floor you are. Lower is better |
| Gradient | Which direction is steepest (uphill) under your feet |
| Learning rate | How big each step is. Too big and you overshoot the valley, bouncing back and forth or even diverging; too small and progress is slow |
| Training | Walking downhill blindfolded: feel the slope, take a small step down, repeat |

## How to run

```powershell
docker compose exec lab python "02. Deep Learning/01-gradient-descent/main.py"
```

## Output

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

(Part 1: gradient descent by hand with numpy. Part 2: the same with PyTorch autograd.)

How to read it:

- In the first 10 steps the loss drops from 1767 to 31: the general direction is found quickly. After that b slowly climbs from 0.3 to 5.2. "Fast at first, then slow" is the typical gradient-descent curve.
- In the end w≈3.0. b settles around 5.2 because only one feature (income) is used here; the effects of years employed and debt get averaged into the intercept.
- Both versions give almost the same result (PyTorch starts w and b at random values, so the first steps differ).

## Try it

- Change `lr` to `0.02` and rerun the hand-written version. What happens to the loss? (Hint: it diverges to `inf` / `nan`.)
- What about `0.0005`? Are 2000 steps enough?

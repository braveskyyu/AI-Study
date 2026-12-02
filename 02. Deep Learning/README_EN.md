<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 02. Deep Learning

[⬆ Home](../README_EN.md)

Deep learning = machine learning with **neural networks**. A neural network is many layers of "linear transformation + non-linear function" stacked together, with its parameters adjusted bit by bit by **gradient descent**. A large language model (the ones used from chapter 3 on) is essentially such a network, just with billions of parameters instead of a few hundred.

This chapter takes it apart with PyTorch: first a hand-written minimal training loop, then a small network, and finally its most common problem: overfitting.

```
data ─► model (a bunch of parameters) ─► prediction ─► loss (how wrong) ─► backprop computes gradients ─► update parameters ─► repeat
```

> The programs print their output in Chinese. The READMEs show that real output and explain what it means.

## 3 cases

| # | Folder | What you learn |
|---|---|---|
| 1 | [01-gradient-descent](01-gradient-descent/README_EN.md) | How a model "learns": loss, gradient, learning rate; by hand vs PyTorch autograd; the 4-line skeleton of every training loop |
| 2 | [02-neural-network](02-neural-network/README_EN.md) | Building a multi-layer network with `nn.Sequential`; ReLU; BCE loss; Adam; epochs; comparison with logistic regression |
| 3 | [03-overfitting](03-overfitting/README_EN.md) | What overfitting looks like (train loss ↓, val loss ↑); dropout, weight decay, early stopping |

## When to use deep learning

| Data | More common choice |
|---|---|
| Tabular data (like this chapter's loan data) | Classic machine learning (gradient-boosted trees such as XGBoost / LightGBM often win); deep learning has little advantage |
| Images, audio, text | Deep learning, practically unrivalled |
| "Generating" content (writing text, drawing images) | Deep learning (Transformers, diffusion models) |

This chapter uses tabular data so the networks stay small and train in seconds on a CPU, keeping the focus on "what training actually is".

## Before you start

The environment must be running; see [Setup](../README_EN.md#setup) on the home page. This chapter only uses the `lab` container (PyTorch, CPU version) and reuses the CSV files from [chapter 1](../01.%20Machine%20Learning/README_EN.md).

To go further: the [official PyTorch 60-minute blitz](https://pytorch.org/tutorials/beginner/deep_learning_60min_blitz.html) and the [3Blue1Brown neural network series](https://www.3blue1brown.com/topics/neural-networks) (highly recommended; the most intuitive explanation of backpropagation).

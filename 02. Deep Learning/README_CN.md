<p align="right"><b>中文</b> | <a href="README.md">English</a></p>

# 02. Deep Learning（深度学习）

[⬆ 返回首页](../README_CN.md)

深度学习 = 用**神经网络**做机器学习。神经网络就是很多层“线性变换 + 非线性函数”叠在一起，靠**梯度下降**一点点调整参数。大语言模型（第 3 章开始用的那些）本质上也是这样一个网络，只是参数从几百个变成了几十亿个。

这一章用 PyTorch 把这件事拆开看：先手写最小的训练循环，再搭一个小网络，最后看它最常见的毛病——过拟合。

```
数据 ─► 模型（一堆参数）─► 预测 ─► loss（错了多少）─► 反向传播算梯度 ─► 更新参数 ─► 重复
```

## 3 个 case

| # | 文件夹 | 学什么 |
|---|---|---|
| 1 | [01-gradient-descent](01-gradient-descent/README_CN.md) | 模型到底怎么“学”：loss、梯度、学习率；手写 vs PyTorch 自动求导；训练循环的 4 行骨架 |
| 2 | [02-neural-network](02-neural-network/README_CN.md) | 用 `nn.Sequential` 搭多层网络；ReLU；BCE loss；Adam；epoch；和逻辑回归对比 |
| 3 | [03-overfitting](03-overfitting/README_CN.md) | 过拟合长什么样（train loss ↓、val loss ↑）；Dropout、weight decay、early stopping |

## 什么时候用深度学习

| 数据 | 更常用 |
|---|---|
| 表格数据（本章的贷款数据） | 传统机器学习（梯度提升树 XGBoost / LightGBM 往往最好），深度学习优势不大 |
| 图片、语音、文本 | 深度学习，几乎没有对手 |
| 需要“生成”内容（写文字、画图） | 深度学习（Transformer、扩散模型） |

本章用表格数据，是为了让网络足够小、在 CPU 上几秒钟跑完，把注意力放在“训练是怎么回事”上。

## 开始之前

环境需要已经启动，见首页的[安装](../README_CN.md#安装)。这一章只用到 `lab` 容器（PyTorch CPU 版），数据复用[第 1 章](../01.%20Machine%20Learning/README_CN.md)的 CSV。

想继续深入：[PyTorch 官方 60 分钟入门](https://pytorch.org/tutorials/beginner/deep_learning_60min_blitz.html)、[3Blue1Brown 神经网络系列视频](https://www.3blue1brown.com/topics/neural-networks)（强烈推荐，把反向传播讲得最直观）。

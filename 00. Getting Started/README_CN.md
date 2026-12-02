<p align="right"><b>中文</b> | <a href="README.md">English</a></p>

# 00. Getting Started（零基础起步）

[⬆ 返回首页](../README_CN.md)

这一章给**完全没有 AI 背景**的人准备，两件事：

1. **工具**：AI 领域几乎都用 Python。这里只讲后面 case 会用到的部分：Python 基本语法、NumPy（数字和向量）、pandas（表格）。
2. **最核心的一个想法**：什么叫“机器学习”？用 30 行纯 Python 讲清楚。

如果你已经会 Python，可以直接跳到 [case 04](04-rules-vs-learning/README_CN.md)，它是整个项目的“第一课”。

## 4 个 case

| # | 文件夹 | 学什么 |
|---|---|---|
| 1 | [01-python](01-python/README_CN.md) | 变量、list、dict、循环、函数、列表推导式、JSON；和 Java 的对照 |
| 2 | [02-numpy](02-numpy/README_CN.md) | 数组运算、shape、向量、点积和余弦相似度、矩阵乘法 |
| 3 | [03-pandas](03-pandas/README_CN.md) | 读 CSV、看统计、筛选、加列、分组汇总、缺失值；和 SQL 的对照 |
| 4 | [04-rules-vs-learning](04-rules-vs-learning/README_CN.md) | **人写规则 vs 从数据中学规则**：数据、模型、参数、训练、评估 |

## 为什么是 Python

不是因为 Python 特别快（它的计算其实都交给底层的 C / CUDA 代码），而是因为整个 AI 生态都在这里：NumPy、pandas、scikit-learn、PyTorch、各家大模型 SDK，以及几乎所有教程和论文代码。会 Java 的话，一两天就能看懂本项目的代码。

## 开始之前

环境需要已经启动，见首页的[安装](../README_CN.md#安装)。不需要在电脑上安装 Python，代码都在 `lab` 容器里运行。

想在容器里随手试几行代码：

```powershell
docker compose exec lab python
```

```python
>>> 1 + 1
2
>>> [x * 2 for x in range(5)]
[0, 2, 4, 6, 8]
>>> exit()
```

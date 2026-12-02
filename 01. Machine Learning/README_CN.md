<p align="right"><b>中文</b> | <a href="README.md">English</a></p>

# 01. Machine Learning（传统机器学习）

[⬆ 返回首页](../README_CN.md)

所有 AI 的起点：**给模型看大量“输入 → 正确答案”的例子，让它自己找出规律，再用规律去预测没见过的数据。** 这一章不涉及神经网络，用 scikit-learn 几行代码就能跑完，但这里学到的概念（训练集/测试集、特征、过拟合、评估指标）在深度学习和大模型里一直会用到。

```
data/*.csv ─► pandas 读入 ─► 切分训练集/测试集 ─► model.fit() 训练 ─► model.predict() 预测 ─► 评估指标
```

## 4 个 case

| # | 文件夹 | 任务类型 | 学什么 |
|---|---|---|---|
| 1 | [01-linear-regression](01-linear-regression/README_CN.md) | 回归（预测一个数） | 特征和标签、训练集/测试集、模型学到的“权重”、MAE 和 R² |
| 2 | [02-classification](02-classification/README_CN.md) | 分类（预测是/否） | 逻辑回归 vs 决策树、混淆矩阵、准确率/精确率/召回率、预测概率 |
| 3 | [03-imbalanced-fraud](03-imbalanced-fraud/README_CN.md) | 不平衡分类 | 为什么 99% 准确率可能毫无用处；`class_weight`；调阈值 |
| 4 | [04-clustering](04-clustering/README_CN.md) | 聚类（无监督） | 没有标签也能分组；特征缩放；用轮廓系数选 k |

## 三种学习方式

| | 监督学习 | 无监督学习 | 强化学习 |
|---|---|---|---|
| 数据 | 有正确答案（标签） | 没有标签 | 没有现成数据，靠试错拿奖励 |
| 例子 | 预测房价、判断垃圾邮件 | 客户分群、异常检测 | 下棋、机器人控制、大模型的 RLHF |
| 本章 | case 01–03 | case 04 | 不涉及 |

## 开始之前

环境需要已经启动，见首页的[安装](../README_CN.md#安装)。所有命令都在 **AI 文件夹**（包含 `docker-compose.yml` 的目录）的 PowerShell 里执行。这一章不需要大模型，只用到 `lab` 容器。

测试数据由 [tools/generate_data.py](../tools/generate_data.py) 用固定随机种子生成，是**模拟数据**，所以每次运行结果都一样，也能和 README 里的结果对照。

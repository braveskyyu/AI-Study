<p align="right"><b>中文</b> | <a href="README.md">English</a></p>

# 01-02 Classification：预测是 / 否

[⬆ 返回首页](../../README_CN.md) | [01. Machine Learning](../README_CN.md)

**场景**：根据申请人的年龄、收入、贷款金额、负债率、过去 12 个月的逾期次数和工作年限，预测这笔贷款会不会违约。答案只有两种（0 / 1），这类问题叫**分类**。

```
loan_default.csv（1000 笔，违约 22.8%）─► 75% 训练 / 25% 测试 ─► 逻辑回归 / 决策树 ─► 混淆矩阵、精确率、召回率
```

## 文件说明

| 文件 | 作用 |
|---|---|
| [main.py](main.py) | 训练两个模型并对比 |
| [data/loan_default.csv](data/loan_default.csv) | 1000 行模拟数据，`default` 列是标签。[第 2 章](../../02.%20Deep%20Learning/README_CN.md)也会用它 |

## 关键代码

```python
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)

models = {
    "逻辑回归": make_pipeline(StandardScaler(), LogisticRegression()),
    "决策树":   DecisionTreeClassifier(max_depth=3, random_state=42),
}
```

| 写法 | 为什么 |
|---|---|
| `stratify=y` | 让训练集和测试集的违约比例一样（都是 22.8%），否则可能碰巧测试集里违约特别少 |
| `StandardScaler()` | 把每个特征缩放到均值 0、标准差 1。逻辑回归对特征的数值大小敏感（年龄几十，负债率零点几） |
| `make_pipeline` | 把“缩放 + 模型”打包成一个整体，`fit` / `predict` 时自动先缩放，避免忘记 |
| `max_depth=3` | 决策树最多问 3 层问题。不限制的话它会长到把训练集背下来（过拟合） |

## 怎么评价一个分类模型

**混淆矩阵**把预测结果分成 4 格：

| | 预测不违约 | 预测违约 |
|---|---|---|
| **实际不违约** | TN 真阴性 ✅ | FP 误报 ❌（好客户被拒） |
| **实际违约** | FN 漏报 ❌（坏账放出去了） | TP 真阳性 ✅ |

| 指标 | 公式 | 回答的问题 |
|---|---|---|
| 准确率 accuracy | (TP+TN) / 全部 | 总共判对多少 |
| 精确率 precision | TP / (TP+FP) | 我说“会违约”的人里，几成真的违约 |
| 召回率 recall | TP / (TP+FN) | 真正违约的人里，我抓出来几成 |

哪个指标重要取决于**哪种错误更贵**。放出一笔坏账通常比拒掉一个好客户代价大，所以贷款场景更看重召回率。

## 运行步骤

```powershell
docker compose exec lab python "01. Machine Learning/02-classification/main.py"
```

## 运行结果

```
共 1000 笔贷款，违约 228 笔（22.8%）

== 逻辑回归 LogisticRegression ==
  准确率 accuracy  = 0.844
  精确率 precision = 0.737   (预测会违约的人里，真的违约的比例)
  召回率 recall    = 0.491   (真正违约的人里，被抓出来的比例)
  混淆矩阵：
                 预测不违约  预测违约
    实际不违约       183         10
    实际违约          29         28

== 决策树 DecisionTree(max_depth=3) ==
  准确率 accuracy  = 0.804
  精确率 precision = 0.700
  召回率 recall    = 0.246
  ...

== 决策树学到的规则 ==
|--- late_payments_12m <= 0.50
|   |--- loan_amount_k <= 148.30
...
|--- late_payments_12m >  0.50
|   |--- monthly_income_k <= 7.55
|   |   |--- debt_ratio <= 0.36
|   |   |   |--- class: 0
|   |   |--- debt_ratio >  0.36
|   |   |   |--- class: 1
...

新申请人（负债率 0.6，过去 12 个月逾期 3 次）的违约概率：91.8%
```

怎么读：

- 准确率 84.4% 听起来不错，但**召回率只有 49%**：57 个真正违约的人只抓到 28 个。如果全部预测“不违约”，准确率也有 77%（193/250）。所以**只看准确率不够**，下一个 case 会把这个问题推到极端。
- 决策树准确率略低，但它的规则可以直接打印出来给人看：“过去一年有逾期、月收入低于 7.55k、负债率高于 0.36 → 违约”。在需要向客户或监管解释的场景，**可解释性**本身就是价值。
- 逻辑回归不只给 0/1，还给**概率**（91.8%）。拿到概率后可以自己决定线划在哪里，见 [case 03](../03-imbalanced-fraud/README_CN.md)。

## 想一想

- 把决策树的 `max_depth` 改成 `None`（不限制），训练集和测试集上的准确率分别会怎样？
- 去掉 `StandardScaler()` 再跑逻辑回归，结果有变化吗？

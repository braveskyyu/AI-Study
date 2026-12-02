<p align="right"><b>中文</b> | <a href="README.md">English</a></p>

# 01-04 Clustering：没有标签也能分组

[⬆ 返回首页](../../README_CN.md) | [01. Machine Learning](../README_CN.md)

**场景**：手里有 300 个客户的余额、每月交易次数、刷卡消费和年龄，但**没有人告诉你他们属于哪一类**。想把相似的客户自动分成几群，再分别设计产品和营销。这是**无监督学习**。

```
customers.csv（300 人，4 个特征）─► StandardScaler ─► KMeans(k=2..6) ─► 选 k ─► 看每群的平均特征
```

## 文件说明

| 文件 | 作用 |
|---|---|
| [main.py](main.py) | 缩放、选 k、聚类、对照 |
| [data/customers.csv](data/customers.csv) | 模拟数据。`true_group` 是生成数据时的真实分组，**模型看不到**，只用来最后对照 |

## 关键代码

```python
X = StandardScaler().fit_transform(df[features])          # 先缩放！
labels = KMeans(n_clusters=4, n_init=10, random_state=42).fit_predict(X)
silhouette_score(X, labels)                                # 分得好不好
```

**KMeans 怎么工作**：随机放 k 个中心点 → 每个客户归到最近的中心 → 中心移到本群的平均位置 → 重复，直到不再变化。

**为什么必须缩放**：KMeans 用“距离”判断相似。余额的单位是几十到几百（千），年龄是几十，交易次数是个位到几十。不缩放的话，距离几乎完全由余额决定，其他特征等于没用。

## 运行步骤

```powershell
docker compose exec lab python "01. Machine Learning/04-clustering/main.py"
```

## 运行结果

```
== 选 k：轮廓系数 silhouette ==
  k=2  silhouette=0.494
  k=3  silhouette=0.587
  k=4  silhouette=0.549
  k=5  silhouette=0.520
  k=6  silhouette=0.464

== k=4 时每个群的平均特征（业务人员据此给群起名字）==
         avg_balance_k  monthly_txn_count  card_spend_k   age   人数
cluster
0                 40.2               33.0           3.9  41.2  106
1                  5.6               61.9           2.7  26.9   76
2                419.7               18.8          11.6  52.0   44
3                158.0                6.6           0.8  66.4   74

== 对照：模型分出的群 vs 数据生成时的真实分组 ==
true_group  affluent  retiree-saver  salaried-family  young-digital
cluster
0                  2              0               99              5
1                  0              0                1             75
2                 44              0                0              0
3                  4             70                0              0
```

## 怎么读

- **模型只输出 0/1/2/3，群的“意义”是人看平均特征后起的名字**：群 1 年轻、余额低、交易频繁（数字化年轻人）；群 2 余额 42 万、消费高（富裕客户）；群 3 年龄 66、几乎不交易（退休储蓄族）；群 0 是中间的上班族家庭。
- 对照表显示 300 人里只有 12 人被分到“错”的群，模型在没有任何标签的情况下找回了隐藏的结构。
- **轮廓系数最高的是 k=3，不是真实的 4。** 富裕客户和退休族都是高余额，靠得较近。指标只是参考，最终选几群要看业务上分出来有没有用。这是无监督学习的常态：**没有标准答案**。

## 想一想

- 去掉 `StandardScaler()` 再跑一次，对照表会变成什么样？
- 再加一个特征“是否有房贷”，会怎样影响分群？

<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 01-04 Clustering: grouping without labels

[⬆ Home](../../README_EN.md) | [01. Machine Learning](../README_EN.md)

**Scenario**: you have 300 customers' balances, monthly transaction counts, card spending and ages, but **nobody tells you which type each customer is**. You want to group similar customers automatically, then design products and marketing for each group. This is **unsupervised learning**.

```
customers.csv (300 people, 4 features) ─► StandardScaler ─► KMeans(k=2..6) ─► choose k ─► look at each group's averages
```

## Files

| File | Purpose |
|---|---|
| [main.py](main.py) | Scaling, choosing k, clustering, comparison |
| [data/customers.csv](data/customers.csv) | Synthetic data. `true_group` is the real group used to generate the data; **the model never sees it**, it is only used for the final comparison |

## Key code

```python
X = StandardScaler().fit_transform(df[features])          # scale first!
labels = KMeans(n_clusters=4, n_init=10, random_state=42).fit_predict(X)
silhouette_score(X, labels)                                # how well separated are the groups?
```

**How KMeans works**: place k centres at random → assign each customer to the nearest centre → move each centre to the average of its group → repeat until nothing changes.

**Why scaling is a must**: KMeans judges similarity by "distance". Balance is in the tens to hundreds (thousands), age in the tens, transaction count from single digits to tens. Without scaling, distance is almost entirely decided by balance and the other features are ignored.

## How to run

```powershell
docker compose exec lab python "01. Machine Learning/04-clustering/main.py"
```

## Output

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

(Sections: choosing k by silhouette score; average features per cluster at k=4 (人数 = count); the model's clusters vs the true groups used to generate the data.)

## How to read it

- **The model only outputs 0/1/2/3; the "meaning" of each group is a name a person gives after looking at the averages**: cluster 1 is young, low balance, many transactions (digital-native young people); cluster 2 has a 420k balance and high spending (affluent); cluster 3 is 66 years old and barely transacts (retired savers); cluster 0 is the salaried families in the middle.
- The comparison table shows only 12 of 300 people landed in the "wrong" group: with no labels at all, the model recovered the hidden structure.
- **The best silhouette score is at k=3, not the true 4.** Affluent customers and retirees both have high balances and sit fairly close together. Metrics are only a guide; how many groups to use depends on whether the groups are useful for the business. This is normal for unsupervised learning: **there is no right answer**.

## Try it

- Remove `StandardScaler()` and run again. What does the comparison table look like?
- Add a feature "has a mortgage". How would it affect the clusters?

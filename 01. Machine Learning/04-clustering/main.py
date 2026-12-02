"""01-04 Clustering (unsupervised): group customers into segments without any labels.

Run:  docker compose exec lab python "01. Machine Learning/04-clustering/main.py"
"""
from pathlib import Path

import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

HERE = Path(__file__).parent
pd.set_option("display.width", 120)

df = pd.read_csv(HERE / "data/customers.csv")
features = ["avg_balance_k", "monthly_txn_count", "card_spend_k", "age"]
print(f"{len(df)} 个客户，用 {features} 分群（不告诉模型 true_group）\n")

# Balance is in the hundreds, txn count in tens: without scaling, balance would dominate the distance
X = StandardScaler().fit_transform(df[features])

# How many groups? Try k = 2..6 and compare the silhouette score (closer to 1 = better separated)
print("== 选 k：轮廓系数 silhouette ==")
for k in range(2, 7):
    labels = KMeans(n_clusters=k, n_init=10, random_state=42).fit_predict(X)
    print(f"  k={k}  silhouette={silhouette_score(X, labels):.3f}")

k = 4
df["cluster"] = KMeans(n_clusters=k, n_init=10, random_state=42).fit_predict(X)

print(f"\n== k={k} 时每个群的平均特征（业务人员据此给群起名字）==")
print(df.groupby("cluster")[features].mean().round(1).assign(人数=df.groupby("cluster").size()))

print("\n== 对照：模型分出的群 vs 数据生成时的真实分组 ==")
print(pd.crosstab(df["cluster"], df["true_group"]))

"""00-02 NumPy: arrays, vectors and matrices. Every AI library is built on this idea.

Run:  docker compose exec lab python "00. Getting Started/02-numpy/main.py"
"""
import numpy as np

# ---- 1. An array is like a list of numbers, but math works on ALL elements at once
prices = np.array([10.0, 20.0, 30.0])
print("1. 数组运算:", prices * 1.1, "| 总和", prices.sum(), "| 平均", prices.mean())
# With a plain Python list you would need a loop: [p * 1.1 for p in [10, 20, 30]]

# ---- 2. Shape: how many rows and columns
m = np.array([[1, 2, 3],
              [4, 5, 6]])
print("2. shape:", m.shape, "(2 行 3 列) | 第 2 行:", m[1], "| 第 3 列:", m[:, 2])

# ---- 3. A vector = a point / direction in space. In AI everything becomes vectors:
#        a customer = [age, income, debt], a sentence = [1024 numbers from an embedding model]
a = np.array([1.0, 2.0, 2.0])
b = np.array([2.0, 4.0, 4.0])     # same direction as a, twice as long
c = np.array([-2.0, 1.0, 0.0])    # perpendicular to a
print("3. 向量长度 |a| =", np.linalg.norm(a))

# ---- 4. Dot product and cosine similarity: "how much do two vectors point the same way"
def cosine(x, y):
    return x @ y / (np.linalg.norm(x) * np.linalg.norm(y))   # @ = dot product

print(f"4. 余弦相似度  a·b: {cosine(a, b):.2f}（同方向）  a·c: {cosine(a, c):.2f}（垂直，无关）  "
      f"a·-a: {cosine(a, -a):.2f}（相反）")
# Chapter 04 (RAG) uses exactly this to find sentences with similar meaning.

# ---- 5. Matrix multiplication: one neural-network layer is  output = input @ W + b
x = np.array([[1.0, 2.0, 3.0]])            # 1 sample, 3 features
W = np.array([[0.1, 0.2],
              [0.3, 0.4],
              [0.5, 0.6]])                 # 3 inputs -> 2 outputs
bias = np.array([0.01, 0.02])
print("5. 矩阵乘法 (1x3)@(3x2) ->", (x @ W + bias).round(2), "shape", (x @ W).shape)

# ---- 6. Filtering with a condition (boolean mask)
ages = np.array([22, 35, 47, 19, 63])
print("6. 过滤:", ages[ages >= 30], "| 条件本身:", ages >= 30)

# ---- 7. Random numbers with a fixed seed -> same "random" numbers every run (reproducible experiments)
rng = np.random.default_rng(42)
print("7. 随机数:", rng.normal(0, 1, 3).round(3), rng.integers(1, 7, 5))

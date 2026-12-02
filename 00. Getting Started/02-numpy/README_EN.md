<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 00-02 NumPy: arrays, vectors and matrices

[⬆ Home](../../README_EN.md) | [00. Getting Started](../README_EN.md)

**Why learn it**: in AI, everything ends up as **a list of numbers (a vector)** or **a table of numbers (a matrix)**. A customer is `[age, income, debt]`; a sentence is 1024 numbers ([04-01](../../04.%20RAG/01-embeddings/README_EN.md)); one layer of a neural network is one matrix multiplication ([02-02](../../02.%20Deep%20Learning/02-neural-network/README_EN.md)). NumPy is Python's base library for these numbers, and PyTorch code looks almost the same.

## Files

| File | Purpose |
|---|---|
| [main.py](main.py) | 7 small examples |

## 5 things to remember

| # | Concept | Code | Why it matters |
|---|---|---|---|
| 1 | Array operations apply to **every element** | `prices * 1.1` | No loops: shorter and faster |
| 2 | `shape` | `m.shape  # (2, 3)` | Half of all errors in AI code are mismatched shapes |
| 3 | A vector = a direction in space | `a = np.array([1, 2, 2])` | Similar things have vectors pointing in similar directions |
| 4 | Cosine similarity | `x @ y / (norm(x) * norm(y))` | 1 = same direction, 0 = unrelated, -1 = opposite. Semantic search is built on this |
| 5 | Matrix multiplication | `x @ W + b` | One neural-network layer is exactly this line |

```
Intuition for cosine similarity (2-D):

   b ↗            a and b same direction  -> 1.0
  a ↗             a and c perpendicular   -> 0.0
      c ↖         a and -a opposite       -> -1.0
```

## How to run

```powershell
docker compose exec lab python "00. Getting Started/02-numpy/main.py"
```

## Output

```
1. 数组运算: [11. 22. 33.] | 总和 60.0 | 平均 20.0
2. shape: (2, 3) (2 行 3 列) | 第 2 行: [4 5 6] | 第 3 列: [3 6]
3. 向量长度 |a| = 3.0
4. 余弦相似度  a·b: 1.00（同方向）  a·c: 0.00（垂直，无关）  a·-a: -1.00（相反）
5. 矩阵乘法 (1x3)@(3x2) -> [[2.21 2.82]] shape (1, 2)
6. 过滤: [35 47 63] | 条件本身: [False  True  True False  True]
7. 随机数: [ 0.305 -1.04   0.75 ] [1 5 2 1 4]
```

How to read it:

- Line 4: b is twice as long as a but points the **same way**, so the similarity is 1. Cosine similarity only looks at direction, not length.
- Line 5: the rule for matrix multiplication is `(1×3) @ (3×2) → (1×2)`; the inner 3s must match. A neural-network layer with "3 input features, 2 outputs" works exactly like this.
- Line 7: the random seed is fixed at 42, so the "random" numbers are the same on every run. AI experiments do this all the time so results can be reproduced.

## Try it

- What error does `np.array([[1, 2], [3, 4]]) @ np.array([[1, 2, 3]])` give? Why?

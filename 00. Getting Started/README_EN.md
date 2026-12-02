<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 00. Getting Started

[⬆ Home](../README_EN.md)

This chapter is for people with **no AI background at all**. It covers two things:

1. **Tools**: almost all AI work is done in Python. This chapter covers only what the later cases use: basic Python syntax, NumPy (numbers and vectors) and pandas (tables).
2. **The single most important idea**: what does "machine learning" actually mean? Explained in 30 lines of plain Python.

If you already know Python, jump straight to [case 04](04-rules-vs-learning/README_EN.md). It is the "first lesson" of the whole project.

> The programs print their output in Chinese. The READMEs show that real output and explain what it means.

## 4 cases

| # | Folder | What you learn |
|---|---|---|
| 1 | [01-python](01-python/README_EN.md) | Variables, list, dict, loops, functions, list comprehensions, JSON; compared with Java |
| 2 | [02-numpy](02-numpy/README_EN.md) | Array operations, shape, vectors, dot product and cosine similarity, matrix multiplication |
| 3 | [03-pandas](03-pandas/README_EN.md) | Reading CSV, summary statistics, filtering, new columns, group-by, missing values; compared with SQL |
| 4 | [04-rules-vs-learning](04-rules-vs-learning/README_EN.md) | **Rules written by a person vs rules learned from data**: data, model, parameters, training, evaluation |

## Why Python

Not because Python is especially fast (the heavy computation is handed off to C / CUDA code underneath), but because the whole AI ecosystem lives here: NumPy, pandas, scikit-learn, PyTorch, every LLM vendor's SDK, and almost every tutorial and paper's code. If you know Java, you can read this project's code after a day or two.

## Before you start

The environment must be running; see [Setup](../README_EN.md#setup) on the home page. You don't need Python installed on your machine: all code runs in the `lab` container.

To try a few lines of code in the container:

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

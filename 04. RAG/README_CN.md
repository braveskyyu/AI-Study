<p align="right"><b>中文</b> | <a href="README.md">English</a></p>

# 04. RAG（检索增强生成）

[⬆ 返回首页](../README_CN.md)

大模型只知道训练时见过的公开资料，不知道你公司的产品手册、你自己的笔记、昨天刚发布的新政策。直接问，它要么说不知道，要么**一本正经地编一个**。

**RAG（Retrieval-Augmented Generation）** 的思路很简单：先从你的资料里**找出**和问题相关的几段，**放进提示词**，再让模型**只根据这些资料**回答。

```
                         ┌─────────── 离线：建索引 ───────────┐
你的文档 ─► 切成小段（chunk）─► embedding 模型 ─► 向量 ─► 向量索引
                                                              │
用户问题 ─► embedding 模型 ─► 向量 ─► 找最相似的 k 段 ◄─────────┘
                                         │
                       提示词 = 规则 + 这 k 段资料 + 问题 ─► LLM ─► 带来源的回答
```

## 4 个 case

| # | 文件夹 | 学什么 |
|---|---|---|
| 1 | [01-embeddings](01-embeddings/README_CN.md) | embedding 是什么；余弦相似度；同义、跨语言 |
| 2 | [02-semantic-search](02-semantic-search/README_CN.md) | 关键词搜索 vs 向量搜索 |
| 3 | [03-rag-qa](03-rag-qa/README_CN.md) | 完整的 RAG：切分、索引、检索、生成、引用来源、拒答 |
| 4 | [04-rag-evaluation](04-rag-evaluation/README_CN.md) | 用标注问题集评测检索（Hit@k）和最终答案；对比两种切分方式 |

## 用到的模型

| 用途 | 模型 | 说明 |
|---|---|---|
| Embedding | **bge-m3**（智源 BAAI，约 1.2 GB） | 多语言，中英文都好，输出 1024 维向量 |
| 生成答案 | qwen2.5:1.5b | 和第 3 章一样 |

## 资料从哪来

case 03、04 用的是 [03-rag-qa/data/docs/](03-rag-qa/data/docs/) 下 4 份虚构的“示例银行”产品说明（定期存款、信用卡、跨境汇款、个人贷款）。**特意用虚构的内容**：模型训练时不可能见过，答对了只能是因为 RAG 检索到了资料。

想换成你自己的资料，把 Markdown 文件放进那个文件夹即可（切分规则是按 `## ` 二级标题切，见 [rag.py](03-rag-qa/rag.py)）。

## 开始之前

环境需要已经启动、模型已下载完，见首页的[安装](../README_CN.md#安装)。

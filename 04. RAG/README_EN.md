<p align="right"><a href="README.md">中文</a> | <b>English</b></p>

# 04. RAG (Retrieval-Augmented Generation)

[⬆ Home](../README_EN.md)

A large model only knows the public material it saw during training. It doesn't know your company's product manuals, your own notes, or the policy published yesterday. Ask it directly and it either says it doesn't know or **confidently makes something up**.

The idea behind **RAG (Retrieval-Augmented Generation)** is simple: first **find** the few passages in your material related to the question, **put them in the prompt**, and have the model answer **only from those passages**.

```
                         ┌──────────── offline: build the index ────────────┐
your documents ─► split into chunks ─► embedding model ─► vectors ─► vector index
                                                                        │
user question ─► embedding model ─► vector ─► find the k most similar ◄─┘
                                                   │
                     prompt = rules + those k chunks + question ─► LLM ─► answer with sources
```

> The documents, questions and program output are in Chinese. The READMEs show that real output and explain what it means.

## 4 cases

| # | Folder | What you learn |
|---|---|---|
| 1 | [01-embeddings](01-embeddings/README_EN.md) | What an embedding is; cosine similarity; synonyms and cross-language matching |
| 2 | [02-semantic-search](02-semantic-search/README_EN.md) | Keyword search vs vector search |
| 3 | [03-rag-qa](03-rag-qa/README_EN.md) | Full RAG: chunking, indexing, retrieval, generation, citing sources, refusing to answer |
| 4 | [04-rag-evaluation](04-rag-evaluation/README_EN.md) | Evaluating retrieval (Hit@k) and final answers on a labelled question set; comparing two chunking strategies |

## Models used

| Purpose | Model | Notes |
|---|---|---|
| Embeddings | **bge-m3** (BAAI, about 1.2 GB) | Multilingual, good at both Chinese and English, outputs 1024-dimensional vectors |
| Answer generation | qwen2.5:1.5b | Same as chapter 3 |

## Where the documents come from

Cases 03 and 04 use 4 fictional "Demo Bank" (示例银行) product descriptions in [03-rag-qa/data/docs/](03-rag-qa/data/docs/): fixed deposits, credit card, cross-border remittance, personal loans. **The content is deliberately fictional**: the model can't have seen it during training, so a correct answer can only come from RAG retrieving the documents.

To use your own material, put Markdown files in that folder (the chunking rule splits on `## ` second-level headings; see [rag.py](03-rag-qa/rag.py)).

## Before you start

The environment must be running and the models downloaded; see [Setup](../README_EN.md#setup) on the home page.

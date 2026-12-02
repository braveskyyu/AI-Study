"""Shared helpers for the LLM / RAG / Agent cases.

All cases talk to the model through the OpenAI-compatible API. By default that is the local
Ollama container (see docker-compose.yml). To use another provider, change the three
environment variables LLM_BASE_URL, LLM_API_KEY and CHAT_MODEL - no code changes.
Embeddings use EMBED_BASE_URL / EMBED_API_KEY / EMBED_MODEL (default: same server as chat).
"""
import os

import numpy as np
from openai import OpenAI

CHAT_MODEL = os.getenv("CHAT_MODEL", "qwen2.5:1.5b")
EMBED_MODEL = os.getenv("EMBED_MODEL", "bge-m3")

client = OpenAI(
    base_url=os.getenv("LLM_BASE_URL", "http://localhost:11434/v1"),
    api_key=os.getenv("LLM_API_KEY", "ollama"),
)

# Embeddings can come from a different place than chat (e.g. cloud chat model + local bge-m3)
embed_client = OpenAI(
    base_url=os.getenv("EMBED_BASE_URL", os.getenv("LLM_BASE_URL", "http://localhost:11434/v1")),
    api_key=os.getenv("EMBED_API_KEY", os.getenv("LLM_API_KEY", "ollama")),
)


def chat(messages, **kwargs):
    """Send a list of messages, return the reply text. temperature=0 + seed make runs repeatable."""
    kwargs.setdefault("temperature", 0)
    kwargs.setdefault("seed", 42)
    resp = client.chat.completions.create(model=CHAT_MODEL, messages=messages, **kwargs)
    return resp.choices[0].message.content


def embed(texts):
    """Turn a list of texts into a 2-D numpy array, one normalised vector per text."""
    resp = embed_client.embeddings.create(model=EMBED_MODEL, input=texts)
    vecs = np.array([d.embedding for d in resp.data], dtype=np.float32)
    return vecs / np.linalg.norm(vecs, axis=1, keepdims=True)

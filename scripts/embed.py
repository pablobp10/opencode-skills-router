#!/usr/bin/env python3
"""Embedder mínimo para potion-base-2M (ONNX, 64 dims) en Termux.

Tokenizer WordPiece uncased propio (vocab.txt de BGE) + onnxruntime.
Sin dependencias más allá de numpy/onnxruntime.
"""
from __future__ import annotations

import os
import re
import unicodedata

import numpy as np

MODEL_DIR = os.path.join(os.path.dirname(__file__), "..", "models", "potion-base-2M")


def load_vocab(path: str) -> dict[str, int]:
    vocab = {}
    with open(path, encoding="utf-8") as f:
        for i, line in enumerate(f):
            vocab[line.rstrip("\n")] = i
    return vocab


def basic_tokenize(text: str) -> list[str]:
    text = unicodedata.normalize("NFD", text.lower())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.findall(r"[a-z0-9]+|[^\sa-z0-9]", text)


def wordpiece(tok: str, vocab: dict[str, int]) -> list[str]:
    if tok in vocab:
        return [tok]
    out, start = [], 0
    while start < len(tok):
        end, found = len(tok), None
        while start < end:
            sub = tok[start:end]
            if start > 0:
                sub = "##" + sub
            if sub in vocab:
                found = sub
                break
            end -= 1
        if not found:
            return ["[UNK]"]
        out.append(found)
        start = end
    return out


def encode(text: str, vocab: dict[str, int], max_len: int = 512) -> list[int]:
    ids = [vocab["[CLS]"]]
    for tok in basic_tokenize(text):
        ids.extend(vocab[t] for t in wordpiece(tok, vocab))
        if len(ids) >= max_len - 1:
            break
    ids.append(vocab["[SEP]"])
    return ids[:max_len]


class Embedder:
    def __init__(self, model_path: str | None = None, vocab_path: str | None = None):
        import onnxruntime as ort

        model_path = model_path or os.path.join(MODEL_DIR, "model.onnx")
        vocab_path = vocab_path or os.path.join(MODEL_DIR, "vocab.txt")
        self.vocab = load_vocab(vocab_path)
        self.session = ort.InferenceSession(model_path, providers=["CPUExecutionProvider"])

    def embed(self, texts: list[str]) -> np.ndarray:
        seqs = [encode(t, self.vocab) for t in texts]
        lengths = np.array([len(s) for s in seqs], dtype=np.int64)
        flat = np.concatenate([np.array(s, dtype=np.int64) for s in seqs]) if seqs else np.zeros(0, dtype=np.int64)
        offsets = np.cumsum(lengths) - lengths
        out = self.session.run(None, {"input_ids": flat, "offsets": offsets.astype(np.int64)})[0]
        norm = np.linalg.norm(out, axis=1, keepdims=True)
        return out / np.maximum(norm, 1e-9)

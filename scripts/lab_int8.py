#!/usr/bin/env python3
"""Cuantización int8 del embedder sin depender del paquete `onnx`.

Lee model.safetensors (matriz [vocab, dim] F32), cuantiza por fila a int8 con
una escala por fila, y compara el recall de selección fp32 vs int8 con las
consultas independientes (coseno, pooling medio + normalización L2).

Registra en docs/lab-results.jsonl.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import struct
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(__file__))
from embed import encode, load_vocab  # noqa: E402
from shorten import DEFAULT_SKILLS_DIR, TRIGGER, read_description, sentences  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "..", "docs", "lab-results.jsonl")


def read_safetensors(path: str) -> np.ndarray:
    with open(path, "rb") as f:
        n = struct.unpack("<Q", f.read(8))[0]
        header = json.loads(f.read(n))
        header.pop("__metadata__", None)
        key, info = next(iter(header.items()))
        start, end = info["data_offsets"]
        raw = f.read(end - start)
    return np.frombuffer(raw, dtype=np.float32).reshape(info["shape"])


def embed_texts(texts, matrix, vocab, dim):
    out = np.zeros((len(texts), dim), dtype=np.float32)
    for i, t in enumerate(texts):
        ids = [j for j in encode(t, vocab) if j < matrix.shape[0]]
        if ids:
            out[i] = matrix[ids].mean(axis=0)
        n = np.linalg.norm(out[i]) or 1
        out[i] /= n
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model-dir", default=os.path.join(os.path.dirname(__file__), "..", "models", "potion-base-8M"))
    ap.add_argument("--out", default=OUT)
    args = ap.parse_args()

    emb = read_safetensors(os.path.join(args.model_dir, "model.safetensors"))
    vocab = load_vocab(os.path.join(args.model_dir, "vocab.txt"))
    dim = emb.shape[1]

    scale = np.abs(emb).max(axis=1) / 127.0
    q = np.round(emb / scale[:, None]).astype(np.int8)
    deq = q.astype(np.float32) * scale[:, None]
    err = float(np.abs(deq - emb).mean())

    corpus = []
    for f in sorted(glob.glob(DEFAULT_SKILLS_DIR + "/**/SKILL.md", recursive=True)):
        desc = read_description(f)
        if desc:
            corpus.append((os.path.basename(os.path.dirname(f)), desc))
    ids = [i for i, _ in corpus]
    descs = [d for _, d in corpus]

    queries, labels = [], []
    name_tokens = [set(t.lower() for t in __import__("re").findall(r"[a-z0-9][a-z0-9_+-]{1,}", i)) for i in ids]
    for i, d in enumerate(descs):
        parts = sentences(d)
        trig = next((s for s in parts if TRIGGER.search(s)), None)
        if not trig:
            continue
        first = set(__import__("re").findall(r"[a-z0-9][a-z0-9_+-]{1,}", parts[0].lower())) if parts else set()
        rest = [t for t in __import__("re").findall(r"[a-z0-9][a-z0-9_+-]{1,}", trig.lower()) if t not in first and t not in name_tokens[i]]
        if len(rest) >= 3:
            queries.append(" ".join(rest))
            labels.append(i)

    rows = []
    for label, matrix in (("fp32", emb), ("int8", deq)):
        docs = embed_texts(descs, matrix, vocab, dim)
        qs = embed_texts(queries, matrix, vocab, dim)
        sims = qs @ docs.T
        rankings = [list(map(int, (-s).argsort())) for s in sims]
        r = {k: sum(1 for o, lab in zip(rankings, labels) if lab in o[:k]) / len(labels) for k in (1, 5, 20)}
        size = emb.size * (1 if label == "fp32" else 1) + (emb.shape[0] * 4 if label == "int8" else 0)
        row = {"exp": "quantization", "model": "potion-base-8M", "precision": label, "dim": dim,
               "r1": round(r[1], 4), "r5": round(r[5], 4), "r20": round(r[20], 4),
               "bytes": int(emb.shape[0] * dim * (4 if label == "fp32" else 1) + (emb.shape[0] * 4 if label == "int8" else 0)),
               "mean_abs_error": round(err, 5) if label == "int8" else 0}
        rows.append(row)
        print(f"{label:4s} dim={dim} R@1={r[1]:.1%} R@5={r[5]:.1%} R@20={r[20]:.1%} bytes={row['bytes']/1e6:.2f}MB")

    with open(args.out, "a", encoding="utf-8") as o:
        for row in rows:
            o.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"\n{len(rows)} filas registradas · consultas indep={len(queries)} · error medio int8={err:.4f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

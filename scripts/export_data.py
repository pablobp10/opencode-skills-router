#!/usr/bin/env python3
"""Extrae los datos del plugin opencode-skills-router (uso en desarrollo).

Lee potion-base-2M (safetensors) y vocab.txt, cuantiza por fila a int8 y escribe:
  data/embeddings.i8   matriz [vocab, 64] int8
  data/scales.f32      escala por fila (float32)
  data/vocab.txt       vocabulario WordPiece
  data/meta.json       dimensiones y estadísticas de error de cuantización

El plugin en runtime no necesita Python: solo lee estos binarios.
"""
from __future__ import annotations

import json
import os
import struct

import numpy as np

SRC = os.path.join(os.path.dirname(__file__), "..", "..", "resumidor", "models", "potion-base-2M")
DST = os.path.join(os.path.dirname(__file__), "..", "data")


def main() -> None:
    os.makedirs(DST, exist_ok=True)
    with open(os.path.join(SRC, "model.safetensors"), "rb") as f:
        n = struct.unpack("<Q", f.read(8))[0]
        header = json.loads(f.read(n))
        meta = header.pop("__metadata__", None) or {}
        info = header["embeddings"]
        start, end = info["data_offsets"]
        raw = f.read(end - start)
    emb = np.frombuffer(raw, dtype=np.float32).reshape(info["shape"])

    scale = np.abs(emb).max(axis=1) / 127.0
    q = np.round(emb / scale[:, None]).astype(np.int8)
    deq = q.astype(np.float32) * scale[:, None]
    err = float(np.abs(deq - emb).mean())

    q.tofile(os.path.join(DST, "embeddings.i8"))
    scale.astype(np.float32).tofile(os.path.join(DST, "scales.f32"))
    with open(os.path.join(SRC, "vocab.txt"), "rb") as src, open(os.path.join(DST, "vocab.txt"), "wb") as dst:
        dst.write(src.read())
    meta_out = {
        "vocab": int(emb.shape[0]), "dim": int(emb.shape[1]),
        "quantization": "int8 per row", "mean_abs_error": round(err, 6),
        "source": "minishlab/potion-base-2M", "metadata": meta,
    }
    with open(os.path.join(DST, "meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta_out, f, indent=2)
    print(json.dumps(meta_out, indent=2))
    print("tamaños:")
    for name in ("embeddings.i8", "scales.f32", "vocab.txt"):
        print(f"  {name}: {os.path.getsize(os.path.join(DST, name)) / 1e6:.2f} MB")


if __name__ == "__main__":
    main()

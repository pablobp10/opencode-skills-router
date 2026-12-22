#!/usr/bin/env python3
"""Técnicas de mejora de consulta sobre el conjunto independiente.

  base       BM25 con la consulta tal cual
  filtro     consulta sin términos demasiado comunes (df > 30% del corpus)
  rm3        pseudo-relevancia: expande la consulta con los términos de los
             top-10 documentos (interpolación alpha)
  rm3+rerank RM3 y después reordena el top-20 por coseno con potion-base-2M

Registra en docs/lab-results.jsonl.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(__file__))
from embed import Embedder  # noqa: E402
from evaluate import bm25, recall, tokenize  # noqa: E402
from shorten import DEFAULT_SKILLS_DIR, TRIGGER, read_description, sentences  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "..", "docs", "lab-results.jsonl")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--skills-dir", default=DEFAULT_SKILLS_DIR)
    ap.add_argument("--out", default=OUT)
    args = ap.parse_args()

    corpus = []
    for f in sorted(glob.glob(args.skills_dir + "/**/SKILL.md", recursive=True)):
        desc = read_description(f)
        if desc:
            corpus.append((os.path.basename(os.path.dirname(f)), desc))
    ids = [i for i, _ in corpus]
    descs = [d for _, d in corpus]
    tok_full = [tokenize(d) for d in descs]

    df: Counter[str] = Counter()
    for t in tok_full:
        df.update(set(t))
    n = len(tok_full)
    common = {w for w, c in df.items() if c > 0.3 * n}

    queries, labels = [], []
    name_tokens = [set(tokenize(i.replace("-", " "))) for i in ids]
    for i, d in enumerate(descs):
        parts = sentences(d)
        trig = next((s for s in parts if TRIGGER.search(s)), None)
        if not trig:
            continue
        first = set(tokenize(parts[0])) if parts else set()
        rest = [t for t in tokenize(trig) if t not in first and t not in name_tokens[i]]
        if len(rest) >= 3:
            queries.append(" ".join(rest))
            labels.append(i)

    emb = Embedder()
    doc_vecs = emb.embed(descs)

    rows = []

    def record(name: str, rankings: list[list[int]]) -> None:
        row = {"exp": "novel", "qset": "indep", "method": name, "queries": len(queries),
               "r1": round(recall(rankings, labels, ["x"] * len(labels), 1), 4),
               "r5": round(recall(rankings, labels, ["x"] * len(labels), 5), 4),
               "r20": round(recall(rankings, labels, ["x"] * len(labels), 20), 4)}
        rows.append(row)
        print(f"{name:22s} R@1={row['r1']:.1%} R@5={row['r5']:.1%} R@20={row['r20']:.1%}")

    record("base", [bm25(q, tok_full) for q in queries])
    record("filtro-comunes", [bm25(" ".join(t for t in tokenize(q) if t not in common), tok_full) for q in queries])

    def rm3(q: str, alpha: float = 0.5, k: int = 10, terms: int = 20) -> str:
        top = bm25(q, tok_full)[:k]
        fb: Counter[str] = Counter()
        for i in top:
            for t in tok_full[i]:
                if t not in common:
                    fb[t] += 1
        expanded = [t for t, _ in fb.most_common(terms)]
        reps = max(1, round((1 - alpha) / alpha))
        return q + " " + " ".join(expanded * reps)

    rm3_rank = [bm25(rm3(q), tok_full) for q in queries]
    record("rm3", rm3_rank)
    q_vecs = emb.embed(queries)
    sims = q_vecs @ doc_vecs.T
    record("rm3+rerank-coseno", [sorted(r[:20], key=lambda i: -sims[qi, i]) for qi, r in enumerate(rm3_rank)])

    with open(args.out, "a", encoding="utf-8") as o:
        for r in rows:
            o.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"\n{len(rows)} métodos registrados en {os.path.abspath(args.out)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

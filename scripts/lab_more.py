#!/usr/bin/env python3
"""Experimentos pendientes.

1. Acortadores medidos: template, greedy, mmr y tags a varios caps (BM25, indep).
2. K adaptativo: cuántas descripciones completas mostrar según la confianza
   del ranking (ratio con el mejor score, masa acumulada o codo).

Registra en docs/lab-results.jsonl.
"""
from __future__ import annotations

import glob
import json
import math
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(__file__))
from lab_experiments import greedy, idf_corpus, mmr, tags, template  # noqa: E402
from shorten import DEFAULT_SKILLS_DIR, TRIGGER, read_description, sentences  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "..", "docs", "lab-results.jsonl")
TOKEN = __import__("re").compile(r"[a-z0-9][a-z0-9_+-]{1,}")


def tokenize(t: str) -> list[str]:
    return TOKEN.findall(t.lower())


def prep(docs: list[str]) -> dict:
    toks = [tokenize(d) for d in docs]
    df: Counter[str] = Counter()
    for t in toks:
        df.update(set(t))
    n = len(toks)
    return {"toks": toks, "tfs": [Counter(t) for t in toks], "n": n,
            "avg": sum(map(len, toks)) / max(n, 1),
            "idf": {w: math.log(1 + (n - c + 0.5) / (c + 0.5)) for w, c in df.items()}}


def scores(q: str, idx: dict, k1: float = 1.5, b: float = 0.75) -> list[float]:
    out = []
    for i, tf in enumerate(idx["tfs"]):
        dl = len(idx["toks"][i])
        norm = 1 - b + b * dl / max(idx["avg"], 1)
        s = 0.0
        for t in tokenize(q):
            f = tf.get(t, 0)
            if f:
                s += idx["idf"].get(t, 0.0) * f * (k1 + 1) / (f + k1 * norm)
        out.append(s)
    return out


def main() -> int:
    corpus = []
    for f in sorted(glob.glob(DEFAULT_SKILLS_DIR + "/**/SKILL.md", recursive=True)):
        desc = read_description(f)
        if desc:
            corpus.append((os.path.basename(os.path.dirname(f)), desc))
    ids = [i for i, _ in corpus]
    descs = [d for _, d in corpus]
    idf = idf_corpus(descs)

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

    rows = []

    def recall_at(rankings: list[list[int]], k: int) -> float:
        return sum(1 for r, lab in zip(rankings, labels) if lab in r[:k]) / max(len(labels), 1)

    def record(**row) -> None:
        rows.append(row)
        print(" ".join(f"{k}={v}" for k, v in row.items() if k in ("exp", "method", "cap", "r1", "r5", "r20", "mean_k", "avg_chars")))

    # 1. Acortadores
    for name, fn in (("template", template), ("greedy", lambda d, c: greedy(d, c, idf)),
                     ("mmr", lambda d, c: mmr(d, c, idf)), ("tags", lambda d, c: tags(d, c, idf))):
        for cap in (120, 160, 200):
            docs = [fn(d, cap) for d in descs]
            idx = prep(docs)
            rankings = [[i for i in sorted(range(idx["n"]), key=lambda j: -s[j])] for s in (scores(q, idx) for q in queries)]
            record(exp="shortener", method=name, cap=cap, r1=round(recall_at(rankings, 1), 4),
                   r5=round(recall_at(rankings, 5), 4), r20=round(recall_at(rankings, 20), 4),
                   avg_chars=round(sum(map(len, docs)) / len(docs), 1))

    # 2. K adaptativo
    idx = prep(descs)
    all_scores = [scores(q, idx) for q in queries]
    orders = [sorted(range(len(s)), key=lambda j: -s[j]) for s in all_scores]

    def evaluate(strategy: str, choose) -> None:
        ks = [choose(s) for s in all_scores]
        hit = sum(1 for o, k, lab in zip(orders, ks, labels) if lab in o[:k])
        payload = sum(k * (sum(map(len, descs)) / len(descs)) for k in ks)
        record(exp="adaptive-k", method=strategy, r1=round(hit / len(labels), 4),
               mean_k=round(sum(ks) / len(ks), 1), avg_chars=round(payload / len(ks), 0))

    evaluate("fijo-10", lambda s: 10)
    evaluate("fijo-20", lambda s: 20)
    evaluate("ratio-0.5", lambda s: max(5, min(40, sum(1 for x in s if x >= 0.5 * max(s)))))
    evaluate("ratio-0.3", lambda s: max(5, min(40, sum(1 for x in s if x >= 0.3 * max(s)))))
    def mass(s):
        total, acc = sum(s), 0.0
        for i, x in enumerate(sorted(s, reverse=True)):
            acc += x
            if total and acc >= 0.9 * total:
                return max(5, min(40, i + 1))
        return 20
    evaluate("masa-90%", mass)

    with open(OUT, "a", encoding="utf-8") as o:
        for r in rows:
            o.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"\n{len(rows)} experimentos registrados · consultas indep={len(queries)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

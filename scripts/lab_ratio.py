#!/usr/bin/env python3
"""Barrido del umbral del K adaptativo y coste de mantener todos los nombres.

Para cada ratio r: se muestran las descripciones con score >= r * max(score).
Mide recall, K medio y payload (solo descripciones, y nombres + descripciones).
Registra en docs/lab-results.jsonl.
"""
from __future__ import annotations

import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from lab_more import prep, scores, tokenize  # noqa: E402
from shorten import DEFAULT_SKILLS_DIR, TRIGGER, read_description, sentences  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "..", "docs", "lab-results.jsonl")


def main() -> int:
    corpus = []
    for f in sorted(glob.glob(DEFAULT_SKILLS_DIR + "/**/SKILL.md", recursive=True)):
        desc = read_description(f)
        if desc:
            corpus.append((os.path.basename(os.path.dirname(f)), desc))
    ids = [i for i, _ in corpus]
    descs = [d for _, d in corpus]
    name_tokens = [set(tokenize(i.replace("-", " "))) for i in ids]

    queries, labels = [], []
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

    idx = prep(descs)
    all_scores = [scores(q, idx) for q in queries]
    orders = [sorted(range(len(s)), key=lambda j: -s[j]) for s in all_scores]
    avg = sum(map(len, descs)) / len(descs)
    names_chars = sum(len(i) + 1 for i in ids)

    rows = []
    for r in (0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8):
        ks = [max(3, min(40, sum(1 for x in s if x >= r * max(s)))) for s in all_scores]
        hit = sum(1 for o, k, lab in zip(orders, ks, labels) if lab in o[:k])
        payload = sum(ks) * avg
        row = {"exp": "adaptive-ratio-sweep", "ratio": r, "queries": len(labels),
               "recall": round(hit / len(labels), 4), "mean_k": round(sum(ks) / len(ks), 2),
               "payload_chars": round(payload / len(ks)),
               "payload_with_names_chars": round(names_chars + payload / len(ks))}
        rows.append(row)
        print(f"ratio={r:.1f} recall={row['recall']:.1%} K medio={row['mean_k']:5.2f} "
              f"payload={row['payload_chars']:6d} chars · con nombres={row['payload_with_names_chars']:6d} chars "
              f"(~{round(row['payload_with_names_chars']/4)} tok)")

    with open(OUT, "a", encoding="utf-8") as o:
        for row in rows:
            o.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"\n{len(rows)} umbrales registrados en {os.path.abspath(OUT)} · nombres={names_chars} chars")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

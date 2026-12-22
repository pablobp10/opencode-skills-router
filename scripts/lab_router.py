#!/usr/bin/env python3
"""Compara arquitecturas de listado con consultas independientes (sin fuga).

Configuraciones medidas por presupuesto K:
  topk-full      solo las K descripciones completas mejor rankeadas
  names+topk     todos los ids (nombres) + las K descripciones completas
  all-short      todas las descripciones recortadas (greedy)
  names+short    todos los ids + las K descripciones recortadas

Rankers: BM25, embedder estático potion-base-2M (ONNX) y fusión RRF.
Métrica: recall@K (la skill correcta está entre las K mostradas).
Registra en docs/lab-results.jsonl.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from embed import Embedder  # noqa: E402
from evaluate import bm25, recall, tokenize  # noqa: E402
from lab_experiments import idf_corpus  # noqa: E402
from shorten import DEFAULT_SKILLS_DIR, TRIGGER, greedy_shorten, read_description, sentences  # noqa: E402

OUT = os.path.join(os.path.dirname(__file__), "..", "docs", "lab-results.jsonl")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--skills-dir", default=DEFAULT_SKILLS_DIR)
    ap.add_argument("--cap", type=int, default=160)
    ap.add_argument("--out", default=OUT)
    ap.add_argument("--model-dir", default=None, help="directorio con model.onnx y vocab.txt")
    args = ap.parse_args()

    corpus = []
    for f in sorted(glob.glob(args.skills_dir + "/**/SKILL.md", recursive=True)):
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

    tok_full = [tokenize(d) for d in descs]
    bm = [bm25(q, tok_full) for q in queries]
    emb = Embedder(model_path=os.path.join(args.model_dir, "model.onnx") if args.model_dir else None,
                   vocab_path=os.path.join(args.model_dir, "vocab.txt") if args.model_dir else None)
    label = os.path.basename(os.path.normpath(args.model_dir)) if args.model_dir else "potion-base-2M"
    doc_vecs = emb.embed(descs)
    q_vecs = emb.embed(queries)
    sims = q_vecs @ doc_vecs.T
    sem = [list(map(int, (-s).argsort())) for s in sims]
    rrf = []
    for b, s in zip(bm, sem):
        score: dict[int, float] = {}
        for ranked, w in ((b, 0.5), (s, 0.5)):
            for r, doc in enumerate(ranked):
                score[doc] = score.get(doc, 0.0) + w / (60 + r)
        rrf.append(sorted(score, key=lambda i: -score[i]))

    short = [greedy_shorten(d, args.cap, idf) for d in descs]
    names_chars = sum(len(i) + 1 for i in ids)
    avg_full = sum(map(len, descs)) / len(descs)
    avg_short = sum(map(len, short)) / len(short)

    rows = []

    def record(ranker: str, K: int, arch: str, recall_k: float, chars: int) -> None:
        row = {"exp": f"arch-{ranker}", "qset": "indep", "docs": arch, "k": K, "ranker": ranker,
               "queries": len(queries), "recall_at_k": round(recall_k, 4),
               "payload_chars": chars, "payload_tokens_est": round(chars / 4)}
        rows.append(row)
        print(f"{ranker:9s} K={K:3d} {arch:12s} recall@K={recall_k:.1%} payload={chars:7d} chars (~{round(chars/4):6d} tok)")

    for ranker, rankings in (("bm25", bm), ("semantic", sem), ("rrf", rrf)):
        record(ranker, 0, "all-short", recall(rankings, labels, ["x"] * len(labels), 685), int(len(descs) * avg_short))
        for K in (5, 10, 20, 40):
            recall_k = recall(rankings, labels, ["x"] * len(labels), K)
            record(ranker, K, "topk-full", recall_k, int(K * avg_full))
            record(ranker, K, "names+topk", recall_k, int(names_chars + K * avg_full))
            record(ranker, K, "names+short", recall_k, int(names_chars + K * avg_short))

    with open(args.out, "a", encoding="utf-8") as o:
        for r in rows:
            o.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"\n{len(rows)} configuraciones registradas en {os.path.abspath(args.out)} · consultas indep={len(queries)}")
    print(f"nombres de las {len(ids)} skills: {names_chars} chars (~{round(names_chars/4)} tok) · media full={avg_full:.0f} short={avg_short:.0f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

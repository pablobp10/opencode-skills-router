#!/usr/bin/env python3
"""Evalúa la vía A: selección semántica con potion-base-2M (ONNX, 64 dims).

Variantes:
  A1 · coseno puro        rankea las 685 descripciones completas por coseno.
  A2 · rerank BM25        primera etapa: top-20 de la lista corta greedy (lo que
                          de verdad se inyecta); segunda: reordena esos 20 por
                          coseno con la descripción completa (índice en memoria).

Mismas consultas y métricas que evaluate.py. Registra en out/results.jsonl.
"""
from __future__ import annotations

import argparse
import glob
import json
import math
import os
import sys
import time
from collections import Counter

sys.path.insert(0, os.path.dirname(__file__))
from embed import Embedder  # noqa: E402
from evaluate import bm25, recall, tokenize  # noqa: E402
from shorten import DEFAULT_SKILLS_DIR, TRIGGER, greedy_shorten, read_description, sentences, shorten  # noqa: E402


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--skills-dir", default=DEFAULT_SKILLS_DIR)
    ap.add_argument("--cap", type=int, default=160)
    ap.add_argument("--lead", type=int, default=100)
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "..", "out", "results.jsonl"))
    ap.add_argument("--model-dir", default=None, help="directorio con model.onnx y vocab.txt")
    ap.add_argument("--weights", default="0.25,0.5,0.75", help="pesos de BM25 en la fusión RRF")
    args = ap.parse_args()

    corpus = []
    for f in sorted(glob.glob(args.skills_dir + "/**/SKILL.md", recursive=True)):
        sid = os.path.basename(os.path.dirname(f))
        desc = read_description(f)
        if desc:
            corpus.append((sid, desc))
    full = [d for _, d in corpus]
    short = [shorten(d, args.cap)[0] for d in full]

    df: Counter[str] = Counter()
    for d in full:
        df.update(set(tokenize(d)))
    n = max(len(corpus), 1)
    idf = {w: math.log(n / (1 + c)) for w, c in df.items()}
    greedy = [greedy_shorten(d, args.cap, idf, args.lead) for d in full]

    queries, labels, kinds = [], [], []
    for i, d in enumerate(full):
        parts = sentences(d)
        if parts:
            queries.append(parts[0]); labels.append(i); kinds.append("what")
        trig = next((s for s in parts if TRIGGER.search(s)), None)
        if trig:
            queries.append(trig); labels.append(i); kinds.append("trigger")

    emb = Embedder(model_path=os.path.join(args.model_dir, "model.onnx") if args.model_dir else None,
                   vocab_path=os.path.join(args.model_dir, "vocab.txt") if args.model_dir else None)
    model_label = os.path.basename(os.path.normpath(args.model_dir)) if args.model_dir else "potion-base-2M"
    t0 = time.time()
    doc_vecs = emb.embed(full)
    doc_ms = (time.time() - t0) * 1000
    t0 = time.time()
    q_vecs = emb.embed(queries)
    q_ms = (time.time() - t0) * 1000

    def record(variant: str, rankings: list[list[int]], extra: dict | None = None) -> dict:
        row = {
            "variant": variant, "cap": args.cap, "lead": args.lead, "ranker": "cosine", "k1": None, "b": None,
            "r1": round(recall(rankings, labels, kinds, 1), 4),
            "r5": round(recall(rankings, labels, kinds, 5), 4),
            "r20": round(recall(rankings, labels, kinds, 20), 4),
            "r1_what": round(recall(rankings, labels, kinds, 1, "what"), 4),
            "r1_trigger": round(recall(rankings, labels, kinds, 1, "trigger"), 4),
            "avg_chars": round(sum(map(len, short)) / len(short), 1),
            **(extra or {}),
        }
        print(f"{variant:44s} R@1={row['r1']:.1%} R@5={row['r5']:.1%} R@20={row['r20']:.1%} "
              f"(what {row['r1_what']:.1%} / trigger {row['r1_trigger']:.1%})")
        return row

    rows = []
    sims = q_vecs @ doc_vecs.T
    sem_rank = [list(map(int, (-s).argsort())) for s in sims]
    rows.append(record(f"A1 {model_label} · coseno puro", sem_rank,
                       {"doc_embed_ms": round(doc_ms), "query_ms": round(q_ms / max(len(queries), 1), 2)}))

    tok_greedy = [tokenize(d) for d in greedy]
    bm_rank = [bm25(q, tok_greedy) for q in queries]
    tok_full = [tokenize(d) for d in full]
    full_rank = [bm25(q, tok_full) for q in queries]

    rankings = [sorted(bm_rank[qi][:20], key=lambda i: -sims[qi, i]) for qi in range(len(queries))]
    rows.append(record(f"A2 {model_label} · rerank top-20 BM25(greedy)", rankings,
                       {"doc_embed_ms": round(doc_ms), "query_ms": round(q_ms / max(len(queries), 1), 2)}))

    def rrf(w: float) -> list[list[int]]:
        out = []
        for bm, sem in zip(bm_rank, sem_rank):
            score: dict[int, float] = {}
            for ranked, weight in ((bm, w), (sem, 1 - w)):
                for rank, doc in enumerate(ranked):
                    score[doc] = score.get(doc, 0.0) + weight / (60 + rank)
            out.append(sorted(score, key=lambda i: -score[i]))
        return out

    best = None
    for w in [float(x) for x in args.weights.split(",") if x.strip()]:
        r = rrf(w)
        row = record(f"A3 {model_label} · RRF w(BM25)={w}", r,
                     {"doc_embed_ms": round(doc_ms), "query_ms": round(q_ms / max(len(queries), 1), 2)})
        rows.append(row)
        if best is None or row["r1"] > best[1]["r1"]:
            best = (w, row, r)

    # A4: RRF -> rerank del top-20 por coseno.
    w = best[0]
    rankings = [sorted(r[:20], key=lambda i: -sims[qi, i]) for qi, r in enumerate(best[2])]
    rows.append(record(f"A4 {model_label} · RRF(w={w}) + rerank top-20 coseno", rankings,
                       {"doc_embed_ms": round(doc_ms), "query_ms": round(q_ms / max(len(queries), 1), 2)}))

    # Techo efectivo: si el top-20 falla, la búsqueda en el índice completo la recupera (V0 R@1).
    v0_r1 = recall(full_rank, labels, kinds, 1)
    r20 = best[1]["r20"]
    effective = r20 + (1 - r20) * v0_r1
    print(f"\ntecho efectivo con índice completo: {effective:.1%} (top-20 {r20:.1%} + fallback V0 {v0_r1:.1%})")

    with open(args.out, "a", encoding="utf-8") as o:
        for r in rows:
            o.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"\n{len(rows)} variantes registradas en {os.path.abspath(args.out)} ({len(queries)} consultas, {len(corpus)} skills)")
    print(f"latencia: embed de {len(full)} descripciones {doc_ms:.0f} ms · {q_ms / max(len(queries), 1):.1f} ms/consulta")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

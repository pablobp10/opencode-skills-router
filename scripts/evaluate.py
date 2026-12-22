#!/usr/bin/env python3
"""Evalúa si las descripciones recortadas siguen permitiendo encontrar la skill.

Sin IA: BM25 (y un router booleano) rankean las descripciones para cada
consulta y se mide recall@1/@5/@20 de la skill correcta, comparando
descripciones completas (V0) frente a recortadas (B).

Consultas por skill: la primera frase (qué hace) y la frase de disparador
("Use when..."), cuando existe; las métricas se separan por tipo.

Con --matrix recorre una rejilla de cap/modo/lead/parámetros BM25 y guarda
todo en out/results.jsonl.
"""
from __future__ import annotations

import argparse
import glob
import json
import math
import os
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(__file__))
from shorten import DEFAULT_SKILLS_DIR, TRIGGER, greedy_shorten, read_description, sentences, shorten  # noqa: E402

TOKEN = __import__("re").compile(r"[a-z0-9][a-z0-9_+-]{1,}")


def tokenize(text: str) -> list[str]:
    return TOKEN.findall(text.lower())


def bm25(query: str, docs: list[list[str]], k1: float = 1.5, b: float = 0.75) -> list[int]:
    n = len(docs)
    avgdl = sum(len(d) for d in docs) / max(n, 1)
    df: Counter[str] = Counter()
    for d in docs:
        df.update(set(d))
    idf = {w: math.log(1 + (n - c + 0.5) / (c + 0.5)) for w, c in df.items()}
    scores = []
    for d in docs:
        tf = Counter(d)
        s = 0.0
        for q in tokenize(query):
            f = tf.get(q, 0)
            if f:
                s += idf.get(q, 0.0) * f * (k1 + 1) / (f + k1 * (1 - b + b * len(d) / max(avgdl, 1)))
        scores.append(s)
    return sorted(range(n), key=lambda i: -scores[i])


def bool_router(query: str, docs: list[list[str]], **_: float) -> list[int]:
    q = set(tokenize(query))
    return sorted(range(len(docs)), key=lambda i: -len(q & set(docs[i])))


def recall(rankings: list[list[int]], labels: list[int], kinds: list[str], k: int, kind: str | None = None) -> float:
    pairs = [(r, lab) for r, lab, kd in zip(rankings, labels, kinds) if kind is None or kd == kind]
    return sum(1 for r, lab in pairs if lab in r[:k]) / max(len(pairs), 1)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--skills-dir", default=DEFAULT_SKILLS_DIR)
    ap.add_argument("--cap", type=int, default=160)
    ap.add_argument("--lead", type=int, default=100)
    ap.add_argument("--k1", type=float, default=1.5)
    ap.add_argument("--b", type=float, default=0.75)
    ap.add_argument("--matrix", action="store_true", help="rejilla completa de variantes")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "..", "out", "results.jsonl"))
    args = ap.parse_args()

    corpus = []
    for f in sorted(glob.glob(args.skills_dir + "/**/SKILL.md", recursive=True)):
        sid = os.path.basename(os.path.dirname(f))
        desc = read_description(f)
        if desc:
            corpus.append((sid, desc))

    full = [d for _, d in corpus]
    df: Counter[str] = Counter()
    for _, d in corpus:
        df.update(set(tokenize(d)))
    n = max(len(corpus), 1)
    idf = {w: math.log(n / (1 + c)) for w, c in df.items()}

    queries, labels, kinds = [], [], []
    for i, (_, desc) in enumerate(corpus):
        parts = sentences(desc)
        if parts:
            queries.append(parts[0])
            labels.append(i)
            kinds.append("what")
        trig = next((s for s in parts if TRIGGER.search(s)), None)
        if trig:
            queries.append(trig)
            labels.append(i)
            kinds.append("trigger")

    tok_full = [tokenize(d) for d in full]

    def run(name: str, docs_text: list[str], ranker, cap: int | None, lead: int | None, k1: float, b: float) -> dict:
        docs = [tokenize(d) for d in docs_text]
        rankings = [ranker(q, docs, k1=k1, b=b) for q in queries]
        row = {
            "variant": name, "cap": cap, "lead": lead, "ranker": ranker.__name__, "k1": k1, "b": b,
            "r1": round(recall(rankings, labels, kinds, 1), 4),
            "r5": round(recall(rankings, labels, kinds, 5), 4),
            "r20": round(recall(rankings, labels, kinds, 20), 4),
            "r1_what": round(recall(rankings, labels, kinds, 1, "what"), 4),
            "r1_trigger": round(recall(rankings, labels, kinds, 1, "trigger"), 4),
            "avg_chars": round(sum(map(len, docs_text)) / len(docs_text), 1),
        }
        print(f"{name:42s} cap={str(cap):>4s} lead={str(lead):>4s} k1={k1:<4} b={b:<5} "
              f"R@1={row['r1']:.1%} R@5={row['r5']:.1%} R@20={row['r20']:.1%} "
              f"(what {row['r1_what']:.1%} / trigger {row['r1_trigger']:.1%}) chars={row['avg_chars']}")
        return row

    rows: list[dict] = []
    if args.matrix:
        rows.append(run("V0 completo · BM25", full, bm25, None, None, 1.5, 0.75))
        rows.append(run("V0 completo · BM25 k1=1.2 b=0.5", full, bm25, None, None, 1.2, 0.5))
        for cap in (100, 120, 160, 200, 250, 300):
            rows.append(run("plantilla · BM25", [shorten(d, cap)[0] for d in full], bm25, cap, None, 1.5, 0.75))
            for lead in (60, 100, 140):
                rows.append(run("greedy · BM25", [greedy_shorten(d, cap, idf, lead) for d in full], bm25, cap, lead, 1.5, 0.75))
            rows.append(run("greedy · BM25 k1=1.2 b=0.5",
                            [greedy_shorten(d, cap, idf, 100) for d in full], bm25, cap, 100, 1.2, 0.5))
        rows.append(run("plantilla · router booleano", [shorten(d, 160)[0] for d in full], bool_router, 160, None, 0, 0))
    else:
        rows.append(run("V0 completo · BM25", full, bm25, None, None, args.k1, args.b))
        rows.append(run("plantilla · BM25", [shorten(d, args.cap)[0] for d in full], bm25, args.cap, None, args.k1, args.b))
        rows.append(run("greedy · BM25", [greedy_shorten(d, args.cap, idf, args.lead) for d in full], bm25, args.cap, args.lead, args.k1, args.b))
        rows.append(run("plantilla · router booleano", [shorten(d, args.cap)[0] for d in full], bool_router, args.cap, None, 0, 0))

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "a", encoding="utf-8") as o:
        for r in rows:
            o.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"\n{len(rows)} variantes registradas en {os.path.abspath(args.out)} ({len(queries)} consultas, {len(corpus)} skills)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

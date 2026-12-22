#!/usr/bin/env python3
"""Laboratorio de experimentos para enrutar y acortar skills.

Registra cada variante en docs/lab-results.jsonl (una fila por experimento).
Sin dependencias más allá de la librería estándar.

Conjuntos de consultas:
  leaky   primera frase + frase de disparador (como en evaluaciones previas)
  indep   frase de disparador sin los términos que ya aparecen en la primera
          frase o en el nombre de la skill (evita la fuga definición-consulta)

Métodos de ranking:
  bm25, bm25+, bm25l, tfidf-coseno, char3-coseno, bm25-stem, bm25-campo
Métodos de acortado:
  template, greedy (IDF), mmr (IDF + novedad), tags (frase + palabras clave)
"""
from __future__ import annotations

import argparse
import glob
import json
import math
import os
import random
import re
from collections import Counter

TOKEN = re.compile(r"[a-z0-9][a-z0-9_+-]{1,}")
TRIGGER = re.compile(
    r"(?i)\b(use (?:it |this )?when|use for|use this when|triggers? on|invoke when|when the user|don'?t use when|do not use when)\b"
)
SKILLS_DIR = os.path.expanduser("~/.config/opencode/skills")
OUT = os.path.join(os.path.dirname(__file__), "..", "docs", "lab-results.jsonl")


def tokenize(text: str) -> list[str]:
    return TOKEN.findall(text.lower())


def stem(w: str) -> str:
    for suf in ("ational", "ations", "ation", "ings", "ing", "ers", "er", "ies", "ied", "es", "ed", "s"):
        if w.endswith(suf) and len(w) - len(suf) >= 4:
            return w[: -len(suf)]
    return w


def sentences(text: str) -> list[str]:
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]


def read_description(path: str) -> str | None:
    text = open(path, encoding="utf-8", errors="replace").read()
    if not text.startswith("---") or text.count("---") < 2:
        return None
    fm = text.split("---", 2)[1]
    m = re.search(r"(?m)^description:\s*(.+?)(?=^\S|\Z)", fm, re.S)
    if not m:
        return None
    desc = re.sub(r"^[>|]-?\s*", "", m.group(1).strip())
    return re.sub(r"\s+", " ", desc).strip().strip("\"'")


def load_corpus(d: str) -> list[tuple[str, str]]:
    out = []
    for f in sorted(glob.glob(d + "/**/SKILL.md", recursive=True)):
        desc = read_description(f)
        if desc:
            out.append((os.path.basename(os.path.dirname(f)), desc))
    return out


# ----------------------------- acortadores ---------------------------------
def idf_corpus(descs: list[str]) -> dict[str, float]:
    df: Counter[str] = Counter()
    for d in descs:
        df.update(set(tokenize(d)))
    n = max(len(descs), 1)
    return {w: math.log(n / (1 + c)) for w, c in df.items()}


def template(d: str, cap: int) -> str:
    if len(d) <= cap:
        return d
    parts = sentences(d)
    kept = [parts[0]] if parts else []
    if parts and not any(TRIGGER.search(k) for k in kept):
        t = next((s for s in parts[1:] if TRIGGER.search(s)), None)
        if t:
            kept.append(t)
    out = " ".join(kept)
    if len(out) > cap:
        cut = out[:cap]
        ms = list(re.finditer(r"[.!?](?:\s|$)", cut))
        out = cut[: ms[-1].end()].strip() if ms and ms[-1].end() >= cap * 0.45 else cut.rsplit(" ", 1)[0].rstrip(" ,;:-") + "…"
    return out


def greedy(d: str, cap: int, idf: dict[str, float], lead: int = 100) -> str:
    parts = sentences(d)
    if not parts:
        return ""
    chosen = [parts[0][:lead].rstrip(" ,;:-")]
    covered = set(tokenize(" ".join(chosen)))
    pend = parts[1:]
    while pend:
        best, bg = None, 0
        for s in pend:
            g = sum(idf.get(t, 1) for t in set(tokenize(s)) - covered)
            if g > bg:
                best, bg = s, g
        if not best:
            break
        if len(" ".join(chosen)) + len(best) + 1 > cap:
            room = cap - len(" ".join(chosen)) - 2
            if room > 40:
                chosen.append(best[:room].rsplit(" ", 1)[0].rstrip(" ,;:-") + "…")
            break
        chosen.append(best)
        covered |= set(tokenize(best))
        pend.remove(best)
    return " ".join(chosen)


def mmr(d: str, cap: int, idf: dict[str, float], lam: float = 0.7, lead: int = 80) -> str:
    parts = sentences(d)
    if not parts:
        return ""
    chosen = [parts[0][:lead].rstrip(" ,;:-")]
    covered = set(tokenize(" ".join(chosen)))
    pend = parts[1:]
    while pend:
        best, bs = None, -1e9
        for s in pend:
            toks = set(tokenize(s))
            gain = sum(idf.get(t, 1) for t in toks - covered)
            red = len(toks & covered) / max(len(toks), 1)
            sc = lam * gain - (1 - lam) * red * 10
            if sc > bs:
                best, bs = s, sc
        if best is None:
            break
        if len(" ".join(chosen)) + len(best) + 1 > cap:
            room = cap - len(" ".join(chosen)) - 2
            if room > 40:
                chosen.append(best[:room].rsplit(" ", 1)[0].rstrip(" ,;:-") + "…")
            break
        chosen.append(best)
        covered |= set(tokenize(best))
        pend.remove(best)
    return " ".join(chosen)


def tags(d: str, cap: int, idf: dict[str, float]) -> str:
    head = template(d, max(40, cap // 2))
    toks = [t for t in dict.fromkeys(tokenize(d)) if idf.get(t, 0) > 0]
    toks.sort(key=lambda t: -idf.get(t, 0))
    chosen: list[str] = []
    for t in toks:
        if len(head) + sum(len(x) + 2 for x in chosen) + len(t) + 2 > cap:
            break
        chosen.append(t)
    return head + (" · " + ", ".join(chosen) if chosen else "")


# ------------------------------- rankers -----------------------------------
def prep(docs: list[str]) -> dict:
    toks = [tokenize(d) for d in docs]
    df: Counter[str] = Counter()
    for t in toks:
        df.update(set(t))
    n = len(toks)
    avg = sum(map(len, toks)) / max(n, 1)
    return {
        "toks": toks, "tfs": [Counter(t) for t in toks], "n": n, "avg": avg,
        "idf": {w: math.log(1 + (n - c + 0.5) / (c + 0.5)) for w, c in df.items()},
    }


def rank_bm25(q: str, idx: dict, k1: float = 1.5, b: float = 0.75, variant: str = "bm25", delta: float = 1.0) -> list[int]:
    qs = tokenize(q)
    scores = []
    for i, tf in enumerate(idx["tfs"]):
        dl = len(idx["toks"][i])
        norm = 1 - b + b * dl / max(idx["avg"], 1)
        s = 0.0
        for t in qs:
            f = tf.get(t, 0)
            if not f:
                continue
            idf = idx["idf"].get(t, 0.0)
            if variant == "bm25":
                s += idf * f * (k1 + 1) / (f + k1 * norm)
            elif variant == "bm25+":
                s += idf * (delta + f * (k1 + 1) / (f + k1 * norm))
            elif variant == "bm25l":
                ctd = f / norm
                s += idf * (k1 + 1) * (ctd + delta) / (k1 + ctd + delta)
        scores.append(s)
    return sorted(range(len(scores)), key=lambda i: -scores[i])


def vectorize(text: str, idf: dict[str, float]) -> Counter:
    tf = Counter(tokenize(text))
    return Counter({t: (1 + math.log(c)) * idf.get(t, 0.0) for t, c in tf.items()})


def rank_vector(q: str, docs: list[str], idf: dict[str, float]) -> list[int]:
    qv = vectorize(q, idf)
    qn = math.sqrt(sum(v * v for v in qv.values())) or 1
    scores = []
    for d in docs:
        dv = vectorize(d, idf)
        dn = math.sqrt(sum(v * v for v in dv.values())) or 1
        scores.append(sum(qv[t] * dv[t] for t in qv) / (qn * dn))
    return sorted(range(len(docs)), key=lambda i: -scores[i])


def char_ngrams(text: str, n: int = 3) -> Counter:
    t = re.sub(r"\s+", " ", text.lower())
    return Counter(t[i : i + n] for i in range(len(t) - n + 1))


def rank_char3(q: str, docs: list[str]) -> list[int]:
    qv = char_ngrams(q)
    qn = math.sqrt(sum(v * v for v in qv.values())) or 1
    scores = []
    for d in docs:
        dv = char_ngrams(d)
        dn = math.sqrt(sum(v * v for v in dv.values())) or 1
        scores.append(sum(qv[t] * dv[t] for t in qv) / (qn * dn))
    return sorted(range(len(docs)), key=lambda i: -scores[i])


# -------------------------------- métricas ---------------------------------
def recall_at(rankings: list[list[int]], labels: list[int], k: int) -> float:
    return sum(1 for r, lab in zip(rankings, labels) if lab in r[:k]) / max(len(labels), 1)


def bootstrap_ci(rankings: list[list[int]], labels: list[int], k: int = 1, rounds: int = 500, seed: int = 7) -> tuple[float, float]:
    rng = random.Random(seed)
    hits = [1 if lab in r[:k] else 0 for r, lab in zip(rankings, labels)]
    means = []
    for _ in range(rounds):
        means.append(sum(hits[rng.randrange(len(hits))] for _ in range(len(hits))) / len(hits))
    means.sort()
    return means[int(0.025 * rounds)], means[int(0.975 * rounds)]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--skills-dir", default=SKILLS_DIR)
    ap.add_argument("--cap", type=int, default=160)
    ap.add_argument("--out", default=OUT)
    args = ap.parse_args()

    corpus = load_corpus(args.skills_dir)
    ids = [i for i, _ in corpus]
    descs = [d for _, d in corpus]
    idf = idf_corpus(descs)
    name_tokens = [set(tokenize(i.replace("-", " "))) for i in ids]

    qsets: dict[str, tuple[list[str], list[int]]] = {"leaky": ([], []), "indep": ([], [])}
    for i, d in enumerate(descs):
        parts = sentences(d)
        if parts:
            qsets["leaky"][0].append(parts[0])
            qsets["leaky"][1].append(i)
        trig = next((s for s in parts if TRIGGER.search(s)), None)
        if trig:
            qsets["leaky"][0].append(trig)
            qsets["leaky"][1].append(i)
            first = set(tokenize(parts[0])) if parts else set()
            rest = [t for t in tokenize(trig) if t not in first and t not in name_tokens[i]]
            if len(rest) >= 3:
                qsets["indep"][0].append(" ".join(rest))
                qsets["indep"][1].append(i)

    doc_sets = {
        "full": descs,
        "template": [template(d, args.cap) for d in descs],
        "greedy": [greedy(d, args.cap, idf) for d in descs],
        "mmr": [mmr(d, args.cap, idf) for d in descs],
        "tags": [tags(d, args.cap, idf) for d in descs],
    }

    rows = []

    def record(exp: str, qset: str, docs_name: str, ranker: str, rankings: list[list[int]]) -> None:
        queries, labels = qsets[qset]
        lo, hi = bootstrap_ci(rankings, labels)
        row = {
            "exp": exp, "qset": qset, "docs": docs_name, "ranker": ranker, "queries": len(queries),
            "r1": round(recall_at(rankings, labels, 1), 4),
            "r5": round(recall_at(rankings, labels, 5), 4),
            "r20": round(recall_at(rankings, labels, 20), 4),
            "r1_ci95": [round(lo, 4), round(hi, 4)],
            "avg_chars": round(sum(len(d) for d in doc_sets[docs_name]) / len(descs), 1),
        }
        rows.append(row)
        print(f"{exp:34s} {qset:6s} {docs_name:9s} R@1={row['r1']:.1%} [{lo:.1%},{hi:.1%}] R@5={row['r5']:.1%} R@20={row['r20']:.1%} chars={row['avg_chars']}")

    # Fase 1: rankers sobre documento completo y recortado
    for docs_name in ("full", "greedy"):
        idx = prep(doc_sets[docs_name])
        for qset, (queries, _) in qsets.items():
            record("bm25", qset, docs_name, "bm25", [rank_bm25(q, idx) for q in queries])
            record("bm25+", qset, docs_name, "bm25+", [rank_bm25(q, idx, variant="bm25+") for q in queries])
            record("bm25l", qset, docs_name, "bm25l", [rank_bm25(q, idx, variant="bm25l") for q in queries])
            record("tfidf-coseno", qset, docs_name, "tfidf", [rank_vector(q, doc_sets[docs_name], idx["idf"]) for q in queries])
            if docs_name == "full":
                record("char3-coseno", qset, docs_name, "char3", [rank_char3(q, doc_sets[docs_name]) for q in queries])

    # Fase 2: stemming y peso por campo de nombre
    stemmed = [" ".join(stem(t) for t in tokenize(d)) for d in descs]
    doc_sets["stem"] = stemmed
    idx = prep(stemmed)
    for qset, (queries, _) in qsets.items():
        record("bm25-stem", qset, "stem", "bm25", [rank_bm25(" ".join(stem(t) for t in tokenize(q)), idx) for q in queries])
    field = [" ".join(tokenize(d) + tokenize(ids[i].replace("-", " ")) * 3) for i, d in enumerate(descs)]
    doc_sets["field"] = field
    idx = prep(field)
    for qset, (queries, _) in qsets.items():
        record("bm25-campo-nombre-x3", qset, "field", "bm25", [rank_bm25(q, idx) for q in queries])

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "a", encoding="utf-8") as o:
        for r in rows:
            o.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"\n{len(rows)} experimentos registrados en {os.path.abspath(args.out)}")
    print(f"consultas: leaky={len(qsets['leaky'][0])} indep={len(qsets['indep'][0])} · skills={len(corpus)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

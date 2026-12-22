#!/usr/bin/env python3
"""Acorta descripciones de skills con plantillas deterministas (sin IA).

Regla: primera frase (qué hace) + primera frase de disparador (Use when /
Triggers on...) + cap por longitud. Valida que se conservan las palabras
clave distintivas de la original.

No modifica las skills reales: escribe un JSONL en out/.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import re

STOP = set(
    "the a an of for to in on with and or by from is are be as at it its this that your you when use used using "
    "can not no if then than into via any all more most such only also just but so own same other each".split()
)
TRIGGER = re.compile(
    r"(?i)\b(use (?:it |this )?when|use for|use this when|triggers? on|invoke when|when the user|don'?t use when|do not use when)\b"
)
DEFAULT_SKILLS_DIR = os.path.expanduser("~/.config/opencode/skills")


def sentences(text: str) -> list[str]:
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s.strip()]


def keywords(text: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9][a-z0-9_+-]{3,}", text.lower()) if w not in STOP}


def shorten(desc: str, cap: int) -> tuple[str, str]:
    desc = re.sub(r"\s+", " ", desc).strip()
    if len(desc) <= cap:
        return desc, "short"
    parts = sentences(desc)
    kept: list[str] = [parts[0]] if parts else []
    has_trigger = any(TRIGGER.search(k) for k in kept)
    for s in parts[1:]:
        if not has_trigger and TRIGGER.search(s):
            kept.append(s)
            has_trigger = True
    out = " ".join(kept)
    if len(out) > cap:
        cut = out[:cap]
        m = list(re.finditer(r"[.!?](?:\s|$)", cut))
        if m and m[-1].end() >= cap * 0.45:
            out = cut[: m[-1].end()].strip()
        else:
            out = cut.rsplit(" ", 1)[0].rstrip(" ,;:-") + "…"
    return out, "template"


def greedy_shorten(desc: str, cap: int, idf: dict[str, float], lead: int = 100) -> str:
    """Selección extractiva: primera frase acotada + frases que más IDF nuevo aportan."""
    parts = sentences(desc)
    if not parts:
        return ""
    chosen = [parts[0][:lead].rstrip(" ,;:-")]
    covered = set(re.findall(r"[a-z0-9][a-z0-9_+-]{1,}", " ".join(chosen).lower()))
    pending = parts[1:]
    while pending:
        best, best_gain = None, 0.0
        for s in pending:
            gain = sum(idf.get(t, 1.0) for t in set(re.findall(r"[a-z0-9][a-z0-9_+-]{1,}", s.lower())) - covered)
            if gain > best_gain:
                best, best_gain = s, gain
        if best is None:
            break
        candidate = " ".join(chosen + [best])
        if len(candidate) > cap:
            room = cap - len(" ".join(chosen)) - 2
            if room > 40:
                chosen.append(best[:room].rsplit(" ", 1)[0].rstrip(" ,;:-") + "…")
            break
        chosen.append(best)
        covered |= set(re.findall(r"[a-z0-9][a-z0-9_+-]{1,}", best.lower()))
        pending.remove(best)
    return " ".join(chosen)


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


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--skills-dir", default=DEFAULT_SKILLS_DIR)
    ap.add_argument("--cap", type=int, default=160)
    ap.add_argument("--mode", choices=["template", "greedy"], default="greedy",
                    help="template: primera frase + disparador; greedy: selección extractiva por IDF")
    ap.add_argument("--lead", type=int, default=100, help="presupuesto de la primera frase en modo greedy")
    ap.add_argument("--min-keep", type=float, default=0.6, help="fracción mínima de peso IDF conservado")
    ap.add_argument("--dry-run", action="store_true", help="solo estadísticas, no escribe el JSONL")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "..", "out", "short-descriptions.jsonl"))
    args = ap.parse_args()

    corpus = []
    for f in sorted(glob.glob(args.skills_dir + "/**/SKILL.md", recursive=True)):
        sid = os.path.basename(os.path.dirname(f))
        desc = read_description(f)
        if desc:
            corpus.append((sid, desc))

    # IDF: un término que aparece en casi todas las skills apenas discrimina.
    import math
    df: dict[str, int] = {}
    for _, desc in corpus:
        for w in keywords(desc):
            df[w] = df.get(w, 0) + 1
    n = max(len(corpus), 1)
    idf = {w: math.log(n / (1 + d)) for w, d in df.items()}

    rows, ok, low = [], 0, 0
    before = after = 0
    for sid, desc in corpus:
        if args.mode == "greedy":
            short, how = greedy_shorten(desc, args.cap, idf, lead=args.lead), "greedy"
        else:
            short, how = shorten(desc, args.cap)
        k0, k1 = keywords(desc), keywords(short)
        total = sum(idf.get(w, 1.0) for w in k0) or 1.0
        keep = sum(idf.get(w, 1.0) for w in k0 & k1) / total
        status = "ok" if keep >= args.min_keep else "LOW-KEEP"
        ok += status == "ok"
        low += status != "ok"
        before += len(desc)
        after += len(short)
        rows.append({"id": sid, "how": how, "keep": round(keep, 2), "status": status,
                     "before": len(desc), "after": len(short), "short": short})

    if not args.dry_run:
        os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
        with open(args.out, "w", encoding="utf-8") as o:
            for r in rows:
                o.write(json.dumps(r, ensure_ascii=False) + "\n")

    pct = 100 * (before - after) / max(before, 1)
    print(f"{len(rows)} skills | antes {before} chars | después {after} chars | ahorro {pct:.1f}%")
    print(f"validación de palabras clave: ok={ok} low-keep={low} (umbral {args.min_keep:.0%})")
    for r in sorted(rows, key=lambda x: x["keep"])[:5]:
        print(f"  ⚠ {r['id']}: keep={r['keep']} {r['before']}→{r['after']} :: {r['short'][:110]}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

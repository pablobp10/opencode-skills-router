#!/usr/bin/env python3
"""Genera un índice completo de skills (id + descripción íntegra) para grep.

La idea del router sin IA: el modelo ve una línea corta por skill y, si
necesita el detalle, busca aquí con grep/search.
"""
from __future__ import annotations

import argparse
import glob
import os

DEFAULT_SKILLS_DIR = os.path.expanduser("~/.config/opencode/skills")


def read_description(path: str) -> str | None:
    import re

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
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--skills-dir", default=DEFAULT_SKILLS_DIR)
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "..", "out", "skills-index.md"))
    args = ap.parse_args()

    entries = []
    for f in sorted(glob.glob(args.skills_dir + "/**/SKILL.md", recursive=True)):
        sid = os.path.basename(os.path.dirname(f))
        desc = read_description(f)
        if desc:
            entries.append((sid, desc, f))

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as o:
        o.write("# Índice de skills (descripción completa)\n\n")
        o.write("Busca con: `grep -i '<palabra>' skills-index.md`\n\n")
        for sid, desc, f in entries:
            o.write(f"## {sid}\n\n{desc}\n\n`{f}`\n\n")
    print(f"{len(entries)} skills indexadas en {os.path.abspath(args.out)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

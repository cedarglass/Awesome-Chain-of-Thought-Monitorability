#!/usr/bin/env python3
"""Check data/papers.yaml against data/themes.yaml. Exits non-zero on any error.

Usage: python scripts/validate.py
"""
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
TYPES = {"paper", "blog", "lab-report"}
REQUIRED = ["key", "title", "type", "home", "tldr", "bibtex"]


def main():
    themes = yaml.safe_load((ROOT / "data/themes.yaml").read_text())
    papers = yaml.safe_load((ROOT / "data/papers.yaml").read_text()) or []
    valid = {t["slug"]: {s["slug"] for s in t["subtopics"]} for t in themes}
    errors, keys, arx, titles = [], {}, {}, {}
    for t in themes:
        if not t.get("category"):
            errors.append(f"[theme {t['slug']}] missing category")

    def err(p, msg):
        errors.append(f"[{p.get('key', '?')}] {msg}")

    for p in papers:
        for f in REQUIRED:
            if not p.get(f):
                err(p, f"missing {f}")
        k = p.get("key", "")
        if k in keys:
            err(p, "duplicate key")
        keys[k] = 1
        if not re.fullmatch(r"[A-Za-z0-9_:\-]+", k or ""):
            err(p, "key has invalid characters")
        if p.get("type") not in TYPES:
            err(p, f"type must be one of {sorted(TYPES)}")
        links = p.get("links") or {}
        if not any(links.get(x) for x in ("arxiv", "openreview", "url")):
            err(p, "needs at least one of links.arxiv / links.openreview / links.url")
        a = links.get("arxiv")
        if a:
            if not re.fullmatch(r"\d{4}\.\d{4,5}", a):
                err(p, f"bad arXiv id {a}")
            if a in arx:
                err(p, f"duplicate arXiv id {a} (also {arx[a]})")
            arx[a] = k
        t = re.sub(r"[^a-z0-9]", "", (p.get("title") or "").lower())
        if t in titles:
            err(p, f"duplicate title (also {titles[t]})")
        titles[t] = k
        d = str(p.get("date") or "")
        if not re.fullmatch(r"\d{4}(-\d{2}(-\d{2})?)?", d):
            err(p, f"date must be YYYY, YYYY-MM or YYYY-MM-DD, got {d!r}")
        h = p.get("home") or {}
        if h.get("theme") not in valid or h.get("subtopic") not in valid.get(h.get("theme"), ()):
            err(p, f"unknown home {h}")
        for x in p.get("also") or []:
            if x.get("theme") not in valid or x.get("subtopic") not in valid.get(x.get("theme"), ()):
                err(p, f"unknown also {x}")
            if x == h:
                err(p, "also repeats home")
        bk = re.match(r"\s*@\w+\{([^,]+),", p.get("bibtex") or "")
        if not bk or bk.group(1).strip() != k:
            err(p, "bibtex key does not match key")
    if errors:
        print("\n".join(errors))
        print(f"\n{len(errors)} error(s)")
        return 1
    print(f"ok: {len(papers)} papers, {len(themes)} themes")
    return 0


if __name__ == "__main__":
    sys.exit(main())

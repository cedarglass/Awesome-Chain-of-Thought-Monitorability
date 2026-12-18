#!/usr/bin/env python3
"""Weekly update, step 4 (no model): apply an agent's decisions.yaml to the data files.

Usage: python scripts/add_entries.py maintenance/runs/<date>
"""
import datetime
import json
import pathlib
import re
import sys
import unicodedata

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
STOP = {"a", "an", "the", "on", "of", "in", "for", "to", "and", "is", "are", "can", "do", "does", "when", "what",
        "how", "why", "not", "your", "our", "with", "from", "by", "at", "be", "it", "its", "as", "via", "towards", "toward"}
GENERIC = {"chain", "thought", "thoughts", "cot", "cots", "llm", "llms", "language", "languages", "model", "models",
           "large", "reasoning", "monitoring", "monitor", "monitors", "monitorability", "using", "ai", "lm", "lms",
           "study", "evidence", "analysis", "understanding", "measuring", "evaluating", "investigating",
           "new", "case", "beyond", "more", "less", "than", "into", "their", "they", "own", "gpt"}


def ascii_(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()


def make_key(authors, date, title, used):
    last = re.sub(r"[^a-z0-9]", "", ascii_(authors[0].split()[-1] if authors else "anon").lower()) or "anon"
    allw = [w for w in re.findall(r"[a-z0-9]+", ascii_(title).lower()) if w not in STOP]
    words = [w for w in allw if w not in GENERIC and len(w) > 2] or allw
    base = f"{last}{str(date)[:4]}{words[0] if words else 'x'}"
    k, i = base, 0
    while k in used:
        i += 1
        k = base + "abcdefghijklmnopqrstuvwxyz"[i - 1]
    used.add(k)
    return k


def bibesc(s):
    return s.replace("&", r"\&").replace("%", r"\%").replace("#", r"\#")


def bibtex(key, title, authors, date, links, venue):
    f = [f"  title = {{{{{bibesc(title)}}}}}", f"  author = {{{' and '.join(authors) or 'Anonymous'}}}",
         f"  year = {{{str(date)[:4]}}}"]
    if links.get("arxiv"):
        f += [f"  eprint = {{{links['arxiv']}}}", "  archivePrefix = {arXiv}", f"  url = {{https://arxiv.org/abs/{links['arxiv']}}}"]
    else:
        f.append(f"  howpublished = {{\\url{{{links.get('url') or links.get('openreview', '')}}}}}")
    if venue:
        f.append(f"  note = {{{bibesc(venue)}}}")
    return "@misc{" + key + ",\n" + ",\n".join(f) + "\n}"


class Dumper(yaml.SafeDumper):
    pass


Dumper.add_representer(str, lambda d, s: d.represent_scalar("tag:yaml.org,2002:str", s, style="|" if "\n" in s else None))


def main():
    run = pathlib.Path(sys.argv[1])
    cands = json.loads((run / "candidates.json").read_text())
    decisions = []
    for name in ("decisions.yaml", "decisions_manual.yaml"):  # manual sweep may be written separately
        if (run / name).exists():
            decisions += yaml.safe_load((run / name).read_text()) or []
    pf, ef = ROOT / "data/papers.yaml", ROOT / "data/excluded.yaml"
    header = "".join(l + "\n" for l in pf.read_text().splitlines() if l.startswith("#")) + "\n"
    papers = yaml.safe_load(pf.read_text()) or []
    excluded = yaml.safe_load(ef.read_text()) or []
    used = {p["key"] for p in papers}
    seen = {c["cand"] for c in decisions}
    undecided = [k for k in cands if k not in seen]
    if undecided:
        sys.exit(f"{len(undecided)} candidates have no decision, e.g. {undecided[:5]}")
    added, rejected = [], 0
    today = datetime.date.today().isoformat()
    for d in decisions:
        c = cands.get(d["cand"], {})
        if not d.get("include"):
            excluded.append({"title": d.get("title") or c.get("title"), "arxiv": c.get("arxiv"),
                             "url": c.get("url") or (d.get("links") or {}).get("url"),
                             "reason": d.get("reason", ""), "date_excluded": today})
            rejected += 1
            continue
        links = {k: v for k, v in (d.get("links") or {}).items() if v}
        if c.get("arxiv"):
            links.setdefault("arxiv", c["arxiv"])
        elif c.get("url"):
            links.setdefault("url", c["url"])
        title = (d.get("title") or c["title"]).strip()
        authors = d.get("authors") or c.get("authors") or []
        date = str(d.get("date") or c.get("date") or "")
        venue = d.get("venue") or ("Alignment Forum" if c.get("alignment_forum") else "LessWrong" if c.get("source") == "lesswrong" else "")
        key = make_key(authors, date, title, used)
        p = {"key": key, "title": title, "authors": authors, "date": date, "type": d.get("type") or "paper"}
        if venue:
            p["venue"] = venue
        p.update({"links": links, "home": d["home"], "also": [a for a in (d.get("also") or []) if a != d["home"]],
                  "peripheral": bool(d.get("peripheral")), "tldr": " ".join(d["tldr"].split()),
                  "bibtex": bibtex(key, title, authors, date, links, venue)})
        papers.append(p)
        added.append(p)
    papers.sort(key=lambda p: (p["home"]["theme"], p["home"]["subtopic"], p["key"]))
    pf.write_text(header + yaml.dump(papers, Dumper=Dumper, sort_keys=False, allow_unicode=True, width=1000))
    ehead = "".join(l + "\n" for l in ef.read_text().splitlines() if l.startswith("#")) + "\n"
    ef.write_text(ehead + yaml.safe_dump(excluded, sort_keys=False, allow_unicode=True, width=1000))
    until = run.name
    (ROOT / "maintenance/state.yaml").write_text(
        "# last_run: end date of the most recent completed weekly update window.\n" f"last_run: '{until}'\n")
    summary = {"added": len(added), "excluded": rejected,
               "by_theme": {t: sum(1 for p in added if p["home"]["theme"] == t) for t in sorted({p["home"]["theme"] for p in added})},
               "added_titles": [f"{p['title']} ({p['home']['theme']})" for p in added]}
    (run / "summary.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False))
    print(json.dumps(summary, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Weekly update, step 1 (no model): collect candidate works posted in a date window.

Runs the fixed search in maintenance/search_queries.yaml against arXiv, Semantic Scholar citations and
LessWrong/Alignment Forum, drops anything already in data/papers.yaml or data/excluded.yaml, and writes
  maintenance/runs/<run-date>/candidates.json   candidates with metadata and abstracts
  maintenance/runs/<run-date>/search_log.md     every query with its hit count

Usage: python scripts/fetch_candidates.py [--since YYYY-MM-DD] [--until YYYY-MM-DD]
       (--since defaults to last_run in maintenance/state.yaml; --until defaults to today)
"""
import argparse
import datetime
import json
import pathlib
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
UA = {"User-Agent": "awesome-cot-monitorability-updater/1.0"}
NS = {"a": "http://www.w3.org/2005/Atom"}


def get(url, data=None, headers=None, tries=6, wait=20):
    h = dict(UA, **(headers or {}))
    for i in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers=h)
            return urllib.request.urlopen(req, timeout=90).read()
        except Exception as e:  # rate limits are common; back off
            print(f"  retry {i + 1} ({e}) {url[:90]}", file=sys.stderr)
            time.sleep(wait * (i + 1))
    return None


def norm_title(t):
    return re.sub(r"[^a-z0-9]", "", (t or "").lower())


def arxiv_entries(xml):
    out = {}
    if not xml:
        return out
    for e in ET.fromstring(xml).findall("a:entry", NS):
        idt = e.find("a:id", NS).text
        if "/abs/" not in idt:
            continue
        aid = re.sub(r"v\d+$", "", idt.split("/abs/")[-1])
        g = lambda t: re.sub(r"\s+", " ", e.find("a:" + t, NS).text or "").strip()
        out[aid] = {
            "source": "arxiv", "arxiv": aid, "title": g("title"), "abstract": g("summary"),
            "date": e.find("a:published", NS).text[:10],
            "authors": [a.find("a:name", NS).text for a in e.findall("a:author", NS)],
            "url": f"https://arxiv.org/abs/{aid}",
        }
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--since")
    ap.add_argument("--until")
    args = ap.parse_args()
    state_f = ROOT / "maintenance/state.yaml"
    state = yaml.safe_load(state_f.read_text()) if state_f.exists() else {}
    since = args.since or str(state.get("last_run"))
    until = args.until or datetime.date.today().isoformat()
    run_dir = ROOT / "maintenance/runs" / until
    run_dir.mkdir(parents=True, exist_ok=True)
    Q = yaml.safe_load((ROOT / "maintenance/search_queries.yaml").read_text())

    papers = yaml.safe_load((ROOT / "data/papers.yaml").read_text()) or []
    excluded = yaml.safe_load((ROOT / "data/excluded.yaml").read_text()) or []
    known_ax = {(p.get("links") or {}).get("arxiv") for p in papers} | {x.get("arxiv") for x in excluded}
    known_t = {norm_title(p["title"]) for p in papers} | {norm_title(x.get("title")) for x in excluded}
    known_url = {(p.get("links") or {}).get("url") for p in papers} | {x.get("url") for x in excluded}

    log = [f"# Search log {until}\n", f"Window: {since} to {until} (inclusive, by first-posted date).\n"]
    cands, ax_ids = {}, {}

    # 1. arXiv keyword queries
    log += ["## arXiv API\n", "| # | query | hits in window | new |", "|---|---|---:|---:|"]
    d0, d1 = since.replace("-", "") + "0000", until.replace("-", "") + "2359"
    for i, q in enumerate(Q["arxiv"], 1):
        sq = f"({q}) AND submittedDate:[{d0} TO {d1}]"
        url = "https://export.arxiv.org/api/query?" + urllib.parse.urlencode(
            {"search_query": sq, "max_results": 200, "sortBy": "submittedDate", "sortOrder": "descending"})
        raw = get(url)
        res = arxiv_entries(raw)
        res = {k: v for k, v in res.items() if since <= v["date"] <= until}
        new = [k for k in res if k not in known_ax and norm_title(res[k]["title"]) not in known_t]
        for k in new:
            ax_ids.setdefault(k, res[k]).setdefault("found_by", []).append(f"arxiv#{i}")
        log.append(f"| A{i} | `{q}` | {len(res) if raw else 'request failed'} | {len(new)} |")
        time.sleep(4)

    # 2. Semantic Scholar citation chaining
    log += ["\n## Semantic Scholar citations\n", "| seed | citing papers in window | new |", "|---|---:|---:|"]
    for s in Q["seeds"]:
        url = (f"https://api.semanticscholar.org/graph/v1/paper/arXiv:{s}/citations"
               "?fields=title,externalIds,publicationDate&limit=1000")
        raw = get(url, wait=10)
        n_win, n_new = 0, 0
        for c in (json.loads(raw).get("data", []) if raw else []):
            p = c.get("citingPaper") or {}
            d = p.get("publicationDate") or ""
            ax = (p.get("externalIds") or {}).get("ArXiv")
            if not ax or not d or not (since <= d <= until):
                continue
            n_win += 1
            if ax in known_ax or norm_title(p.get("title")) in known_t:
                continue
            n_new += 1
            ax_ids.setdefault(ax, {"source": "arxiv", "arxiv": ax}).setdefault("found_by", []).append(f"cites:{s}")
        log.append(f"| {s} | {n_win if raw else 'request failed'} | {n_new} |")
        time.sleep(3)

    # fill in arXiv metadata for citation-only hits
    missing = [k for k, v in ax_ids.items() if "abstract" not in v]
    for i in range(0, len(missing), 40):
        meta = arxiv_entries(get("https://export.arxiv.org/api/query?id_list=" + ",".join(missing[i:i + 40]) + "&max_results=50"))
        for k, m in meta.items():
            ax_ids[k] = m | {"found_by": ax_ids[k]["found_by"]}
        time.sleep(4)
    for k, v in ax_ids.items():
        if "abstract" in v and since <= v["date"] <= until:
            cands[f"arxiv:{k}"] = v

    # 3. LessWrong / Alignment Forum
    pats = [re.compile(p, re.I) for p in Q["lesswrong_patterns"]]
    gql = """{ posts(input:{terms:{view:"new", after:"%s", before:"%s", limit:500}}) { results {
        _id title postedAt pageUrl af user{displayName} coauthors{displayName} contents{markdown} } } }""" % (
        since, (datetime.date.fromisoformat(until) + datetime.timedelta(days=1)).isoformat())
    raw = get("https://www.lesswrong.com/graphql", data=json.dumps({"query": gql}).encode(),
              headers={"Content-Type": "application/json"}, wait=15)
    posts = (json.loads(raw)["data"]["posts"]["results"] if raw else [])
    n_match = 0
    for p in posts:
        body = ((p.get("contents") or {}).get("markdown") or "")
        if not any(r.search(p["title"]) or r.search(body[:20000]) for r in pats):
            continue
        n_match += 1
        if p["pageUrl"] in known_url or norm_title(p["title"]) in known_t:
            continue
        authors = [p["user"]["displayName"]] + [c["displayName"] for c in (p.get("coauthors") or [])]
        cands[f"lw:{p['_id']}"] = {"source": "lesswrong", "title": p["title"], "date": p["postedAt"][:10],
                                    "authors": authors, "url": p["pageUrl"], "alignment_forum": p.get("af"),
                                    "abstract": re.sub(r"\s+", " ", body[:2500]), "found_by": ["lesswrong"]}
    log += ["\n## LessWrong / Alignment Forum\n",
            f"{len(posts) if raw else 'request failed'} posts in window; {n_match} match the patterns; "
            f"{sum(1 for k in cands if k.startswith('lw:'))} new.\n",
            "\n## Manual sites (agent)\n", "Checked by the agent; see the agent's notes below.\n"]

    (run_dir / "candidates.json").write_text(json.dumps(cands, indent=1, ensure_ascii=False))
    (run_dir / "search_log.md").write_text("\n".join(log) + "\n")
    print(f"window {since}..{until}: {len(cands)} new candidates "
          f"({sum(1 for k in cands if k.startswith('arxiv:'))} arXiv, {sum(1 for k in cands if k.startswith('lw:'))} LessWrong) -> {run_dir}")


if __name__ == "__main__":
    sys.exit(main())

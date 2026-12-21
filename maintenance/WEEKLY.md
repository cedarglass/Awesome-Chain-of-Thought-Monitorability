# Weekly update runbook

How the paper list is kept current. Steps 1, 4 and 5 are scripts (no model); steps 2–3 need an agent.

## 1. Fetch candidates (script)

```bash
python scripts/fetch_candidates.py            # window = state.yaml last_run .. today
```
Writes `maintenance/runs/<today>/candidates.json` and `search_log.md`. It runs the fixed search in `maintenance/search_queries.yaml`: arXiv keyword queries, Semantic Scholar citations of seed papers, and a LessWrong/Alignment Forum keyword sweep. It drops anything already in `data/papers.yaml` or `data/excluded.yaml`. Rate limits (HTTP 429) are retried; failed queries are marked in the log.

## 2. Triage candidates (agent)

For every candidate in `candidates.json`, decide **include** or **exclude**, and write one item per candidate to `maintenance/runs/<today>/decisions.yaml`.

**Scope:** include only works where the chain of thought matters: its faithfulness or causal role, what it reveals or hides, how training, prompting or architecture changes it, latent or no-CoT reasoning as a threat to CoT monitoring, monitors that read it, evasion of CoT monitors, evaluation of CoT monitoring, or self-reports about reasoning. Exclude generic reasoning, capability, efficiency, AI-control or interpretability work that never uses the CoT. Citation-chaining hits are mostly noise; judge each on its abstract.

**Source of truth:** the `abstract` field (arXiv abstract, or the first part of a LessWrong post). Open the page if the abstract is ambiguous. Never state anything not supported by the source.

## 3. Sweep sites the script cannot (agent)

Check each site in `manual_sites` (search_queries.yaml) for items posted in the window about CoT monitorability: lab blogs, system cards and risk reports, and OpenReview submissions (web search; OpenReview blocks scripts). Add each in-scope item not already in `data/papers.yaml` to `decisions.yaml` with `cand: new:<short-slug>` and full metadata. For system cards and risk reports, read the CoT-monitorability sections of the primary document. **OpenReview items:** OpenReview blocks automated access, so when an OpenReview submission cannot be read, search arXiv for its exact title and read it there. Also check whether entries listed with `Anonymous` authors have since appeared on arXiv or been de-anonymized (search the title); if so, update the entry's authors, links, venue, key and BibTeX directly in `data/papers.yaml` and list the change in the PR body. Record which sites you checked, and what you found, in `maintenance/runs/<today>/manual_sweep.md`.

### decisions.yaml format
```yaml
- cand: arxiv:2612.29341          # key from candidates.json, or new:<slug> for manual finds
  include: true
  title: "..."                    # fix if needed; required for new:
  type: paper                     # paper | blog | lab-report
  venue: ""                       # e.g. "LessWrong", "OpenAI", "ICLR 2027 submission"
  links: {}                       # required for new: (arxiv / openreview / url / code); optional extra links otherwise
  authors: []                     # required for new:
  date: ""                        # required for new: YYYY-MM-DD
  home: {theme: causal-dependence, subtopic: how-much}
  also: []                        # 0–3 {theme, subtopic}
  peripheral: false
  tldr: "..."
- cand: arxiv:2612.25471
  include: false
  reason: "LLM planning benchmark; no CoT-monitoring angle."
```
Themes and subtopics: `data/themes.yaml` (use only existing slugs; if a new subtopic is clearly needed, say so in the PR description rather than inventing one).

**TL;DR style:** 1–2 plain, neutral sentences saying what was done and found. Present tense. Don't start with "This paper"; no hype; at most one number, only if central. Example: "Corrupts one reasoning step and lets the model continue. On tasks easy for the model, it ignores the corrupted step; on hard tasks, it follows the step and carries the error through."

**Peripheral:** in scope, but only tangential to its home theme.

## 4. Apply (script)

```bash
python scripts/add_entries.py maintenance/runs/<today>
python scripts/validate.py && python scripts/build.py
```
`add_entries.py` adds included items to `data/papers.yaml` (generating BibTeX keys and entries), appends excluded items to `data/excluded.yaml` so they are not re-triaged, and sets `last_run` in `maintenance/state.yaml`.

## 5. Publish

Commit on a branch `weekly/<today>`, push, and open a pull request titled `Weekly update <today>`. Put these in the body: counts (candidates, included, excluded), new works by theme, items worth a look (e.g. new lab reports, contested results), and failed queries. The maintainer merges it; CI rebuilds on merge.

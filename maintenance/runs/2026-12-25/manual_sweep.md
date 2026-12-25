# Manual sweep 2026-12-25

Window: 2026-12-24 to 2026-12-25 (the previous run was on 2026-12-24). Every find was checked against `data/papers.yaml` and `data/excluded.yaml` by URL and title. Decisions are in `decisions_manual.yaml`.

## Sites checked

| Site | Result |
|---|---|
| alignment.openai.com / openai.com/safety (same listing), Deployment Safety Hub | Newest post is "A Sonnet for Another Machine" (2026-12-23); newest card is the Sound System Card (2026-12-23). Both were covered by the last run. Nothing in the window. |
| alignment.anthropic.com (articles, reports, training) | Newest items are from 2026-12-22 (already handled). Nothing in the window. |
| anthropic.com/research, news and system cards | Newest research post is from 2026-12-23 (mathematics formalization; no CoT content). Nothing in the window. The **Claude Opus 5.6 and Sonnet 5.6 system card** (2026-12-21) was not listed; see below. |
| deepmind.google/discover/blog and publications | The blog shows months only; no new post since the last run, and the newest publication is from 2026-12-04. The **Gemini Helium Safety & Security Report** (announced 2026-12-18) was not listed; see below. |
| aisi.gov.uk research and blog | Newest research item 2026-12-18, newest blog post 2026-12-10. Nothing in the window. |
| metr.org blog, notes and research | Newest items: blog 2026-12-22, notes 2026-12-19, research 2026-12-15. Nothing in the window. |
| Redwood Research (Substack API) | Newest post 2026-12-23 ("[Paper] Chain-of-Thought Controllability Evaluations are Underelicited", already listed). Nothing in the window. |
| apolloresearch.ai research and blog | Newest research 2026-12-17; newest blog post 2026-12-22 (embedded evaluations policy; no CoT content). Nothing in the window. |
| OpenReview | Web search only, because it blocks scripts. No new in-window submission found. |

## System cards from the previous window that were not listed

Neither report appears in `papers.yaml`, `excluded.yaml` or the earlier sweep notes. Both belong to series the list already carries (Claude system cards, Gemini safety reports), so I added them after reading the CoT sections of the primary PDFs.

- **System Card: Claude Opus 5.6 & Claude Sonnet 5.6** (Anthropic, 2026-12-21). Sections 6.6.5.1 to 6.6.5.9: covert side tasks with and without visible reasoning, monitor evasion under prompted sandbagging, CoT controllability, capabilities without CoT, and UK AISI's monitorability findings.
- **Gemini Helium Safety & Security Report** (Google DeepMind; the PDF says December 2026, and the launch post is dated 2026-12-18, which I used as the date). Section 3.4.2: audit of RL training for CoT exposure to graders, CoT legibility and step coverage, monitoring awareness, and no-CoT reasoning.

## Anonymous entries

I searched arXiv by exact title for all 9 entries with anonymous authors. None has appeared.

## Semantic Scholar seeds that failed in the script

The citation queries for 2507.11473, 2505.05410 and 2412.06769 failed in `fetch_candidates.py` (HTTP 429) and were fetched again by hand, successfully (2412.06769 needed a second page, 1,038 citations in total). None has a citing arXiv paper dated in the window.

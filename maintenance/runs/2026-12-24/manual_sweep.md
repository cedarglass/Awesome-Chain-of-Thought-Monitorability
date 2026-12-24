# Manual sweep 2026-12-24

Window: 2026-12-18 to 2026-12-24. Every find was checked against `data/papers.yaml` and `data/excluded.yaml` by arXiv id, URL and title. Decisions are in `decisions_manual.yaml`.

## Sites checked

| Site | Result |
|---|---|
| OpenAI safety and alignment posts, Deployment Safety Hub | **GPT-Ada addendum to the GPT-6.3 Astra System Card** (2026-12-21) → included. **IM2 RL safety case**, linked from "An update on OpenAI's approach to safety cases" (2026-12-22) → included, peripheral. The GPT-6.2 Cyber, GPT-Live-1.2 and Sound cards, the EIM-1 post and the human-oversight post have little or no CoT content. |
| alignment.anthropic.com (articles, reports, training) | **"Working around monitors with CoT control"** (2026-12-22) → included. **"Anthropic's alignment training interventions"** (2026-12-21) → included, peripheral. "Working around safety measures" has little CoT content. |
| anthropic.com/research and risk reports | The Alignment Risk Update (2026-12-10, already listed) was revised on 2026-12-21; the changelog only adds a credit to METR. The entry now links the current PDF. The AI R&D Risk Update has little CoT content. |
| metr.org/blog and notes | **Alignment assessment** and **control assessment** of Anthropic (2026-12-22) → included through their LessWrong candidates, with the METR URL. METR's Ergo summary has little CoT content. |
| DeepMind blog and publications | Nothing in scope in the window. |
| aisi.gov.uk research and blog | Nothing new in scope in the window. |
| Redwood Research (Substack API), Apollo Research | Nothing new in scope in the window. |
| Other labs and third parties | **Concordia AI, "2026 Assessment of Frontier Model Chain-of-Thought Monitorability"** (2026-12-23) → included. The Amazon Ergo safety report has little CoT content. |
| OpenReview | Web search only, because it blocks scripts. No new in-window submission found. |

## Anonymous entries

I searched arXiv for the titles of all 12 entries with anonymous authors. Only **CRISP** has appeared (arXiv 2612.29399); its entry was updated by hand.

## Semantic Scholar seeds that failed in the script

The citation queries for 2507.11473, 2503.11926 and 2512.18311 failed in `fetch_candidates.py` and were fetched again by hand, successfully. They gave 11 in-window arXiv papers not already in `candidates.json`. None is in scope; they are excluded with `s2-` slugs.

## Items from before the window (added on request)

- "Measuring AI Abilities to Conceal and Detect Off Task Actions" (METR, arXiv 2612.25063, 2026-12-15), missed by last week's run.
- "How Transparent is DiffusionGemma?" (arXiv 2606.20560). The DiffusionGemma Technical Report is excluded.
- Ryan Greenblatt's three no-CoT posts (2025-12-22, 2025-12-26, 2026-01-01).
- The GPT-6 Astra system card was already listed.

## Backfill from fellowship project citations

32 works were checked at their primary sources (slugs starting `bf-`): 27 included and 5 excluded. The five papers that had been matched by surname only (Ramjee; Xu and Wu; Dilgren and Wiegreffe; Lu et al.; Rizvi-Martel et al.) exist with those authors, and their abstracts fit. For Xu and Wu only the NeurIPS workshop page was available, so the date is that of the poster session (2026-12-11).

## Gaps outside the window (not added; maintainer's call)

- Gemini 4 Neon safety report (2026-11-24) and the Gemini 4 Hydrogen report are not listed.
- METR's review (2026-10-20) of Anthropic's August risk report is not listed.
- OpenAI, "Perplexity and Intelligence" (2026-11-22) proposes development limits tied to perplexity until there is a successor to CoT monitors; it reports no no-CoT results.

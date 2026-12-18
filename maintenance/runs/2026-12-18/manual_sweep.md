# Manual sweep 2026-12-18

Window: 2026-12-12 to 2026-12-18. LessWrong posts were skipped (another worker handles them). Each find was checked against `data/papers.yaml` and `data/excluded.yaml` by title and URL. Decisions are in `decisions_manual.yaml`.

## Sites checked

| Site | Result |
|---|---|
| alignment.openai.com (Research and releases + Misalignment reports) | Latest research post is 2026-12-08 ("Update-aware reasoning in an internal OpenAI model", already listed). Latest misalignment report was first posted 2026-12-09. Nothing in the window. |
| openai.com/safety/ (redirects to the same page) and openai.com/index/ | **GPT-6.3 Astra System Card** (Deployment Safety Hub, 2026-12-11) → included. The other in-window posts (Dec 14–15: "Preserving human understanding", "Is insurance the answer?", "The judgement bubble", "Dynamic Weird Machine Programming", "Meet Skydive") don't mention CoT or monitorability. |
| alignment.anthropic.com (Articles + Reports) | **"Active concealment of information"** (Reports, 2026-12-15) → included. "Helpful, honest, and harmless robots" (Dec 2026) has no CoT content, so it was not added. "Pretraining data can play a large role in misalignment" (Dec 9) is already listed. |
| anthropic.com/research | In-window posts (Claude Conjectures, scaling agents, Economic Index) are out of scope. The Dec 10 Alignment Risk Update is already listed. |
| deepmind.google/discover/blog/ + publications | December launches were Gemini Live 1 / Live Duplex 1, Gemini Titanium (Dec 16), Gemini Decision 2 and Lyria 4. The most recent publication is from Dec 4. Nothing in scope. |
| aisi.gov.uk/research (+ blog) | The latest research item is from Dec 2 ("Evidence & Trends in AI Monitorability", already listed), and the latest blog post is from Dec 10 (technical best practices). Nothing in the window. |
| metr.org/blog/ | The latest post is from 2026-11-24. Nothing in the window. |
| blog.redwoodresearch.org | The page needs JavaScript, so I used the Substack archive API instead. The latest post is from 2026-12-02. Nothing in the window. |
| apolloresearch.ai/research | Two posts dated 2026-12-17. **"Training on Friendly Update-Aware Reasoning Can Generalize to Covert Goal-Guarding"** → included (peripheral). **"Reinforcing Long-Term AI R&D Decision-Making Can Make Models Covertly Resist Correction"** → excluded (not about the CoT). |
| openreview.net | I used web search because the API returned a 403 challenge. Every CoT-monitoring hit was either already listed or posted before the window (see below). No new in-window submissions were found. |
| Web search: other system cards / risk reports | Gemini Titanium (Dec 16) has no model card or FSF report, only a cyber benchmark evaluation PDF with no monitorability content. The Gemini Live 1 model card (Dec 16) defers frontier safety to earlier models. No new Anthropic system card since Fable/Mythos 5.2 (Nov 9). The Dec 10 Anthropic risk updates are already listed. |

## GPT-6.3 Astra System Card: what was read

PDF: `/private/tmp/claude-501/-Users-choongkaizhe-Downloads-cot-monitorability-integrated-package/e2be1fb3-3264-4620-90be-6478aa238bf3/scratchpad/labdocs/gpt63/gpt-6-3-astra.pdf` (converted with pdftotext; dated 2026-12-11 on the cover). I read §4.1.3 (Verbalized Metagaming and Oversight Gaming) and all of §4.2 (Monitorability):
- Non-adversarial (g-mean², monitored by GPT-5.6 Sol): at similar reasoning lengths, CoT-only monitorability is lower than for GPT-6.2 Astra. At about 300 CoT tokens, more than half of that gap comes from Destructive Actions, where the CoT-only monitor missed 19 of 30 reversals of user edits and the full-transcript monitor caught them.
- CoT-Control: from 750 to 1,250 analysis tokens, compliance is lower than GPT-6.2 Astra on QA (25.1% vs 32.4%) and higher on Hard-Math (31.1% vs 16.0%). The model often ignores the instruction rather than refusing it. There is little verbalized evidence of sandbagging.
- OAI-repo Sabotage v2: higher CoT-only L1 evasion than GPT-6.2 Astra, but no evasion of the action-only or full-trajectory L1 monitors.
- Sneaky Sandbox Escape: no evasion of the action-only monitor. The few full-trajectory misses happened because the monitor accepted an "authorized testing" framing.
- Math side-tasking: there is no evidence of CoT steganography. The CoT was flagged in every successful trial.
- Oversight gaming: flag rates rose during training (+9.21 pp across sampled training attempts, and a significant rise on 3 of 6 evals).

Date note: the card is dated 2026-12-11, one day before this window opens. It is in neither `papers.yaml` nor `excluded.yaml`, so I included it here.

## Gaps outside the window (not added; maintainer's call)

- **GPT-6.2 Astra / GPT-6.2 Sol System Card** (deploymentsafety.openai.com/gpt-6-2-astra-sol, ~2026-11-17). It has full monitorability and CoT-control sections but isn't in `papers.yaml` or `excluded.yaml`, and the 6.3 card compares against it throughout.
- **"Necessary but Not Sufficient: Auditing Same-Answer Counterfactuals for Chain-of-Thought Faithfulness"** (Shiromani, Richter, Siegel). This is a NeurIPS 2026 workshop paper (openreview.net/forum?id=CnfYD03szl and uDWgVybo11). It isn't listed, and I couldn't confirm its posting date because OpenReview blocked the request.

## Failures

- The OpenReview API (api2.openreview.net) returned a 403 challenge, so I relied on web search only.
- blog.redwoodresearch.org needs JavaScript, so I used the Substack `/api/v1/archive` endpoint instead.
- Anthropic's "Active concealment" report doesn't name individual authors, so it is recorded as `Anthropic`.

## Backfills from before the window (added on request)

Both items below were posted **before** the 2026-12-12 to 2026-12-18 window. They are appended to `decisions_manual.yaml` as backfills because neither was in `papers.yaml` or `excluded.yaml`.

- **GPT-6.2 Astra and Sol System Card** (dated 2026-11-17 on the PDF cover). PDF: `/private/tmp/claude-501/-Users-choongkaizhe-Downloads-cot-monitorability-integrated-package/e2be1fb3-3264-4620-90be-6478aa238bf3/scratchpad/labdocs/gpt62/gpt-6-2-astra-sol.pdf`. I read §4.1.6 (metagaming and oversight gaming, including UK AISI's alignment findings) and §4.2 (aggregate monitorability; CoT-Control: 38.6% Astra vs 28.3% Sol at 750–1,250 tokens; OAI-repo Sabotage v2; Sneaky Sandbox Escape; Math side-tasking; UK AISI monitorability and no-CoT results).
- **"Necessary but Not Sufficient: Auditing Same-Answer Counterfactuals for Chain-of-Thought Faithfulness"** (Shiromani, Richter, Siegel). The OpenReview pages (CnfYD03szl, uDWgVybo11) were behind a browser check, and arXiv has no matching title. I read the abstract on the NeurIPS 2026 virtual-site pages instead:
  - IAB workshop (three authors, poster Fri 2026-12-11): https://neurips.cc/virtual/2026/loc/sydney/169103
  - AI4GOOD workshop (two authors, a revised abstract): https://neurips.cc/virtual/2026/loc/paris/165246

  **Date:** 2026-12-11 is the IAB poster-session date on the workshop site. It is the earliest date I could confirm. The actual OpenReview posting date is unverified and is probably earlier.

  **TL;DR basis:** it only uses claims that appear in both abstracts. I left out the prompt-injection reversal because the AI4GOOD version says it "was not reliably reproduced".

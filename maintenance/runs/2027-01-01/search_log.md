# Search log 2027-01-01

Window: 2026-12-25 to 2027-01-01 (inclusive, by first-posted date).

## arXiv API

| # | query | hits in window | new |
|---|---|---:|---:|
| A1 | `abs:"chain of thought" AND abs:monitorability` | 4 | 4 |
| A2 | `abs:"chain-of-thought" AND abs:monitorability` | 4 | 4 |
| A3 | `abs:"CoT monitoring"` | 1 | 1 |
| A4 | `abs:"chain-of-thought monitoring"` | 0 | 0 |
| A5 | `abs:"chain of thought monitoring"` | 0 | 0 |
| A6 | `abs:"CoT monitor"` | 1 | 1 |
| A7 | `abs:"reasoning trace" AND abs:monitor` | 0 | 0 |
| A8 | `abs:"reasoning traces" AND abs:oversight` | 0 | 0 |
| A9 | `abs:"chain-of-thought faithfulness"` | 0 | 0 |
| A10 | `abs:"CoT faithfulness"` | 0 | 0 |
| A11 | `abs:"unfaithful" AND abs:"chain-of-thought"` | 1 | 1 |
| A12 | `abs:"faithful" AND abs:"reasoning trace"` | 1 | 1 |
| A13 | `abs:"post-hoc rationalization" AND abs:reasoning` | 0 | 0 |
| A14 | `abs:"answer commitment"` | 0 | 0 |
| A15 | `abs:"thought anchors"` | 0 | 0 |
| A16 | `abs:"verbalization" AND abs:hint AND abs:reasoning` | 1 | 1 |
| A17 | `abs:"counterfactual simulatability"` | 0 | 0 |
| A18 | `abs:neuralese` | 0 | 0 |
| A19 | `abs:"latent reasoning" AND (abs:monitor OR abs:interpretab OR abs:faithful)` | 1 | 1 |
| A20 | `abs:"latent chain of thought"` | 0 | 0 |
| A21 | `abs:"continuous thought" AND abs:reasoning` | 0 | 0 |
| A22 | `abs:"filler tokens"` | 1 | 1 |
| A23 | `abs:"opaque serial depth"` | 0 | 0 |
| A24 | `abs:"without chain of thought" AND abs:reasoning` | 0 | 0 |
| A25 | `abs:"hidden computation" AND abs:"language model"` | 0 | 0 |
| A26 | `abs:steganography AND (abs:reasoning OR abs:"chain of thought")` | 0 | 0 |
| A27 | `abs:"encoded reasoning"` | 0 | 0 |
| A28 | `abs:"obfuscated reasoning"` | 0 | 0 |
| A29 | `abs:obfuscation AND abs:"chain-of-thought"` | 1 | 1 |
| A30 | `abs:evade AND abs:monitor AND abs:reasoning` | 0 | 0 |
| A31 | `abs:"CoT controllability"` | 0 | 0 |
| A32 | `abs:"chain-of-thought controllability"` | 0 | 0 |
| A33 | `abs:"evaluation awareness"` | 1 | 1 |
| A34 | `abs:"monitoring awareness"` | 0 | 0 |
| A35 | `abs:sandbagging AND abs:reasoning` | 0 | 0 |
| A36 | `abs:scheming AND abs:"chain of thought"` | 0 | 0 |
| A37 | `abs:"optimization pressure" AND abs:"chain of thought"` | 0 | 0 |
| A38 | `abs:"process supervision" AND abs:obfuscation` | 0 | 0 |
| A39 | `abs:"reward hacking" AND abs:"chain-of-thought"` | 2 | 2 |
| A40 | `abs:"reward hacking" AND abs:"reasoning model"` | 0 | 0 |
| A41 | `abs:legibility AND abs:reasoning AND abs:training` | 0 | 0 |
| A42 | `abs:"hybrid monitor"` | 0 | 0 |
| A43 | `abs:"trusted monitoring" AND abs:reasoning` | 0 | 0 |
| A44 | `abs:probe AND abs:"reasoning model" AND abs:deception` | 0 | 0 |
| A45 | `abs:"monitorability benchmark"` | 0 | 0 |
| A46 | `abs:"faithfulness benchmark" AND abs:reasoning` | 0 | 0 |
| A47 | `abs:"red teaming" AND abs:"CoT monitor"` | 0 | 0 |
| A48 | `abs:sabotage AND abs:monitor AND abs:agent` | 0 | 0 |

## Semantic Scholar citations

| seed | citing papers in window | new |
|---|---:|---:|
| 2507.11473 | 3 | 3 |
| 2503.11926 | 11 | 11 |
| 2307.13702 | 4 | 4 |
| 2305.04388 | 30 | 30 |
| 2505.05410 | 7 | 7 |
| 2507.05246 | 1 | 1 |
| 2512.18311 | 0 | 0 |
| 2505.23575 | request failed | 0 |
| 2412.06769 | 15 | 15 |

## LessWrong / Alignment Forum

169 posts in window; 26 match the patterns; 24 new.


## Manual sites (agent)

Checked by the agent; see the agent's notes below.

## Re-runs by hand

- **A26** failed in the script (HTTP 429 on all six tries) but was logged as 0 hits, because failed arXiv queries were not marked. `fetch_candidates.py` now logs "request failed" for these.
- Earlier failures could have been hidden the same way, so all 38 arXiv queries logged with 0 hits were run again. All completed, with 0 hits each.
- Semantic Scholar seed **2505.23575** failed in the script. Run again: 75 citing papers, 3 in the window, all already candidates.
- The script reads only the first 1,000 citations per seed. Later pages were read for the other 8 seeds (2305.04388 has 1,567 citations and 2412.06769 has 1,064): none in the window.

The re-runs added no candidates.

## Anonymous entries

The 9 entries with anonymous authors were searched on arXiv by title. None has appeared.

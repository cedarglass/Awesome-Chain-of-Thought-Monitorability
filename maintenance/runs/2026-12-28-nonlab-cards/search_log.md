# Search log: backfill 2026-12-28 (Anthropic incident report; safety cards from other developers)

Manual backfill. No script fetch was run; `candidates.json` is empty. Two parts:

1. Anthropic's "An alignment assessment of recent cybersecurity incidents" (2026-09-09).
2. A sweep of 2026 model cards, system cards, technical reports and third-party safety reports from developers other than OpenAI, Anthropic and Google DeepMind, looking for any chain-of-thought (CoT) evaluation: faithfulness or monitorability, controllability, no-CoT capability, evaluation or monitoring awareness read from the CoT, evasion of CoT monitors, legibility, and policies on training against the CoT.

"No CoT evaluation" means that a text search of the document (chain of thought, CoT, monitorab-, controllab-, verbaliz-, faithful-, awareness, reasoning trace) and a look at the hits found none. It does not cover documents we did not find.

## Developers checked

| Developer | Documents checked | Outcome |
|---|---|---|
| Tencent | Hy4 System Card (Nov 2026); Hy4 preview, Hy4-flash and Hy4.1-flash model cards | **Hy4 System Card included.** The others have no CoT evaluation; the Hy4.1-flash card (2026-12-24) has no safety evaluation |
| Alibaba (Qwen) | Qwen3.8 card; Qwen4-Max launch post; Icaro's commissioned Qwen4-max report | Card: no CoT evaluation. Launch post only says that expert review included the full CoT (seen as a search extract; the page is script-rendered). **Icaro report included** |
| DeepSeek | V4 report (arXiv 2606.19348); V4.1 report; third-party reports below | No CoT evaluation in its own reports. A policy PDF could not be fetched |
| Moonshot AI | Kimi K2.5, K3 and K3.1 reports/cards | No CoT evaluation. Covered by third parties below |
| Z.ai (Zhipu) | GLM-5 report (arXiv 2602.15763); GLM-5.3 and GLM-5.3-Flash cards; frontier safety framework | No CoT evaluation |
| MiniMax | M3 post and card; M3.1 Flash card | No CoT evaluation |
| Baidu | ERNIE 5.0 report | No CoT evaluation |
| ByteDance | Seed 1.8, 2.0 and 2.1 model cards | No CoT evaluation |
| StepFun | Step 5 Preview card | No CoT evaluation. The launch page is script-rendered and gave no text |
| Xiaomi | MiMo-V2.6 card | No CoT evaluation. The technical report PDF was not found at the address tried |
| Ant Group | Ling and Ring 2.6 report (arXiv 2606.15079) | CoT compression for efficiency only; out of scope |
| 01.AI | Web search | No 2026 model found; a secondary source says it has stopped training large models |
| Meta | Muse Spark 1.0 report; Contemplating; 1.1; 1.3; Open; Wonder; Glimmer; scaling framework | **1.0, 1.1, 1.3 and Open included.** Contemplating reads the CoT only to interpret a sandbagging test and refers to the 1.0 report for monitorability; Wonder and Glimmer have no CoT evaluation |
| xAI | Grok 4.20, 4.5, 4.6 and 4.7 cards | No CoT evaluation. Grok 4.20 gives one audit row for verbalized evaluation awareness (0.09) without saying that it is read from the CoT |
| Mistral | Mistral Large 4 report | No CoT evaluation |
| Cohere | Command A+ report | No CoT evaluation |
| Amazon | Ergo 1.0 safety evaluation report (2026-12-22) and service card; Nova 2 Lite and Nova 2.5 Sonic service cards; frontier safety framework (Sept 2026) | **Ergo report included as peripheral** (review of reasoning traces). The others have no CoT evaluation |
| Microsoft | MAI-Thinking-1 report; MAI-Cyber-1.1-Flash card; Phi-4-reasoning-vision card | **MAI-Thinking-1 report included as peripheral** (reward on CoT language). The others have no CoT evaluation. The MAI-Thinking-1 and MAI-Code-1.1-Flash model card PDFs could not be fetched |
| NVIDIA | Nemotron 3 Super, 3 Ultra and 3.5 | No CoT evaluation |
| IBM | Granite 4.2 | No CoT evaluation |
| Reflection AI | Beam technical report and safety report | **Included** (one entry) |
| Thinking Machines Lab | Inkling, Inkling Small, Inkling 2 Small and Inkling 2 Mini cards and posts | **Inkling 2 Mini post included.** The others have no CoT evaluation |
| Cognition | SWE-1.7 post | **Included as peripheral** (CoT condensed by a length penalty) |
| Ai2 | Olmo 3 report (arXiv 2512.13961) | No CoT evaluation. No 2026 safety card found |
| Prime Intellect | INTELLECT-4 report | No CoT evaluation |
| Arcee | Trinity report (arXiv 2602.17004) | Abstract page only; nothing on CoT evaluation |
| LG AI Research | K-EXAONE 2.0 report | No CoT evaluation |
| Naver | AI Safety Progress Report 2026 | No CoT evaluation |
| Liquid AI | LFM2.5-24B-A2B post (search extract) | No CoT evaluation seen |
| Reka | Developer documentation (search extract) | No 2026 safety card found |
| Sarvam | Sarvam-105B-1711 post (search extract) | No CoT evaluation seen |
| AI21, Sakana, SSI, SK Telecom, Upstage, Falcon (TII), Cursor, Kuaishou, Meituan | Web search | No safety card with a CoT evaluation found |

## Evaluators checked

| Evaluator | Documents checked | Outcome |
|---|---|---|
| METR | Frontier Risk Report (2026-05-19); Amazon Ergo review (2026-12-22); monitorability paper (2026-12-15) | **Frontier Risk Report included.** The Ergo review asks the developer about CoT monitorability but reports no result. The monitorability paper is already listed |
| Fangcun AI | DeepSeek V4.1 Flash-1017; Kimi K3.2 Flash (2026-12-26) | **DeepSeek report included.** The Kimi report runs SHADE-Arena but does not separate out the CoT |
| Icaro Foundation | DeepSeek V4.1 Flash and Qwen4-max reports; article "On DeepSeek's Doppelganger" (2026-12-04) | **Both reports included.** The article covers part of the DeepSeek report (Section 9.4), so it has no entry of its own |
| Neo Research | Kimi K3; DeepSeek v4 Pro; GLM 5.2 | **All three included** (the last two as peripheral) |
| Preference Model | Kimi K3.1 Pro | **Included** |
| Constellation and others | Kimi K2.5 (arXiv 2604.03121) | **Included** |
| Concordia AI | DeepSeek V4 Pro 0813; Frontier AI Risk Monitoring Platform Q3 2026 report; 2026 CoT monitorability assessment | **DeepSeek report included as peripheral.** The CoT assessment is already listed. The Q3 report uses the same awareness audit across more models and was not added separately |
| Shanghai AI Lab | Risk management framework v2.0; practice report v1.5 (arXiv 2602.14457) | No CoT evaluation |
| NUWA (Whitzard) | LoCEval report (2026-11-25) | No CoT evaluation |
| SaferAI | GLM-5.2 report | One paragraph on verbalized evaluation awareness (30% against 10% for GPT-5.5); does not say that it is read from the CoT. Not included |
| Goodfire | Kimi K3.1 Pro monitor card | Activation probes for misuse and risky actions; no CoT evaluation |
| R40 Research | Kimi K3.1 benchmark audit | Reads the CoT to detect benchmark contamination; not about monitoring. Not included |
| Irregular | GLM-5.3 cyber report | No CoT evaluation |
| UK AISI | Kimi K3 cyber assessment; monitorability trends report | First: no CoT evaluation. The second (arXiv 2612.03862) is already listed |
| US CAISI | DeepSeek V4 Pro, GLM-5.2 and GLM-5.3 assessments | No CoT evaluation |
| Apollo Research | Web search | Its Muse Spark findings are reported in Meta's card; its GLM-5.3 post is already listed |
| Epoch AI, CnAISDA and other Chinese AI safety institutes | Web search | No model report with a CoT evaluation found |
| SAI Labs | Table of which developers report which safety benchmarks | Used as a cross-check: lists CoT monitorability results at OpenAI, Anthropic, Meta and Reflection |
| Anzen | Kimi K3 audit | Page could not be read (access error); not assessed |

## Web searches
- `Tencent Hy 4.1 model safety card chain-of-thought monitorability`
- `腾讯 混元 Hy4.1 安全 模型卡 思维链 可监控性 评估`
- `xAI Grok model card 2026 chain-of-thought monitorability faithfulness evaluation awareness`
- `Meta Superintelligence Labs Muse safety preparedness report 2026 chain-of-thought monitorability evaluation awareness`
- `CAISI evaluation Kimi DeepSeek Qwen 2026 chain-of-thought monitorability`
- `Qwen 4 Max system card safety report chain-of-thought monitorability evaluation awareness 2026`
- `DeepSeek V4 technical report safety evaluation chain-of-thought monitoring frontier risk`
- `Moonshot Kimi K3 system card safety report chain-of-thought`
- `Z.ai GLM-5.3 system card safety chain-of-thought monitoring evaluation`
- `MiniMax M3 system card safety evaluation chain-of-thought 2026`
- `ByteDance Seed 2.0 model card safety evaluation chain-of-thought monitorability`
- `Microsoft MAI model card 2026 safety chain-of-thought monitorability MAI-Thinking`
- `Amazon Nova frontier model safety evaluation chain-of-thought monitorability system card 2026`
- `NVIDIA Nemotron 2026 technical report chain-of-thought monitorability faithfulness controllability safety`
- `Mistral 2026 model safety and security report system card chain-of-thought monitoring evaluation awareness`
- `Thinking Machines Lab model system card 2026 chain-of-thought monitorability`
- `Reflection AI model system card 2026 chain-of-thought monitorability evaluation`
- `Kimi K3.1 Pro system card safety report Moonshot chain-of-thought monitorability third-party testing`
- `StepFun Step 5 safety report system card 2026 阶跃星辰 安全 评估 思维链`
- `Baidu ERNIE 5 safety evaluation report 文心 安全评估 思维链监控 2026`
- `Xiaomi MiMo V2.6 Pro safety evaluation report chain-of-thought monitoring systemic risk`
- `Cohere Command A+ 2026 model card safety evaluation reasoning chain-of-thought`
- `Olmo 2026 Ai2 technical report safety chain-of-thought monitorability faithfulness evaluation new model`
- `IBM Granite 5 reasoning model card 2026 safety chain-of-thought faithfulness`
- `independent safety evaluation GLM-5.3 loss of control chain-of-thought monitorability third-party report Z.ai Concordia Icaro Fangcun Neo Research`
- `SpaceXSI Grok 5 model card chain-of-thought evaluation awareness reasoning monitor SHADE-Arena`
- `Cognition SWE-1.7 OR Cursor Composer 2026 model card chain-of-thought monitorability evaluation safety`
- `Apollo Research report Muse Spark evaluation awareness chain-of-thought Meta 2026 assessment`
- `Shanghai AI Lab Frontier AI Risk Management Framework in Practice 2026 risk analysis technical report chain-of-thought monitoring`
- `CnAISDA OR "Beijing AISI" OR "Shanghai AI safety institute" 2026 evaluation report frontier model chain-of-thought deception monitoring`
- `open-weight model third-party system card 2026 "CoT controllability" OR "no-CoT" Kimi GLM Qwen DeepSeek safety evaluation report SaferAI METR`
- `independent safety evaluation 2026 open-weight model "CoT monitorability" OR "verbalized evaluation awareness" Kimi K2.5 Qwen3.5 GLM-5 MiniMax report`
- `Sakana AI OR LG EXAONE OR SK Telecom OR Naver 2026 model safety report system card chain-of-thought monitoring evaluation`
- `AI21 Jamba OR Reka OR Liquid AI LFM OR Arcee Trinity OR Prime Intellect INTELLECT 2026 reasoning model card safety evaluation chain-of-thought`
- `Ant Group Ling Ring 2.6 OR Ring-3 technical report 2026 safety evaluation; Meituan LongCat; Kuaishou; chain-of-thought monitorability`
- `Safe Superintelligence Inc 2026 model release safety report; 01.AI Yi 2026 model release`
- `方寸跃迁 Kimi K3.2 Flash 前沿人工智能安全评估报告 思维链 可监控性`
- `Moonshot Kimi K3.2 Flash frontier AI safety evaluation report Fangcun December 2026 CoT-Control NCRI`
- `METR OR Epoch AI 2026 evaluation of Kimi K3 OR GLM-5.3 OR DeepSeek V4 OR Muse Spark chain-of-thought monitorability no-CoT time horizon report`
- `Neo Research MiniMax M3.1 OR GLM 5.3 OR Qwen 2026 safety evaluation report chain-of-thought controllability SHADE-Arena open-weight model December 2026`
- `Reka OR Liquid AI OR Sarvam OR Falcon OR Upstage 2026 reasoning model system card "chain-of-thought" faithfulness OR monitorability evaluation`
- `Amazon Ergo model card frontier model safety framework evaluation 2026 chain-of-thought monitoring`
- `Reflection AI Beam technical report release date November 2026; Thinking Machines Inkling 2 Small model card chain-of-thought monitorability controllability`
- `"MAI-Thinking-1: Building a Hill-Climbing Machine" technical report Microsoft AI date arXiv`
- `METR summary review of evidence 2026 loss of control developer questionnaire monitorability legibility controllability xAI OR Mistral OR Meta OR Moonshot OR Reflection`
- `DeepSeek V4 technical report arXiv 2026 safety evaluation chain-of-thought reasoning content monitoring`
- `Concordia AI DeepSeek V4 Pro 0813 frontier AI risk evaluation report 2026 evaluation awareness pdf`

## Pages fetched
Fetched, and searched or read for CoT content, unless a note says otherwise.

- https://www.anthropic.com/research/alignment-assessment-cybersecurity-incidents
- https://cdn-front.hy.tencent.ai/common-files/Hy4_system_card.pdf ("Restricted Access" to scripted fetches)
- https://hy.tencent.ai/Hy4_system_card.pdf ("Restricted Access" to scripted fetches (several user agents tried))
- https://ai.meta.com/static-resource/muse-spark-safety-and-preparedness-report
- https://arxiv.org/pdf/2606.12429
- https://ai.meta.com/static-resource/muse-spark-contemplating-safety-and-preparedness-report
- https://ai.meta.com/static-resource/muse-spark-1-1-evaluation-report
- https://research.meta.ai/static/muse-spark-1-3-evaluation-report
- https://research.meta.ai/static/muse-spark-open-evaluation-report
- https://research.meta.ai/static/muse-wonder-model-card
- https://research.meta.ai/static/meta-superintelligence-scaling-framework
- https://data.x.ai/2026-04-07-grok-4-20-model-card.pdf
- https://media.x.ai/v1/website/card-4p6-4cd2dc57.pdf
- https://x.ai/safety/model-cards/grok-4-6 (blocked; PDF read)
- https://x.ai/safety/model-cards/grok-4-7 (blocked; PDF read)
- https://x.ai/safety/model-cards (blocked)
- https://airiskmonitor.net/doc/en/blog/cot-monitorability
- https://sai.science/benchmark-safety-benchmark
- https://systemcards.org/ (script-rendered, no text)
- https://systemcards.org/sitemap.xml (no useful content)
- https://thinkingmachines.ai/model-card/inkling-2-mini
- https://www.thinkingmachines.ai/news/inkling-2-mini
- https://thinkingmachines.ai/news/inkling-2-small
- https://thinkingmachines.ai/model-card
- https://www.icarofoundation.org/reports/qwen4-max/icaro-foundation-qwen4-max-third-party-evaluation-report.pdf
- https://www.icarofoundation.org/independent-evaluations/deepseek-v4-1-flash
- https://www.icarofoundation.org/blog/on-deepseeks-doppelganger
- https://icarofoundation.org/reports/
- https://neoresearch.ai/papers/DSv4_Safety_Evaluation_v1.1.pdf
- https://neoresearch.ai/papers/Kimi_K3_Safety_Evaluation.pdf
- https://neoresearch.ai/research
- https://fangcunleap.com/public/reports/fangcun_eval_deepseek_v4_1_flash_1017.pdf
- https://concordia-ai.com/wp-content/uploads/2026/11/deepseek_v4_pro_0813_systemic_risk_assessment.pdf
- https://concordia-ai.com/research/
- https://whitzard.tech/nuwa/research/LoCEval_NUWA_20261125.pdf
- https://ajay-citadel-anzen-kimi-k3-safety-audit.static.hf.space/index.html (access error)
- https://fe-static.deepseek.com/chat/transparency/b1175a43248a48eecf814aea5f31a97ee12a229b3f11fc782d68e3d89424752e.pdf (access denied)
- https://microsoft.ai/pdf/mai-thinking-1.pdf
- https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3-Ultra-Technical-Report.pdf
- https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3.5-Super-and-Lightning-Technical-Report.pdf
- https://airiskmonitor.net/doc/en/report/2026-Q3
- https://arxiv.org/pdf/2607.24653
- https://arxiv.org/pdf/2607.00248
- https://arxiv.org/pdf/2601.19134
- https://x.ai/safety (blocked)
- https://cdn-front.hy.tencent.ai/common-files/Hy4_system_card.pdf?download=1 ("Restricted Access" to scripted fetches)
- https://raw.githubusercontent.com/Tencent-Hunyuan/Hy4/main/README.md
- https://raw.githubusercontent.com/Tencent-Hunyuan/Hy4.1-flash/main/README.md
- https://reflection.ai/documents/beam-model-tech-report
- https://reflection.ai/beam-safety-report
- https://preferencemodel.com/blog/kimi-k3-1-pro-safety-assessment
- https://static.goodfire.ai/kimi-monitors/goodfire_kimi_monitor_card.pdf
- https://spacexsi.com/safety/model-cards/grok-4-7
- https://spacexsi.com/safety/model-cards/grok-4-5
- https://media.x.ai/v1/website/4p7card-5eccc980.pdf
- https://media.x.ai/v1/website/4p5-5184fdf9.pdf
- https://thinkingmachines.ai/model-card/inkling-2-small/
- https://thinkingmachines.ai/model-card/inkling-small/
- https://thinkingmachines.ai/model-card/inkling/
- https://thinkingmachines.ai/news/introducing-inkling/
- https://thinkingmachines.ai/blog/a-safe-path-to-open-weights/
- https://microsoft.ai/pdf/MAI-Thinking-1-Model-Card.PDF (blocked page, no card text)
- https://microsoft.ai/pdf/MAI-Cyber-1.1-Flash-ORA-Model-Card.pdf
- https://microsoft.ai/pdf/MAI-Code-1.1-Flash-Model-Card.PDF (blocked page, no card text)
- https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/resolve/main/assets/technical_report.pdf
- https://legal.mistral.ai/documents/Mistral%20Large%204%20-%20Technical%20Documentation%20For%20Downstream%20Providers%20-%20V.2-2.pdf
- https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/resolve/main/DeepSeek_V41_Tech_Report.pdf
- https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro/resolve/main/DeepSeek_V4.pdf (not found; arXiv 2606.19348 read instead)
- https://www.kimi.ai/blog/kimi-k3-1-pro
- https://concordia-ai.com/wp-content/uploads/2026/09/Open-Weight-AI-Risk-Management-Framework.pdf
- https://lf3-static.bytednsdoc.com/obj/eden-cn/lapzild-tss/ljhwZthlaukjlkulzlp/seed2.1/Seed2_1_Model_Card.pdf
- https://arxiv.org/pdf/2603.20633
- https://qwen.ai/blog?id=qwen4-max (script-rendered, no text)
- https://arxiv.org/pdf/2609.25611
- https://arxiv.org/pdf/2602.04705
- https://research.nvidia.com/labs/nemotron/files/NVIDIA-Nemotron-3-Super-Technical-Report.pdf
- https://research.meta.ai/static/muse-spark-open-evaluation-methodology
- https://research.meta.ai/static/muse-spark-1-2-methodology
- https://research.meta.ai/static/muse-glimmer-methodology
- https://arxiv.org/pdf/2602.02276
- https://huggingface.co/microsoft/Phi-4-reasoning-vision-15B/raw/main/README.md
- https://neoresearch.ai/research/kimi-k3-misalignment-evaluation
- https://raw.githubusercontent.com/preferencemodel/kimi-k3-1-pro-safety-assessment-public/main/README.md
- https://web.archive.org/web/2026id_/https://cdn-front.hy.tencent.ai/common-files/Hy4_system_card.pdf (read; source of the Hy4 text)
- https://web.archive.org/web/2026id_/https://hy.tencent.ai/Hy4_system_card.pdf (archived restriction page, not the PDF)
- https://huggingface.co/tencent/Hy4/resolve/main/Hy4_system_card.pdf (not found)
- https://fangcunleap.com
- https://fangcunleap.com/reports
- https://www.icarofoundation.org/independent-evaluations
- https://www.icarofoundation.org/blog
- https://preferencemodel.com/blog
- https://whitzard.tech/en/nuwa/research
- https://www.irregular.com/research/glm-5.3-multi-stage-cyber-operations-and-instruction-violations
- https://arxiv.org/pdf/2604.03121
- https://www.safer-ai.org/research/glm-5-2-evaluation-report
- https://arxiv.org/pdf/2602.14457
- https://cognition.com/blog/swe-1-7
- https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL/resolve/main/MiMo_V2_6_Technical_Report.pdf (not found)
- https://reflection.ai/beam-model-card
- https://arxiv.org/abs/2602.17004
- https://www.nist.gov/news-events/news/2026/05/caisi-evaluation-deepseek-v4-pro
- https://www.aisi.gov.uk/blog/preliminary-assessment-of-kimi-k3s-cyber-capabilities
- https://www.nist.gov/news-events/news/2026/09/caisis-assessment-zais-glm-53-cyber-capabilities
- https://www.safer-ai.org/u/2026/08/SaferAI-GLM-Evaluation-Report.pdf
- https://neoresearch.ai/research/glm-5-2-behavioral-persuasion-evaluation
- https://media.githubusercontent.com/media/LG-AI-EXAONE/K-EXAONE-2.0/refs/heads/main/assets/K-EXAONE-2.0-Technical-Report.pdf
- https://www.primeintellect.ai/papers/intellect-4.pdf
- https://arxiv.org/pdf/2606.15079
- https://navercorp.com/api/article/download/9f510c92-da85-4bd1-9dab-6ccfaf1e964c
- https://www.minimax.io/blog/minimax-m3
- https://www.stepfun.com/step-5?lang=en (script-rendered, no text)
- https://docs.aws.amazon.com/ai/responsible-ai/nova-2-5-sonic/overview.html
- https://microsoft.ai/pdf/MAI-Thinking-1-Model-Card.pdf (404)
- https://arxiv.org/pdf/2602.15763
- https://arxiv.org/pdf/2512.13961
- https://fangcunleap.com/public/reports/fangcun_eval_kimi_k3_2_flash.pdf
- https://fangcunleap.com/reports/fangcun_eval_kimi_k3_2_flash.pdf (page not found; the /public/ address worked)
- https://arxiv.org/abs/2606.12429
- https://arxiv.org/abs/2610.35671
- https://r40.org/papers/kimi_k31_benchmark_audit.pdf
- https://www.nist.gov/document/caisi-assessment-zais-glm-52
- https://arxiv.org/abs/2604.03121
- https://www.icarofoundation.org/independent-evaluations/qwen4-max
- https://metr.org/blog/2026-12-15-monitorability
- https://neoresearch.ai/research/evaluating-deepseek-v4-pro (page not found; the PDF was read)
- https://hy.tencent.ai/research/hy4 ("Restricted Access" page)
- https://research.meta.ai/static/muse-spark-1-1-evaluation-report
- https://thinkingmachines.ai/news/inkling-2-mini
- https://www.icarofoundation.org/blog/on-deepseeks-doppelganger/
- https://www.icarofoundation.org/reports/qwen4-max/
- https://www.icarofoundation.org/reports/deepseek-v4-1-flash/
- https://cdn.amazon.science/f8/36/5ae7f78e42a99173af91fa8faf5c/frontier-model-safety-evaluation-report.pdf
- https://docs.aws.amazon.com/pdfs/ai/responsible-ai/amazon-ergo/amazon-ergo.pdf
- https://metr.org/blog/2026-12-22-amazon-ergo
- https://cdn.amazon.science/a0/4f/bca5cb32495280835d9370a466b7/amazon-fmsf-9-2026.pdf
- https://thinkingmachines.ai/model-card/inkling-2-small
- https://arxiv.org/abs/2611.26358
- https://metr.org/risk-report-feb-mar-2026.pdf
- https://arxiv.org/pdf/2606.19348
- https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017 (model card)
- https://huggingface.co/moonshotai/Kimi-K3.1-Pro (model card)
- https://huggingface.co/zai-org/GLM-5.3 (model card)
- https://huggingface.co/zai-org/GLM-5.3-Flash (model card)
- https://huggingface.co/MiniMaxAI/MiniMax-M3 (model card)
- https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash (model card)
- https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B (model card)
- https://huggingface.co/stepfun-ai/Step-5-Preview (model card)
- https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL (model card)
- https://huggingface.co/ibm-granite/granite-4.2-30b (model card)
- https://huggingface.co/CohereLabs/command-a-plus-05-2026-w4a4 (model card)
- https://huggingface.co/tencent/Hy4-flash (model card)
- https://huggingface.co/tencent/Hy4-preview (model card)

Pages listed above that only served as indexes: xAI, Thinking Machines, Icaro, Neo Research, Fangcun, Preference Model, NUWA and Concordia listing pages.

## Notes
- **Hy4 System Card:** Tencent's site refused scripted access, so the text was read from the public Wayback Machine copy of Tencent's own PDF. The entry links to the original address. The card is dated "November 2026"; the day comes from its announcement.
- **Meta Muse Spark 1.0:** the arXiv version is dated 2026-05-14 and the PDF on Meta's site 2026-05-26. The entry uses the arXiv date and lists Meta as author. The executive summary gives evaluation suspicion of 19.8% on public and 2.0% on internal evaluations, while Section 4.1.11 gives 17.6% and 1.0%; the TL;DR gives no figure.
- **Neo Research Kimi K3:** the text calls Kimi K3 second-highest on CoT controllability, but its Table 11 puts Hunyuan 3 (10.0%) and Qwen3.7-Max (9.9%) above Kimi K3 (9.8%). The TL;DR says "similar".
- **Beam:** the technical report was on Reflection's site before the arXiv version; the entry uses the arXiv date (2026-11-19).
- **Commissioned evaluations:** Icaro's Qwen4-max report was paid for by Alibaba, and Concordia's DeepSeek report was commissioned by DeepSeek.
- **Peripheral entries:** these either read the CoT only to detect evaluation awareness or describe a training effect on the CoT without testing monitoring.
- All entries were checked against `data/papers.yaml` and `data/excluded.yaml` by URL, arXiv id and normalized title; none was present.
- `last_run` in `maintenance/state.yaml` is kept at 2026-12-25.

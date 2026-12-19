# LLM Quant Benchmarks · Source ledger

> Collected: 2026-12-06 · 22 datasets, 462 traceable values, 6 documented gaps · Interactive: [sources.html](sources.html)

## Principle

Every number traces back to one publisher page and one explicit protocol. Compare curve shape and knees, not absolute heights.

Each row is one publisher + one protocol + one source table. The coverage column counts values actually stored in the repository; every value is also present in the JSON under `assets/` and can be rebuilt with the scripts in `tools/`.

## Added in this pass

- QUASAR Inkling-2-Mini: six-benchmark table expanded from 4 to 8 tiers and fidelity table from 4 to 12 tiers, all from the original model card.
- Added bartowski imatrix 24-tier KLD / Top-1 text table for Qwen3.8-27B as a reproducible alternative to Unsloth image-only data.
- Added Unsloth UD v3.1 nine-tier KLD / Top-1 for Inkling-2-Mini (reference UD-Q8_K_XL).
- Added ngquocvinh 29-tier and bartowski 24-tier fidelity tables for Qwen4-35B-A3B; values for the same tier are not comparable across publishers.
- Added the pink ISTA-DASLab Qwen4-35B-A3B GSQ-RCO panel: IQ2_S / Q2_K_XL / IQ3_XXS / IQ3_S on AIME25 / GPQA-D / LCB v6 / task mean. Size is On GPU weights; the n-gram table stays in system RAM.

## Source details

| Model | Publisher | Dataset | Coverage | Protocol | Original source | Verified mirror | Status |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B | Unsloth UD v3.1 | Quantization fidelity curves | 21 quant tiers / 21 values | B200 llama-bench; Top-1/KLD vs BF16 over 11 eval sets; accuracy = 300 Q GSM8K/MATH-500/CRUXEval-O/MMLU-Pro, thinking on<br>resident weights (engram 11.5GB on SSD, not counted) | [Source](https://unsloth.ai/docs/models/qwen4) | Direct read | Verified (text table) || Qwen4-35B-A3B | ngquocvinh imatrix (b12973) | Quantization fidelity curves | 29 quant tiers / 29 values | WikiText-2 valid+test, 4 chunks x 2048 tokens, llama.cpp b12973, BF16 reference<br>GGUF file size, decimal GB (bytes / 1e9) | [Source](https://huggingface.co/ngquocvinh/Qwen4-35B-A3B-GGUF) | [Mirror](https://cdn-avatars.qwak.ai/ngquocvinh/Qwen4-35B-A3B-GGUF) | Verified (text table) || Qwen4-35B-A3B | bartowski imatrix (b12969) | Quantization fidelity curves | 24 quant tiers / 24 values | wiki.test.raw, 100 chunks, BF16 reference, llama.cpp b12969; base PPL 7.5358 +/- 0.12713<br>GGUF file size (decimal GB) | [Source](https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF) | [Mirror](https://cdn-avatars.qwak.ai/bartowski/Qwen4-35B-A3B-GGUF/raw/main/README.md) | Verified (text table) || Qwen3.8-27B | AtomicChat AD | Quantization fidelity curves | 10 quant tiers / 10 values | H100, self BF16 reference, held-out technical corpus; 60x2048 tokens per corpus<br>GGUF file size | [Source](https://huggingface.co/AtomicChat/Qwen3.8-27B-GGUF) | Direct read | Verified (text table) || Qwen3.8-27B | Bartowski + SINQ | Quantization fidelity curves | 12 quant tiers / 12 values | Wikitext-2 full test, 64K context, 297,193 aligned targets, BF16 reference, BeeLlama.cpp v0.5.0<br>GGUF file size | [Source](https://huggingface.co/Anbeeld/Qwen3.8-27B-GGUF-Bartowski-SINQ) | Direct read | Verified (text table) || Inkling-2-Mini | AtomicChat AD | Quantization fidelity curves | 9 quant tiers / 9 values | H100, self BF16 reference, 4096-token neutral windows<br>GGUF file size | [Source](https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF) | Direct read | Verified (text table) || Inkling-2-Mini | QUASAR-QAT | Quantization fidelity curves | 12 quant tiers / 12 values | A6000, ggml BF16 reference, WikiText-2 test ctx512 (40 chunks) + 90 held-out thinking chats ctx2048<br>GGUF file size | [Source](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF) | [Mirror](https://cdn-avatars.qwak.ai/QUASAR-QAT/Inkling-2-Mini-GGUF) | Verified (text table) || Inkling-2-Mini | Unsloth UD v3.1 | Quantization fidelity curves | 9 quant tiers / 9 values | Mean KLD and same-top-token vs UD-Q8_K_XL reference (22.87 GB); Unsloth Dynamic 3.1<br>UD-Q8_K_XL (22.87 GB) | [Source](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF) | [Mirror](https://cdn-avatars.qwak.ai/unsloth/Inkling-2-Mini-GGUF) | Verified (text table) || Qwen3.8-Flash-Next | Unsloth D3.1 | Quantization fidelity curves | 10 quant tiers / 10 values | BF16 full reference; mean KLD & Top-1 recovery over 10 quants (official qwen3.8-next table, 3-dec top-1 / 6-dec KLD)<br>total size incl. n-gram shard | [Source](https://www.unsloth.ai/docs/zh/mo-xing/qwen3.8-next) | Direct read | Verified (text table) || Qwen3.8-Flash-Next | ISTA GSQ-RCO | Quantization fidelity curves | 4 quant tiers / 4 values | BF16 354GB reference, dev-set KLD + AIME25/GPQA-D/LiveCodeBench v6, task mean 93.12<br>total download incl. n-gram shard | [Source](https://huggingface.co/pfeifferj/Qwen3.8-Flash-Next-GSQ-RCO-GGUF) | Direct read | Verified (text table) || DeepSeek-V4.1-Flash-1214 | Unsloth UD v3.1 | Quantization fidelity curves | 9 quant tiers / 9 values | Top-1/KLD vs BF16 (lossless) over ~418K tokens / 12 domains (Wikipedia, web, code, multilingual, long-context, chat, math, code-reasoning, tool-calling); avg6 = AIME25 + HMMT Feb26 + GPQA-D + MMLU-Pro + IFEval + LCB v6(32K); acc = avg of 6 (BF16/UD-Q8_K_XL ref = 87.68)<br>disk total (weights + Engram table on SSD); Engram-only basis: IQ1_S 122.4 / IQ1_M 139.8 / IQ2_XXS 165.3 / Q2_K_XL 199.6 / IQ3_XXS 233.5 / IQ3_S 262.3 / Q3_K_XL 282.3 / Q4_K_XL 297.9 / Q8_K_XL 305.6 | [Source](https://unsloth.ai/docs/models/deepseek-v4.1-flash) | Direct read | Verified (text table) || DeepSeek-V4.1-Flash-1214 | GSQ-RCO | Quantization fidelity curves | 3 quant tiers / 3 values | Same avg6 protocol; claimed vs measured restoration with 95% CI and p-values (IQ1_M 98.70 claimed / 97.24 measured; IQ2_XXS 100.0 / 98.38; IQ2_XS 99.8 / 99.54)<br>disk total (weights + Engram on SSD) | [Source](https://unsloth.ai/docs/models/deepseek-v4.1-flash) | Direct read | Verified (text table) || Mistral 5 Nano (NemoChonk) | Magnitude 官方 GGUF | Quantization fidelity curves | 3 quant tiers / 3 values | Forward KL and Top-1 agreement vs native MXFP4, 24,325 assistant-token positions across 34 held-out prompts (40 turns); MTP drafter + Pixtral vision<br>disk size (GGUF + embedded MTP; Engram/vision separate) | [Source](https://huggingface.co/magnitudedev/NemoChonk-Nano-95B-A7B-Preview-GGUF) | Direct read | Verified (text table) || Qwen3.8-27B | ISTA-DASLab | Same-benchmark score matrix | 8 variants x 7 tests / 56 values | Publisher self-evaluation: three reasoning benchmarks AIME25 / GPQA-Diamond / LiveCodeBench v6, plus Wikitext2/C4/FineWeb-Edu PPL and a 5-task zero-shot mean. Baseline is same-card BF16 (53.8GB). The three UD rows are ISTA's same-protocol re-measurement for comparison.<br>UD rows follow the ISTA protocol; Unsloth disputes the AIME25/LCB conclusions (see caveats). | [Source](https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF) | [Mirror](https://unsloth.ai/docs/models/qwen3.8.md) | Verified (publisher text table) || Qwen3.8-Flash-Next | ISTA-DASLab | Same-benchmark score matrix | 5 variants x 5 tests / 24 values | Same as the 27B panel: AIME25 / GPQA-Diamond / LiveCodeBench v6 + 3-task mean + 5-task zero-shot mean. Baseline BF16 (354GB, including the n-gram shard). xhigh reasoning effort.<br>IQ3_S has no zero-shot result; ZS/task means slightly above 100% are within one standard error and should be read as parity. | [Source](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF) | Direct read | Verified (publisher text table) || Qwen4-35B-A3B | Unsloth | Same-benchmark score matrix | 22 variants x 4 tests / 66 values | Three test families under one protocol (A100/B200, thinking on): (1) 4-Bench accuracy = GSM8K+MATH-500+CRUXEval-O+MMLU-Pro aggregated over 300 questions x 4 samples, BF16=95.3; (2) BFCL v3 AST tool use, 200 questions x 2; (3) vision ChartQA/DocVQA/TextVQA, 100 questions each. The latter two use UD-Q8_K_XL as reference.<br>Qwen4 publishes no per-task quantized scores for AIME25/GPQA, only the 4-task aggregate; it cannot be joined with ISTA's per-task panels. BFCL/vision baselines are UD-Q8_K_XL, not BF16. | [Source](https://unsloth.ai/docs/models/qwen4) | Direct read | Verified (publisher text table) || Qwen4-35B-A3B | ISTA-DASLab | Same-benchmark score matrix | 5 variants x 4 tests / 20 values | Publisher self-evaluation: AIME25 (10 runs), GPQA-Diamond and LiveCodeBench v6 (3 runs each), plus the 3-task mean, all at reasoning effort xhigh. Baseline is the same-card BF16 (95.33 / 88.72 / 70.86; task mean 84.97). Size is the On GPU weight under llama.cpp -ngl 99, excluding the 1.02GB token embedding and the 40.96GB n-gram table, both kept in system RAM; the GGUF model file is 1.51GB larger.<br>Every build needs a shared n-gram table: BF16 40.96GB or Q8_0 21.76GB, resident in system RAM rather than VRAM. All card results use the BF16 table; the Q8_0 table was not benchmarked. IQ3_XXS and IQ3_S differ by 0.35 task-average points, within noise. Size is VRAM weight, not download size. | [Source](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF) | [Mirror](https://github.com/IST-DASLab/GSQ-RCO-eval) | Verified (publisher text table) || Four models, original weights | Qwen official | Same-benchmark score matrix | 4 variants x 12 tests / 48 values | BF16 original weights of four models with one shared agentic/general benchmark suite (published by Qwen, compiled by Unsloth). This is an 'original model reference' panel answering 'which model leads on which test'.<br>These are BF16 original-model scores, not quantized ones; AA-Briefcase is an Elo score (different scale, normalized separately in the profile chart). | [Source](https://unsloth.ai/docs/models/qwen4) | Direct read | Verified (publisher text table) || Inkling-2-Mini | QUASAR-QAT | Same-benchmark score matrix | 8 variants x 6 tests / 48 values | Six general benchmarks: GSM8K / MMLU-Pro / IFEval / HumanEval+ / MBPP+ / GPQA-Diamond. Reference is Q8_0 (27.82GB), not BF16.<br>Reference is Q8_0; IQ4_XS is within error of Q8_0 across the six tasks, but slightly lower on IFEval (91.7 vs 93.5). | [Source](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF) | Direct read | Verified (publisher text table) || Inkling-2-Mini | ShinMegamiBoson | Same-benchmark score matrix | 7 variants x 2 tests / 14 values | Same harness: GSM8K test[:200] and HumanEval (164), greedy; unmodified vs 960 thinking-token cap. This table uses the unmodified column against its own BF16 teacher (18.89 GB).<br>Single-author self-test, only 200/164 items, noisy. The same card also lists a 960 thinking-token cap variant (e.g. 5.4GB at 93.5%/85.4%); this table uses the unmodified column only, never mixing the two. | [Source](https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB) | Direct read | Verified (publisher text table) || Qwen3.8-27B | KarLexAI | Same-benchmark score matrix | 6 variants x 3 tests / 18 values | Same harness: combined AIME 2025+2026 / IFEval / MATH-500, thinking on. Five KLX tiers + BF16 (~54GB). Paired differences against same-size Unsloth/ISTA files are included (+/-1 SE).<br>AIME is a combined 2025+2026 set, a different subset from ISTA's AIME25; the paired Unsloth comparison has not been rerun for the three older files after the UD3.1 update in Oct-Nov. | [Source](https://huggingface.co/KarLexAI/Qwen3.8-27B-GGUF) | Direct read | Verified (publisher text table) || Qwen3.8-27B | @superalesha | Same-benchmark score matrix | 11 variants x 2 tests / 13 values | 300 frozen-task pass rate (maximum thinking, paired with BF16) plus a separate 240-task agentic ladder (max 720, noise floor about 3 points).<br>No BF16 run for the agentic ladder; three tiers are missing from the pass-rate set (not run). p-values show no statistically significant difference from BF16 at 4-bit and above. | [Source](https://vramcalculator.com/qwen-3-8-27b-quantization) | Direct read | Verified (publisher text table) |

## Gaps that remain

### Qwen3.8-27B · Unsloth UD3.1 per-tier KLD / Top-1 table

- Status: Not filled (official images only)
- Reason: The official page publishes these curves as images only. Only scattered text anchors exist (UD-IQ1_S 6.2GB ~72% top-1; UD-Q2_K_XL 9.83GB about 8 points above the next best). We do not digitize images into numbers.
- Source: https://unsloth.ai/docs/models/qwen3.8
- Alternative: A reproducible text-table alternative exists: bartowski imatrix (wiki.test.raw / 100 chunks), 24 tiers; see ledger entry q27-bartowski.

### Qwen3.8-Flash-Next · GSQ-RCO IQ3_S zero-shot 5-task mean

- Status: Not published (official n/a)
- Reason: ISTA's official results table explicitly marks IQ3_S as n/a; the value was never published.
- Source: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF

### Qwen4-35B-A3B · Missing BFCL / vision cells for some Unsloth tiers

- Status: Not measured (outside official table)
- Reason: Unsloth publishes BFCL for 14 tiers and vision for 8 tiers only; BF16 has neither. Blanks mean not measured upstream.
- Source: https://unsloth.ai/docs/models/qwen4

### Qwen3.8-27B · Blank cells in the 300-task + agentic ladder panel

- Status: Not measured (author did not publish)
- Reason: The author did not run several tiers on the 300-task set, and BF16 plus some tiers were not run on the agentic ladder.
- Source: https://vramcalculator.com/qwen-3-8-27b-quantization

### Qwen3.8-Flash-Next · KLD / Top-1 / benchmark scores for community AWQ / GPTQ builds

- Status: Not published (no public measurements)
- Reason: The three selective-AWQ repos document detailed recipes but publish no fidelity or task scores. FitMyLLM percentages are estimates, not measurements, so they are excluded.
- Source: https://huggingface.co/yobo2u/Qwen3.8-Flash-Next-AWQ

### All four models · Downstream benchmark scores at quantized tiers

- Status: Structural gap
- Reason: Except ISTA GSQ-RCO and Unsloth Qwen4 4-Bench/BFCL/vision, publishers report BF16 scores only. Filling across models would mix harnesses and break the one-curve-one-protocol rule.
- Source: https://unsloth.ai/docs/models/qwen3.8


## Independent re-audit (2026-12-06)

> Method: Visited every publisher's original page (HuggingFace model cards via direct or read-only mirror, Unsloth official docs) and compared each local JSON value against the source table. KLD matched with numeric tolerance; top-1 and task scores checked at source precision.

Of 19 sources: 16 matched exactly, 1 precision-corrected, 1 rebuilt, 1 not independently verifiable.

### Exact matches

- `qwen4-ud31` Qwen4 · Unsloth UD v3.1 (21 values) — KLD / Top-1 / Accuracy columns match the official table tier by tier · [source](https://unsloth.ai/docs/models/qwen4)
- `qwen4-ngquocvinh` Qwen4 · ngquocvinh imatrix (29 values) — All 29 tiers of KLD/Top-1 matched · [source](https://huggingface.co/ngquocvinh/Qwen4-35B-A3B-GGUF)
- `qwen4-bartowski` Qwen4 · bartowski imatrix (24 values) — All 24 tiers of KLD/Top-1 matched · [source](https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF)
- `q27-ad` Qwen3.8-27B · AtomicChat AD (10 values) — All 10 tiers of KLD/Top-1 matched · [source](https://huggingface.co/AtomicChat/Qwen3.8-27B-GGUF)
- `q27-sinq` Qwen3.8-27B · SINQ (12 values) — All 12 tiers of KLD/Top-1 matched · [source](https://huggingface.co/Anbeeld/Qwen3.8-27B-GGUF-Bartowski-SINQ)
- `ink-ad` Inkling · AtomicChat AD (9 values) — All 9 tiers matched · [source](https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF)
- `ink-quasar` Inkling · QUASAR QAT (12 values) — All 12 tiers of KLD/Top-1 matched · [source](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF)
- `ink-unsloth-ud31` Inkling · Unsloth UD v3.1 (9 values) — All 9 tiers matched · [source](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
- `qwen4-official` Qwen official four-model 12 benchmarks (48 values) — All 48 scores (4 models x 12 benchmarks) match the official table · [source](https://unsloth.ai/docs/models/qwen4)
- `q27-gsq` 27B · ISTA GSQ-RCO panel (56 values) — All 56 values (8 tiers x 7 tests) matched · [source](https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF)
- `flash-gsq` Flash-Next · ISTA GSQ-RCO panel (24 values) — All 24 values (5 tiers x 5 tests) matched; IQ3_S blank zs = official n/a · [source](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)
- `ink-quasar-panel` Inkling · QUASAR 6-task panel (48 values) — All 48 values (8 tiers x 6 tests) matched · [source](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF)
- `q27-klx` 27B · KLX panel (18 values) — All 18 values (6 tiers x 3 tests) matched · [source](https://huggingface.co/KarLexAI/Qwen3.8-27B-GGUF)
- `panel-qwen4-ud` Qwen4 · Unsloth 4-Bench/BFCL/Vision (66 values) — All 66 values (22 tiers x 3 families) matched · [source](https://unsloth.ai/docs/models/qwen4)
- `fn-gsq-fidelity` Flash-Next · ISTA GSQ-RCO fidelity (4 values) — All 4 tiers of KLD/task-mean matched · [source](https://huggingface.co/pfeifferj/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)
- `qwen4-gsq-rco` Qwen4 · ISTA GSQ-RCO GGUF (25 values) — All 25 values in the official Results table (5 rows x 4 task scores + recovery) match tier by tier; size uses the On GPU column, n-gram table listed separately. · [source](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)

### Corrections

- `fn-ud31` Flash-Next · Unsloth D3.1 fidelity: was [Top-1 truncated to 2 decimals (77.33), KLD to 5 decimals], now [Official 3-decimal Top-1 (77.325) and 6-decimal KLD (0.396070); all 10 tiers replaced with official precise values]. Used in quality curves only, not in estimated scores; generators rerun · [source](https://www.unsloth.ai/docs/zh/mo-xing/qwen3.8-next)
- `ink-lamq` Inkling · LookAtMyQuant panel: was [6 rows including 3 fabricated Unsloth UD comparison rows; baseline 73.5/40.2, none of the values exist in the official source], now [Rebuilt as 7 LAMQ in-house tiers from the official unmodified column, baseline 94.0/89.6; removed unsourced UD comparison rows]. Affects GSM8K/HumanEval panels and related text; all generators rerun; four-model overview estimates unaffected · [source](https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB)

### Not independently verified

- `q27-superalesha` 27B · superalesha 300-task + Agentic: Cloudflare bot check blocks both direct access and read-only mirrors; values retained but flagged "not independently verified" in the ledger — cite with caution · [source](https://vramcalculator.com/qwen-3-8-27b-quantization)

## Caveats

- Top-1 is single-token argmax agreement and does not measure reasoning quality;
- KLD references vary (BF16 / Q8_0 / UD-Q8_K_XL) and corpora span 512 to 64K tokens, so the same quant tier is not comparable across publishers;
- Blank cells mean the publisher never measured or published them; no estimates are substituted.

> Data checked: 2026-12-06. Always cite the original source links.

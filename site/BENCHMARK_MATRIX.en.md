# Cross-model quantization quality · same-benchmark absolute score matrix

> Collected 2026-12-06 · 9 same-protocol panels · 76 version rows · 4 models

## Why panels instead of one big table

No single publisher has tested every model × every quant with one identical harness. Merging numbers from different sources means **cross-protocol mixing** — a single-run AIME25 100% is not the same as 93–96% over 14 repeats, and LiveCodeBench at 96K context differs from 128K.

So this doc is split into **9 panels**, each locking one publisher and one **test protocol**. Rows inside a panel are strictly comparable; across panels compare only shape and turning points.

Two tables serve different needs:

- **Absolute-score table**: raw published numbers (**bold** = best in column).
- **Relative-baseline table**: score ÷ baseline ×100 (PPL inverted); **100% = parity**, >100% = beats the source model. The profile charts use these values so different units (points / PPL / Elo) can share one axis.

⚠️ Full caveats at the end.

## Panel index

| # | Panel | Tests | Variants | Baseline |
|---:|---|---:|---:|---|
| 1 | [Qwen3.8-27B · ISTA GSQ-RCO](#p1) | 7 | 8 | BF16 |
| 2 | [Qwen3.8-Flash-Next · ISTA GSQ-RCO](#p2) | 5 | 5 | BF16 |
| 3 | [Qwen4-35B-A3B · Unsloth UD v3.1](#p3) | 4 | 22 | BF16 / UD-Q8_K_XL |
| 4 | [Qwen4-35B-A3B · ISTA GSQ-RCO GGUF](#p4) | 4 | 5 | BF16 |
| 5 | [Four models, original weights · Qwen official benchmarks](#p5) | 12 | 4 | Qwen4-35B-A3B |
| 6 | [Inkling-2-Mini · QUASAR-QAT](#p6) | 6 | 8 | Q8_0 |
| 7 | [Inkling-2-Mini · LookAtMyQuant (personal repo)](#p7) | 2 | 7 | BF16 teacher |
| 8 | [Qwen3.8-27B · KLX GGUF (personal repo)](#p8) | 3 | 6 | BF16 |
| 9 | [Qwen3.8-27B · 300-task + Agentic ladder (community)](#p9) | 2 | 11 | BF16 / top ladder tier |

<a id="p1"></a>
## 1. Qwen3.8-27B · ISTA GSQ-RCO

- Protocol：Publisher self-evaluation: three reasoning benchmarks AIME25 / GPQA-Diamond / LiveCodeBench v6, plus Wikitext2/C4/FineWeb-Edu PPL and a 5-task zero-shot mean. Baseline is same-card BF16 (53.8GB). The three UD rows are ISTA's same-protocol re-measurement for comparison.
- Source：[ISTA-DASLab](https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF) · [Unsloth rebuttal](https://unsloth.ai/docs/models/qwen3.8.md)
- Caveat：UD rows follow the ISTA protocol; Unsloth disputes the AIME25/LCB conclusions (see caveats).

### 1.1 Absolute scores

| Quant variant | AIME25<br><sub>pts</sub> | GPQA-Diamond<br><sub>pts</sub> | LiveCodeBench v6<br><sub>pts</sub> | Zero-shot 5-test mean<br><sub>pts</sub> | WikiText-2 PPL<br><sub>PPL (lower better)</sub> | C4 PPL<br><sub>PPL (lower better)</sub> | FineWeb-Edu PPL<br><sub>PPL (lower better)</sub> |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 original <sub>(Baseline)</sub><br><sub>53.8 GB</sub> | **100** | **89.9** | **85.71** | 74.34 | **7.05** | **11.45** | **8.14** |
| GSQ IQ2_XS <sub>(ISTA)</sub><br><sub>8.4 GB</sub> | 96.67 | 84.85 | 76.57 | 74.54 | 7.69 | 12.98 | 9.19 |
| GSQ IQ2_S <sub>(ISTA)</sub><br><sub>9.3 GB</sub> | **100** | 86.36 | 82.29 | **75.7** | 7.39 | 12.40 | 8.80 |
| GSQ IQ3_XXS <sub>(ISTA)</sub><br><sub>10.1 GB</sub> | **100** | 88.89 | 84.57 | 74.81 | 7.20 | 12.13 | 8.59 |
| GSQ IQ3_S <sub>(ISTA recommended)</sub><br><sub>11.8 GB</sub> | **100** | 89.39 | **85.71** | 74.47 | 7.07 | 11.76 | 8.34 |
| UD-IQ2_S <sub>(Unsloth@ISTA)</sub><br><sub>8.4 GB</sub> | 86.67 | 76.26 | 72 | 73.8 | 8.02 | 12.78 | 9.08 |
| UD-Q2_K_XL <sub>(Unsloth@ISTA)</sub><br><sub>9.8 GB</sub> | **100** | 86.87 | 82.28 | 74.37 | 7.54 | 12.25 | 8.69 |
| UD-IQ3_S <sub>(Unsloth@ISTA)</sub><br><sub>12 GB</sub> | 96.67 | **89.9** | 84 | 75.49 | 7.16 | 11.75 | 8.34 |

### 1.2 Relative to baseline % (chart data)

| Quant variant | AIME25 | GPQA-Diamond | LiveCodeBench v6 | Zero-shot 5-test mean | WikiText-2 PPL | C4 PPL | FineWeb-Edu PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 original | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GSQ IQ2_XS | 96.7% | 94.4% | 89.3% | 100.3% | 91.7% | 88.2% | 88.6% |
| GSQ IQ2_S | 100.0% | 96.1% | 96.0% | 101.8% | 95.4% | 92.3% | 92.5% |
| GSQ IQ3_XXS | 100.0% | 98.9% | 98.7% | 100.6% | 97.9% | 94.4% | 94.8% |
| GSQ IQ3_S | 100.0% | 99.4% | 100.0% | 100.2% | 99.7% | 97.4% | 97.6% |
| UD-IQ2_S | 86.7% | 84.8% | 84.0% | 99.3% | 87.9% | 89.6% | 89.6% |
| UD-Q2_K_XL | 100.0% | 96.6% | 96.0% | 100.0% | 93.5% | 93.5% | 93.7% |
| UD-IQ3_S | 96.7% | 100.0% | 98.0% | 101.5% | 98.5% | 97.4% | 97.6% |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-q27-gsq-en-dark.svg"><img src="assets/bench_matrix/bm-q27-gsq-en.svg" alt="Qwen3.8-27B · ISTA GSQ-RCO"></picture>

<p align="center"><sub>UD rows follow the ISTA protocol; Unsloth disputes the AIME25/LCB conclusions (see caveats).</sub></p>

<a id="p2"></a>
## 2. Qwen3.8-Flash-Next · ISTA GSQ-RCO

- Protocol：Same as the 27B panel: AIME25 / GPQA-Diamond / LiveCodeBench v6 + 3-task mean + 5-task zero-shot mean. Baseline BF16 (354GB, including the n-gram shard). xhigh reasoning effort.
- Source：[ISTA-DASLab](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)
- Caveat：IQ3_S has no zero-shot result; ZS/task means slightly above 100% are within one standard error and should be read as parity.

### 2.1 Absolute scores

| Quant variant | AIME25<br><sub>pts</sub> | GPQA-Diamond<br><sub>pts</sub> | LiveCodeBench v6<br><sub>pts</sub> | Three-task mean<br><sub>pts</sub> | Zero-shot 5-test mean<br><sub>pts</sub> |
|---|---:|---:|---:|---:|---:|
| BF16 original <sub>(Baseline)</sub><br><sub>354 GB</sub> | **100** | 91.92 | **87.43** | 93.12 | 76.94 |
| GSQ Q2_0 <sub>(Throughput-first)</sub><br><sub>66.4 GB</sub> | 96.67 | 89.39 | 81.14 | 89.07 | **78** |
| GSQ IQ2_XS <sub>(ISTA)</sub><br><sub>68 GB</sub> | 96.67 | 87.37 | 83.43 | 89.16 | 77.16 |
| GSQ IQ3_XXS <sub>(ISTA)</sub><br><sub>75.8 GB</sub> | **100** | 91.41 | 86.29 | 92.57 | 77.23 |
| GSQ IQ3_S <sub>(ISTA recommended)</sub><br><sub>83.6 GB</sub> | **100** | **92.93** | 86.86 | **93.26** | — |

### 2.2 Relative to baseline % (chart data)

| Quant variant | AIME25 | GPQA-Diamond | LiveCodeBench v6 | Three-task mean | Zero-shot 5-test mean |
|---|---:|---:|---:|---:|---:|
| BF16 original | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GSQ Q2_0 | 96.7% | 97.2% | 92.8% | 95.7% | 101.4% |
| GSQ IQ2_XS | 96.7% | 95.1% | 95.4% | 95.7% | 100.3% |
| GSQ IQ3_XXS | 100.0% | 99.4% | 98.7% | 99.4% | 100.4% |
| GSQ IQ3_S | 100.0% | 101.1% | 99.3% | 100.2% | — |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-flash-gsq-en-dark.svg"><img src="assets/bench_matrix/bm-flash-gsq-en.svg" alt="Qwen3.8-Flash-Next · ISTA GSQ-RCO"></picture>

<p align="center"><sub>IQ3_S has no zero-shot result; ZS/task means slightly above 100% are within one standard error and should be read as parity.</sub></p>

<a id="p3"></a>
## 3. Qwen4-35B-A3B · Unsloth UD v3.1

- Protocol：Three test families under one protocol (A100/B200, thinking on): (1) 4-Bench accuracy = GSM8K+MATH-500+CRUXEval-O+MMLU-Pro aggregated over 300 questions x 4 samples, BF16=95.3; (2) BFCL v3 AST tool use, 200 questions x 2; (3) vision ChartQA/DocVQA/TextVQA, 100 questions each. The latter two use UD-Q8_K_XL as reference.
- Source：[Unsloth](https://unsloth.ai/docs/models/qwen4)
- Caveat：Qwen4 publishes no per-task quantized scores for AIME25/GPQA, only the 4-task aggregate; it cannot be joined with ISTA's per-task panels. BFCL/vision baselines are UD-Q8_K_XL, not BF16.

### 3.1 Absolute scores

| Quant variant | 4-Bench accuracy<br><sub>%</sub> | BFCL v3 tool use<br><sub>pts</sub> | Vision 3-test total<br><sub>pts</sub> | Top-1 agreement<br><sub>%</sub> |
|---|---:|---:|---:|---:|
| BF16 original <sub>(acc baseline)</sub><br><sub>70.1 GB</sub> | **95.3** | — | — | **100** |
| UD-IQ1_S<br><sub>9.8 GB</sub> | 89.6 | 0.818 | — | 80.1 |
| UD-IQ1_M<br><sub>10.8 GB</sub> | 93.4 | 0.840 | — | 81.99 |
| UD-IQ2_XXS<br><sub>11.9 GB</sub> | 93.6 | 0.860 | — | 84 |
| UD-IQ2_XS<br><sub>13 GB</sub> | 93.8 | 0.875 | — | 85.42 |
| UD-IQ2_S<br><sub>14 GB</sub> | 94.7 | 0.873 | — | 86.8 |
| UD-IQ2_M<br><sub>15.1 GB</sub> | 94.3 | 0.868 | — | 88 |
| UD-Q2_K_XL<br><sub>16.2 GB</sub> | 94.8 | 0.873 | — | 88.98 |
| UD-IQ3_XXS<br><sub>17.2 GB</sub> | 94.8 | 0.868 | — | 89.96 |
| UD-IQ3_S<br><sub>18.3 GB</sub> | 94.7 | 0.863 | — | 90.66 |
| UD-Q3_K_XL<br><sub>19.4 GB</sub> | 94 | 0.868 | — | 91.39 |
| UD-IQ4_XS <sub>(24GB pick)</sub><br><sub>20.5 GB</sub> | 95.2 | 0.868 | — | 91.83 |
| UD-IQ4_NL<br><sub>21.6 GB</sub> | 95 | **0.885** | — | 92.34 |
| UD-Q4_K_S<br><sub>22.7 GB</sub> | 94.5 | — | — | 92.72 |
| UD-Q4_K_M<br><sub>23.7 GB</sub> | 94.4 | — | 0.880 | 93.2 |
| UD-Q4_K_XL<br><sub>24.7 GB</sub> | 95 | 0.863 | 0.880 | 93.2 |
| UD-Q5_K_S<br><sub>25.9 GB</sub> | **95.3** | — | 0.877 | 93.78 |
| UD-Q5_K_M <sub>(Best vision)</sub><br><sub>27 GB</sub> | 95.2 | — | **0.888** | 94 |
| UD-Q5_K_XL<br><sub>27.8 GB</sub> | 95 | — | 0.868 | 94.2 |
| UD-Q6_K<br><sub>29.2 GB</sub> | **95.3** | — | 0.883 | 94.35 |
| UD-Q6_K_XL<br><sub>30.5 GB</sub> | 94.9 | — | 0.874 | 94.52 |
| UD-Q8_K_XL <sub>(Reference)</sub><br><sub>40.5 GB</sub> | 94.8 | 0.870 | 0.873 | 95.49 |

### 3.2 Relative to baseline % (chart data)

| Quant variant | 4-Bench accuracy | BFCL v3 tool use | Vision 3-test total | Top-1 agreement |
|---|---:|---:|---:|---:|
| BF16 original | 100.0% | — | — | 100.0% |
| UD-IQ1_S | 94.0% | 94.0% | — | 80.1% |
| UD-IQ1_M | 98.0% | 96.6% | — | 82.0% |
| UD-IQ2_XXS | 98.2% | 98.9% | — | 84.0% |
| UD-IQ2_XS | 98.4% | 100.6% | — | 85.4% |
| UD-IQ2_S | 99.4% | 100.3% | — | 86.8% |
| UD-IQ2_M | 99.0% | 99.8% | — | 88.0% |
| UD-Q2_K_XL | 99.5% | 100.3% | — | 89.0% |
| UD-IQ3_XXS | 99.5% | 99.8% | — | 90.0% |
| UD-IQ3_S | 99.4% | 99.2% | — | 90.7% |
| UD-Q3_K_XL | 98.6% | 99.8% | — | 91.4% |
| UD-IQ4_XS | 99.9% | 99.8% | — | 91.8% |
| UD-IQ4_NL | 99.7% | 101.7% | — | 92.3% |
| UD-Q4_K_S | 99.2% | — | — | 92.7% |
| UD-Q4_K_M | 99.1% | — | 100.8% | 93.2% |
| UD-Q4_K_XL | 99.7% | 99.2% | 100.8% | 93.2% |
| UD-Q5_K_S | 100.0% | — | 100.5% | 93.8% |
| UD-Q5_K_M | 99.9% | — | 101.7% | 94.0% |
| UD-Q5_K_XL | 99.7% | — | 99.4% | 94.2% |
| UD-Q6_K | 100.0% | — | 101.1% | 94.3% |
| UD-Q6_K_XL | 99.6% | — | 100.1% | 94.5% |
| UD-Q8_K_XL | 99.5% | 100.0% | 100.0% | 95.5% |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-qwen4-ud-en-dark.svg"><img src="assets/bench_matrix/bm-qwen4-ud-en.svg" alt="Qwen4-35B-A3B · Unsloth UD v3.1"></picture>

<p align="center"><sub>Qwen4 publishes no per-task quantized scores for AIME25/GPQA, only the 4-task aggregate; it cannot be joined with ISTA&#x27;s per-task panels. BFCL/vision baselines are UD-Q8_K_XL, not BF16.</sub></p>

<a id="p4"></a>
## 4. Qwen4-35B-A3B · ISTA GSQ-RCO GGUF

- Protocol：Publisher self-evaluation: AIME25 (10 runs), GPQA-Diamond and LiveCodeBench v6 (3 runs each), plus the 3-task mean, all at reasoning effort xhigh. Baseline is the same-card BF16 (95.33 / 88.72 / 70.86; task mean 84.97). Size is the On GPU weight under llama.cpp -ngl 99, excluding the 1.02GB token embedding and the 40.96GB n-gram table, both kept in system RAM; the GGUF model file is 1.51GB larger.
- Source：[ISTA-DASLab](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF) · [Unsloth rebuttal](https://github.com/IST-DASLab/GSQ-RCO-eval)
- Caveat：Every build needs a shared n-gram table: BF16 40.96GB or Q8_0 21.76GB, resident in system RAM rather than VRAM. All card results use the BF16 table; the Q8_0 table was not benchmarked. IQ3_XXS and IQ3_S differ by 0.35 task-average points, within noise. Size is VRAM weight, not download size.

### 4.1 Absolute scores

| Quant variant | AIME25<br><sub>pts</sub> | GPQA-Diamond<br><sub>pts</sub> | LiveCodeBench v6<br><sub>pts</sub> | 3-task mean<br><sub>pts</sub> |
|---|---:|---:|---:|---:|
| BF16 original <sub>(Baseline)</sub><br><sub>69.06 GB</sub> | **95.33** | **88.72** | 70.86 | **84.97** |
| GSQ-RCO IQ2_S <sub>(ISTA)</sub><br><sub>11.88 GB</sub> | 92.33 | 86.03 | 68.38 | 82.25 |
| GSQ-RCO Q2_K_XL <sub>(ISTA)</sub><br><sub>12.96 GB</sub> | 92.67 | 87.54 | 68.95 | 83.05 |
| GSQ-RCO IQ3_XXS <sub>(ISTA sweet spot)</sub><br><sub>14.03 GB</sub> | 95 | 87.54 | 71.24 | 84.59 |
| GSQ-RCO IQ3_S <sub>(ISTA recommended)</sub><br><sub>15.11 GB</sub> | 94.33 | 86.2 | **72.19** | 84.24 |

### 4.2 Relative to baseline % (chart data)

| Quant variant | AIME25 | GPQA-Diamond | LiveCodeBench v6 | 3-task mean |
|---|---:|---:|---:|---:|
| BF16 original | 100.0% | 100.0% | 100.0% | 100.0% |
| GSQ-RCO IQ2_S | 96.9% | 97.0% | 96.5% | 96.8% |
| GSQ-RCO Q2_K_XL | 97.2% | 98.7% | 97.3% | 97.7% |
| GSQ-RCO IQ3_XXS | 99.7% | 98.7% | 100.5% | 99.6% |
| GSQ-RCO IQ3_S | 99.0% | 97.2% | 101.9% | 99.1% |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-qwen4-gsq-en-dark.svg"><img src="assets/bench_matrix/bm-qwen4-gsq-en.svg" alt="Qwen4-35B-A3B · ISTA GSQ-RCO GGUF"></picture>

<p align="center"><sub>Every build needs a shared n-gram table: BF16 40.96GB or Q8_0 21.76GB, resident in system RAM rather than VRAM. All card results use the BF16 table; the Q8_0 table was not benchmarked. IQ3_XXS and IQ3_S differ by 0.35 task-average points, within noise. Size is VRAM weight, not download size.</sub></p>

<a id="p5"></a>
## 5. Four models, original weights · Qwen official benchmarks

- Protocol：BF16 original weights of four models with one shared agentic/general benchmark suite (published by Qwen, compiled by Unsloth). This is an 'original model reference' panel answering 'which model leads on which test'.
- Source：[Qwen official](https://unsloth.ai/docs/models/qwen4)
- Caveat：These are BF16 original-model scores, not quantized ones; AA-Briefcase is an Elo score (different scale, normalized separately in the profile chart).

### 5.1 Absolute scores

| Quant variant | Terminal Bench 4.1<br><sub>pts</sub> | DeepSWE v1.1<br><sub>pts</sub> | FrontierCode 2.0<br><sub>pts</sub> | NL2Repo<br><sub>pts</sub> | APEX Agents 1.1<br><sub>pts</sub> | Work360<br><sub>pts</sub> | AA-Briefcase (Elo)<br><sub>Elo</sub> | AutomationBench-AA<br><sub>pts</sub> | HealthBench Pro<br><sub>pts</sub> | GPQA<br><sub>pts</sub> | Chartography<br><sub>pts</sub> | VideoIndex<br><sub>pts</sub> |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B <sub>(Baseline)</sub> | 21.2 | **61.8** | 16.1 | **51.7** | 59 | 42.9 | 1486 | **57.9** | **47.4** | 86.9 | **27.8** | **52.9** |
| Qwen3.8-Flash-Next | **24.2** | 58.7 | **27.1** | 48.1 | **61** | **43.7** | **1567** | 55.9 | 34.8 | **91.7** | 24.6 | 51.4 |
| Qwen3.8-27B | 5.6 | 42.2 | 14.9 | 42.3 | 47.5 | 37.1 | 1391 | 48.2 | 29.8 | 89.2 | **27.8** | 51.9 |
| Inkling2 Mini | 5.6 | 48.2 | 15.1 | 41.8 | 50.9 | 30.4 | 1263 | 41.8 | 45.7 | 86.9 | 22.1 | 44 |

### 5.2 Relative to baseline % (chart data)

| Quant variant | Terminal Bench 4.1 | DeepSWE v1.1 | FrontierCode 2.0 | NL2Repo | APEX Agents 1.1 | Work360 | AA-Briefcase (Elo) | AutomationBench-AA | HealthBench Pro | GPQA | Chartography | VideoIndex |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Qwen3.8-Flash-Next | 114.2% | 95.0% | 168.3% | 93.0% | 103.4% | 101.9% | 105.5% | 96.5% | 73.4% | 105.5% | 88.5% | 97.2% |
| Qwen3.8-27B | 26.4% | 68.3% | 92.5% | 81.8% | 80.5% | 86.5% | 93.6% | 83.2% | 62.9% | 102.6% | 100.0% | 98.1% |
| Inkling2 Mini | 26.4% | 78.0% | 93.8% | 80.9% | 86.3% | 70.9% | 85.0% | 72.2% | 96.4% | 100.0% | 79.5% | 83.2% |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-qwen4-official-en-dark.svg"><img src="assets/bench_matrix/bm-qwen4-official-en.svg" alt="Four models, original weights · Qwen official benchmarks"></picture>

<p align="center"><sub>These are BF16 original-model scores, not quantized ones; AA-Briefcase is an Elo score (different scale, normalized separately in the profile chart).</sub></p>

<a id="p6"></a>
## 6. Inkling-2-Mini · QUASAR-QAT

- Protocol：Six general benchmarks: GSM8K / MMLU-Pro / IFEval / HumanEval+ / MBPP+ / GPQA-Diamond. Reference is Q8_0 (27.82GB), not BF16.
- Source：[QUASAR-QAT](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF)
- Caveat：Reference is Q8_0; IQ4_XS is within error of Q8_0 across the six tasks, but slightly lower on IFEval (91.7 vs 93.5).

### 6.1 Absolute scores

| Quant variant | GSM8K<br><sub>pts</sub> | MMLU-Pro<br><sub>pts</sub> | IFEval<br><sub>pts</sub> | HumanEval+<br><sub>pts</sub> | MBPP+<br><sub>pts</sub> | GPQA-Diamond<br><sub>pts</sub> |
|---|---:|---:|---:|---:|---:|---:|
| IQ3_XXS<br><sub>11.66 GB</sub> | 96.8 | 81.5 | 93 | 91.5 | 82.5 | 79.3 |
| Q3_K_M<br><sub>13.63 GB</sub> | 97 | 81.8 | 93.2 | 93.3 | 81.7 | 79.7 |
| IQ4_XS <sub>(Sweet spot)</sub><br><sub>15.68 GB</sub> | **97.3** | **82.8** | 91.7 | 93.3 | 81.2 | 80.5 |
| Q4_K_M<br><sub>16.61 GB</sub> | 96.7 | 80.7 | 92.2 | **95.7** | 81.5 | **80.8** |
| Q4_K_XL<br><sub>17.63 GB</sub> | 97 | 82.3 | 91.3 | 92.7 | **83.6** | 80.2 |
| Q5_K_M<br><sub>19.37 GB</sub> | 96.4 | 82 | 91.1 | 93.9 | 81 | 80.7 |
| Q6_K<br><sub>21.83 GB</sub> | 96.5 | 82.1 | 91.7 | 93.9 | 82.5 | 79.9 |
| Q8_0 <sub>(Reference)</sub><br><sub>27.82 GB</sub> | 96.9 | 82.4 | **93.5** | 94.5 | 81.7 | 80.3 |

### 6.2 Relative to baseline % (chart data)

| Quant variant | GSM8K | MMLU-Pro | IFEval | HumanEval+ | MBPP+ | GPQA-Diamond |
|---|---:|---:|---:|---:|---:|---:|
| IQ3_XXS | 99.9% | 98.9% | 99.5% | 96.8% | 101.0% | 98.8% |
| Q3_K_M | 100.1% | 99.3% | 99.7% | 98.7% | 100.0% | 99.3% |
| IQ4_XS | 100.4% | 100.5% | 98.1% | 98.7% | 99.4% | 100.2% |
| Q4_K_M | 99.8% | 97.9% | 98.6% | 101.3% | 99.8% | 100.6% |
| Q4_K_XL | 100.1% | 99.9% | 97.6% | 98.1% | 102.3% | 99.9% |
| Q5_K_M | 99.5% | 99.5% | 97.4% | 99.4% | 99.1% | 100.5% |
| Q6_K | 99.6% | 99.6% | 98.1% | 99.4% | 101.0% | 99.5% |
| Q8_0 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-ink-quasar-en-dark.svg"><img src="assets/bench_matrix/bm-ink-quasar-en.svg" alt="Inkling-2-Mini · QUASAR-QAT"></picture>

<p align="center"><sub>Reference is Q8_0; IQ4_XS is within error of Q8_0 across the six tasks, but slightly lower on IFEval (91.7 vs 93.5).</sub></p>

<a id="p7"></a>
## 7. Inkling-2-Mini · LookAtMyQuant (personal repo)

- Protocol：Same harness: GSM8K test[:200] and HumanEval (164), greedy; unmodified vs 960 thinking-token cap. This table uses the unmodified column against its own BF16 teacher (18.89 GB).
- Source：[ShinMegamiBoson](https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB)
- Caveat：Single-author self-test, only 200/164 items, noisy. The same card also lists a 960 thinking-token cap variant (e.g. 5.4GB at 93.5%/85.4%); this table uses the unmodified column only, never mixing the two.

### 7.1 Absolute scores

| Quant variant | GSM8K (200)<br><sub>%</sub> | HumanEval (164)<br><sub>%</sub> |
|---|---:|---:|
| BF16 teacher <sub>(Baseline)</sub><br><sub>18.89 GB</sub> | 94 | 89.6 |
| LAMQ 12.8GB <sub>(SQYFR)</sub><br><sub>12.74 GB</sub> | 94.5 | **90.9** |
| LAMQ 11.2GB <sub>(SQYFR)</sub><br><sub>11.16 GB</sub> | **95** | 88.4 |
| LAMQ 8.9GB <sub>(SQYFR)</sub><br><sub>8.85 GB</sub> | **95** | 84.8 |
| LAMQ 5.4GB <sub>(SQYFR)</sub><br><sub>5.38 GB</sub> | 92.5 | 76.8 |
| LAMQ 4.7GB <sub>(SQYFR)</sub><br><sub>4.72 GB</sub> | 90.5 | 67.1 |
| LAMQ 3.9GB <sub>(SQYFR)</sub><br><sub>3.85 GB</sub> | 86.5 | 59.2 |

### 7.2 Relative to baseline % (chart data)

| Quant variant | GSM8K (200) | HumanEval (164) |
|---|---:|---:|
| BF16 teacher | 100.0% | 100.0% |
| LAMQ 12.8GB | 100.5% | 101.5% |
| LAMQ 11.2GB | 101.1% | 98.7% |
| LAMQ 8.9GB | 101.1% | 94.6% |
| LAMQ 5.4GB | 98.4% | 85.7% |
| LAMQ 4.7GB | 96.3% | 74.9% |
| LAMQ 3.9GB | 92.0% | 66.1% |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-ink-lamq-en-dark.svg"><img src="assets/bench_matrix/bm-ink-lamq-en.svg" alt="Inkling-2-Mini · LookAtMyQuant (personal repo)"></picture>

<p align="center"><sub>Single-author self-test, only 200/164 items, noisy. The same card also lists a 960 thinking-token cap variant (e.g. 5.4GB at 93.5%/85.4%); this table uses the unmodified column only, never mixing the two.</sub></p>

<a id="p8"></a>
## 8. Qwen3.8-27B · KLX GGUF (personal repo)

- Protocol：Same harness: combined AIME 2025+2026 / IFEval / MATH-500, thinking on. Five KLX tiers + BF16 (~54GB). Paired differences against same-size Unsloth/ISTA files are included (+/-1 SE).
- Source：[KarLexAI](https://huggingface.co/KarLexAI/Qwen3.8-27B-GGUF)
- Caveat：AIME is a combined 2025+2026 set, a different subset from ISTA's AIME25; the paired Unsloth comparison has not been rerun for the three older files after the UD3.1 update in Oct-Nov.

### 8.1 Absolute scores

| Quant variant | AIME 25+26<br><sub>pts</sub> | IFEval<br><sub>pts</sub> | MATH-500<br><sub>pts</sub> |
|---|---:|---:|---:|
| BF16 original <sub>(Baseline)</sub><br><sub>54 GB</sub> | **96** | 93.4 | **99.2** |
| KLX IQ1_S<br><sub>6.19 GB</sub> | 53.8 | 50.5 | 87.8 |
| KLX IQ2_XXS<br><sub>7.21 GB</sub> | 82.7 | 88.5 | 98.4 |
| KLX IQ2_XS<br><sub>8 GB</sub> | 89.4 | 93.5 | 97.8 |
| KLX IQ3_XXS <sub>(Near-full)</sub><br><sub>10.93 GB</sub> | 94.2 | **94.3** | 99 |
| KLX IQ4_XS <sub>(Closest)</sub><br><sub>14.25 GB</sub> | 95.2 | **94.3** | 98.8 |

### 8.2 Relative to baseline % (chart data)

| Quant variant | AIME 25+26 | IFEval | MATH-500 |
|---|---:|---:|---:|
| BF16 original | 100.0% | 100.0% | 100.0% |
| KLX IQ1_S | 56.0% | 54.1% | 88.5% |
| KLX IQ2_XXS | 86.1% | 94.8% | 99.2% |
| KLX IQ2_XS | 93.1% | 100.1% | 98.6% |
| KLX IQ3_XXS | 98.1% | 101.0% | 99.8% |
| KLX IQ4_XS | 99.2% | 101.0% | 99.6% |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-q27-klx-en-dark.svg"><img src="assets/bench_matrix/bm-q27-klx-en.svg" alt="Qwen3.8-27B · KLX GGUF (personal repo)"></picture>

<p align="center"><sub>AIME is a combined 2025+2026 set, a different subset from ISTA&#x27;s AIME25; the paired Unsloth comparison has not been rerun for the three older files after the UD3.1 update in Oct-Nov.</sub></p>

<a id="p9"></a>
## 9. Qwen3.8-27B · 300-task + Agentic ladder (community)

- Protocol：300 frozen-task pass rate (maximum thinking, paired with BF16) plus a separate 240-task agentic ladder (max 720, noise floor about 3 points).
- Source：[@superalesha](https://vramcalculator.com/qwen-3-8-27b-quantization)
- Caveat：No BF16 run for the agentic ladder; three tiers are missing from the pass-rate set (not run). p-values show no statistically significant difference from BF16 at 4-bit and above.

### 9.1 Absolute scores

| Quant variant | 300-task pass rate<br><sub>%</sub> | Agentic /720<br><sub>pts</sub> |
|---|---:|---:|
| BF16 original <sub>(Baseline)</sub><br><sub>54.7 GB</sub> | 80.3 | — |
| FP8<br><sub>30.9 GB</sub> | **81.3** | 647 |
| UD-Q6_K_M<br><sub>23.1 GB</sub> | 80.8 | — |
| UD-Q4_K_XL <sub>(Ladder top)</sub><br><sub>17.6 GB</sub> | 79.6 | **660** |
| UD-Q4_K_M<br><sub>16.5 GB</sub> | — | 652 |
| UD-IQ4_XS<br><sub>14.3 GB</sub> | — | 650 |
| UD-Q3_K_XL<br><sub>13.1 GB</sub> | 79.9 | 643 |
| UD-Q2_K_XL<br><sub>9.8 GB</sub> | 79.4 | 629 |
| UD-IQ2_S<br><sub>8.4 GB</sub> | — | — |
| UD-IQ2_XXS <sub>(avoid)</sub><br><sub>7.3 GB</sub> | — | — |
| UD-IQ1_M <sub>(Not compressed)</sub><br><sub>6.7 GB</sub> | 43 | — |

### 9.2 Relative to baseline % (chart data)

| Quant variant | 300-task pass rate | Agentic /720 |
|---|---:|---:|
| BF16 original | 100.0% | — |
| FP8 | 101.2% | 98.0% |
| UD-Q6_K_M | 100.6% | — |
| UD-Q4_K_XL | 99.1% | 100.0% |
| UD-Q4_K_M | — | 98.8% |
| UD-IQ4_XS | — | 98.5% |
| UD-Q3_K_XL | 99.5% | 97.4% |
| UD-Q2_K_XL | 98.9% | 95.3% |
| UD-IQ2_S | — | — |
| UD-IQ2_XXS | — | — |
| UD-IQ1_M | 53.5% | — |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-q27-superalesha-en-dark.svg"><img src="assets/bench_matrix/bm-q27-superalesha-en.svg" alt="Qwen3.8-27B · 300-task + Agentic ladder (community)"></picture>

<p align="center"><sub>No BF16 run for the agentic ladder; three tiers are missing from the pass-rate set (not run). p-values show no statistically significant difference from BF16 at 4-bit and above.</sub></p>

## ⚠️ Caveats

- UD rows in the ISTA panels are ISTA's re-measurement of Unsloth files under its own protocol, not Unsloth's published numbers. Unsloth publicly disputes the conclusions: a single AIME25 run at 100% becomes 93-96% across 14 repeats, and LCB used a 96K context budget (UD uses 128K).
- The Inkling QUASAR panel uses Q8_0, not BF16, as its reference; LookAtMyQuant used reasoning off, greedy decoding and only 200 GSM8K items, so results are noisy.
- KLX tests use a combined AIME 2025+2026 set and MATH-500, a different subset from ISTA's AIME25; do not compare across panels.
- The Qwen4 four-model table uses BF16 original weights (not quantized) as an 'original model reference', answering 'which model leads on which test'.
- Qwen4-35B-A3B publishes only a 4-task aggregate accuracy (GSM8K/MATH-500/CRUXEval-O/MMLU-Pro, 300 questions x 4 samples), with no per-task split, so it cannot share a row with single benchmarks such as AIME25 or GPQA-D.

## Takeaways

- **New pink Qwen4 ISTA panel**: GSQ-RCO IQ3_XXS keeps 99.6% of the 3-task mean at 14.03GB VRAM weights, while IQ3_S keeps 99.1% at 15.11GB; the gap is within noise, and a 40.96GB n-gram table stays in system RAM.
- **4-bit is the knee**: 27B GSQ IQ3_S (3.5bpw, 11.8GB) matches BF16 exactly on AIME25/LCB; Flash-Next IQ3_S task mean 93.26 edges out BF16 93.12.
- **10 points at the same size**: at 8.4GB, 27B GSQ IQ2_XS scores 96.67 AIME25 vs UD-IQ2_S 86.67 (both sides dispute the harness).
- **Don't crush small models**: Inkling LAMQ 5.4GB HumanEval 76.8% vs BF16 89.6%, 8.9GB holds 84.8%; same-harness unmodified column only.
- **1-bit is not compression**: 27B UD-IQ1_M at 6.7GB scores 43.0% pass vs BF16 80.3% (p<0.0001).
- **Personal repos shine**: KLX IQ3_XXS 10.93GB beats BF16 on IFEval (94.3 vs 93.4); LAMQ 8.9GB ties BF16 on GSM8K.
- **Original models**: Qwen4-35B-A3B leads on DeepSWE/NL2Repo/Work360; Flash-Next leads on Terminal Bench/FrontierCode/GPQA/Elo.

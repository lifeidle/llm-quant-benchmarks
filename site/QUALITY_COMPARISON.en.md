# Cross-model quantization quality comparison

> Data checked: 2026-12-19 · Interactive explorer: [quality-explorer.html](quality-explorer.html) · Machine-readable data: [assets/quality/data.json](assets/quality/data.json)

## Why this chart

A single model ships 20+ quant tiers from 2-bit to 8-bit, and different publishers (Unsloth, AtomicChat, ISTA-DASLab, Bartowski+SINQ, QUASAR-QAT) each have their own quant recipe. What users actually want: **under my VRAM budget, which model's which quant gives the best speed/quality balance.**

This chart places five locally-runnable popular models on the same "size × quality" plot, Artificial-Analysis-style. X is size (log scale), and the 24GB line marks the mainstream consumer GPU ceiling. DeepSeek-V4.1-Flash-1214 is a 230–515GB giant beyond the consumer-GPU context, so it gets its own chart (Chart 5).

## ⚠️ Read this caveat first

1. Reference baselines, corpora and context windows for Top-1 and KLD differ across publishers: Unsloth uses a blend of 11 evaluation sets, AtomicChat held-out internal documents, and SINQ Wikitext-2 at 64K. Across curves compare only shape (knee position), not absolute height.
2. Flash-Next's n-gram table (51.2B parameters) is fixed at >=4bit; even Q8_0 reaches only 94.1% Top-1 recovery versus 27B's 98.9%, so they are not on the same scale.
3. Absolute baseline scores for benchmark_retention are published by only a few providers, so points are sparse; the Inkling row references Q8_0 rather than BF16, as noted separately.
4. As of 2026-12-06, Qwen4-35B-A3B has tabulated quality data from Unsloth UD v3.1, bartowski (b12969), ngquocvinh (b12973) and AtomicChat (edited version); values for the same tier are not directly comparable across publishers because corpora, windows and references differ.
5. Points above 100% retention (Flash-Next IQ3_S) are baseline variance and should be read as parity, not as beating BF16.
6. DeepSeek-V4.1-Flash-1214 is a 230–515GB giant (incl. Engram table); the 24GB consumer-GPU axis is meaningless for it, so its curve gets its own chart (QUALITY_COMPARISON Chart 5). No per-tier benchmark table is published; acc exists only for 4 tiers (Unsloth avg6 panel).
7. Mistral 5 Nano Top-1/KLD reference is native MXFP4 (not BF16), 24,325 assistant-token positions; different ruler from Unsloth/ISTA panels — compare shape only.

**In short**: compare **shape and knee** across curves, **absolute values** within a curve. For a rigorous two-recipe comparison, look for "identical-bytes showdowns" (AP vs Unsloth, SINQ vs Bartowski, Gyro vs ISTA/Unsloth) which carry paired confidence intervals.

## Chart 1: Top-1 agreement vs size

One curve = one publisher, one protocol. Y is the probability the quantized model picks the same next token as the reference (usually BF16).

![Top-1 vs size](assets/quality/quality-top1-vs-size.svg)

**Reading the knee**: where the curve shifts from steep to flat is the sweet spot. Qwen4 hits 91.83% Top-1 at 20.5GB / IQ4_XS; each additional few GB buys only a fraction of a point.

## Chart 2: Mean KLD vs size

Lower KL divergence is closer to the reference. But each publisher uses a different corpus and window (512 / 2K / 32K / 64K), so the same tier can differ 3–5x.

![KLD vs size](assets/quality/quality-kld-vs-size.svg)

## Chart 3: All 21 Qwen4 tiers

One B200 llama-bench run, identical protocol — the only chart here where absolute values can be compared safely.

![Qwen4 21 tiers](assets/quality/quality-qwen4-21tiers.svg)

BF16 accuracy is 95.3%. UD-IQ4_XS reaches 95.2% with 20.5GB resident weights, inside the ±1-point noise band; UD-Q5_K_S (25.9GB) even records 95.3%, but no longer fits a 24GB card.

## Chart 4: Benchmark retention vs size

The closest view to Artificial Analysis' "intelligence index": size vs capability retained. Few publishers report absolute scores, so points are sparse; the Inkling row uses Q8_0 rather than BF16.

![Retention vs size](assets/quality/quality-retention-vs-size.svg)

## Chart 5: DeepSeek-V4.1-Flash-1214 (own 230–515GB axis)

The giant model on its own axis: 200–560GB, the 24GB consumer line is meaningless here. The Top-1 curve shows IQ1_S at only 88.5%, climbing past 97% only at Q3_K_XL (491GB); KLD drops from 0.16 to 0.007. The GSQ-RCO panel has avg6 accuracy only (no Top-1/KLD), and all three tiers trail the same-size Unsloth tiers.

![DS Top-1 vs size](assets/quality/quality-dsv41flash-vs-size.svg)

![DS KLD vs size](assets/quality/quality-dsv41flash-kld-vs-size.svg)

## Chart 6: Mistral 5 Nano (NemoChonk, own 20–70GB axis)

Magnitude official three tiers: MXFP4 (58.5GB, lossless ref), IQ3_XXS (41GB, Top-1 95.04%), IQ2_XXS (29.7GB, 91.10%). Reference is native MXFP4, not BF16 — compare shape only.

![Nano Top-1 vs size](assets/quality/quality-mistral5nano-vs-size.svg)

![Nano KLD vs size](assets/quality/quality-mistral5nano-kld-vs-size.svg)

## Per-model data sources

#### Qwen4-35B-A3B / Unsloth UD v3.1

- Protocol：B200 llama-bench; Top-1/KLD vs BF16 over 11 eval sets; accuracy = 300 Q GSM8K/MATH-500/CRUXEval-O/MMLU-Pro, thinking on
- Size basis：resident weights (engram 11.5GB on SSD, not counted)
- Source：[unsloth.ai](https://unsloth.ai/docs/models/qwen4)
| Quant | Size GB | Top-1 % | KLD ↓ | Accuracy % |
|---:|---:|---:|---:|---:|
| IQ1_S | 9.8 | 80.1 | 0.3008 | 89.6 |
| IQ1_M | 10.8 | 81.99 | 0.2458 | 93.4 |
| IQ2_XXS | 11.9 | 84 | 0.1935 | 93.6 |
| IQ2_XS | 13 | 85.42 | 0.1616 | 93.8 |
| IQ2_S | 14 | 86.8 | 0.1312 | 94.7 |
| IQ2_M | 15.1 | 88 | 0.1084 | 94.3 |
| Q2_K_XL | 16.2 | 88.98 | 0.0928 | 94.8 |
| IQ3_XXS | 17.2 | 89.96 | 0.076 | 94.8 |
| IQ3_S | 18.3 | 90.66 | 0.0664 | 94.7 |
| Q3_K_XL | 19.4 | 91.39 | 0.0569 | 94 |
| IQ4_XS | 20.5 | 91.83 | 0.0532 | 95.2 |
| IQ4_NL | 21.6 | 92.34 | 0.0474 | 95 |
| Q4_K_S | 22.7 | 92.72 | 0.0429 | 94.5 |
| Q4_K_M | 23.7 | 93.2 | 0.0387 | 94.4 |
| Q4_K_XL | 24.7 | 93.2 | 0.0375 | 95 |
| Q5_K_S | 25.9 | 93.78 | 0.0319 | 95.3 |
| Q5_K_M | 27 | 94 | 0.0292 | 95.2 |
| Q5_K_XL | 27.8 | 94.2 | 0.0278 | 95 |
| Q6_K | 29.2 | 94.35 | 0.0259 | 95.3 |
| Q6_K_XL | 30.5 | 94.52 | 0.0247 | 94.9 |
| Q8_K_XL | 40.5 | 95.49 | 0.0171 | 94.8 |

#### Qwen4-35B-A3B / ngquocvinh imatrix (b12973)

- Protocol：WikiText-2 valid+test, 4 chunks x 2048 tokens, llama.cpp b12973, BF16 reference
- Size basis：GGUF file size, decimal GB (bytes / 1e9)
- Source：[huggingface.co](https://huggingface.co/ngquocvinh/Qwen4-35B-A3B-GGUF)
| Quant | Size GB | Top-1 % | KLD ↓ |
|---:|---:|---:|---:|
| Q1_0 | 8.4 | 0 | 12.2695 |
| IQ1_M | 20.41 | 56.09 | 1.2864 |
| IQ2_XXS | 21.69 | 63.16 | 0.8248 |
| IQ2_XS | 22.71 | 67.8 | 0.6328 |
| IQ2_S | 22.83 | 70.49 | 0.5521 |
| IQ2_M | 23.85 | 71.88 | 0.4783 |
| Q2_K_S | 24.37 | 63.23 | 0.9754 |
| Q2_K | 24.99 | 64.1 | 0.9 |
| IQ3_XXS | 25.85 | 78.25 | 0.2792 |
| IQ3_XS | 26.71 | 80.18 | 0.2389 |
| Q3_K_S | 27.38 | 71.19 | 0.5808 |
| IQ3_S | 27.48 | 80.9 | 0.2169 |
| IQ3_M | 27.67 | 81.59 | 0.2029 |
| Q3_K_M | 28.93 | 71.79 | 0.5841 |
| Q3_K_L | 30.4 | 72.28 | 0.5778 |
| IQ4_XS | 30.97 | 87.44 | 0.1067 |
| Q4_0 | 32.04 | 84.2 | 0.1549 |
| IQ4_NL | 32.05 | 87.61 | 0.1034 |
| Q4_K_S | 34.69 | 87.55 | 0.0944 |
| Q4_1 | 35.39 | 87.84 | 0.0913 |
| Q4_K_M | 36.08 | 87.79 | 0.0894 |
| Q5_0 | 38.91 | 88.72 | 0.0771 |
| Q5_K_S | 40.21 | 91.37 | 0.0482 |
| Q5_K_M | 41.02 | 91.12 | 0.0466 |
| Q5_1 | 42.26 | 91.57 | 0.0455 |
| Q4_K_XL | 44.83 | 91.35 | 0.0469 |
| Q5_K_XL | 48.19 | 93.27 | 0.029 |
| Q6_K | 51.31 | 92.91 | 0.0296 |
| Q8_0 | 59.99 | 93.92 | 0.023 |

#### Qwen4-35B-A3B / bartowski imatrix (b12969)

- Protocol：wiki.test.raw, 100 chunks, BF16 reference, llama.cpp b12969; base PPL 7.5358 +/- 0.12713
- Size basis：GGUF file size (decimal GB)
- Source：[huggingface.co](https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF)
| Quant | Size GB | Top-1 % | KLD ↓ |
|---:|---:|---:|---:|
| IQ1_M | 21.8 | 68 | 0.698 |
| IQ2_XS | 23.59 | 76.1 | 0.396 |
| IQ2_S | 24.55 | 77.1 | 0.3574 |
| IQ2_M | 25.52 | 79.7 | 0.2832 |
| Q2_K | 26.32 | 79.3 | 0.284 |
| IQ3_XXS | 27.92 | 84.4 | 0.1705 |
| IQ3_XS | 28.62 | 85.2 | 0.1436 |
| Q3_K_S | 28.62 | 85.1 | 0.144 |
| Q3_K_M | 29.72 | 85.9 | 0.1291 |
| Q3_K_L | 30.54 | 86.8 | 0.1123 |
| IQ3_M | 31.46 | 87.1 | 0.1133 |
| Q4_0 | 32.17 | 84.5 | 0.1533 |
| IQ4_XS | 32.23 | 89.8 | 0.0661 |
| IQ4_NL | 34.75 | 90.1 | 0.0635 |
| Q4_1 | 35.51 | 87.3 | 0.0994 |
| Q4_K_S | 35.79 | 90 | 0.063 |
| Q4_K_M | 37.31 | 90.4 | 0.0586 |
| Q4_K_L | 39.03 | 90.7 | 0.0531 |
| Q5_K_S | 41.24 | 92 | 0.0391 |
| Q5_K_M | 43.15 | 92.3 | 0.0381 |
| Q6_K_S | 51.97 | 92.9 | 0.0329 |
| Q6_K | 53.34 | 93 | 0.031 |
| Q6_K_L | 54.9 | 92.9 | 0.0304 |
| Q8_0 | 60 | 93.2 | 0.0287 |
#### Qwen3.8-27B / AtomicChat AD

- Protocol：H100, self BF16 reference, held-out technical corpus; 60x2048 tokens per corpus
- Size basis：GGUF file size
- Source：[huggingface.co](https://huggingface.co/AtomicChat/Qwen3.8-27B-GGUF)
| Quant | Size GB | Top-1 % | KLD ↓ |
|---:|---:|---:|---:|
| IQ2_XXS | 9 | 79.44 | 0.2566 |
| IQ2_S | 11.1 | 87.18 | 0.0983 |
| IQ3_XXS | 12.1 | 89.13 | 0.0697 |
| IQ3_S | 13.8 | 92.41 | 0.0325 |
| IQ4_XS | 16.5 | 95.39 | 0.0125 |
| Q4_K_M | 17.1 | 95.59 | 0.0113 |
| Q5/Q4 | 18.6 | 96.43 | 0.0073 |
| Q5_K_M | 20.2 | 97.34 | 0.0042 |
| Q6_K | 25 | 98.67 | 0.0011 |
| Q8_0 | 28.9 | 98.92 | 0.0006 |

#### Qwen3.8-27B / Bartowski + SINQ

- Protocol：Wikitext-2 full test, 64K context, 297,193 aligned targets, BF16 reference, BeeLlama.cpp v0.5.0
- Size basis：GGUF file size
- Source：[huggingface.co](https://huggingface.co/Anbeeld/Qwen3.8-27B-GGUF-Bartowski-SINQ)
| Quant | Size GB | Top-1 % | KLD ↓ |
|---:|---:|---:|---:|
| IQ2_XXS | 8.89 | 79.73 | 0.2927 |
| IQ2_XS | 9.09 | 81.24 | 0.2589 |
| IQ2_S | 9.69 | 82.54 | 0.2228 |
| IQ2_M | 10.53 | 84.95 | 0.1848 |
| Q2_K | 10.83 | 84.84 | 0.1724 |
| IQ3_XXS | 12.33 | 89.42 | 0.0886 |
| Q3_K_S | 12.75 | 90.21 | 0.0819 |
| Q3_K_M | 13.41 | 91.01 | 0.0699 |
| Q3_K_L | 14.13 | 91.88 | 0.0581 |
| IQ4_XS | 15.48 | 94.92 | 0.0295 |
| Q4_K_M | 17.44 | — | 0.0139 |
| Q6_K | 23.86 | — | 0.003 |
#### Inkling-2-Mini / AtomicChat AD

- Protocol：H100, self BF16 reference, 4096-token neutral windows
- Size basis：GGUF file size
- Source：[huggingface.co](https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF)
| Quant | Size GB | Top-1 % | KLD ↓ |
|---:|---:|---:|---:|
| IQ1_S | 6.88 | 79.5 | 0.278 |
| IQ1_M | 7.26 | 81.1 | 0.236 |
| IQ2_M | 8.67 | 85.7 | 0.13 |
| IQ3_S | 13.34 | 94.2 | 0.0205 |
| IQ4_XS | 15 | 95.8 | 0.0101 |
| Q4_K | 16.53 | 96.3 | 0.008 |
| Q5_K | 19.07 | 97.1 | 0.0052 |
| Q6_K | 23.79 | 97.6 | 0.0037 |
| Q8_0 | 27.74 | 97.7 | 0.0033 |

#### Inkling-2-Mini / QUASAR-QAT

- Protocol：A6000, ggml BF16 reference, WikiText-2 test ctx512 (40 chunks) + 90 held-out thinking chats ctx2048
- Size basis：GGUF file size
- Source：[huggingface.co](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF)
| Quant | Size GB | Top-1 % | KLD ↓ |
|---:|---:|---:|---:|
| IQ1_S | 7.76 | 86.2 | 0.1199 |
| IQ1_M | 8.02 | 86.5 | 0.1102 |
| IQ2_XXS | 8.49 | 87.4 | 0.0938 |
| Q2_K | 9.14 | 89 | 0.0719 |
| IQ3_XXS | 11.66 | — | 0.0271 |
| Q3_K_M | 13.63 | — | 0.0159 |
| IQ4_XS | 15.68 | — | 0.0095 |
| Q4_K_M | 16.61 | 96.2 | 0.0079 |
| Q4_K_XL | 17.63 | 96.5 | 0.0071 |
| Q5_K_M | 19.37 | 96.9 | 0.005 |
| Q6_K | 21.83 | 97.4 | 0.0043 |
| Q8_0 | 27.82 | — | 0.0033 |

#### Inkling-2-Mini / Unsloth UD v3.1

- Protocol：Mean KLD and same-top-token vs UD-Q8_K_XL reference (22.87 GB); Unsloth Dynamic 3.1
- Size basis：GGUF file size (decimal GB)
- Source：[huggingface.co](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
| Quant | Size GB | Top-1 % | KLD ↓ |
|---:|---:|---:|---:|
| UD-IQ1_S | 7.76 | 89.4 | 0.0911 |
| UD-IQ1_M | 8.02 | 90.2 | 0.0867 |
| UD-IQ2_XXS | 8.49 | 90.6 | 0.0726 |
| UD-Q2_K_XL | 9.14 | 91.6 | 0.0595 |
| UD-IQ3_XXS | 11.66 | 94.7 | 0.0269 |
| UD-Q3_K_XL | 13.63 | 96.3 | 0.0174 |
| UD-IQ4_XS | 15.73 | 97.7 | 0.0109 |
| UD-Q4_K_M | 16.61 | 97.9 | 0.0108 |
| UD-Q4_K_XL | 17.63 | 98 | 0.0107 |
#### Qwen3.8-Flash-Next / Unsloth D3.1

- Protocol：BF16 full reference; mean KLD & Top-1 recovery over 10 quants (official qwen3.8-next table, 3-dec top-1 / 6-dec KLD)
- Size basis：total size incl. n-gram shard
- Source：[www.unsloth.ai](https://www.unsloth.ai/docs/zh/mo-xing/qwen3.8-next)
| Quant | Size GB | Top-1 % | KLD ↓ |
|---:|---:|---:|---:|
| IQ1_S | 72.5 | 77.33 | 0.3961 |
| IQ1_M | 74.5 | 79.69 | 0.3147 |
| Q2_K_XL | 78.9 | 82.72 | 0.2246 |
| IQ3_XXS | 82 | 85.41 | 0.1651 |
| Q3_K_XL | 90 | 88.31 | 0.1065 |
| IQ4_XS | 93.7 | 89.55 | 0.0836 |
| Q4_K_XL | 111.3 | 92.25 | 0.0469 |
| Q5_K_XL | 158.3 | 93.68 | 0.0304 |
| Q6_K_XL | 169.2 | 94.09 | 0.0271 |
| Q8_0 | 188.2 | 94.12 | 0.0266 |

#### Qwen3.8-Flash-Next / ISTA GSQ-RCO

- Protocol：BF16 354GB reference, dev-set KLD + AIME25/GPQA-D/LiveCodeBench v6, task mean 93.12
- Size basis：total download incl. n-gram shard
- Source：[huggingface.co](https://huggingface.co/pfeifferj/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)
| Quant | bpw | Size GB | Top-1 % | KLD ↓ |
|---:|---:|---:|---:|---:|
| Q2_0 | 66.4 | 2.4 | — | 0.4244 |
| IQ2_XS | 68 | 2.5 | — | 0.3413 |
| IQ3_XXS | 75.8 | 3 | — | 0.2401 |
| IQ3_S | 83.6 | 3.5 | — | 0.1447 |
#### DeepSeek-V4.1-Flash-1214 / Unsloth UD v3.1

- Protocol：Top-1/KLD vs BF16 (lossless) over ~418K tokens / 12 domains; avg6 = AIME25 + HMMT Feb26 + GPQA-D + MMLU-Pro + IFEval + LCB v6(32K); acc = avg of 6 (UD-Q8_K_XL ref = 87.68)
- Size basis：disk total (weights + Engram on SSD); Engram-only basis listed per tier
- Source：[unsloth.ai](https://unsloth.ai/docs/models/deepseek-v4.1-flash)
| Quant | Size GB | Top-1 % | KLD ↓ | Accuracy % |
|---:|---:|---:|---:|---:|
| IQ1_S | 233 | 88.51 | 0.1609 | 83.5 |
| IQ1_M | 250.4 | 91.03 | 0.1033 | 85.5 |
| IQ2_XXS | 300.5 | 92.93 | 0.0635 | 86.6 |
| Q2_K_XL | 334.8 | 94.52 | 0.0369 | 87.5 |
| IQ3_XXS | 394.7 | 95.98 | 0.02 | — |
| IQ3_S | 423.6 | 97.02 | 0.0102 | — |
| Q3_K_XL | 491.2 | 97.6 | 0.0066 | — |
| Q4_K_XL | 506.9 | 98.2 | 0.009 | — |
| Q8_K_XL | 508.4 | 98.5 | 0.0048 | 87.7 |

#### DeepSeek-V4.1-Flash-1214 / GSQ-RCO

- Protocol：Same avg6 protocol; claimed vs measured restoration with 95% CI and p-values
- Size basis：disk total (weights + Engram on SSD)
- Source：[unsloth.ai](https://unsloth.ai/docs/models/deepseek-v4.1-flash)
| Quant | Size GB | Top-1 % | KLD ↓ | Accuracy % |
|---:|---:|---:|---:|---:|
| IQ1_M | 231.3 | — | — | 81.8 |
| IQ2_XXS | 248.8 | — | — | 83.7 |
| IQ2_XS | 265.8 | — | — | 85.6 |
#### Mistral 5 Nano (NemoChonk) / Magnitude 官方 GGUF

- Protocol：Forward KL and Top-1 vs native MXFP4, 24,325 assistant-token positions / 34 prompts
- Size basis：disk size (GGUF + embedded MTP)
- Source：[huggingface.co](https://huggingface.co/magnitudedev/NemoChonk-Nano-95B-A7B-Preview-GGUF)
| Quant | Size GB | Top-1 % | KLD ↓ |
|---:|---:|---:|---:|
| MXFP4 | 58.5 | 100 | 0 |
| IQ3_XXS | 41 | 95.04 | 0.0318 |
| IQ2_XXS | 29.7 | 91.1 | 0.1061 |

## Benchmark retention detail

#### Qwen3.8-27B / ISTA GSQ-RCO

- Protocol: BF16 reference (GPQA 89.9 / LCB 85.7 / AIME25 100.0); mean of 3-task retention
- Source: [link](https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF)
| Quant | Size GB | Retention % |
| --- | ---: | ---: |
| 2.16bpw | 7.27 | 75.2 |
| 2.49bpw | 8.37 | 90.8 |
| 2.75bpw | 9.26 | 93.9 |

#### Flash-Next / ISTA GSQ-RCO

- Protocol: BF16 task mean 93.12; retention = task mean / BF16
- Source: [link](https://huggingface.co/pfeifferj/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)
| Quant | Size GB | Retention % |
| --- | ---: | ---: |
| Q2_0 2.40bpw | 66.4 | 95.7 |
| IQ2_XS 2.50bpw | 68 | 95.7 |
| IQ3_XXS 3.00bpw | 75.8 | 99.4 |
| IQ3_S 3.50bpw | 83.6 | 100.2 |

#### Inkling-2-Mini / QUASAR-QAT

- Protocol: vs Q8_0 (not BF16) on 6 benchmarks; mean of 6-task ratio
- Source: [link](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF)
| Quant | Size GB | Retention % |
| --- | ---: | ---: |
| IQ3_XXS | 11.66 | 99.1 |
| Q3_K_M | 13.63 | 99.5 |
| IQ4_XS | 15.68 | 99.6 |

#### Qwen4-35B-A3B / ISTA GSQ-RCO

- Protocol: 3-task mean relative to same-card BF16 (84.97); AIME25 10 runs, GPQA-D / LCB v6 3 runs each, xhigh. GB = On GPU weights; GGUF file +1.51GB and a 40.96GB BF16 n-gram table stays in system RAM.
- Source: [link](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
| Quant | Size GB | Retention % |
| --- | ---: | ---: |
| GSQ IQ2_S | 11.88 | 96.8 |
| GSQ Q2_K_XL | 12.96 | 97.7 |
| GSQ IQ3_XXS | 14.03 | 99.6 |
| GSQ IQ3_S | 15.11 | 99.1 |

#### DeepSeek-V4.1-Flash-1214 / Unsloth avg6 retention

- Protocol: avg6 retention vs UD-Q8_K_XL ref 87.68; the ref itself = 100%
- Source: [link](https://unsloth.ai/docs/models/deepseek-v4.1-flash)
| Quant | Size GB | Retention % |
| --- | ---: | ---: |
| IQ1_S | 233 | 95.3 |
| IQ1_M | 250.4 | 97.6 |
| IQ2_XXS | 300.5 | 98.8 |
| Q2_K_XL | 334.8 | 99.8 |

## Picking a quant by hardware (speed + quality)

| VRAM | Recommended model + quant | Quality basis | Notes |
| --- | --- | --- | --- |
| 8–12 GB | Inkling-2-Mini IQ2_M / Qwen3.8-27B IQ2_XXS | Inkling Top-1 85.7%; 27B 79.4% | MoE small model clearly beats 27B dense here |
| 16 GB | Inkling-2-Mini IQ4_XS; Qwen3.8-27B IQ4_XS | Top-1 95.8% / 95.4% | 4-bit is the shared sweet spot |
| 24 GB | **Qwen4 UD-IQ4_XS** (20.5GB resident) | 95.2% accuracy (BF16 95.3%) | Only Qwen4 tier that fits fully and keeps near-full accuracy |
| 32 GB | Qwen4 UD-Q4_K_XL; Qwen3.8-27B Q6_K | Top-1 93.2% / 98.7% | More headroom for KV cache |
| 64 GB+ | Flash-Next GSQ-RCO IQ3_S | task mean 93.26≈BF16 93.12 | Large model only matches original at 3.5bpw |
| 192 GB+ (giant) | DeepSeek-V4.1-Flash-1214 UD-IQ1_S / IQ1_M | Top-1 88.5 / 91.0; avg6 83.5 / 85.6 (ref 87.68) | 230–250GB disk + Engram on SSD; meaningless on consumer GPUs, multi-GPU workstation only |

> Quality data only answers "how similar to the original", not "how fast". This repo focuses on quality and efficiency-frontier analysis; speed measurements live in the companion repo `lifeidle/Qwen4-35B-A3B-Benchmarks`. See this repo's [README methodology](README.md) for how the two connect.

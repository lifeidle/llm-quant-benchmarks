# 跨模型量化质量对比

> 数据核对：2026-12-19 · 交互式探索器见 [quality-explorer.html](quality-explorer.html) · 机器可读数据见 [assets/quality/data.json](assets/quality/data.json)

## 为什么需要这张图

同一个模型有 2-bit 到 8-bit 二十多个量化档，不同组织（Unsloth、AtomicChat、ISTA-DASLab、Bartowski+SINQ、QUASAR-QAT）又各有自己的量化配方。用户真正想知道的是：**在我的显存约束下，哪个模型的哪个量化档，能在速度和质量之间给出最好的平衡。**

这张图把五个能在本地跑的热门模型按「体积 × 质量」画在一起，风格类似 Artificial Analysis。横轴是体积（对数刻度），24GB 竖线标出主流消费显卡的显存上限。DeepSeek-V4.1-Flash-1214 是 230–515GB 级巨无霸，超出消费显卡语境，单独一图（图 5）。

## ⚠️ 口径警告（务必先读）

1. Top-1 与 KLD 的参考基线、语料、上下文窗口在每个发布方都不同：Unsloth 用 11 套评测混合，AtomicChat 用 held-out 内部文档，SINQ 用 Wikitext-2 64K。跨曲线只能看形状（拐点位置），不能比绝对高低。
2. Flash-Next 的 n-gram 表（51.2B 参数）固定在 >=4bit，即使 Q8_0 的 Top-1 恢复率也只有 94.1%，与 27B 的 98.9% 不是同一标尺。
3. benchmark_retention 只有少数发布方给出绝对基准分，数据点稀疏；Inkling 行的参考是 Q8_0 而非 BF16，已单独标注。
4. Qwen4-35B-A3B 截至 2026-12-06 已有 Unsloth UD v3.1、bartowski（b12969）、ngquocvinh（b12973）与 AtomicChat（编辑版）等成表质量数据；同一档位跨发布方因语料/窗口/参考不同，数值不可直接横比。
5. 质量保持率 100% 以上的点（Flash-Next IQ3_S）属于基准方差，应理解为追平而非超过 BF16。
6. DeepSeek-V4.1-Flash-1214 是 230–515GB 级巨无霸（含 Engram 表），横轴 24GB 消费显卡语境对它无意义；其曲线单列一图（QUALITY_COMPARISON 图 5），且该模型官方未发布逐档 benchmark 表，acc 列仅 4 档有值（Unsloth avg6 面板）。
7. Mistral 5 Nano 的 Top-1/KLD 参考是原生 MXFP4（非 BF16），语料 24,325 assistant-token positions；与 Unsloth 11 评测集 / ISTA 面板不同标尺，只比曲线形状。

**一句话**：跨曲线比较看**形状与拐点**，同曲线内比较看**绝对数值**。想严谨对比两个量化方案，优先看"同尺寸对决"（AP vs Unsloth、SINQ vs Bartowski、Gyro vs ISTA/Unsloth），这类设计有配对置信区间。

## 图 1：Top-1 一致率 vs 体积

每条曲线单一发布方、单一协议。纵轴是"与参考模型（多为 BF16）逐 token 首选一致的概率"。

![Top-1 vs 体积](assets/quality/quality-top1-vs-size.svg)

**拐点读法**：曲线从陡降变平缓处就是甜点。Qwen4 在 20.5GB / IQ4_XS 处 Top-1 达 91.83%，之后每加几 GB 只换零点几个百分点。

## 图 2：Mean KLD vs 体积

KL 散度越低越接近参考分布。注意不同发布方的 KLD 语料与窗口不同（512 / 2K / 32K / 64K），同档位可差 3–5 倍。

![KLD vs 体积](assets/quality/quality-kld-vs-size.svg)

## 图 3：Qwen4 全 21 档

同一次 B200 llama-bench 运行，口径完全一致，这是四张图里唯一可以放心比较绝对数值的。

![Qwen4 21 档](assets/quality/quality-qwen4-21tiers.svg)

BF16 准确率 95.3%。UD-IQ4_XS 用 20.5GB 驻留权重拿到 95.2%，落在 ±1 点噪声带内；UD-Q5_K_S（25.9GB）甚至记录到 95.3%，但已超出 24GB 卡。

## 图 4：基准分保持率 vs 体积

最接近 Artificial Analysis 的"智能指数"视图：把体积对"能力保留百分比"画出来。但只有少数发布方公布绝对基准分，点很稀疏；Inkling 行的参考是 Q8_0 而非 BF16。

![保持率 vs 体积](assets/quality/quality-retention-vs-size.svg)

## 图 5：DeepSeek-V4.1-Flash-1214 专属（230–515GB 轴）

巨无霸模型单列：横轴 200–560GB，24GB 消费显卡竖线对它无意义。Top-1 曲线显示 IQ1_S 只有 88.5%，到 Q3_K_XL（491GB）才爬过 97%；KLD 从 0.16 降到 0.007。GSQ-RCO 面板只有 avg6 准确率（无 Top-1/KLD），三档均低于同体积 Unsloth 档。

![DS Top-1 vs 体积](assets/quality/quality-dsv41flash-vs-size.svg)

![DS KLD vs 体积](assets/quality/quality-dsv41flash-kld-vs-size.svg)

## 图 6：Mistral 5 Nano（NemoChonk，20–70GB 轴）

Magnitude 官方三档保真度：MXFP4（58.5GB，无损参考）、IQ3_XXS（41GB，Top-1 95.04%）、IQ2_XXS（29.7GB，91.10%）。参考是原生 MXFP4 而非 BF16，跨面板只比形状。

![Nano Top-1 vs 体积](assets/quality/quality-mistral5nano-vs-size.svg)

![Nano KLD vs 体积](assets/quality/quality-mistral5nano-kld-vs-size.svg)

## 各模型数据来源明细

#### Qwen4-35B-A3B / Unsloth UD v3.1

- 协议：B200 llama-bench; Top-1/KLD vs BF16 over 11 eval sets; accuracy = 300 Q GSM8K/MATH-500/CRUXEval-O/MMLU-Pro, thinking on
- 体积口径：resident weights (engram 11.5GB on SSD, not counted)
- 来源：[unsloth.ai](https://unsloth.ai/docs/models/qwen4)
| 量化 | 体积 GB | Top-1 % | KLD ↓ | 准确率 % |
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

- 协议：WikiText-2 valid+test, 4 chunks x 2048 tokens, llama.cpp b12973, BF16 reference
- 体积口径：GGUF file size, decimal GB (bytes / 1e9)
- 来源：[huggingface.co](https://huggingface.co/ngquocvinh/Qwen4-35B-A3B-GGUF)
| 量化 | 体积 GB | Top-1 % | KLD ↓ |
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

- 协议：wiki.test.raw, 100 chunks, BF16 reference, llama.cpp b12969; base PPL 7.5358 +/- 0.12713
- 体积口径：GGUF file size (decimal GB)
- 来源：[huggingface.co](https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF)
| 量化 | 体积 GB | Top-1 % | KLD ↓ |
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

- 协议：H100, self BF16 reference, held-out technical corpus; 60x2048 tokens per corpus
- 体积口径：GGUF file size
- 来源：[huggingface.co](https://huggingface.co/AtomicChat/Qwen3.8-27B-GGUF)
| 量化 | 体积 GB | Top-1 % | KLD ↓ |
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

- 协议：Wikitext-2 full test, 64K context, 297,193 aligned targets, BF16 reference, BeeLlama.cpp v0.5.0
- 体积口径：GGUF file size
- 来源：[huggingface.co](https://huggingface.co/Anbeeld/Qwen3.8-27B-GGUF-Bartowski-SINQ)
| 量化 | 体积 GB | Top-1 % | KLD ↓ |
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

- 协议：H100, self BF16 reference, 4096-token neutral windows
- 体积口径：GGUF file size
- 来源：[huggingface.co](https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF)
| 量化 | 体积 GB | Top-1 % | KLD ↓ |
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

- 协议：A6000, ggml BF16 reference, WikiText-2 test ctx512 (40 chunks) + 90 held-out thinking chats ctx2048
- 体积口径：GGUF file size
- 来源：[huggingface.co](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF)
| 量化 | 体积 GB | Top-1 % | KLD ↓ |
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

- 协议：Mean KLD and same-top-token vs UD-Q8_K_XL reference (22.87 GB); Unsloth Dynamic 3.1
- 体积口径：GGUF file size (decimal GB)
- 来源：[huggingface.co](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
| 量化 | 体积 GB | Top-1 % | KLD ↓ |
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

- 协议：BF16 full reference; mean KLD & Top-1 recovery over 10 quants (official qwen3.8-next table, 3-dec top-1 / 6-dec KLD)
- 体积口径：total size incl. n-gram shard
- 来源：[www.unsloth.ai](https://www.unsloth.ai/docs/zh/mo-xing/qwen3.8-next)
| 量化 | 体积 GB | Top-1 % | KLD ↓ |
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

- 协议：BF16 354GB reference, dev-set KLD + AIME25/GPQA-D/LiveCodeBench v6, task mean 93.12
- 体积口径：total download incl. n-gram shard
- 来源：[huggingface.co](https://huggingface.co/pfeifferj/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)
| 量化 | bpw | 体积 GB | Top-1 % | KLD ↓ |
|---:|---:|---:|---:|---:|
| Q2_0 | 66.4 | 2.4 | — | 0.4244 |
| IQ2_XS | 68 | 2.5 | — | 0.3413 |
| IQ3_XXS | 75.8 | 3 | — | 0.2401 |
| IQ3_S | 83.6 | 3.5 | — | 0.1447 |
#### DeepSeek-V4.1-Flash-1214 / Unsloth UD v3.1

- 协议：Top-1/KLD vs BF16 (lossless) over ~418K tokens / 12 domains (Wikipedia, web, code, multilingual, long-context, chat, math, code-reasoning, tool-calling); avg6 = AIME25 + HMMT Feb26 + GPQA-D + MMLU-Pro + IFEval + LCB v6(32K); acc = avg of 6 (BF16/UD-Q8_K_XL ref = 87.68)
- 体积口径：disk total (weights + Engram table on SSD); Engram-only basis: IQ1_S 122.4 / IQ1_M 139.8 / IQ2_XXS 165.3 / Q2_K_XL 199.6 / IQ3_XXS 233.5 / IQ3_S 262.3 / Q3_K_XL 282.3 / Q4_K_XL 297.9 / Q8_K_XL 305.6
- 来源：[unsloth.ai](https://unsloth.ai/docs/models/deepseek-v4.1-flash)
| 量化 | 体积 GB | Top-1 % | KLD ↓ | 准确率 % |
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

- 协议：Same avg6 protocol; claimed vs measured restoration with 95% CI and p-values (IQ1_M 98.70 claimed / 97.24 measured; IQ2_XXS 100.0 / 98.38; IQ2_XS 99.8 / 99.54)
- 体积口径：disk total (weights + Engram on SSD)
- 来源：[unsloth.ai](https://unsloth.ai/docs/models/deepseek-v4.1-flash)
| 量化 | 体积 GB | Top-1 % | KLD ↓ | 准确率 % |
|---:|---:|---:|---:|---:|
| IQ1_M | 231.3 | — | — | 81.8 |
| IQ2_XXS | 248.8 | — | — | 83.7 |
| IQ2_XS | 265.8 | — | — | 85.6 |
#### Mistral 5 Nano (NemoChonk) / Magnitude 官方 GGUF

- 协议：Forward KL and Top-1 agreement vs native MXFP4, 24,325 assistant-token positions across 34 held-out prompts (40 turns); MTP drafter + Pixtral vision
- 体积口径：disk size (GGUF + embedded MTP; Engram/vision separate)
- 来源：[huggingface.co](https://huggingface.co/magnitudedev/NemoChonk-Nano-95B-A7B-Preview-GGUF)
| 量化 | 体积 GB | Top-1 % | KLD ↓ |
|---:|---:|---:|---:|
| MXFP4 | 58.5 | 100 | 0 |
| IQ3_XXS | 41 | 95.04 | 0.0318 |
| IQ2_XXS | 29.7 | 91.1 | 0.1061 |

## 基准分保持率明细


#### Qwen3.8-27B / ISTA GSQ-RCO

- 协议：BF16 reference (GPQA 89.9 / LCB 85.7 / AIME25 100.0); mean of 3-task retention
- 来源：[链接](https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF)
| 量化 | 体积 GB | 保持率 % |
| --- | ---: | ---: |
| 2.16bpw | 7.27 | 75.2 |
| 2.49bpw | 8.37 | 90.8 |
| 2.75bpw | 9.26 | 93.9 |

#### Flash-Next / ISTA GSQ-RCO

- 协议：BF16 task mean 93.12; retention = task mean / BF16
- 来源：[链接](https://huggingface.co/pfeifferj/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)
| 量化 | 体积 GB | 保持率 % |
| --- | ---: | ---: |
| Q2_0 2.40bpw | 66.4 | 95.7 |
| IQ2_XS 2.50bpw | 68 | 95.7 |
| IQ3_XXS 3.00bpw | 75.8 | 99.4 |
| IQ3_S 3.50bpw | 83.6 | 100.2 |

#### Inkling-2-Mini / QUASAR-QAT

- 协议：vs Q8_0 (not BF16) on 6 benchmarks; mean of 6-task ratio
- 来源：[链接](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF)
| 量化 | 体积 GB | 保持率 % |
| --- | ---: | ---: |
| IQ3_XXS | 11.66 | 99.1 |
| Q3_K_M | 13.63 | 99.5 |
| IQ4_XS | 15.68 | 99.6 |

#### Qwen4-35B-A3B / ISTA GSQ-RCO

- 协议：3-task mean relative to same-card BF16 (84.97); AIME25 10 runs, GPQA-D / LCB v6 3 runs each, xhigh. GB = On GPU weights; GGUF file +1.51GB and a 40.96GB BF16 n-gram table stays in system RAM.
- 来源：[链接](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)
| 量化 | 体积 GB | 保持率 % |
| --- | ---: | ---: |
| GSQ IQ2_S | 11.88 | 96.8 |
| GSQ Q2_K_XL | 12.96 | 97.7 |
| GSQ IQ3_XXS | 14.03 | 99.6 |
| GSQ IQ3_S | 15.11 | 99.1 |

#### DeepSeek-V4.1-Flash-1214 / Unsloth avg6 retention

- 协议：avg6 (AIME25/HMMT/GPQA-D/MMLU-Pro/IFEval/LCB) retention vs UD-Q8_K_XL ref 87.68; UD-Q8_K_XL itself = 100%
- 来源：[链接](https://unsloth.ai/docs/models/deepseek-v4.1-flash)
| 量化 | 体积 GB | 保持率 % |
| --- | ---: | ---: |
| IQ1_S | 233 | 95.3 |
| IQ1_M | 250.4 | 97.6 |
| IQ2_XXS | 300.5 | 98.8 |
| Q2_K_XL | 334.8 | 99.8 |

## 按硬件选量化（结合速度与质量）

| 显存 | 推荐模型 + 量化 | 质量依据 | 说明 |
| --- | --- | --- | --- |
| 8–12 GB | Inkling-2-Mini IQ2_M / Qwen3.8-27B IQ2_XXS | Inkling Top-1 85.7%；27B 79.4% | MoE 小模型在这个档位明显优于 27B dense |
| 16 GB | Inkling-2-Mini IQ4_XS；Qwen3.8-27B IQ4_XS | Top-1 95.8% / 95.4% | 4-bit 是两者共同甜点 |
| 24 GB | **Qwen4 UD-IQ4_XS**（20.5GB 驻留） | 准确率 95.2%（BF16 95.3%） | 唯一能整卡驻留且保留近满精度的 Qwen4 档 |
| 32 GB | Qwen4 UD-Q4_K_XL；Qwen3.8-27B Q6_K | Top-1 93.2% / 98.7% | 可给 KV cache 留更多余量 |
| 64 GB+ | Flash-Next GSQ-RCO IQ3_S | 任务均分 93.26≈BF16 93.12 | 大模型只有在 3.5bpw 才追平原版 |
| 192 GB+（巨无霸） | DeepSeek-V4.1-Flash-1214 UD-IQ1_S / IQ1_M | Top-1 88.5 / 91.0；avg6 83.5 / 85.6（参考 87.68） | 230–250GB 磁盘 + Engram 表放 SSD；消费显卡无意义，仅多卡工作站 |

> 质量数据只回答"和原版有多像"，不回答"生成有多快"。本仓库只做质量与效率前沿分析，速度实测见原跑分仓库 `lifeidle/Qwen4-35B-A3B-Benchmarks`；两者的结合方式见本仓库 [README 方法论](README.md)。

# LLM Quant Benchmarks · 权威数据总台账 (DATA-LEDGER)

> **这是本项目的唯一权威数据文件**：包含全部采纳的准确数值、每个数值的官方出处、复核与修正记录，以及在线站点的数据同步清单。
> 采集与复核日期：2026-12-06 · 21 组数据源 · 459 个可核对数值 · 6 项缺口说明。
> 本文件由 `tools/gen_ledger.py` 从仓库内 JSON 自动生成，请勿手工编辑；引用数字请以文末「来源台账」中的原始链接为准。

## 目录

1. [核心方法](#1-核心方法)
2. [四模型官方基准分（12 项）](#2-四模型官方基准分12-项)
3. [量化档保真度全集（63 档）](#3-量化档保真度全集63-档)
4. [同测试基准面板（逐格数值）](#4-同测试基准面板逐格数值)
5. [量化保真度曲线（逐档 KLD / Top-1）](#5-量化保真度曲线逐档-kld--top-1)
6. [数据来源台账（21 组）](#6-数据来源台账21-组)
7. [缺口说明（6 项）](#7-缺口说明6-项)
8. [复核与修正记录](#8-复核与修正记录)
9. [在线站点数据同步清单](#9-在线站点数据同步清单)

---

## 1. 核心方法

`估算分(M, Q, T) = 官方分(M, T) × 保真度(Q) ÷ 100`

- **官方分**：来自 Qwen 官方四模型同协议原权重表（BF16），12 项基准。
- **保真度**：来自各发布方对自己量化档的实测保持率（面板内逐测试对基线的百分比，几何平均）。
- 两层来自不同评测，结果是**方向性估算**，不是实测分。官方基准是 agentic / 通用专项，量化保真度来自各家自测（AIME25 / GPQA-D / LCB / 4-Bench 等），没有公共任务子集；唯一字面交集 GPQA 的题目子集也不同。
- 跨模型保真度口径不同，只判方向，不引用绝对分。

## 2. 四模型官方基准分（12 项）

| 基准 | Qwen4-35B-A3B | Qwen3.8-Flash-Next | Qwen3.8-27B | Inkling2 Mini |
|---|---|---|---|---|
| Terminal Bench 4.1 (tb) | 21.2 | 24.2 | 5.6 | 5.6 |
| DeepSWE v1.1 (ds) | 61.8 | 58.7 | 42.2 | 48.2 |
| FrontierCode 2.0 (fc) | 16.1 | 27.1 | 14.9 | 15.1 |
| NL2Repo (nl) | 51.7 | 48.1 | 42.3 | 41.8 |
| APEX Agents 1.1 (apex) | 59 | 61 | 47.5 | 50.9 |
| Work360 (work) | 42.9 | 43.7 | 37.1 | 30.4 |
| AA-Briefcase (Elo) (brief) | 1486 | 1567 | 1391 | 1263 |
| AutomationBench-AA (auto) | 57.9 | 55.9 | 48.2 | 41.8 |
| HealthBench Pro (health) | 47.4 | 34.8 | 29.8 | 45.7 |
| GPQA (gpqa) | 86.9 | 91.7 | 89.2 | 86.9 |
| Chartography (chart) | 27.8 | 24.6 | 27.8 | 22.1 |
| VideoIndex (video) | 52.9 | 51.4 | 51.9 | 44 |

**来源**：Qwen 官方四模型同协议原权重表，由 Unsloth 汇编 — https://unsloth.ai/docs/models/qwen4

> 说明：`brief` 为 Elo 分（越高越好），其余为百分制。表中数值已逐格与官方表核对一致（4 × 12 = 48 个值）。

## 3. 量化档保真度全集（63 档）

> 这是生成估算分的档位清单。**在线站点应与此表完全一致**：注意「同步标记」列。

| 模型 | 档位 | 体积 GB | 保真度 % | 发布方 / 面板 | 明细（原始测试值） | 主档 | 来源 | 同步标记 |
|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B | UD-IQ1_S | 9.8 | 94.02 | Unsloth Dynamic v3.1 / qwen4-ud | acc=94 | 是 | [出处](https://unsloth.ai/docs/models/qwen4) |  |
| Qwen4-35B-A3B | UD-IQ1_M | 10.8 | 98.01 | Unsloth Dynamic v3.1 / qwen4-ud | acc=98 | 是 | [出处](https://unsloth.ai/docs/models/qwen4) |  |
| Qwen4-35B-A3B | UD-IQ2_XXS | 11.9 | 98.22 | Unsloth Dynamic v3.1 / qwen4-ud | acc=98.2 | 是 | [出处](https://unsloth.ai/docs/models/qwen4) |  |
| Qwen4-35B-A3B | UD-IQ2_XS | 13 | 98.43 | Unsloth Dynamic v3.1 / qwen4-ud | acc=98.4 | 是 | [出处](https://unsloth.ai/docs/models/qwen4) |  |
| Qwen4-35B-A3B | UD-IQ2_S | 14 | 99.37 | Unsloth Dynamic v3.1 / qwen4-ud | acc=99.4 | 是 | [出处](https://unsloth.ai/docs/models/qwen4) |  |
| Qwen4-35B-A3B | UD-IQ2_M | 15.1 | 98.95 | Unsloth Dynamic v3.1 / qwen4-ud | acc=99 | 是 | [出处](https://unsloth.ai/docs/models/qwen4) |  |
| Qwen4-35B-A3B | UD-Q2_K_XL | 16.2 | 99.48 | Unsloth Dynamic v3.1 / qwen4-ud | acc=99.5 | 是 | [出处](https://unsloth.ai/docs/models/qwen4) |  |
| Qwen4-35B-A3B | UD-IQ3_XXS | 17.2 | 99.48 | Unsloth Dynamic v3.1 / qwen4-ud | acc=99.5 | 是 | [出处](https://unsloth.ai/docs/models/qwen4) |  |
| Qwen4-35B-A3B | UD-IQ3_S | 18.3 | 99.37 | Unsloth Dynamic v3.1 / qwen4-ud | acc=99.4 | 是 | [出处](https://unsloth.ai/docs/models/qwen4) |  |
| Qwen4-35B-A3B | UD-Q3_K_XL | 19.4 | 98.64 | Unsloth Dynamic v3.1 / qwen4-ud | acc=98.6 | 是 | [出处](https://unsloth.ai/docs/models/qwen4) |  |
| Qwen4-35B-A3B | UD-IQ4_XS | 20.5 | 99.9 | Unsloth Dynamic v3.1 / qwen4-ud | acc=99.9 | 是 | [出处](https://unsloth.ai/docs/models/qwen4) |  |
| Qwen4-35B-A3B | UD-IQ4_NL | 21.6 | 99.69 | Unsloth Dynamic v3.1 / qwen4-ud | acc=99.7 | 是 | [出处](https://unsloth.ai/docs/models/qwen4) |  |
| Qwen4-35B-A3B | UD-Q4_K_S | 22.7 | 99.16 | Unsloth Dynamic v3.1 / qwen4-ud | acc=99.2 | 是 | [出处](https://unsloth.ai/docs/models/qwen4) |  |
| Qwen4-35B-A3B | UD-Q4_K_M | 23.7 | 99.06 | Unsloth Dynamic v3.1 / qwen4-ud | acc=99.1 | 是 | [出处](https://unsloth.ai/docs/models/qwen4) |  |
| Qwen4-35B-A3B | UD-Q4_K_XL | 24.7 | 99.69 | Unsloth Dynamic v3.1 / qwen4-ud | acc=99.7 | 是 | [出处](https://unsloth.ai/docs/models/qwen4) |  |
| Qwen4-35B-A3B | UD-Q5_K_S | 25.9 | 100 | Unsloth Dynamic v3.1 / qwen4-ud | acc=100 | 是 | [出处](https://unsloth.ai/docs/models/qwen4) |  |
| Qwen4-35B-A3B | UD-Q5_K_M | 27 | 99.9 | Unsloth Dynamic v3.1 / qwen4-ud | acc=99.9 | 是 | [出处](https://unsloth.ai/docs/models/qwen4) |  |
| Qwen4-35B-A3B | UD-Q5_K_XL | 27.8 | 99.69 | Unsloth Dynamic v3.1 / qwen4-ud | acc=99.7 | 是 | [出处](https://unsloth.ai/docs/models/qwen4) |  |
| Qwen4-35B-A3B | UD-Q6_K | 29.2 | 100 | Unsloth Dynamic v3.1 / qwen4-ud | acc=100 | 是 | [出处](https://unsloth.ai/docs/models/qwen4) |  |
| Qwen4-35B-A3B | UD-Q6_K_XL | 30.5 | 99.58 | Unsloth Dynamic v3.1 / qwen4-ud | acc=99.6 | 是 | [出处](https://unsloth.ai/docs/models/qwen4) |  |
| Qwen4-35B-A3B | UD-Q8_K_XL | 40.5 | 99.48 | Unsloth Dynamic v3.1 / qwen4-ud | acc=99.5 | 是 | [出处](https://unsloth.ai/docs/models/qwen4) |  |
| Qwen4-35B-A3B | GSQ-RCO IQ2_S | 11.88 | 96.78 | ISTA-DASLab GSQ-RCO / qwen4-gsq | aime25=96.9, gpqa=97, lcb=96.5, taskavg=96.8 | 是 | [出处](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF) |  |
| Qwen4-35B-A3B | GSQ-RCO Q2_K_XL | 12.96 | 97.73 | ISTA-DASLab GSQ-RCO / qwen4-gsq | aime25=97.2, gpqa=98.7, lcb=97.3, taskavg=97.7 | 是 | [出处](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF) |  |
| Qwen4-35B-A3B | GSQ-RCO IQ3_XXS | 14.03 | 99.6 | ISTA-DASLab GSQ-RCO / qwen4-gsq | aime25=99.7, gpqa=98.7, lcb=100.5, taskavg=99.6 | 是 | [出处](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF) |  |
| Qwen4-35B-A3B | GSQ-RCO IQ3_S | 15.11 | 99.27 | ISTA-DASLab GSQ-RCO / qwen4-gsq | aime25=99, gpqa=97.2, lcb=101.9, taskavg=99.1 | 是 | [出处](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF) |  |
| Qwen3.8-27B | GSQ IQ2_XS | 8.4 | 91.42 | ISTA-DASLab GSQ-RCO / q27-gsq | aime25=96.7, gpqa=94.4, lcb=89.3, wiki2=91.7, c4=88.2, fwe=88.6 | 是 | [出处](https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF) |  |
| Qwen3.8-27B | GSQ IQ2_S | 9.3 | 95.35 | ISTA-DASLab GSQ-RCO / q27-gsq | aime25=100, gpqa=96.1, lcb=96, wiki2=95.4, c4=92.3, fwe=92.5 | 是 | [出处](https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF) |  |
| Qwen3.8-27B | GSQ IQ3_XXS | 10.1 | 97.41 | ISTA-DASLab GSQ-RCO / q27-gsq | aime25=100, gpqa=98.9, lcb=98.7, wiki2=97.9, c4=94.4, fwe=94.8 | 是 | [出处](https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF) |  |
| Qwen3.8-27B | GSQ IQ3_S | 11.8 | 99.01 | ISTA-DASLab GSQ-RCO / q27-gsq | aime25=100, gpqa=99.4, lcb=100, wiki2=99.7, c4=97.4, fwe=97.6 | 是 | [出处](https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF) |  |
| Qwen3.8-27B | UD-IQ2_S | 8.4 | 87.08 | Unsloth Dynamic v3.1（ISTA 同协议复测） / q27-gsq-ud | aime25=86.7, gpqa=84.8, lcb=84, wiki2=87.9, c4=89.6, fwe=89.6 | 是 | [出处](https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF) |  |
| Qwen3.8-27B | UD-Q2_K_XL | 9.8 | 95.52 | Unsloth Dynamic v3.1（ISTA 同协议复测） / q27-gsq-ud | aime25=100, gpqa=96.6, lcb=96, wiki2=93.5, c4=93.5, fwe=93.7 | 是 | [出处](https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF) |  |
| Qwen3.8-27B | UD-IQ3_S | 12 | 98.03 | Unsloth Dynamic v3.1（ISTA 同协议复测） / q27-gsq-ud | aime25=96.7, gpqa=100, lcb=98, wiki2=98.5, c4=97.4, fwe=97.6 | 是 | [出处](https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF) |  |
| Qwen3.8-27B | KLX IQ1_S | 6.19 | 64.49 | KarLexAI KLX（个人仓库） / q27-klx | aime=56, ifeval=54.1, math=88.5 | 否 | [出处](https://huggingface.co/KarLexAI/Qwen3.8-27B-GGUF) |  |
| Qwen3.8-27B | KLX IQ2_XXS | 7.21 | 93.2 | KarLexAI KLX（个人仓库） / q27-klx | aime=86.1, ifeval=94.8, math=99.2 | 否 | [出处](https://huggingface.co/KarLexAI/Qwen3.8-27B-GGUF) |  |
| Qwen3.8-27B | KLX IQ2_XS | 8 | 97.23 | KarLexAI KLX（个人仓库） / q27-klx | aime=93.1, ifeval=100.1, math=98.6 | 否 | [出处](https://huggingface.co/KarLexAI/Qwen3.8-27B-GGUF) |  |
| Qwen3.8-27B | KLX IQ3_XXS | 10.93 | 99.62 | KarLexAI KLX（个人仓库） / q27-klx | aime=98.1, ifeval=101, math=99.8 | 否 | [出处](https://huggingface.co/KarLexAI/Qwen3.8-27B-GGUF) |  |
| Qwen3.8-27B | KLX IQ4_XS | 14.25 | 99.91 | KarLexAI KLX（个人仓库） / q27-klx | aime=99.2, ifeval=101, math=99.6 | 否 | [出处](https://huggingface.co/KarLexAI/Qwen3.8-27B-GGUF) |  |
| Qwen3.8-27B | UD-IQ1_M | 6.7 | 53.55 | superalesha（300任务+Agentic，个人评测） / q27-superalesha | pass=53.5 | 否 | [出处](https://vramcalculator.com/qwen-3-8-27b-quantization) | **在线缺失，须补** |
| Qwen3.8-27B | UD-Q2_K_XL | 9.8 | 98.88 | superalesha（300任务+Agentic，个人评测） / q27-superalesha | pass=98.9 | 否 | [出处](https://vramcalculator.com/qwen-3-8-27b-quantization) | **在线缺失，须补** |
| Qwen3.8-27B | UD-Q3_K_XL | 13.1 | 99.5 | superalesha（300任务+Agentic，个人评测） / q27-superalesha | pass=99.5 | 否 | [出处](https://vramcalculator.com/qwen-3-8-27b-quantization) | **在线缺失，须补** |
| Qwen3.8-27B | UD-Q4_K_XL | 17.6 | 99.13 | superalesha（300任务+Agentic，个人评测） / q27-superalesha | pass=99.1 | 否 | [出处](https://vramcalculator.com/qwen-3-8-27b-quantization) | **在线缺失，须补** |
| Qwen3.8-27B | UD-Q6_K_M | 23.1 | 100.62 | superalesha（300任务+Agentic，个人评测） / q27-superalesha | pass=100.6 | 否 | [出处](https://vramcalculator.com/qwen-3-8-27b-quantization) | **在线缺失，须补** |
| Qwen3.8-27B | FP8 | 30.9 | 101.25 | superalesha（300任务+Agentic，个人评测） / q27-superalesha | pass=101.2 | 否 | [出处](https://vramcalculator.com/qwen-3-8-27b-quantization) | **在线缺失，须补** |
| Qwen3.8-Flash-Next | GSQ Q2_0 | 66.4 | 95.58 | ISTA-DASLab GSQ-RCO / flash-gsq | aime25=96.7, gpqa=97.2, lcb=92.8, taskavg=95.7 | 是 | [出处](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF) |  |
| Qwen3.8-Flash-Next | GSQ IQ2_XS | 68 | 95.72 | ISTA-DASLab GSQ-RCO / flash-gsq | aime25=96.7, gpqa=95.1, lcb=95.4, taskavg=95.7 | 是 | [出处](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF) |  |
| Qwen3.8-Flash-Next | GSQ IQ3_XXS | 75.8 | 99.39 | ISTA-DASLab GSQ-RCO / flash-gsq | aime25=100, gpqa=99.4, lcb=98.7, taskavg=99.4 | 是 | [出处](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF) |  |
| Qwen3.8-Flash-Next | GSQ IQ3_S | 83.6 | 100.15 | ISTA-DASLab GSQ-RCO / flash-gsq | aime25=100, gpqa=101.1, lcb=99.3, taskavg=100.2 | 是 | [出处](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF) |  |
| Inkling2 Mini | LAMQ 3.9GB | 3.85 | 77.97 | LookAtMyQuant（个人仓库） / ink-lamq | gsm=92, he=66.1 | 是 | [出处](https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB) | **在线为旧值，须改** |
| Inkling2 Mini | LAMQ 4.7GB | 4.72 | 84.91 | LookAtMyQuant（个人仓库） / ink-lamq | gsm=96.3, he=74.9 | 是 | [出处](https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB) | **在线为旧值，须改** |
| Inkling2 Mini | LAMQ 5.4GB | 5.38 | 91.84 | LookAtMyQuant（个人仓库） / ink-lamq | gsm=98.4, he=85.7 | 是 | [出处](https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB) | **在线为旧值，须改** |
| Inkling2 Mini | LAMQ 8.9GB | 8.85 | 97.8 | LookAtMyQuant（个人仓库） / ink-lamq | gsm=101.1, he=94.6 | 是 | [出处](https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB) | **在线为旧值，须改** |
| Inkling2 Mini | LAMQ 11.2GB | 11.16 | 99.86 | LookAtMyQuant（个人仓库） / ink-lamq | gsm=101.1, he=98.7 | 是 | [出处](https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB) | **在线为旧值，须改** |
| Inkling2 Mini | LAMQ 12.8GB | 12.74 | 100.99 | LookAtMyQuant（个人仓库） / ink-lamq | gsm=100.5, he=101.5 | 是 | [出处](https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB) | **在线为旧值，须改** |
| Inkling2 Mini | IQ3_XXS | 11.66 | 99.13 | QUASAR-QAT / ink-quasar | gsm=99.9, mmlu=98.9, ifeval=99.5, he=96.8, mbpp=101, gpqa=98.8 | 否 | [出处](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF) |  |
| Inkling2 Mini | Q3_K_M | 13.63 | 99.51 | QUASAR-QAT / ink-quasar | gsm=100.1, mmlu=99.3, ifeval=99.7, he=98.7, mbpp=100, gpqa=99.3 | 否 | [出处](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF) |  |
| Inkling2 Mini | IQ4_XS | 15.68 | 99.55 | QUASAR-QAT / ink-quasar | gsm=100.4, mmlu=100.5, ifeval=98.1, he=98.7, mbpp=99.4, gpqa=100.2 | 否 | [出处](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF) |  |
| Inkling2 Mini | Q4_K_M | 16.61 | 99.66 | QUASAR-QAT / ink-quasar | gsm=99.8, mmlu=97.9, ifeval=98.6, he=101.3, mbpp=99.8, gpqa=100.6 | 否 | [出处](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF) |  |
| Inkling2 Mini | Q4_K_XL | 17.63 | 99.64 | QUASAR-QAT / ink-quasar | gsm=100.1, mmlu=99.9, ifeval=97.6, he=98.1, mbpp=102.3, gpqa=99.9 | 否 | [出处](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF) |  |
| Inkling2 Mini | Q5_K_M | 19.37 | 99.24 | QUASAR-QAT / ink-quasar | gsm=99.5, mmlu=99.5, ifeval=97.4, he=99.4, mbpp=99.1, gpqa=100.5 | 否 | [出处](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF) |  |
| Inkling2 Mini | Q6_K | 21.83 | 99.52 | QUASAR-QAT / ink-quasar | gsm=99.6, mmlu=99.6, ifeval=98.1, he=99.4, mbpp=101, gpqa=99.5 | 否 | [出处](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF) |  |
| Mistral 5 Nano | MXFP4 | 58.5 | 100 | Magnitude 官方 / nano-mag | top1=100, kld=0 | 是 | [出处](—) |  |
| Mistral 5 Nano | IQ3_XXS | 41 | 95.04 | Magnitude 官方 / nano-mag | top1=95.04, kld=0.0318 | 是 | [出处](—) |  |
| Mistral 5 Nano | IQ2_XXS | 29.7 | 91.1 | Magnitude 官方 / nano-mag | top1=91.1, kld=0.1061 | 是 | [出处](—) |  |

**在线站点当前多出的 3 个错误档（本仓库已删除，在线须移除）**

| 模型 | 档位 | 体积 GB | 保真度 % | 问题 |
|---|---|---|---|---|
| Inkling-2-Mini | UD-IQ1_S | 7.76 | 77.57 | 官方模型卡无此对比表，该行数值无法溯源 |
| Inkling-2-Mini | UD-Q2_K_XL | 9.14 | 81.72 | 同上 |
| Inkling-2-Mini | UD-IQ3_XXS | 11.66 | 101.95 | 同上 |

## 4. 同测试基准面板（逐格数值）

> 每个面板为同一发布方、同一协议下的实测对比；面板之间不直接横比。空格表示发布方未测/未发布。

### Qwen3.8-27B · ISTA GSQ-RCO（`q27-gsq`）

- 发布方：ISTA-DASLab
- 协议：发布方自评：3 项推理基准 AIME25 / GPQA-Diamond / LiveCodeBench v6，加 Wikitext2/C4/FineWeb-Edu PPL 与 5 项 zero-shot 均分。基线为同卡 BF16（53.8GB）。UD 三档为 ISTA 同协议复测对照。
- 基线：BF16 · 注意：UD 行数字来自 ISTA 协议，Unsloth 对 AIME25/LCB 结论有异议（见 caveats）。
- 来源：[原始出处](https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF) · [补充](https://unsloth.ai/docs/models/qwen3.8.md)

| 档位 | AIME25 (aime25) | GPQA-Diamond (gpqa) | LiveCodeBench v6 (lcb) | Zero-shot 5项均分 (zs) | WikiText-2 PPL (wiki2) | C4 PPL (c4) | FineWeb-Edu PPL (fwe) |
|---|---|---|---|---|---|---|---|
| BF16 原模型 | 100 | 89.9 | 85.71 | 74.34 | 7.05 | 11.45 | 8.14 |
| GSQ IQ2_XS | 96.67 | 84.85 | 76.57 | 74.54 | 7.69 | 12.98 | 9.19 |
| GSQ IQ2_S | 100 | 86.36 | 82.29 | 75.7 | 7.39 | 12.4 | 8.8 |
| GSQ IQ3_XXS | 100 | 88.89 | 84.57 | 74.81 | 7.2 | 12.13 | 8.59 |
| GSQ IQ3_S | 100 | 89.39 | 85.71 | 74.47 | 7.07 | 11.76 | 8.34 |
| UD-IQ2_S | 86.67 | 76.26 | 72 | 73.8 | 8.02 | 12.78 | 9.08 |
| UD-Q2_K_XL | 100 | 86.87 | 82.28 | 74.37 | 7.54 | 12.25 | 8.69 |
| UD-IQ3_S | 96.67 | 89.9 | 84 | 75.49 | 7.16 | 11.75 | 8.34 |

### Qwen3.8-Flash-Next · ISTA GSQ-RCO（`flash-gsq`）

- 发布方：ISTA-DASLab
- 协议：同 27B 面板：AIME25 / GPQA-Diamond / LiveCodeBench v6 + 三项任务均值 + 5 项 zero-shot 均分。基线 BF16（354GB，含 n-gram 分片）。xhigh 推理强度。
- 基线：BF16 · 注意：IQ3_S 的 zero-shot 未评测；ZS/任务均值略超 100% 属一个标准误内方差，应读作追平。
- 来源：[原始出处](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)

| 档位 | AIME25 (aime25) | GPQA-Diamond (gpqa) | LiveCodeBench v6 (lcb) | 三项任务均值 (taskavg) | Zero-shot 5项均分 (zs) |
|---|---|---|---|---|---|
| BF16 原模型 | 100 | 91.92 | 87.43 | 93.12 | 76.94 |
| GSQ Q2_0 | 96.67 | 89.39 | 81.14 | 89.07 | 78 |
| GSQ IQ2_XS | 96.67 | 87.37 | 83.43 | 89.16 | 77.16 |
| GSQ IQ3_XXS | 100 | 91.41 | 86.29 | 92.57 | 77.23 |
| GSQ IQ3_S | 100 | 92.93 | 86.86 | 93.26 | — |

### Qwen4-35B-A3B · Unsloth UD v3.1（`qwen4-ud`）

- 发布方：Unsloth
- 协议：三类测试同协议（A100/B200, thinking on）：① 4-Bench 准确率 = GSM8K+MATH-500+CRUXEval-O+MMLU-Pro 汇总 300题×4采样，BF16=95.3；② BFCL v3 AST 工具调用 200题×2；③ 视觉 ChartQA/DocVQA/TextVQA 各100题。后两项参考为 UD-Q8_K_XL。
- 基线：BF16 / UD-Q8_K_XL · 注意：Qwen4 官方未发布 AIME25/GPQA 等分项量化分，只有 4 项汇总；故不能与 ISTA 单项面板拼接。BFCL/视觉基线为 UD-Q8_K_XL 非 BF16。
- 来源：[原始出处](https://unsloth.ai/docs/models/qwen4)

| 档位 | 4-Bench 准确率 (acc) | BFCL v3 工具调用 (bfcl) | 视觉3项总分 (vis) | Top-1 一致率 (top1) |
|---|---|---|---|---|
| BF16 原模型 | 95.3 | — | — | 100 |
| UD-IQ1_S | 89.6 | 0.818 | — | 80.1 |
| UD-IQ1_M | 93.4 | 0.84 | — | 81.99 |
| UD-IQ2_XXS | 93.6 | 0.86 | — | 84 |
| UD-IQ2_XS | 93.8 | 0.875 | — | 85.42 |
| UD-IQ2_S | 94.7 | 0.873 | — | 86.8 |
| UD-IQ2_M | 94.3 | 0.868 | — | 88 |
| UD-Q2_K_XL | 94.8 | 0.873 | — | 88.98 |
| UD-IQ3_XXS | 94.8 | 0.868 | — | 89.96 |
| UD-IQ3_S | 94.7 | 0.863 | — | 90.66 |
| UD-Q3_K_XL | 94 | 0.868 | — | 91.39 |
| UD-IQ4_XS | 95.2 | 0.868 | — | 91.83 |
| UD-IQ4_NL | 95 | 0.885 | — | 92.34 |
| UD-Q4_K_S | 94.5 | — | — | 92.72 |
| UD-Q4_K_M | 94.4 | — | 0.88 | 93.2 |
| UD-Q4_K_XL | 95 | 0.863 | 0.88 | 93.2 |
| UD-Q5_K_S | 95.3 | — | 0.877 | 93.78 |
| UD-Q5_K_M | 95.2 | — | 0.888 | 94 |
| UD-Q5_K_XL | 95 | — | 0.868 | 94.2 |
| UD-Q6_K | 95.3 | — | 0.883 | 94.35 |
| UD-Q6_K_XL | 94.9 | — | 0.874 | 94.52 |
| UD-Q8_K_XL | 94.8 | 0.87 | 0.873 | 95.49 |

### Qwen4-35B-A3B · ISTA GSQ-RCO GGUF（`qwen4-gsq`）

- 发布方：ISTA-DASLab
- 协议：发布方自评：AIME25（10 次）/ GPQA-Diamond（3 次）/ LiveCodeBench v6（3 次）+ 三项任务均值，reasoning effort xhigh；基线为同卡 BF16（95.33 / 88.72 / 70.86，任务均值 84.97）。体积列取 llama.cpp -ngl 99 的 On GPU 权重，不含系统内存中的 1.02GB token embedding 与 40.96GB n-gram 表；GGUF 模型文件另大 1.51GB。
- 基线：BF16 · 注意：每个量化档还需一个共享 n-gram 表：BF16 40.96GB 或 Q8_0 21.76GB，常驻系统内存而非显存；本卡所有结果均用 BF16 表，Q8_0 表未评测。IQ3_XXS 与 IQ3_S 的任务均值差 0.35 分，在误差范围内；体积列是 VRAM 权重，不是下载体积。
- 来源：[原始出处](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF) · [补充](https://github.com/IST-DASLab/GSQ-RCO-eval)

| 档位 | AIME25 (aime25) | GPQA-Diamond (gpqa) | LiveCodeBench v6 (lcb) | 三项任务均值 (taskavg) |
|---|---|---|---|---|
| BF16 原模型 | 95.33 | 88.72 | 70.86 | 84.97 |
| GSQ-RCO IQ2_S | 92.33 | 86.03 | 68.38 | 82.25 |
| GSQ-RCO Q2_K_XL | 92.67 | 87.54 | 68.95 | 83.05 |
| GSQ-RCO IQ3_XXS | 95 | 87.54 | 71.24 | 84.59 |
| GSQ-RCO IQ3_S | 94.33 | 86.2 | 72.19 | 84.24 |

### 四大模型原权重 · Qwen 官方基准（`qwen4-official`）

- 发布方：Qwen 官方
- 协议：四个模型的 BF16 原权重，同一套 agentic / 通用基准（Qwen 官方发布，Unsloth 整理）。这是「原模型参照」面板，回答「哪个模型在哪个测试上有优势」。
- 基线：Qwen4-35B-A3B · 注意：这些是 BF16 原模型分数，不是量化版；AA-Briefcase 是 Elo 分（量纲不同，连线图中单独归一化）。
- 来源：[原始出处](https://unsloth.ai/docs/models/qwen4)

| 档位 | Terminal Bench 4.1 (tb) | DeepSWE v1.1 (ds) | FrontierCode 2.0 (fc) | NL2Repo (nl) | APEX Agents 1.1 (apex) | Work360 (work) | AA-Briefcase (Elo) (brief) | AutomationBench-AA (auto) | HealthBench Pro (health) | GPQA (gpqa) | Chartography (chart) | VideoIndex (video) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B | 21.2 | 61.8 | 16.1 | 51.7 | 59 | 42.9 | 1486 | 57.9 | 47.4 | 86.9 | 27.8 | 52.9 |
| Qwen3.8-Flash-Next | 24.2 | 58.7 | 27.1 | 48.1 | 61 | 43.7 | 1567 | 55.9 | 34.8 | 91.7 | 24.6 | 51.4 |
| Qwen3.8-27B | 5.6 | 42.2 | 14.9 | 42.3 | 47.5 | 37.1 | 1391 | 48.2 | 29.8 | 89.2 | 27.8 | 51.9 |
| Inkling2 Mini | 5.6 | 48.2 | 15.1 | 41.8 | 50.9 | 30.4 | 1263 | 41.8 | 45.7 | 86.9 | 22.1 | 44 |

### Inkling-2-Mini · QUASAR-QAT（`ink-quasar`）

- 发布方：QUASAR-QAT
- 协议：6 项通用基准：GSM8K / MMLU-Pro / IFEval / HumanEval+ / MBPP+ / GPQA-Diamond。参考为 Q8_0（27.82GB），非 BF16。
- 基线：Q8_0 · 注意：参考是 Q8_0；IQ4_XS 在 6 项上与 Q8_0 差异在误差范围内，但 IFEval 略低（91.7 vs 93.5）。
- 来源：[原始出处](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF)

| 档位 | GSM8K (gsm) | MMLU-Pro (mmlu) | IFEval (ifeval) | HumanEval+ (he) | MBPP+ (mbpp) | GPQA-Diamond (gpqa) |
|---|---|---|---|---|---|---|
| IQ3_XXS | 96.8 | 81.5 | 93 | 91.5 | 82.5 | 79.3 |
| Q3_K_M | 97 | 81.8 | 93.2 | 93.3 | 81.7 | 79.7 |
| IQ4_XS | 97.3 | 82.8 | 91.7 | 93.3 | 81.2 | 80.5 |
| Q4_K_M | 96.7 | 80.7 | 92.2 | 95.7 | 81.5 | 80.8 |
| Q4_K_XL | 97 | 82.3 | 91.3 | 92.7 | 83.6 | 80.2 |
| Q5_K_M | 96.4 | 82 | 91.1 | 93.9 | 81 | 80.7 |
| Q6_K | 96.5 | 82.1 | 91.7 | 93.9 | 82.5 | 79.9 |
| Q8_0 | 96.9 | 82.4 | 93.5 | 94.5 | 81.7 | 80.3 |

### Inkling-2-Mini · LookAtMyQuant（个人仓库）（`ink-lamq`）

- 发布方：ShinMegamiBoson
- 协议：同一 harness：GSM8K test[:200] 与 HumanEval 164 题，贪心，reasoning off（unmodified）与 thinking 上限 960 两档；基线为 BF16 教师 18.89GB。本表取 unmodified 列，与自身基线同口径。
- 基线：BF16 教师 · 注意：作者单人自测，样本仅 200/164 题，噪声大；同一模型卡另列 thinking 上限 960 的更高分（如 5.4GB 达 93.5%/85.4%），本表统一取 unmodified 列，不混用两种口径。
- 来源：[原始出处](https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB)

| 档位 | GSM8K (200) (gsm) | HumanEval (164) (he) |
|---|---|---|
| BF16 教师 | 94 | 89.6 |
| LAMQ 12.8GB | 94.5 | 90.9 |
| LAMQ 11.2GB | 95 | 88.4 |
| LAMQ 8.9GB | 95 | 84.8 |
| LAMQ 5.4GB | 92.5 | 76.8 |
| LAMQ 4.7GB | 90.5 | 67.1 |
| LAMQ 3.9GB | 86.5 | 59.2 |

### Qwen3.8-27B · KLX GGUF（个人仓库）（`q27-klx`）

- 发布方：KarLexAI
- 协议：同一 harness：AIME 2025+2026 合并集 / IFEval / MATH-500，thinking on。KLX 五档 + BF16（约54GB）。同表附与 Unsloth/ISTA 同尺寸文件的配对差值（±1 SE）。
- 基线：BF16 · 注意：AIME 是 2025+2026 合并集，与 ISTA 的 AIME25 不同子集；与 Unsloth 的配对在 10–11 月 UD3.1 更新后，三档旧文件对比尚未重跑。
- 来源：[原始出处](https://huggingface.co/KarLexAI/Qwen3.8-27B-GGUF)

| 档位 | AIME 25+26 (aime) | IFEval (ifeval) | MATH-500 (math) |
|---|---|---|---|
| BF16 原模型 | 96 | 93.4 | 99.2 |
| KLX IQ1_S | 53.8 | 50.5 | 87.8 |
| KLX IQ2_XXS | 82.7 | 88.5 | 98.4 |
| KLX IQ2_XS | 89.4 | 93.5 | 97.8 |
| KLX IQ3_XXS | 94.2 | 94.3 | 99 |
| KLX IQ4_XS | 95.2 | 94.3 | 98.8 |

### Qwen3.8-27B · 300任务 + Agentic 阶梯（个人评测）（`q27-superalesha`）

- 发布方：@superalesha
- 协议：300 冻结任务通过率（maximum thinking, 配对 BF16）+ 独立 240 任务 agentic 阶梯（满分720，噪声底约3分）。
- 基线：BF16 / 阶梯最高档 · 注意：agentic 阶梯 BF16 未跑；通过率中三档空缺（未跑该集合）。p 值显示 4bit 以上与 BF16 差异无统计显著性。
- 来源：[原始出处](https://vramcalculator.com/qwen-3-8-27b-quantization)

| 档位 | 300任务通过率 (pass) | Agentic /720 (agent) |
|---|---|---|
| BF16 原模型 | 80.3 | — |
| FP8 | 81.3 | 647 |
| UD-Q6_K_M | 80.8 | — |
| UD-Q4_K_XL | 79.6 | 660 |
| UD-Q4_K_M | — | 652 |
| UD-IQ4_XS | — | 650 |
| UD-Q3_K_XL | 79.9 | 643 |
| UD-Q2_K_XL | 79.4 | 629 |
| UD-IQ2_S | — | — |
| UD-IQ2_XXS | — | — |
| UD-IQ1_M | 43 | — |

## 5. 量化保真度曲线（逐档 KLD / Top-1）

> KLD 参考基线有多种（BF16 / Q8_0 / UD-Q8_K_XL），语料窗口 512–64K 不等；同名量化档跨发布方不可直接比较。

### Qwen4-35B-A3B · Unsloth UD v3.1（`qwen4-ud31`）

- 协议：B200 llama-bench; Top-1/KLD vs BF16 over 11 eval sets; accuracy = 300 Q GSM8K/MATH-500/CRUXEval-O/MMLU-Pro, thinking on
- 基线：BF16 准确率 95.3，体积 70.1 GB
- 来源：[原始出处](https://unsloth.ai/docs/models/qwen4)

| 档位 | 体积 GB | Top-1 % | KLD | 准确率 % |
|---|---|---|---|---|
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

### Qwen4-35B-A3B · ngquocvinh imatrix (b12973)（`qwen4-ngquocvinh`）

- 协议：WikiText-2 valid+test, 4 chunks x 2048 tokens, llama.cpp b12973, BF16 reference
- 基线：BF16 准确率 —，体积 — GB
- 来源：[原始出处](https://huggingface.co/ngquocvinh/Qwen4-35B-A3B-GGUF)

| 档位 | 体积 GB | Top-1 % | KLD | 准确率 % |
|---|---|---|---|---|
| Q1_0 | 8.401 | 0 | 12.2695 | — |
| IQ1_M | 20.415 | 56.085 | 1.28638 | — |
| IQ2_XXS | 21.688 | 63.16 | 0.824797 | — |
| IQ2_XS | 22.709 | 67.803 | 0.632758 | — |
| IQ2_S | 22.828 | 70.491 | 0.552096 | — |
| IQ2_M | 23.846 | 71.884 | 0.478265 | — |
| Q2_K_S | 24.371 | 63.233 | 0.975415 | — |
| Q2_K | 24.99 | 64.1 | 0.900024 | — |
| IQ3_XXS | 25.846 | 78.25 | 0.279216 | — |
| IQ3_XS | 26.709 | 80.181 | 0.238941 | — |
| Q3_K_S | 27.376 | 71.188 | 0.580804 | — |
| IQ3_S | 27.478 | 80.901 | 0.216922 | — |
| IQ3_M | 27.67 | 81.586 | 0.202919 | — |
| Q3_K_M | 28.927 | 71.787 | 0.584114 | — |
| Q3_K_L | 30.396 | 72.275 | 0.577843 | — |
| IQ4_XS | 30.97 | 87.439 | 0.106742 | — |
| Q4_0 | 32.042 | 84.201 | 0.154948 | — |
| IQ4_NL | 32.053 | 87.61 | 0.103406 | — |
| Q4_K_S | 34.694 | 87.549 | 0.094412 | — |
| Q4_1 | 35.393 | 87.842 | 0.091309 | — |
| Q4_K_M | 36.078 | 87.793 | 0.089434 | — |
| Q5_0 | 38.913 | 88.722 | 0.077104 | — |
| Q5_K_S | 40.214 | 91.374 | 0.048167 | — |
| Q5_K_M | 41.019 | 91.117 | 0.046581 | — |
| Q5_1 | 42.264 | 91.569 | 0.045468 | — |
| Q4_K_XL | 44.832 | 91.349 | 0.046932 | — |
| Q5_K_XL | 48.19 | 93.267 | 0.028981 | — |
| Q6_K | 51.309 | 92.913 | 0.02964 | — |
| Q8_0 | 59.993 | 93.915 | 0.022971 | — |

### Qwen4-35B-A3B · bartowski imatrix (b12969)（`qwen4-bartowski`）

- 协议：wiki.test.raw, 100 chunks, BF16 reference, llama.cpp b12969; base PPL 7.5358 +/- 0.12713
- 基线：BF16 准确率 —，体积 — GB
- 来源：[原始出处](https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF)

| 档位 | 体积 GB | Top-1 % | KLD | 准确率 % |
|---|---|---|---|---|
| IQ1_M | 21.8 | 68 | 0.698 | — |
| IQ2_XS | 23.59 | 76.1 | 0.396 | — |
| IQ2_S | 24.55 | 77.1 | 0.3574 | — |
| IQ2_M | 25.52 | 79.7 | 0.2832 | — |
| Q2_K | 26.32 | 79.3 | 0.284 | — |
| IQ3_XXS | 27.92 | 84.4 | 0.1705 | — |
| IQ3_XS | 28.62 | 85.2 | 0.1436 | — |
| Q3_K_S | 28.62 | 85.1 | 0.144 | — |
| Q3_K_M | 29.72 | 85.9 | 0.1291 | — |
| Q3_K_L | 30.54 | 86.8 | 0.1123 | — |
| IQ3_M | 31.46 | 87.1 | 0.1133 | — |
| Q4_0 | 32.17 | 84.5 | 0.1533 | — |
| IQ4_XS | 32.23 | 89.8 | 0.0661 | — |
| IQ4_NL | 34.75 | 90.1 | 0.0635 | — |
| Q4_1 | 35.51 | 87.3 | 0.0994 | — |
| Q4_K_S | 35.79 | 90 | 0.063 | — |
| Q4_K_M | 37.31 | 90.4 | 0.0586 | — |
| Q4_K_L | 39.03 | 90.7 | 0.0531 | — |
| Q5_K_S | 41.24 | 92 | 0.0391 | — |
| Q5_K_M | 43.15 | 92.3 | 0.0381 | — |
| Q6_K_S | 51.97 | 92.9 | 0.0329 | — |
| Q6_K | 53.34 | 93 | 0.031 | — |
| Q6_K_L | 54.9 | 92.9 | 0.0304 | — |
| Q8_0 | 60 | 93.2 | 0.0287 | — |

### Qwen3.8-27B · AtomicChat AD（`q27-ad`）

- 协议：H100, self BF16 reference, held-out technical corpus; 60x2048 tokens per corpus
- 基线：BF16 准确率 —，体积 — GB
- 来源：[原始出处](https://huggingface.co/AtomicChat/Qwen3.8-27B-GGUF)

| 档位 | 体积 GB | Top-1 % | KLD | 准确率 % |
|---|---|---|---|---|
| IQ2_XXS | 9 | 79.44 | 0.25663 | — |
| IQ2_S | 11.1 | 87.18 | 0.09832 | — |
| IQ3_XXS | 12.1 | 89.13 | 0.06972 | — |
| IQ3_S | 13.8 | 92.41 | 0.03247 | — |
| IQ4_XS | 16.5 | 95.39 | 0.01248 | — |
| Q4_K_M | 17.1 | 95.59 | 0.01126 | — |
| Q5/Q4 | 18.6 | 96.43 | 0.0073 | — |
| Q5_K_M | 20.2 | 97.34 | 0.00419 | — |
| Q6_K | 25 | 98.67 | 0.00107 | — |
| Q8_0 | 28.9 | 98.92 | 0.00064 | — |

### Qwen3.8-27B · Bartowski + SINQ（`q27-sinq`）

- 协议：Wikitext-2 full test, 64K context, 297,193 aligned targets, BF16 reference, BeeLlama.cpp v0.5.0
- 基线：BF16 准确率 —，体积 — GB
- 来源：[原始出处](https://huggingface.co/Anbeeld/Qwen3.8-27B-GGUF-Bartowski-SINQ)

| 档位 | 体积 GB | Top-1 % | KLD | 准确率 % |
|---|---|---|---|---|
| IQ2_XXS | 8.887 | 79.73 | 0.29271 | — |
| IQ2_XS | 9.094 | 81.24 | 0.2589 | — |
| IQ2_S | 9.69 | 82.54 | 0.2228 | — |
| IQ2_M | 10.528 | 84.95 | 0.18484 | — |
| Q2_K | 10.827 | 84.84 | 0.17235 | — |
| IQ3_XXS | 12.326 | 89.42 | 0.08856 | — |
| Q3_K_S | 12.746 | 90.21 | 0.0819 | — |
| Q3_K_M | 13.41 | 91.01 | 0.06987 | — |
| Q3_K_L | 14.129 | 91.88 | 0.05811 | — |
| IQ4_XS | 15.482 | 94.92 | 0.02949 | — |
| Q4_K_M | 17.44 | — | 0.0139 | — |
| Q6_K | 23.86 | — | 0.003 | — |

### Inkling-2-Mini · AtomicChat AD（`ink-ad`）

- 协议：H100, self BF16 reference, 4096-token neutral windows
- 基线：BF16 准确率 —，体积 — GB
- 来源：[原始出处](https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF)

| 档位 | 体积 GB | Top-1 % | KLD | 准确率 % |
|---|---|---|---|---|
| IQ1_S | 6.88 | 79.5 | 0.278 | — |
| IQ1_M | 7.26 | 81.1 | 0.236 | — |
| IQ2_M | 8.67 | 85.7 | 0.13 | — |
| IQ3_S | 13.34 | 94.2 | 0.0205 | — |
| IQ4_XS | 15 | 95.8 | 0.0101 | — |
| Q4_K | 16.53 | 96.3 | 0.008 | — |
| Q5_K | 19.07 | 97.1 | 0.0052 | — |
| Q6_K | 23.79 | 97.6 | 0.0037 | — |
| Q8_0 | 27.74 | 97.7 | 0.0033 | — |

### Inkling-2-Mini · QUASAR-QAT（`ink-quasar`）

- 协议：A6000, ggml BF16 reference, WikiText-2 test ctx512 (40 chunks) + 90 held-out thinking chats ctx2048
- 基线：BF16 准确率 —，体积 — GB
- 来源：[原始出处](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF)

| 档位 | 体积 GB | Top-1 % | KLD | 准确率 % |
|---|---|---|---|---|
| IQ1_S | 7.76 | 86.2 | 0.1199 | — |
| IQ1_M | 8.02 | 86.5 | 0.1102 | — |
| IQ2_XXS | 8.49 | 87.4 | 0.0938 | — |
| Q2_K | 9.14 | 89 | 0.0719 | — |
| IQ3_XXS | 11.66 | — | 0.0271 | — |
| Q3_K_M | 13.63 | — | 0.0159 | — |
| IQ4_XS | 15.68 | — | 0.0095 | — |
| Q4_K_M | 16.61 | 96.2 | 0.0079 | — |
| Q4_K_XL | 17.63 | 96.5 | 0.0071 | — |
| Q5_K_M | 19.37 | 96.9 | 0.005 | — |
| Q6_K | 21.83 | 97.4 | 0.0043 | — |
| Q8_0 | 27.82 | — | 0.0033 | — |

### Inkling-2-Mini · Unsloth UD v3.1（`ink-unsloth-ud31`）

- 协议：Mean KLD and same-top-token vs UD-Q8_K_XL reference (22.87 GB); Unsloth Dynamic 3.1
- 基线：BF16 准确率 —，体积 — GB
- 来源：[原始出处](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)

| 档位 | 体积 GB | Top-1 % | KLD | 准确率 % |
|---|---|---|---|---|
| UD-IQ1_S | 7.76 | 89.4 | 0.0911 | — |
| UD-IQ1_M | 8.02 | 90.2 | 0.0867 | — |
| UD-IQ2_XXS | 8.49 | 90.6 | 0.0726 | — |
| UD-Q2_K_XL | 9.14 | 91.6 | 0.0595 | — |
| UD-IQ3_XXS | 11.66 | 94.7 | 0.0269 | — |
| UD-Q3_K_XL | 13.63 | 96.3 | 0.0174 | — |
| UD-IQ4_XS | 15.73 | 97.7 | 0.0109 | — |
| UD-Q4_K_M | 16.61 | 97.9 | 0.0108 | — |
| UD-Q4_K_XL | 17.63 | 98 | 0.0107 | — |

### Qwen3.8-Flash-Next · Unsloth D3.1（`fn-ud31`）

- 协议：BF16 full reference; mean KLD & Top-1 recovery over 10 quants (official qwen3.8-next table, 3-dec top-1 / 6-dec KLD)
- 基线：BF16 准确率 —，体积 — GB
- 来源：[原始出处](https://www.unsloth.ai/docs/zh/mo-xing/qwen3.8-next)

| 档位 | 体积 GB | Top-1 % | KLD | 准确率 % |
|---|---|---|---|---|
| IQ1_S | 72.5 | 77.325 | 0.39607 | — |
| IQ1_M | 74.5 | 79.691 | 0.314739 | — |
| Q2_K_XL | 78.9 | 82.715 | 0.224607 | — |
| IQ3_XXS | 82 | 85.414 | 0.16512 | — |
| Q3_K_XL | 90 | 88.315 | 0.106504 | — |
| IQ4_XS | 93.7 | 89.554 | 0.08363 | — |
| Q4_K_XL | 111.3 | 92.255 | 0.046893 | — |
| Q5_K_XL | 158.3 | 93.68 | 0.030415 | — |
| Q6_K_XL | 169.2 | 94.089 | 0.027091 | — |
| Q8_0 | 188.2 | 94.122 | 0.026574 | — |

### Qwen3.8-Flash-Next · ISTA GSQ-RCO（`fn-gsq`）

- 协议：BF16 354GB reference, dev-set KLD + AIME25/GPQA-D/LiveCodeBench v6, task mean 93.12
- 基线：BF16 准确率 —，体积 — GB
- 来源：[原始出处](https://huggingface.co/pfeifferj/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)

| 档位 | 体积 GB | Top-1 % | KLD | 准确率 % |
|---|---|---|---|---|
| Q2_0 | 66.4 | — | 0.4244 | — |
| IQ2_XS | 68 | — | 0.3413 | — |
| IQ3_XXS | 75.8 | — | 0.2401 | — |
| IQ3_S | 83.6 | — | 0.1447 | — |

### DeepSeek-V4.1-Flash-1214 · Unsloth UD v3.1（`dsv41-ud31`）

- 协议：Top-1/KLD vs BF16 (lossless) over ~418K tokens / 12 domains (Wikipedia, web, code, multilingual, long-context, chat, math, code-reasoning, tool-calling); avg6 = AIME25 + HMMT Feb26 + GPQA-D + MMLU-Pro + IFEval + LCB v6(32K); acc = avg of 6 (BF16/UD-Q8_K_XL ref = 87.68)
- 基线：BF16 准确率 87.68，体积 698.8 GB
- 来源：[原始出处](https://unsloth.ai/docs/models/deepseek-v4.1-flash)

| 档位 | 体积 GB | Top-1 % | KLD | 准确率 % |
|---|---|---|---|---|
| IQ1_S | 233 | 88.51 | 0.1609 | 83.53 |
| IQ1_M | 250.4 | 91.03 | 0.1033 | 85.55 |
| IQ2_XXS | 300.5 | 92.93 | 0.0635 | 86.63 |
| Q2_K_XL | 334.8 | 94.52 | 0.0369 | 87.49 |
| IQ3_XXS | 394.7 | 95.98 | 0.02 | — |
| IQ3_S | 423.6 | 97.02 | 0.0102 | — |
| Q3_K_XL | 491.2 | 97.6 | 0.0066 | — |
| Q4_K_XL | 506.9 | 98.2 | 0.009 | — |
| Q8_K_XL | 508.4 | 98.5 | 0.0048 | 87.68 |

### DeepSeek-V4.1-Flash-1214 · GSQ-RCO（`dsv41-gsq`）

- 协议：Same avg6 protocol; claimed vs measured restoration with 95% CI and p-values (IQ1_M 98.70 claimed / 97.24 measured; IQ2_XXS 100.0 / 98.38; IQ2_XS 99.8 / 99.54)
- 基线：BF16 准确率 87.68，体积 698.8 GB
- 来源：[原始出处](https://unsloth.ai/docs/models/deepseek-v4.1-flash)

| 档位 | 体积 GB | Top-1 % | KLD | 准确率 % |
|---|---|---|---|---|
| IQ1_M | 231.3 | — | — | 81.78 |
| IQ2_XXS | 248.8 | — | — | 83.68 |
| IQ2_XS | 265.8 | — | — | 85.64 |

### Mistral 5 Nano (NemoChonk) · Magnitude 官方 GGUF（`nano-mag`）

- 协议：Forward KL and Top-1 agreement vs native MXFP4, 24,325 assistant-token positions across 34 held-out prompts (40 turns); MTP drafter + Pixtral vision
- 基线：BF16 准确率 100.0，体积 58.5 GB
- 来源：[原始出处](https://huggingface.co/magnitudedev/NemoChonk-Nano-95B-A7B-Preview-GGUF)

| 档位 | 体积 GB | Top-1 % | KLD | 准确率 % |
|---|---|---|---|---|
| MXFP4 | 58.5 | 100 | 0 | — |
| IQ3_XXS | 41 | 95.04 | 0.0318 | — |
| IQ2_XXS | 29.7 | 91.1 | 0.1061 | — |

## 6. 数据来源台账（21 组）

| 模型 | 发布方 | 数据集 | 覆盖 / 数字 | 协议 | 原始出处 | 核验镜像 | 状态 |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B | Unsloth UD v3.1 | 量化保真度曲线 | 21 quant tiers / 21 | B200 llama-bench; Top-1/KLD vs BF16 over 11 eval sets; accuracy = 300 Q GSM8K/MATH-500/CRUXEval-O/MMLU-Pro, thinking on | [原文](https://unsloth.ai/docs/models/qwen4) | 原页直读 | 已核对（文本表） |
| Qwen4-35B-A3B | ngquocvinh imatrix (b12973) | 量化保真度曲线 | 29 quant tiers / 29 | WikiText-2 valid+test, 4 chunks x 2048 tokens, llama.cpp b12973, BF16 reference | [原文](https://huggingface.co/ngquocvinh/Qwen4-35B-A3B-GGUF) | https://cdn-avatars.qwak.ai/ngquocvinh/Qwen4-35B-A3B-GGUF | 已核对（文本表） |
| Qwen4-35B-A3B | bartowski imatrix (b12969) | 量化保真度曲线 | 24 quant tiers / 24 | wiki.test.raw, 100 chunks, BF16 reference, llama.cpp b12969; base PPL 7.5358 +/- 0.12713 | [原文](https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF) | https://cdn-avatars.qwak.ai/bartowski/Qwen4-35B-A3B-GGUF/raw/main/README.md | 已核对（文本表） |
| Qwen3.8-27B | AtomicChat AD | 量化保真度曲线 | 10 quant tiers / 10 | H100, self BF16 reference, held-out technical corpus; 60x2048 tokens per corpus | [原文](https://huggingface.co/AtomicChat/Qwen3.8-27B-GGUF) | 原页直读 | 已核对（文本表） |
| Qwen3.8-27B | Bartowski + SINQ | 量化保真度曲线 | 12 quant tiers / 12 | Wikitext-2 full test, 64K context, 297,193 aligned targets, BF16 reference, BeeLlama.cpp v0.5.0 | [原文](https://huggingface.co/Anbeeld/Qwen3.8-27B-GGUF-Bartowski-SINQ) | 原页直读 | 已核对（文本表） |
| Inkling-2-Mini | AtomicChat AD | 量化保真度曲线 | 9 quant tiers / 9 | H100, self BF16 reference, 4096-token neutral windows | [原文](https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF) | 原页直读 | 已核对（文本表） |
| Inkling-2-Mini | QUASAR-QAT | 量化保真度曲线 | 12 quant tiers / 12 | A6000, ggml BF16 reference, WikiText-2 test ctx512 (40 chunks) + 90 held-out thinking chats ctx2048 | [原文](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF) | https://cdn-avatars.qwak.ai/QUASAR-QAT/Inkling-2-Mini-GGUF | 已核对（文本表） |
| Inkling-2-Mini | Unsloth UD v3.1 | 量化保真度曲线 | 9 quant tiers / 9 | Mean KLD and same-top-token vs UD-Q8_K_XL reference (22.87 GB); Unsloth Dynamic 3.1 | [原文](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF) | https://cdn-avatars.qwak.ai/unsloth/Inkling-2-Mini-GGUF | 已核对（文本表） |
| Qwen3.8-Flash-Next | Unsloth D3.1 | 量化保真度曲线 | 10 quant tiers / 10 | BF16 full reference; mean KLD & Top-1 recovery over 10 quants (official qwen3.8-next table, 3-dec top-1 / 6-dec KLD) | [原文](https://www.unsloth.ai/docs/zh/mo-xing/qwen3.8-next) | 原页直读 | 已核对（文本表） |
| Qwen3.8-Flash-Next | ISTA GSQ-RCO | 量化保真度曲线 | 4 quant tiers / 4 | BF16 354GB reference, dev-set KLD + AIME25/GPQA-D/LiveCodeBench v6, task mean 93.12 | [原文](https://huggingface.co/pfeifferj/Qwen3.8-Flash-Next-GSQ-RCO-GGUF) | 原页直读 | 已核对（文本表） |
| DeepSeek-V4.1-Flash-1214 | Unsloth UD v3.1 | 量化保真度曲线 | 9 quant tiers / 9 | Top-1/KLD vs BF16 (lossless) over ~418K tokens / 12 domains (Wikipedia, web, code, multilingual, long-context, chat, math, code-reasoning, tool-calling); avg6 = AIME25 + HMMT Feb26 + GPQA-D + MMLU-Pro + IFEval + LCB v6(32K); acc = avg of 6 (BF16/UD-Q8_K_XL ref = 87.68) | [原文](https://unsloth.ai/docs/models/deepseek-v4.1-flash) | 原页直读 | 已核对（文本表） |
| DeepSeek-V4.1-Flash-1214 | GSQ-RCO | 量化保真度曲线 | 3 quant tiers / 3 | Same avg6 protocol; claimed vs measured restoration with 95% CI and p-values (IQ1_M 98.70 claimed / 97.24 measured; IQ2_XXS 100.0 / 98.38; IQ2_XS 99.8 / 99.54) | [原文](https://unsloth.ai/docs/models/deepseek-v4.1-flash) | 原页直读 | 已核对（文本表） |
| Qwen3.8-27B | ISTA-DASLab | 同测试绝对分数矩阵 | 8 variants x 7 tests / 56 | 发布方自评：3 项推理基准 AIME25 / GPQA-Diamond / LiveCodeBench v6，加 Wikitext2/C4/FineWeb-Edu PPL 与 5 项 zero-shot 均分。基线为同卡 BF16（53.8GB）。UD 三档为 ISTA 同协议复测对照。 | [原文](https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF) | https://unsloth.ai/docs/models/qwen3.8.md | 已核对（发布方文本表） |
| Qwen3.8-Flash-Next | ISTA-DASLab | 同测试绝对分数矩阵 | 5 variants x 5 tests / 24 | 同 27B 面板：AIME25 / GPQA-Diamond / LiveCodeBench v6 + 三项任务均值 + 5 项 zero-shot 均分。基线 BF16（354GB，含 n-gram 分片）。xhigh 推理强度。 | [原文](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF) | 原页直读 | 已核对（发布方文本表） |
| Qwen4-35B-A3B | Unsloth | 同测试绝对分数矩阵 | 22 variants x 4 tests / 66 | 三类测试同协议（A100/B200, thinking on）：① 4-Bench 准确率 = GSM8K+MATH-500+CRUXEval-O+MMLU-Pro 汇总 300题×4采样，BF16=95.3；② BFCL v3 AST 工具调用 200题×2；③ 视觉 ChartQA/DocVQA/TextVQA 各100题。后两项参考为 UD-Q8_K_XL。 | [原文](https://unsloth.ai/docs/models/qwen4) | 原页直读 | 已核对（发布方文本表） |
| Qwen4-35B-A3B | ISTA-DASLab | 同测试绝对分数矩阵 | 5 variants x 4 tests / 20 | 发布方自评：AIME25（10 次）/ GPQA-Diamond（3 次）/ LiveCodeBench v6（3 次）+ 三项任务均值，reasoning effort xhigh；基线为同卡 BF16（95.33 / 88.72 / 70.86，任务均值 84.97）。体积列取 llama.cpp -ngl 99 的 On GPU 权重，不含系统内存中的 1.02GB token embedding 与 40.96GB n-gram 表；GGUF 模型文件另大 1.51GB。 | [原文](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF) | https://github.com/IST-DASLab/GSQ-RCO-eval | 已核对（发布方文本表） |
| 四大模型原权重 | Qwen 官方 | 同测试绝对分数矩阵 | 4 variants x 12 tests / 48 | 四个模型的 BF16 原权重，同一套 agentic / 通用基准（Qwen 官方发布，Unsloth 整理）。这是「原模型参照」面板，回答「哪个模型在哪个测试上有优势」。 | [原文](https://unsloth.ai/docs/models/qwen4) | 原页直读 | 已核对（发布方文本表） |
| Inkling-2-Mini | QUASAR-QAT | 同测试绝对分数矩阵 | 8 variants x 6 tests / 48 | 6 项通用基准：GSM8K / MMLU-Pro / IFEval / HumanEval+ / MBPP+ / GPQA-Diamond。参考为 Q8_0（27.82GB），非 BF16。 | [原文](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF) | 原页直读 | 已核对（发布方文本表） |
| Inkling-2-Mini | ShinMegamiBoson | 同测试绝对分数矩阵 | 7 variants x 2 tests / 14 | 同一 harness：GSM8K test[:200] 与 HumanEval 164 题，贪心，reasoning off（unmodified）与 thinking 上限 960 两档；基线为 BF16 教师 18.89GB。本表取 unmodified 列，与自身基线同口径。 | [原文](https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB) | 原页直读 | 已核对（发布方文本表） |
| Qwen3.8-27B | KarLexAI | 同测试绝对分数矩阵 | 6 variants x 3 tests / 18 | 同一 harness：AIME 2025+2026 合并集 / IFEval / MATH-500，thinking on。KLX 五档 + BF16（约54GB）。同表附与 Unsloth/ISTA 同尺寸文件的配对差值（±1 SE）。 | [原文](https://huggingface.co/KarLexAI/Qwen3.8-27B-GGUF) | 原页直读 | 已核对（发布方文本表） |
| Qwen3.8-27B | @superalesha | 同测试绝对分数矩阵 | 11 variants x 2 tests / 13 | 300 冻结任务通过率（maximum thinking, 配对 BF16）+ 独立 240 任务 agentic 阶梯（满分720，噪声底约3分）。 | [原文](https://vramcalculator.com/qwen-3-8-27b-quantization) | 原页直读 | 已核对（发布方文本表） |

**统计**：21 组数据源 · 459 个可核对数值 · 6 项缺口。

## 7. 缺口说明（6 项）

### Qwen3.8-27B · Unsloth UD3.1 逐档 KLD / Top-1 完整表

- 状态：未补齐（官方仅图片）
- 原因：官方页面只把曲线作为图片发布，没有可引用的逐档文本数字；仅有零散锚点（UD-IQ1_S 6.2GB 约 72% top-1、UD-Q2_K_XL 9.83GB 比次优高约 8%）。本项目不从事图片反读数字，避免引入不可复现的误差。
- 出处：https://unsloth.ai/docs/models/qwen3.8
- 替代：同模型已有 bartowski imatrix（wiki.test.raw / 100 chunks）24 档文本表作为可复现替代，见台账条目 q27-bartowski。

### Qwen3.8-Flash-Next · GSQ-RCO IQ3_S 的 zero-shot 5 项均分

- 状态：未发布（官方 n/a）
- 原因：ISTA 官方结果表对 IQ3_S 明确写为 n/a，未发布该数值，不是遗漏。
- 出处：https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF

### Qwen4-35B-A3B · Unsloth 部分档位的 BFCL / 视觉分数

- 状态：未测（官方表未覆盖）
- 原因：Unsloth 官方 BFCL 表只覆盖 14 个档位，视觉表只覆盖 8 个档位；BF16 未给工具调用与视觉分。空缺是官方未测，不是抓取失败。
- 出处：https://unsloth.ai/docs/models/qwen4

### Qwen3.8-27B · 300 任务 + Agentic 阶梯面板的若干空格

- 状态：未测（作者未发布）
- 原因：作者自测面板中三档未跑 300 任务集合，BF16 与部分档位未跑 agentic 阶梯；原仓库未发布这些数字。
- 出处：https://vramcalculator.com/qwen-3-8-27b-quantization

### Qwen3.8-Flash-Next · 社区 AWQ / GPTQ 的 KLD / Top-1 / 基准分

- 状态：未发布（公开渠道为零）
- 原因：yobo2u、wtdcode、leoncca 三个 selective-AWQ 仓库给出详尽量化配方，但未发布任何保真度或任务分数；FitMyLLM 的百分比是估算，不是实测，因此不入库。
- 出处：https://huggingface.co/yobo2u/Qwen3.8-Flash-Next-AWQ

### 全部四模型 · 量化档位的下游任务基准分（Q4 档 GPQA / Terminal-Bench / DeepSWE 等）

- 状态：结构性缺口
- 原因：除 ISTA GSQ-RCO 与 Unsloth Qwen4 4-Bench / BFCL / 视觉外，发布方普遍只发 BF16 原模型分数。跨模型补齐会混用不同 harness，违反本仓库「一条曲线一个协议」原则。
- 出处：https://unsloth.ai/docs/models/qwen3.8

## 8. 复核与修正记录

> 复核方法：逐组访问发布方原始页面（HuggingFace 模型卡直连 / qwak 只读镜像 / Unsloth 官方文档），把本地 JSON 的每个数值与原文表格逐项比对。KLD 按数值容差匹配，top-1 与任务分按原文精度核对。

共复核 19 组：16 组完全一致、1 组修正末位精度、1 组重建错误数据、1 组无法独立核实。

### 已修正 / 重建（在线站点必须采用修正后的值）

- **fn-ud31** Flash-Next · Unsloth D3.1 保真度：原为「Top-1 截断 2 位（77.33）、KLD 截断 5 位」；现为「官方 3 位 Top-1（77.325）与 6 位 KLD（0.396070），10 档全部改为官方精确值」。影响：仅用于质量曲线，不参与估算分；已重跑生成器 · [出处](https://www.unsloth.ai/docs/zh/mo-xing/qwen3.8-next)
- **ink-lamq** Inkling · LookAtMyQuant 面板：原为「6 行含 3 行 Unsloth UD 对比，基线 73.5/40.2，全部数值在官方原文中不存在」；现为「按官方 unmodified 列重建为 7 行 LAMQ 自研档，基线 94.0/89.6；移除无出处的 UD 对比行」。影响：影响 GSM8K/HumanEval 面板与相关文案；已重跑全部生成器；不影响四模型综合估算 · [出处](https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB)

### 未能独立核实（引用需谨慎）

- **q27-superalesha** 27B · superalesha 300 任务 + Agentic：站点有 Cloudflare 人机验证，直连与只读镜像均无法取得原文；数值保留但在台账标注「未能独立核实」，引用需谨慎 · [出处](https://vramcalculator.com/qwen-3-8-27b-quantization)

### 完全一致（16 组）

- `qwen4-ud31` Qwen4 · Unsloth UD v3.1（21 值）— KLD / Top-1 / Accuracy 三列逐档与官方表一致 · [出处](https://unsloth.ai/docs/models/qwen4)
- `qwen4-ngquocvinh` Qwen4 · ngquocvinh imatrix（29 值）— 29 档 KLD/Top-1 全部匹配 · [出处](https://huggingface.co/ngquocvinh/Qwen4-35B-A3B-GGUF)
- `qwen4-bartowski` Qwen4 · bartowski imatrix（24 值）— 24 档 KLD/Top-1 全部匹配 · [出处](https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF)
- `q27-ad` Qwen3.8-27B · AtomicChat AD（10 值）— 10 档 KLD/Top-1 全部匹配 · [出处](https://huggingface.co/AtomicChat/Qwen3.8-27B-GGUF)
- `q27-sinq` Qwen3.8-27B · SINQ（12 值）— 12 档 KLD/Top-1 全部匹配 · [出处](https://huggingface.co/Anbeeld/Qwen3.8-27B-GGUF-Bartowski-SINQ)
- `ink-ad` Inkling · AtomicChat AD（9 值）— 9 档全部匹配 · [出处](https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF)
- `ink-quasar` Inkling · QUASAR QAT（12 值）— 12 档 KLD/Top-1 全部匹配 · [出处](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF)
- `ink-unsloth-ud31` Inkling · Unsloth UD v3.1（9 值）— 9 档全部匹配 · [出处](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF)
- `qwen4-official` Qwen 官方四模型 12 项基准（48 值）— 4 模型 × 12 项共 48 个分数全部与官方表一致 · [出处](https://unsloth.ai/docs/models/qwen4)
- `q27-gsq` 27B · ISTA GSQ-RCO 面板（56 值）— 8 档 × 7 项全部匹配 · [出处](https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF)
- `flash-gsq` Flash-Next · ISTA GSQ-RCO 面板（24 值）— 5 档 × 5 项全部匹配，IQ3_S 的 zs 空缺对应官方 n/a · [出处](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)
- `ink-quasar-panel` Inkling · QUASAR 六项面板（48 值）— 8 档 × 6 项全部匹配 · [出处](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF)
- `q27-klx` 27B · KLX 面板（18 值）— 6 档 × 3 项全部匹配 · [出处](https://huggingface.co/KarLexAI/Qwen3.8-27B-GGUF)
- `panel-qwen4-ud` Qwen4 · Unsloth 4-Bench/BFCL/视觉（66 值）— 22 档 × 3 类全部匹配 · [出处](https://unsloth.ai/docs/models/qwen4)
- `fn-gsq-fidelity` Flash-Next · ISTA GSQ-RCO 保真度（4 值）— 4 档 KLD/任务均分全部匹配 · [出处](https://huggingface.co/pfeifferj/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)
- `qwen4-gsq-rco` Qwen4 · ISTA GSQ-RCO GGUF（25 值）— 5 行 × 4 项任务分 + Recovery 共 25 个数值与官方 Results 表逐格一致；体积取 On GPU 列，n-gram 表单列。 · [出处](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF)

## 9. 在线站点数据同步清单

> 经比对 `https://models.specul.com/benchmark/`，在线站点与仓库相差一个版本（更正前的旧数据）。按以下清单修改即可与本项目一致。

### 9.1 删除 3 个错误档

在线 `bwData.tiers` 中 `panel === "ink-lamq"` 的以下三行须整行删除（仓库已无这些档，且官方模型卡无此对比表）：

- `UD-IQ1_S` (7.76 GB, fidelity 77.57)
- `UD-Q2_K_XL` (9.14 GB, fidelity 81.72)
- `UD-IQ3_XXS` (11.66 GB, fidelity 101.95)

### 9.2 修正 2 个档的值

| 档位 | 字段 | 在线旧值 | 应改为（仓库权威值） |
|---|---|---|---|
| LAMQ 5.4GB | fidelity | 91.1 | **91.84** |
| LAMQ 5.4GB | detail | {gsm:91.2, he:91} | **{gsm:98.4, he:85.7}** |
| LAMQ 8.9GB | gb | 8.87 | **8.85** |
| LAMQ 8.9GB | fidelity | 94.16 | **97.8** |
| LAMQ 8.9GB | detail | {gsm:100.7, he:88.1} | **{gsm:101.1, he:94.6}** |

### 9.3 补齐 10 个在线缺失档

直接用下方 9.5 的完整 `tiers` 数组替换在线 `bwData.tiers`，即可一次完成删除、修正与补齐。

### 9.4 同步来源台账与文案

- 「来源台账」须包含第 8 节的「逐项复核」章节与修正前后对比；数值统计改为 **459**。
- Inkling LAMQ 面板文案须改为「官方 unmodified 列、基线 94.0/89.6」，删除原「Unsloth UD 对比」表述。
- Flash-Next D3.1 保真度须用官方精确值（Top-1 三位、KLD 六位）。

### 9.5 可直接替换的完整 tiers 数组（仓库权威值）

```json
[
  {
    "model": "Qwen4-35B-A3B",
    "q": "UD-IQ1_S",
    "gb": 9.8,
    "fidelity": 94.02,
    "detail": {
      "acc": 94.0
    },
    "provider": "Unsloth Dynamic v3.1",
    "panel": "qwen4-ud",
    "primary": true,
    "testNote": "11 评测集汇总准确率（4-Bench），相对 BF16；该面板 BFCL 无 BF16 基线、Top-1 是 token 指标，均未纳入"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "UD-IQ1_M",
    "gb": 10.8,
    "fidelity": 98.01,
    "detail": {
      "acc": 98.0
    },
    "provider": "Unsloth Dynamic v3.1",
    "panel": "qwen4-ud",
    "primary": true,
    "testNote": "11 评测集汇总准确率（4-Bench），相对 BF16；该面板 BFCL 无 BF16 基线、Top-1 是 token 指标，均未纳入"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "UD-IQ2_XXS",
    "gb": 11.9,
    "fidelity": 98.22,
    "detail": {
      "acc": 98.2
    },
    "provider": "Unsloth Dynamic v3.1",
    "panel": "qwen4-ud",
    "primary": true,
    "testNote": "11 评测集汇总准确率（4-Bench），相对 BF16；该面板 BFCL 无 BF16 基线、Top-1 是 token 指标，均未纳入"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "UD-IQ2_XS",
    "gb": 13.0,
    "fidelity": 98.43,
    "detail": {
      "acc": 98.4
    },
    "provider": "Unsloth Dynamic v3.1",
    "panel": "qwen4-ud",
    "primary": true,
    "testNote": "11 评测集汇总准确率（4-Bench），相对 BF16；该面板 BFCL 无 BF16 基线、Top-1 是 token 指标，均未纳入"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "UD-IQ2_S",
    "gb": 14.0,
    "fidelity": 99.37,
    "detail": {
      "acc": 99.4
    },
    "provider": "Unsloth Dynamic v3.1",
    "panel": "qwen4-ud",
    "primary": true,
    "testNote": "11 评测集汇总准确率（4-Bench），相对 BF16；该面板 BFCL 无 BF16 基线、Top-1 是 token 指标，均未纳入"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "UD-IQ2_M",
    "gb": 15.1,
    "fidelity": 98.95,
    "detail": {
      "acc": 99.0
    },
    "provider": "Unsloth Dynamic v3.1",
    "panel": "qwen4-ud",
    "primary": true,
    "testNote": "11 评测集汇总准确率（4-Bench），相对 BF16；该面板 BFCL 无 BF16 基线、Top-1 是 token 指标，均未纳入"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "UD-Q2_K_XL",
    "gb": 16.2,
    "fidelity": 99.48,
    "detail": {
      "acc": 99.5
    },
    "provider": "Unsloth Dynamic v3.1",
    "panel": "qwen4-ud",
    "primary": true,
    "testNote": "11 评测集汇总准确率（4-Bench），相对 BF16；该面板 BFCL 无 BF16 基线、Top-1 是 token 指标，均未纳入"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "UD-IQ3_XXS",
    "gb": 17.2,
    "fidelity": 99.48,
    "detail": {
      "acc": 99.5
    },
    "provider": "Unsloth Dynamic v3.1",
    "panel": "qwen4-ud",
    "primary": true,
    "testNote": "11 评测集汇总准确率（4-Bench），相对 BF16；该面板 BFCL 无 BF16 基线、Top-1 是 token 指标，均未纳入"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "UD-IQ3_S",
    "gb": 18.3,
    "fidelity": 99.37,
    "detail": {
      "acc": 99.4
    },
    "provider": "Unsloth Dynamic v3.1",
    "panel": "qwen4-ud",
    "primary": true,
    "testNote": "11 评测集汇总准确率（4-Bench），相对 BF16；该面板 BFCL 无 BF16 基线、Top-1 是 token 指标，均未纳入"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "UD-Q3_K_XL",
    "gb": 19.4,
    "fidelity": 98.64,
    "detail": {
      "acc": 98.6
    },
    "provider": "Unsloth Dynamic v3.1",
    "panel": "qwen4-ud",
    "primary": true,
    "testNote": "11 评测集汇总准确率（4-Bench），相对 BF16；该面板 BFCL 无 BF16 基线、Top-1 是 token 指标，均未纳入"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "UD-IQ4_XS",
    "gb": 20.5,
    "fidelity": 99.9,
    "detail": {
      "acc": 99.9
    },
    "provider": "Unsloth Dynamic v3.1",
    "panel": "qwen4-ud",
    "primary": true,
    "testNote": "11 评测集汇总准确率（4-Bench），相对 BF16；该面板 BFCL 无 BF16 基线、Top-1 是 token 指标，均未纳入"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "UD-IQ4_NL",
    "gb": 21.6,
    "fidelity": 99.69,
    "detail": {
      "acc": 99.7
    },
    "provider": "Unsloth Dynamic v3.1",
    "panel": "qwen4-ud",
    "primary": true,
    "testNote": "11 评测集汇总准确率（4-Bench），相对 BF16；该面板 BFCL 无 BF16 基线、Top-1 是 token 指标，均未纳入"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "UD-Q4_K_S",
    "gb": 22.7,
    "fidelity": 99.16,
    "detail": {
      "acc": 99.2
    },
    "provider": "Unsloth Dynamic v3.1",
    "panel": "qwen4-ud",
    "primary": true,
    "testNote": "11 评测集汇总准确率（4-Bench），相对 BF16；该面板 BFCL 无 BF16 基线、Top-1 是 token 指标，均未纳入"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "UD-Q4_K_M",
    "gb": 23.7,
    "fidelity": 99.06,
    "detail": {
      "acc": 99.1
    },
    "provider": "Unsloth Dynamic v3.1",
    "panel": "qwen4-ud",
    "primary": true,
    "testNote": "11 评测集汇总准确率（4-Bench），相对 BF16；该面板 BFCL 无 BF16 基线、Top-1 是 token 指标，均未纳入"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "UD-Q4_K_XL",
    "gb": 24.7,
    "fidelity": 99.69,
    "detail": {
      "acc": 99.7
    },
    "provider": "Unsloth Dynamic v3.1",
    "panel": "qwen4-ud",
    "primary": true,
    "testNote": "11 评测集汇总准确率（4-Bench），相对 BF16；该面板 BFCL 无 BF16 基线、Top-1 是 token 指标，均未纳入"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "UD-Q5_K_S",
    "gb": 25.9,
    "fidelity": 100.0,
    "detail": {
      "acc": 100.0
    },
    "provider": "Unsloth Dynamic v3.1",
    "panel": "qwen4-ud",
    "primary": true,
    "testNote": "11 评测集汇总准确率（4-Bench），相对 BF16；该面板 BFCL 无 BF16 基线、Top-1 是 token 指标，均未纳入"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "UD-Q5_K_M",
    "gb": 27.0,
    "fidelity": 99.9,
    "detail": {
      "acc": 99.9
    },
    "provider": "Unsloth Dynamic v3.1",
    "panel": "qwen4-ud",
    "primary": true,
    "testNote": "11 评测集汇总准确率（4-Bench），相对 BF16；该面板 BFCL 无 BF16 基线、Top-1 是 token 指标，均未纳入"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "UD-Q5_K_XL",
    "gb": 27.8,
    "fidelity": 99.69,
    "detail": {
      "acc": 99.7
    },
    "provider": "Unsloth Dynamic v3.1",
    "panel": "qwen4-ud",
    "primary": true,
    "testNote": "11 评测集汇总准确率（4-Bench），相对 BF16；该面板 BFCL 无 BF16 基线、Top-1 是 token 指标，均未纳入"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "UD-Q6_K",
    "gb": 29.2,
    "fidelity": 100.0,
    "detail": {
      "acc": 100.0
    },
    "provider": "Unsloth Dynamic v3.1",
    "panel": "qwen4-ud",
    "primary": true,
    "testNote": "11 评测集汇总准确率（4-Bench），相对 BF16；该面板 BFCL 无 BF16 基线、Top-1 是 token 指标，均未纳入"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "UD-Q6_K_XL",
    "gb": 30.5,
    "fidelity": 99.58,
    "detail": {
      "acc": 99.6
    },
    "provider": "Unsloth Dynamic v3.1",
    "panel": "qwen4-ud",
    "primary": true,
    "testNote": "11 评测集汇总准确率（4-Bench），相对 BF16；该面板 BFCL 无 BF16 基线、Top-1 是 token 指标，均未纳入"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "UD-Q8_K_XL",
    "gb": 40.5,
    "fidelity": 99.48,
    "detail": {
      "acc": 99.5
    },
    "provider": "Unsloth Dynamic v3.1",
    "panel": "qwen4-ud",
    "primary": true,
    "testNote": "11 评测集汇总准确率（4-Bench），相对 BF16；该面板 BFCL 无 BF16 基线、Top-1 是 token 指标，均未纳入"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "GSQ-RCO IQ2_S",
    "gb": 11.88,
    "fidelity": 96.78,
    "detail": {
      "aime25": 96.9,
      "gpqa": 97.0,
      "lcb": 96.5,
      "taskavg": 96.8
    },
    "provider": "ISTA-DASLab GSQ-RCO",
    "panel": "qwen4-gsq",
    "primary": true,
    "testNote": "AIME25 / GPQA-D / LCB v6 / 三项任务均值，相对 BF16；体积为 On GPU 权重，n-gram 表 40.96GB 常驻系统内存，不是下载体积"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "GSQ-RCO Q2_K_XL",
    "gb": 12.96,
    "fidelity": 97.73,
    "detail": {
      "aime25": 97.2,
      "gpqa": 98.7,
      "lcb": 97.3,
      "taskavg": 97.7
    },
    "provider": "ISTA-DASLab GSQ-RCO",
    "panel": "qwen4-gsq",
    "primary": true,
    "testNote": "AIME25 / GPQA-D / LCB v6 / 三项任务均值，相对 BF16；体积为 On GPU 权重，n-gram 表 40.96GB 常驻系统内存，不是下载体积"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "GSQ-RCO IQ3_XXS",
    "gb": 14.03,
    "fidelity": 99.6,
    "detail": {
      "aime25": 99.7,
      "gpqa": 98.7,
      "lcb": 100.5,
      "taskavg": 99.6
    },
    "provider": "ISTA-DASLab GSQ-RCO",
    "panel": "qwen4-gsq",
    "primary": true,
    "testNote": "AIME25 / GPQA-D / LCB v6 / 三项任务均值，相对 BF16；体积为 On GPU 权重，n-gram 表 40.96GB 常驻系统内存，不是下载体积"
  },
  {
    "model": "Qwen4-35B-A3B",
    "q": "GSQ-RCO IQ3_S",
    "gb": 15.11,
    "fidelity": 99.27,
    "detail": {
      "aime25": 99.0,
      "gpqa": 97.2,
      "lcb": 101.9,
      "taskavg": 99.1
    },
    "provider": "ISTA-DASLab GSQ-RCO",
    "panel": "qwen4-gsq",
    "primary": true,
    "testNote": "AIME25 / GPQA-D / LCB v6 / 三项任务均值，相对 BF16；体积为 On GPU 权重，n-gram 表 40.96GB 常驻系统内存，不是下载体积"
  },
  {
    "model": "Qwen3.8-27B",
    "q": "GSQ IQ2_XS",
    "gb": 8.4,
    "fidelity": 91.42,
    "detail": {
      "aime25": 96.7,
      "gpqa": 94.4,
      "lcb": 89.3,
      "wiki2": 91.7,
      "c4": 88.2,
      "fwe": 88.6
    },
    "provider": "ISTA-DASLab GSQ-RCO",
    "panel": "q27-gsq",
    "primary": true,
    "testNote": "AIME25/GPQA-D/LCB v6 + Wikitext2/C4/FineWeb PPL，相对 BF16；同场含 UD 复测"
  },
  {
    "model": "Qwen3.8-27B",
    "q": "GSQ IQ2_S",
    "gb": 9.3,
    "fidelity": 95.35,
    "detail": {
      "aime25": 100.0,
      "gpqa": 96.1,
      "lcb": 96.0,
      "wiki2": 95.4,
      "c4": 92.3,
      "fwe": 92.5
    },
    "provider": "ISTA-DASLab GSQ-RCO",
    "panel": "q27-gsq",
    "primary": true,
    "testNote": "AIME25/GPQA-D/LCB v6 + Wikitext2/C4/FineWeb PPL，相对 BF16；同场含 UD 复测"
  },
  {
    "model": "Qwen3.8-27B",
    "q": "GSQ IQ3_XXS",
    "gb": 10.1,
    "fidelity": 97.41,
    "detail": {
      "aime25": 100.0,
      "gpqa": 98.9,
      "lcb": 98.7,
      "wiki2": 97.9,
      "c4": 94.4,
      "fwe": 94.8
    },
    "provider": "ISTA-DASLab GSQ-RCO",
    "panel": "q27-gsq",
    "primary": true,
    "testNote": "AIME25/GPQA-D/LCB v6 + Wikitext2/C4/FineWeb PPL，相对 BF16；同场含 UD 复测"
  },
  {
    "model": "Qwen3.8-27B",
    "q": "GSQ IQ3_S",
    "gb": 11.8,
    "fidelity": 99.01,
    "detail": {
      "aime25": 100.0,
      "gpqa": 99.4,
      "lcb": 100.0,
      "wiki2": 99.7,
      "c4": 97.4,
      "fwe": 97.6
    },
    "provider": "ISTA-DASLab GSQ-RCO",
    "panel": "q27-gsq",
    "primary": true,
    "testNote": "AIME25/GPQA-D/LCB v6 + Wikitext2/C4/FineWeb PPL，相对 BF16；同场含 UD 复测"
  },
  {
    "model": "Qwen3.8-27B",
    "q": "UD-IQ2_S",
    "gb": 8.4,
    "fidelity": 87.08,
    "detail": {
      "aime25": 86.7,
      "gpqa": 84.8,
      "lcb": 84.0,
      "wiki2": 87.9,
      "c4": 89.6,
      "fwe": 89.6
    },
    "provider": "Unsloth Dynamic v3.1（ISTA 同协议复测）",
    "panel": "q27-gsq-ud",
    "primary": true,
    "testNote": "ISTA 用同协议复测的 UD 档，相对 BF16；官方逐档表为图片，此为第三方复测"
  },
  {
    "model": "Qwen3.8-27B",
    "q": "UD-Q2_K_XL",
    "gb": 9.8,
    "fidelity": 95.52,
    "detail": {
      "aime25": 100.0,
      "gpqa": 96.6,
      "lcb": 96.0,
      "wiki2": 93.5,
      "c4": 93.5,
      "fwe": 93.7
    },
    "provider": "Unsloth Dynamic v3.1（ISTA 同协议复测）",
    "panel": "q27-gsq-ud",
    "primary": true,
    "testNote": "ISTA 用同协议复测的 UD 档，相对 BF16；官方逐档表为图片，此为第三方复测"
  },
  {
    "model": "Qwen3.8-27B",
    "q": "UD-IQ3_S",
    "gb": 12.0,
    "fidelity": 98.03,
    "detail": {
      "aime25": 96.7,
      "gpqa": 100.0,
      "lcb": 98.0,
      "wiki2": 98.5,
      "c4": 97.4,
      "fwe": 97.6
    },
    "provider": "Unsloth Dynamic v3.1（ISTA 同协议复测）",
    "panel": "q27-gsq-ud",
    "primary": true,
    "testNote": "ISTA 用同协议复测的 UD 档，相对 BF16；官方逐档表为图片，此为第三方复测"
  },
  {
    "model": "Qwen3.8-27B",
    "q": "KLX IQ1_S",
    "gb": 6.19,
    "fidelity": 64.49,
    "detail": {
      "aime": 56.0,
      "ifeval": 54.1,
      "math": 88.5
    },
    "provider": "KarLexAI KLX（个人仓库）",
    "panel": "q27-klx",
    "primary": false,
    "testNote": "AIME / IFEval / MATH 三项，相对 BF16；个人仓库，样本窄"
  },
  {
    "model": "Qwen3.8-27B",
    "q": "KLX IQ2_XXS",
    "gb": 7.21,
    "fidelity": 93.2,
    "detail": {
      "aime": 86.1,
      "ifeval": 94.8,
      "math": 99.2
    },
    "provider": "KarLexAI KLX（个人仓库）",
    "panel": "q27-klx",
    "primary": false,
    "testNote": "AIME / IFEval / MATH 三项，相对 BF16；个人仓库，样本窄"
  },
  {
    "model": "Qwen3.8-27B",
    "q": "KLX IQ2_XS",
    "gb": 8.0,
    "fidelity": 97.23,
    "detail": {
      "aime": 93.1,
      "ifeval": 100.1,
      "math": 98.6
    },
    "provider": "KarLexAI KLX（个人仓库）",
    "panel": "q27-klx",
    "primary": false,
    "testNote": "AIME / IFEval / MATH 三项，相对 BF16；个人仓库，样本窄"
  },
  {
    "model": "Qwen3.8-27B",
    "q": "KLX IQ3_XXS",
    "gb": 10.93,
    "fidelity": 99.62,
    "detail": {
      "aime": 98.1,
      "ifeval": 101.0,
      "math": 99.8
    },
    "provider": "KarLexAI KLX（个人仓库）",
    "panel": "q27-klx",
    "primary": false,
    "testNote": "AIME / IFEval / MATH 三项，相对 BF16；个人仓库，样本窄"
  },
  {
    "model": "Qwen3.8-27B",
    "q": "KLX IQ4_XS",
    "gb": 14.25,
    "fidelity": 99.91,
    "detail": {
      "aime": 99.2,
      "ifeval": 101.0,
      "math": 99.6
    },
    "provider": "KarLexAI KLX（个人仓库）",
    "panel": "q27-klx",
    "primary": false,
    "testNote": "AIME / IFEval / MATH 三项，相对 BF16；个人仓库，样本窄"
  },
  {
    "model": "Qwen3.8-27B",
    "q": "UD-IQ1_M",
    "gb": 6.7,
    "fidelity": 53.55,
    "detail": {
      "pass": 53.5
    },
    "provider": "superalesha（300任务+Agentic，个人评测）",
    "panel": "q27-superalesha",
    "primary": false,
    "testNote": "仅 pass@1 单项可用（agent 项 BF16 基线缺失），单指标有噪声、可能 >100%，参考为主"
  },
  {
    "model": "Qwen3.8-27B",
    "q": "UD-Q2_K_XL",
    "gb": 9.8,
    "fidelity": 98.88,
    "detail": {
      "pass": 98.9
    },
    "provider": "superalesha（300任务+Agentic，个人评测）",
    "panel": "q27-superalesha",
    "primary": false,
    "testNote": "仅 pass@1 单项可用（agent 项 BF16 基线缺失），单指标有噪声、可能 >100%，参考为主"
  },
  {
    "model": "Qwen3.8-27B",
    "q": "UD-Q3_K_XL",
    "gb": 13.1,
    "fidelity": 99.5,
    "detail": {
      "pass": 99.5
    },
    "provider": "superalesha（300任务+Agentic，个人评测）",
    "panel": "q27-superalesha",
    "primary": false,
    "testNote": "仅 pass@1 单项可用（agent 项 BF16 基线缺失），单指标有噪声、可能 >100%，参考为主"
  },
  {
    "model": "Qwen3.8-27B",
    "q": "UD-Q4_K_XL",
    "gb": 17.6,
    "fidelity": 99.13,
    "detail": {
      "pass": 99.1
    },
    "provider": "superalesha（300任务+Agentic，个人评测）",
    "panel": "q27-superalesha",
    "primary": false,
    "testNote": "仅 pass@1 单项可用（agent 项 BF16 基线缺失），单指标有噪声、可能 >100%，参考为主"
  },
  {
    "model": "Qwen3.8-27B",
    "q": "UD-Q6_K_M",
    "gb": 23.1,
    "fidelity": 100.62,
    "detail": {
      "pass": 100.6
    },
    "provider": "superalesha（300任务+Agentic，个人评测）",
    "panel": "q27-superalesha",
    "primary": false,
    "testNote": "仅 pass@1 单项可用（agent 项 BF16 基线缺失），单指标有噪声、可能 >100%，参考为主"
  },
  {
    "model": "Qwen3.8-27B",
    "q": "FP8",
    "gb": 30.9,
    "fidelity": 101.25,
    "detail": {
      "pass": 101.2
    },
    "provider": "superalesha（300任务+Agentic，个人评测）",
    "panel": "q27-superalesha",
    "primary": false,
    "testNote": "仅 pass@1 单项可用（agent 项 BF16 基线缺失），单指标有噪声、可能 >100%，参考为主"
  },
  {
    "model": "Qwen3.8-Flash-Next",
    "q": "GSQ Q2_0",
    "gb": 66.4,
    "fidelity": 95.58,
    "detail": {
      "aime25": 96.7,
      "gpqa": 97.2,
      "lcb": 92.8,
      "taskavg": 95.7
    },
    "provider": "ISTA-DASLab GSQ-RCO",
    "panel": "flash-gsq",
    "primary": true,
    "testNote": "AIME25/GPQA-D/LCB v6 + 任务均分，相对 BF16"
  },
  {
    "model": "Qwen3.8-Flash-Next",
    "q": "GSQ IQ2_XS",
    "gb": 68.0,
    "fidelity": 95.72,
    "detail": {
      "aime25": 96.7,
      "gpqa": 95.1,
      "lcb": 95.4,
      "taskavg": 95.7
    },
    "provider": "ISTA-DASLab GSQ-RCO",
    "panel": "flash-gsq",
    "primary": true,
    "testNote": "AIME25/GPQA-D/LCB v6 + 任务均分，相对 BF16"
  },
  {
    "model": "Qwen3.8-Flash-Next",
    "q": "GSQ IQ3_XXS",
    "gb": 75.8,
    "fidelity": 99.39,
    "detail": {
      "aime25": 100.0,
      "gpqa": 99.4,
      "lcb": 98.7,
      "taskavg": 99.4
    },
    "provider": "ISTA-DASLab GSQ-RCO",
    "panel": "flash-gsq",
    "primary": true,
    "testNote": "AIME25/GPQA-D/LCB v6 + 任务均分，相对 BF16"
  },
  {
    "model": "Qwen3.8-Flash-Next",
    "q": "GSQ IQ3_S",
    "gb": 83.6,
    "fidelity": 100.15,
    "detail": {
      "aime25": 100.0,
      "gpqa": 101.1,
      "lcb": 99.3,
      "taskavg": 100.2
    },
    "provider": "ISTA-DASLab GSQ-RCO",
    "panel": "flash-gsq",
    "primary": true,
    "testNote": "AIME25/GPQA-D/LCB v6 + 任务均分，相对 BF16"
  },
  {
    "model": "Inkling-2-Mini",
    "q": "LAMQ 3.9GB",
    "gb": 3.85,
    "fidelity": 77.97,
    "detail": {
      "gsm": 92.0,
      "he": 66.1
    },
    "provider": "LookAtMyQuant（个人仓库）",
    "panel": "ink-lamq",
    "primary": true,
    "testNote": "GSM8K(200)/HumanEval(164)，相对 BF16 教师（非该模型官方 BF16）"
  },
  {
    "model": "Inkling-2-Mini",
    "q": "LAMQ 4.7GB",
    "gb": 4.72,
    "fidelity": 84.91,
    "detail": {
      "gsm": 96.3,
      "he": 74.9
    },
    "provider": "LookAtMyQuant（个人仓库）",
    "panel": "ink-lamq",
    "primary": true,
    "testNote": "GSM8K(200)/HumanEval(164)，相对 BF16 教师（非该模型官方 BF16）"
  },
  {
    "model": "Inkling-2-Mini",
    "q": "LAMQ 5.4GB",
    "gb": 5.38,
    "fidelity": 91.84,
    "detail": {
      "gsm": 98.4,
      "he": 85.7
    },
    "provider": "LookAtMyQuant（个人仓库）",
    "panel": "ink-lamq",
    "primary": true,
    "testNote": "GSM8K(200)/HumanEval(164)，相对 BF16 教师（非该模型官方 BF16）"
  },
  {
    "model": "Inkling-2-Mini",
    "q": "LAMQ 8.9GB",
    "gb": 8.85,
    "fidelity": 97.8,
    "detail": {
      "gsm": 101.1,
      "he": 94.6
    },
    "provider": "LookAtMyQuant（个人仓库）",
    "panel": "ink-lamq",
    "primary": true,
    "testNote": "GSM8K(200)/HumanEval(164)，相对 BF16 教师（非该模型官方 BF16）"
  },
  {
    "model": "Inkling-2-Mini",
    "q": "LAMQ 11.2GB",
    "gb": 11.16,
    "fidelity": 99.86,
    "detail": {
      "gsm": 101.1,
      "he": 98.7
    },
    "provider": "LookAtMyQuant（个人仓库）",
    "panel": "ink-lamq",
    "primary": true,
    "testNote": "GSM8K(200)/HumanEval(164)，相对 BF16 教师（非该模型官方 BF16）"
  },
  {
    "model": "Inkling-2-Mini",
    "q": "LAMQ 12.8GB",
    "gb": 12.74,
    "fidelity": 100.99,
    "detail": {
      "gsm": 100.5,
      "he": 101.5
    },
    "provider": "LookAtMyQuant（个人仓库）",
    "panel": "ink-lamq",
    "primary": true,
    "testNote": "GSM8K(200)/HumanEval(164)，相对 BF16 教师（非该模型官方 BF16）"
  },
  {
    "model": "Inkling-2-Mini",
    "q": "IQ3_XXS",
    "gb": 11.66,
    "fidelity": 99.13,
    "detail": {
      "gsm": 99.9,
      "mmlu": 98.9,
      "ifeval": 99.5,
      "he": 96.8,
      "mbpp": 101.0,
      "gpqa": 98.8
    },
    "provider": "QUASAR-QAT",
    "panel": "ink-quasar",
    "primary": false,
    "testNote": "6 项基准，相对自身 Q8_0 档（非 BF16），故保持率口径略宽松"
  },
  {
    "model": "Inkling-2-Mini",
    "q": "Q3_K_M",
    "gb": 13.63,
    "fidelity": 99.51,
    "detail": {
      "gsm": 100.1,
      "mmlu": 99.3,
      "ifeval": 99.7,
      "he": 98.7,
      "mbpp": 100.0,
      "gpqa": 99.3
    },
    "provider": "QUASAR-QAT",
    "panel": "ink-quasar",
    "primary": false,
    "testNote": "6 项基准，相对自身 Q8_0 档（非 BF16），故保持率口径略宽松"
  },
  {
    "model": "Inkling-2-Mini",
    "q": "IQ4_XS",
    "gb": 15.68,
    "fidelity": 99.55,
    "detail": {
      "gsm": 100.4,
      "mmlu": 100.5,
      "ifeval": 98.1,
      "he": 98.7,
      "mbpp": 99.4,
      "gpqa": 100.2
    },
    "provider": "QUASAR-QAT",
    "panel": "ink-quasar",
    "primary": false,
    "testNote": "6 项基准，相对自身 Q8_0 档（非 BF16），故保持率口径略宽松"
  },
  {
    "model": "Inkling-2-Mini",
    "q": "Q4_K_M",
    "gb": 16.61,
    "fidelity": 99.66,
    "detail": {
      "gsm": 99.8,
      "mmlu": 97.9,
      "ifeval": 98.6,
      "he": 101.3,
      "mbpp": 99.8,
      "gpqa": 100.6
    },
    "provider": "QUASAR-QAT",
    "panel": "ink-quasar",
    "primary": false,
    "testNote": "6 项基准，相对自身 Q8_0 档（非 BF16），故保持率口径略宽松"
  },
  {
    "model": "Inkling-2-Mini",
    "q": "Q4_K_XL",
    "gb": 17.63,
    "fidelity": 99.64,
    "detail": {
      "gsm": 100.1,
      "mmlu": 99.9,
      "ifeval": 97.6,
      "he": 98.1,
      "mbpp": 102.3,
      "gpqa": 99.9
    },
    "provider": "QUASAR-QAT",
    "panel": "ink-quasar",
    "primary": false,
    "testNote": "6 项基准，相对自身 Q8_0 档（非 BF16），故保持率口径略宽松"
  },
  {
    "model": "Inkling-2-Mini",
    "q": "Q5_K_M",
    "gb": 19.37,
    "fidelity": 99.24,
    "detail": {
      "gsm": 99.5,
      "mmlu": 99.5,
      "ifeval": 97.4,
      "he": 99.4,
      "mbpp": 99.1,
      "gpqa": 100.5
    },
    "provider": "QUASAR-QAT",
    "panel": "ink-quasar",
    "primary": false,
    "testNote": "6 项基准，相对自身 Q8_0 档（非 BF16），故保持率口径略宽松"
  },
  {
    "model": "Inkling-2-Mini",
    "q": "Q6_K",
    "gb": 21.83,
    "fidelity": 99.52,
    "detail": {
      "gsm": 99.6,
      "mmlu": 99.6,
      "ifeval": 98.1,
      "he": 99.4,
      "mbpp": 101.0,
      "gpqa": 99.5
    },
    "provider": "QUASAR-QAT",
    "panel": "ink-quasar",
    "primary": false,
    "testNote": "6 项基准，相对自身 Q8_0 档（非 BF16），故保持率口径略宽松"
  },
  {
    "model": "Mistral 5 Nano",
    "q": "MXFP4",
    "gb": 58.5,
    "fidelity": 100.0,
    "detail": {
      "top1": 100.0,
      "kld": 0.0
    },
    "provider": "Magnitude 官方",
    "panel": "nano-mag",
    "primary": true,
    "testNote": "Top-1/KLD vs 原生 MXFP4"
  },
  {
    "model": "Mistral 5 Nano",
    "q": "IQ3_XXS",
    "gb": 41.0,
    "fidelity": 95.04,
    "detail": {
      "top1": 95.04,
      "kld": 0.0318
    },
    "provider": "Magnitude 官方",
    "panel": "nano-mag",
    "primary": true,
    "testNote": "Top-1/KLD vs 原生 MXFP4"
  },
  {
    "model": "Mistral 5 Nano",
    "q": "IQ2_XXS",
    "gb": 29.7,
    "fidelity": 91.1,
    "detail": {
      "top1": 91.1,
      "kld": 0.1061
    },
    "provider": "Magnitude 官方",
    "panel": "nano-mag",
    "primary": true,
    "testNote": "Top-1/KLD vs 原生 MXFP4"
  }
]
```

---

> 数据核对：2026-12-06。本文件自动生成于 `tools/gen_ledger.py`；在线站点同步后应逐字段与第 3、9.5 节再次比对。

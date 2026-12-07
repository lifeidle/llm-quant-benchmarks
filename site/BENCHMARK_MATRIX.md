# 跨模型量化质量 · 同测试绝对分数矩阵

> 采集：2026-12-06 · 9 个同协议面板 · 76 个版本行 · 4 个模型

## 为什么是「面板」而不是一张大表

没有任何一个发布方用同一套测试同时测过所有模型 × 所有量化档。把不同来源的分数硬塞进一张表会造成**跨协议混算**——AIME25 单次 100% 和 14 次重复的 93–96% 不是一回事，96K 上下文的 LiveCodeBench 和 128K 的也不是一回事。

因此本文档拆成 **9 个面板**，每个面板锁定一个发布方的**同一测试协议**；面板内可以严格横比，面板间只比形状和拐点。

两张表各有用途：

- **绝对分数表**：原始分，格子里的数值就是官方公布的分数（**加粗** = 该列最优）。
- **相对基线表**：每格 = 分数 ÷ 基线（PPL 取倒数）×100，**100% = 追平原模型**，>100% = 反超。连线图用的就是这一套数值，所以不同量纲（分 / PPL / Elo）能画在同一张图上。

⚠️ 完整口径警告见文末。

## 面板索引

| # | 面板 | 测试数 | 版本数 | 基线 |
|---:|---|---:|---:|---|
| 1 | [Qwen3.8-27B · ISTA GSQ-RCO](#p1) | 7 | 8 | BF16 |
| 2 | [Qwen3.8-Flash-Next · ISTA GSQ-RCO](#p2) | 5 | 5 | BF16 |
| 3 | [Qwen4-35B-A3B · Unsloth UD v3.1](#p3) | 4 | 22 | BF16 / UD-Q8_K_XL |
| 4 | [Qwen4-35B-A3B · ISTA GSQ-RCO GGUF](#p4) | 4 | 5 | BF16 |
| 5 | [四大模型原权重 · Qwen 官方基准](#p5) | 12 | 4 | Qwen4-35B-A3B |
| 6 | [Inkling-2-Mini · QUASAR-QAT](#p6) | 6 | 8 | Q8_0 |
| 7 | [Inkling-2-Mini · LookAtMyQuant（个人仓库）](#p7) | 2 | 7 | BF16 教师 |
| 8 | [Qwen3.8-27B · KLX GGUF（个人仓库）](#p8) | 3 | 6 | BF16 |
| 9 | [Qwen3.8-27B · 300任务 + Agentic 阶梯（个人评测）](#p9) | 2 | 11 | BF16 / 阶梯最高档 |

<a id="p1"></a>
## 1. Qwen3.8-27B · ISTA GSQ-RCO

- 协议：发布方自评：3 项推理基准 AIME25 / GPQA-Diamond / LiveCodeBench v6，加 Wikitext2/C4/FineWeb-Edu PPL 与 5 项 zero-shot 均分。基线为同卡 BF16（53.8GB）。UD 三档为 ISTA 同协议复测对照。
- 来源：[ISTA-DASLab](https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF) · [Unsloth 反驳](https://unsloth.ai/docs/models/qwen3.8.md)
- 注意：UD 行数字来自 ISTA 协议，Unsloth 对 AIME25/LCB 结论有异议（见 caveats）。

### 1.1 绝对分数

| 量化版本 | AIME25<br><sub>分</sub> | GPQA-Diamond<br><sub>分</sub> | LiveCodeBench v6<br><sub>分</sub> | Zero-shot 5项均分<br><sub>分</sub> | WikiText-2 PPL<br><sub>PPL↓</sub> | C4 PPL<br><sub>PPL↓</sub> | FineWeb-Edu PPL<br><sub>PPL↓</sub> |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 原模型 <sub>(基线)</sub><br><sub>53.8 GB</sub> | **100** | **89.9** | **85.71** | 74.34 | **7.05** | **11.45** | **8.14** |
| GSQ IQ2_XS <sub>(ISTA)</sub><br><sub>8.4 GB</sub> | 96.67 | 84.85 | 76.57 | 74.54 | 7.69 | 12.98 | 9.19 |
| GSQ IQ2_S <sub>(ISTA)</sub><br><sub>9.3 GB</sub> | **100** | 86.36 | 82.29 | **75.7** | 7.39 | 12.40 | 8.80 |
| GSQ IQ3_XXS <sub>(ISTA)</sub><br><sub>10.1 GB</sub> | **100** | 88.89 | 84.57 | 74.81 | 7.20 | 12.13 | 8.59 |
| GSQ IQ3_S <sub>(ISTA 推荐)</sub><br><sub>11.8 GB</sub> | **100** | 89.39 | **85.71** | 74.47 | 7.07 | 11.76 | 8.34 |
| UD-IQ2_S <sub>(Unsloth@ISTA)</sub><br><sub>8.4 GB</sub> | 86.67 | 76.26 | 72 | 73.8 | 8.02 | 12.78 | 9.08 |
| UD-Q2_K_XL <sub>(Unsloth@ISTA)</sub><br><sub>9.8 GB</sub> | **100** | 86.87 | 82.28 | 74.37 | 7.54 | 12.25 | 8.69 |
| UD-IQ3_S <sub>(Unsloth@ISTA)</sub><br><sub>12 GB</sub> | 96.67 | **89.9** | 84 | 75.49 | 7.16 | 11.75 | 8.34 |

### 1.2 相对基线 %（连线图数据）

| 量化版本 | AIME25 | GPQA-Diamond | LiveCodeBench v6 | Zero-shot 5项均分 | WikiText-2 PPL | C4 PPL | FineWeb-Edu PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 原模型 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GSQ IQ2_XS | 96.7% | 94.4% | 89.3% | 100.3% | 91.7% | 88.2% | 88.6% |
| GSQ IQ2_S | 100.0% | 96.1% | 96.0% | 101.8% | 95.4% | 92.3% | 92.5% |
| GSQ IQ3_XXS | 100.0% | 98.9% | 98.7% | 100.6% | 97.9% | 94.4% | 94.8% |
| GSQ IQ3_S | 100.0% | 99.4% | 100.0% | 100.2% | 99.7% | 97.4% | 97.6% |
| UD-IQ2_S | 86.7% | 84.8% | 84.0% | 99.3% | 87.9% | 89.6% | 89.6% |
| UD-Q2_K_XL | 100.0% | 96.6% | 96.0% | 100.0% | 93.5% | 93.5% | 93.7% |
| UD-IQ3_S | 96.7% | 100.0% | 98.0% | 101.5% | 98.5% | 97.4% | 97.6% |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-q27-gsq-dark.svg"><img src="assets/bench_matrix/bm-q27-gsq.svg" alt="Qwen3.8-27B · ISTA GSQ-RCO"></picture>

<p align="center"><sub>UD 行数字来自 ISTA 协议，Unsloth 对 AIME25/LCB 结论有异议（见 caveats）。</sub></p>

<a id="p2"></a>
## 2. Qwen3.8-Flash-Next · ISTA GSQ-RCO

- 协议：同 27B 面板：AIME25 / GPQA-Diamond / LiveCodeBench v6 + 三项任务均值 + 5 项 zero-shot 均分。基线 BF16（354GB，含 n-gram 分片）。xhigh 推理强度。
- 来源：[ISTA-DASLab](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF)
- 注意：IQ3_S 的 zero-shot 未评测；ZS/任务均值略超 100% 属一个标准误内方差，应读作追平。

### 2.1 绝对分数

| 量化版本 | AIME25<br><sub>分</sub> | GPQA-Diamond<br><sub>分</sub> | LiveCodeBench v6<br><sub>分</sub> | 三项任务均值<br><sub>分</sub> | Zero-shot 5项均分<br><sub>分</sub> |
|---|---:|---:|---:|---:|---:|
| BF16 原模型 <sub>(基线)</sub><br><sub>354 GB</sub> | **100** | 91.92 | **87.43** | 93.12 | 76.94 |
| GSQ Q2_0 <sub>(吞吐优先)</sub><br><sub>66.4 GB</sub> | 96.67 | 89.39 | 81.14 | 89.07 | **78** |
| GSQ IQ2_XS <sub>(ISTA)</sub><br><sub>68 GB</sub> | 96.67 | 87.37 | 83.43 | 89.16 | 77.16 |
| GSQ IQ3_XXS <sub>(ISTA)</sub><br><sub>75.8 GB</sub> | **100** | 91.41 | 86.29 | 92.57 | 77.23 |
| GSQ IQ3_S <sub>(ISTA 推荐)</sub><br><sub>83.6 GB</sub> | **100** | **92.93** | 86.86 | **93.26** | — |

### 2.2 相对基线 %（连线图数据）

| 量化版本 | AIME25 | GPQA-Diamond | LiveCodeBench v6 | 三项任务均值 | Zero-shot 5项均分 |
|---|---:|---:|---:|---:|---:|
| BF16 原模型 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| GSQ Q2_0 | 96.7% | 97.2% | 92.8% | 95.7% | 101.4% |
| GSQ IQ2_XS | 96.7% | 95.1% | 95.4% | 95.7% | 100.3% |
| GSQ IQ3_XXS | 100.0% | 99.4% | 98.7% | 99.4% | 100.4% |
| GSQ IQ3_S | 100.0% | 101.1% | 99.3% | 100.2% | — |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-flash-gsq-dark.svg"><img src="assets/bench_matrix/bm-flash-gsq.svg" alt="Qwen3.8-Flash-Next · ISTA GSQ-RCO"></picture>

<p align="center"><sub>IQ3_S 的 zero-shot 未评测；ZS/任务均值略超 100% 属一个标准误内方差，应读作追平。</sub></p>

<a id="p3"></a>
## 3. Qwen4-35B-A3B · Unsloth UD v3.1

- 协议：三类测试同协议（A100/B200, thinking on）：① 4-Bench 准确率 = GSM8K+MATH-500+CRUXEval-O+MMLU-Pro 汇总 300题×4采样，BF16=95.3；② BFCL v3 AST 工具调用 200题×2；③ 视觉 ChartQA/DocVQA/TextVQA 各100题。后两项参考为 UD-Q8_K_XL。
- 来源：[Unsloth](https://unsloth.ai/docs/models/qwen4)
- 注意：Qwen4 官方未发布 AIME25/GPQA 等分项量化分，只有 4 项汇总；故不能与 ISTA 单项面板拼接。BFCL/视觉基线为 UD-Q8_K_XL 非 BF16。

### 3.1 绝对分数

| 量化版本 | 4-Bench 准确率<br><sub>%</sub> | BFCL v3 工具调用<br><sub>分</sub> | 视觉3项总分<br><sub>分</sub> | Top-1 一致率<br><sub>%</sub> |
|---|---:|---:|---:|---:|
| BF16 原模型 <sub>(acc 基线)</sub><br><sub>70.1 GB</sub> | **95.3** | — | — | **100** |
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
| UD-IQ4_XS <sub>(24GB 首选)</sub><br><sub>20.5 GB</sub> | 95.2 | 0.868 | — | 91.83 |
| UD-IQ4_NL<br><sub>21.6 GB</sub> | 95 | **0.885** | — | 92.34 |
| UD-Q4_K_S<br><sub>22.7 GB</sub> | 94.5 | — | — | 92.72 |
| UD-Q4_K_M<br><sub>23.7 GB</sub> | 94.4 | — | 0.880 | 93.2 |
| UD-Q4_K_XL<br><sub>24.7 GB</sub> | 95 | 0.863 | 0.880 | 93.2 |
| UD-Q5_K_S<br><sub>25.9 GB</sub> | **95.3** | — | 0.877 | 93.78 |
| UD-Q5_K_M <sub>(视觉最高)</sub><br><sub>27 GB</sub> | 95.2 | — | **0.888** | 94 |
| UD-Q5_K_XL<br><sub>27.8 GB</sub> | 95 | — | 0.868 | 94.2 |
| UD-Q6_K<br><sub>29.2 GB</sub> | **95.3** | — | 0.883 | 94.35 |
| UD-Q6_K_XL<br><sub>30.5 GB</sub> | 94.9 | — | 0.874 | 94.52 |
| UD-Q8_K_XL <sub>(参考)</sub><br><sub>40.5 GB</sub> | 94.8 | 0.870 | 0.873 | 95.49 |

### 3.2 相对基线 %（连线图数据）

| 量化版本 | 4-Bench 准确率 | BFCL v3 工具调用 | 视觉3项总分 | Top-1 一致率 |
|---|---:|---:|---:|---:|
| BF16 原模型 | 100.0% | — | — | 100.0% |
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

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-qwen4-ud-dark.svg"><img src="assets/bench_matrix/bm-qwen4-ud.svg" alt="Qwen4-35B-A3B · Unsloth UD v3.1"></picture>

<p align="center"><sub>Qwen4 官方未发布 AIME25/GPQA 等分项量化分，只有 4 项汇总；故不能与 ISTA 单项面板拼接。BFCL/视觉基线为 UD-Q8_K_XL 非 BF16。</sub></p>

<a id="p4"></a>
## 4. Qwen4-35B-A3B · ISTA GSQ-RCO GGUF

- 协议：发布方自评：AIME25（10 次）/ GPQA-Diamond（3 次）/ LiveCodeBench v6（3 次）+ 三项任务均值，reasoning effort xhigh；基线为同卡 BF16（95.33 / 88.72 / 70.86，任务均值 84.97）。体积列取 llama.cpp -ngl 99 的 On GPU 权重，不含系统内存中的 1.02GB token embedding 与 40.96GB n-gram 表；GGUF 模型文件另大 1.51GB。
- 来源：[ISTA-DASLab](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF) · [Unsloth 反驳](https://github.com/IST-DASLab/GSQ-RCO-eval)
- 注意：每个量化档还需一个共享 n-gram 表：BF16 40.96GB 或 Q8_0 21.76GB，常驻系统内存而非显存；本卡所有结果均用 BF16 表，Q8_0 表未评测。IQ3_XXS 与 IQ3_S 的任务均值差 0.35 分，在误差范围内；体积列是 VRAM 权重，不是下载体积。

### 4.1 绝对分数

| 量化版本 | AIME25<br><sub>分</sub> | GPQA-Diamond<br><sub>分</sub> | LiveCodeBench v6<br><sub>分</sub> | 三项任务均值<br><sub>分</sub> |
|---|---:|---:|---:|---:|
| BF16 原模型 <sub>(基线)</sub><br><sub>69.06 GB</sub> | **95.33** | **88.72** | 70.86 | **84.97** |
| GSQ-RCO IQ2_S <sub>(ISTA)</sub><br><sub>11.88 GB</sub> | 92.33 | 86.03 | 68.38 | 82.25 |
| GSQ-RCO Q2_K_XL <sub>(ISTA)</sub><br><sub>12.96 GB</sub> | 92.67 | 87.54 | 68.95 | 83.05 |
| GSQ-RCO IQ3_XXS <sub>(ISTA 甜点)</sub><br><sub>14.03 GB</sub> | 95 | 87.54 | 71.24 | 84.59 |
| GSQ-RCO IQ3_S <sub>(ISTA 推荐)</sub><br><sub>15.11 GB</sub> | 94.33 | 86.2 | **72.19** | 84.24 |

### 4.2 相对基线 %（连线图数据）

| 量化版本 | AIME25 | GPQA-Diamond | LiveCodeBench v6 | 三项任务均值 |
|---|---:|---:|---:|---:|
| BF16 原模型 | 100.0% | 100.0% | 100.0% | 100.0% |
| GSQ-RCO IQ2_S | 96.9% | 97.0% | 96.5% | 96.8% |
| GSQ-RCO Q2_K_XL | 97.2% | 98.7% | 97.3% | 97.7% |
| GSQ-RCO IQ3_XXS | 99.7% | 98.7% | 100.5% | 99.6% |
| GSQ-RCO IQ3_S | 99.0% | 97.2% | 101.9% | 99.1% |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-qwen4-gsq-dark.svg"><img src="assets/bench_matrix/bm-qwen4-gsq.svg" alt="Qwen4-35B-A3B · ISTA GSQ-RCO GGUF"></picture>

<p align="center"><sub>每个量化档还需一个共享 n-gram 表：BF16 40.96GB 或 Q8_0 21.76GB，常驻系统内存而非显存；本卡所有结果均用 BF16 表，Q8_0 表未评测。IQ3_XXS 与 IQ3_S 的任务均值差 0.35 分，在误差范围内；体积列是 VRAM 权重，不是下载体积。</sub></p>

<a id="p5"></a>
## 5. 四大模型原权重 · Qwen 官方基准

- 协议：四个模型的 BF16 原权重，同一套 agentic / 通用基准（Qwen 官方发布，Unsloth 整理）。这是「原模型参照」面板，回答「哪个模型在哪个测试上有优势」。
- 来源：[Qwen 官方](https://unsloth.ai/docs/models/qwen4)
- 注意：这些是 BF16 原模型分数，不是量化版；AA-Briefcase 是 Elo 分（量纲不同，连线图中单独归一化）。

### 5.1 绝对分数

| 量化版本 | Terminal Bench 4.1<br><sub>分</sub> | DeepSWE v1.1<br><sub>分</sub> | FrontierCode 2.0<br><sub>分</sub> | NL2Repo<br><sub>分</sub> | APEX Agents 1.1<br><sub>分</sub> | Work360<br><sub>分</sub> | AA-Briefcase (Elo)<br><sub>Elo</sub> | AutomationBench-AA<br><sub>分</sub> | HealthBench Pro<br><sub>分</sub> | GPQA<br><sub>分</sub> | Chartography<br><sub>分</sub> | VideoIndex<br><sub>分</sub> |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B <sub>(基线)</sub> | 21.2 | **61.8** | 16.1 | **51.7** | 59 | 42.9 | 1486 | **57.9** | **47.4** | 86.9 | **27.8** | **52.9** |
| Qwen3.8-Flash-Next | **24.2** | 58.7 | **27.1** | 48.1 | **61** | **43.7** | **1567** | 55.9 | 34.8 | **91.7** | 24.6 | 51.4 |
| Qwen3.8-27B | 5.6 | 42.2 | 14.9 | 42.3 | 47.5 | 37.1 | 1391 | 48.2 | 29.8 | 89.2 | **27.8** | 51.9 |
| Inkling2 Mini | 5.6 | 48.2 | 15.1 | 41.8 | 50.9 | 30.4 | 1263 | 41.8 | 45.7 | 86.9 | 22.1 | 44 |

### 5.2 相对基线 %（连线图数据）

| 量化版本 | Terminal Bench 4.1 | DeepSWE v1.1 | FrontierCode 2.0 | NL2Repo | APEX Agents 1.1 | Work360 | AA-Briefcase (Elo) | AutomationBench-AA | HealthBench Pro | GPQA | Chartography | VideoIndex |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |
| Qwen3.8-Flash-Next | 114.2% | 95.0% | 168.3% | 93.0% | 103.4% | 101.9% | 105.5% | 96.5% | 73.4% | 105.5% | 88.5% | 97.2% |
| Qwen3.8-27B | 26.4% | 68.3% | 92.5% | 81.8% | 80.5% | 86.5% | 93.6% | 83.2% | 62.9% | 102.6% | 100.0% | 98.1% |
| Inkling2 Mini | 26.4% | 78.0% | 93.8% | 80.9% | 86.3% | 70.9% | 85.0% | 72.2% | 96.4% | 100.0% | 79.5% | 83.2% |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-qwen4-official-dark.svg"><img src="assets/bench_matrix/bm-qwen4-official.svg" alt="四大模型原权重 · Qwen 官方基准"></picture>

<p align="center"><sub>这些是 BF16 原模型分数，不是量化版；AA-Briefcase 是 Elo 分（量纲不同，连线图中单独归一化）。</sub></p>

<a id="p6"></a>
## 6. Inkling-2-Mini · QUASAR-QAT

- 协议：6 项通用基准：GSM8K / MMLU-Pro / IFEval / HumanEval+ / MBPP+ / GPQA-Diamond。参考为 Q8_0（27.82GB），非 BF16。
- 来源：[QUASAR-QAT](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF)
- 注意：参考是 Q8_0；IQ4_XS 在 6 项上与 Q8_0 差异在误差范围内，但 IFEval 略低（91.7 vs 93.5）。

### 6.1 绝对分数

| 量化版本 | GSM8K<br><sub>分</sub> | MMLU-Pro<br><sub>分</sub> | IFEval<br><sub>分</sub> | HumanEval+<br><sub>分</sub> | MBPP+<br><sub>分</sub> | GPQA-Diamond<br><sub>分</sub> |
|---|---:|---:|---:|---:|---:|---:|
| IQ3_XXS<br><sub>11.66 GB</sub> | 96.8 | 81.5 | 93 | 91.5 | 82.5 | 79.3 |
| Q3_K_M<br><sub>13.63 GB</sub> | 97 | 81.8 | 93.2 | 93.3 | 81.7 | 79.7 |
| IQ4_XS <sub>(甜点)</sub><br><sub>15.68 GB</sub> | **97.3** | **82.8** | 91.7 | 93.3 | 81.2 | 80.5 |
| Q4_K_M<br><sub>16.61 GB</sub> | 96.7 | 80.7 | 92.2 | **95.7** | 81.5 | **80.8** |
| Q4_K_XL<br><sub>17.63 GB</sub> | 97 | 82.3 | 91.3 | 92.7 | **83.6** | 80.2 |
| Q5_K_M<br><sub>19.37 GB</sub> | 96.4 | 82 | 91.1 | 93.9 | 81 | 80.7 |
| Q6_K<br><sub>21.83 GB</sub> | 96.5 | 82.1 | 91.7 | 93.9 | 82.5 | 79.9 |
| Q8_0 <sub>(参考)</sub><br><sub>27.82 GB</sub> | 96.9 | 82.4 | **93.5** | 94.5 | 81.7 | 80.3 |

### 6.2 相对基线 %（连线图数据）

| 量化版本 | GSM8K | MMLU-Pro | IFEval | HumanEval+ | MBPP+ | GPQA-Diamond |
|---|---:|---:|---:|---:|---:|---:|
| IQ3_XXS | 99.9% | 98.9% | 99.5% | 96.8% | 101.0% | 98.8% |
| Q3_K_M | 100.1% | 99.3% | 99.7% | 98.7% | 100.0% | 99.3% |
| IQ4_XS | 100.4% | 100.5% | 98.1% | 98.7% | 99.4% | 100.2% |
| Q4_K_M | 99.8% | 97.9% | 98.6% | 101.3% | 99.8% | 100.6% |
| Q4_K_XL | 100.1% | 99.9% | 97.6% | 98.1% | 102.3% | 99.9% |
| Q5_K_M | 99.5% | 99.5% | 97.4% | 99.4% | 99.1% | 100.5% |
| Q6_K | 99.6% | 99.6% | 98.1% | 99.4% | 101.0% | 99.5% |
| Q8_0 | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% | 100.0% |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-ink-quasar-dark.svg"><img src="assets/bench_matrix/bm-ink-quasar.svg" alt="Inkling-2-Mini · QUASAR-QAT"></picture>

<p align="center"><sub>参考是 Q8_0；IQ4_XS 在 6 项上与 Q8_0 差异在误差范围内，但 IFEval 略低（91.7 vs 93.5）。</sub></p>

<a id="p7"></a>
## 7. Inkling-2-Mini · LookAtMyQuant（个人仓库）

- 协议：同一 harness：GSM8K test[:200] 与 HumanEval 164 题，贪心，reasoning off（unmodified）与 thinking 上限 960 两档；基线为 BF16 教师 18.89GB。本表取 unmodified 列，与自身基线同口径。
- 来源：[ShinMegamiBoson](https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB)
- 注意：作者单人自测，样本仅 200/164 题，噪声大；同一模型卡另列 thinking 上限 960 的更高分（如 5.4GB 达 93.5%/85.4%），本表统一取 unmodified 列，不混用两种口径。

### 7.1 绝对分数

| 量化版本 | GSM8K (200)<br><sub>%</sub> | HumanEval (164)<br><sub>%</sub> |
|---|---:|---:|
| BF16 教师 <sub>(基线)</sub><br><sub>18.89 GB</sub> | 94 | 89.6 |
| LAMQ 12.8GB <sub>(SQYFR)</sub><br><sub>12.74 GB</sub> | 94.5 | **90.9** |
| LAMQ 11.2GB <sub>(SQYFR)</sub><br><sub>11.16 GB</sub> | **95** | 88.4 |
| LAMQ 8.9GB <sub>(SQYFR)</sub><br><sub>8.85 GB</sub> | **95** | 84.8 |
| LAMQ 5.4GB <sub>(SQYFR)</sub><br><sub>5.38 GB</sub> | 92.5 | 76.8 |
| LAMQ 4.7GB <sub>(SQYFR)</sub><br><sub>4.72 GB</sub> | 90.5 | 67.1 |
| LAMQ 3.9GB <sub>(SQYFR)</sub><br><sub>3.85 GB</sub> | 86.5 | 59.2 |

### 7.2 相对基线 %（连线图数据）

| 量化版本 | GSM8K (200) | HumanEval (164) |
|---|---:|---:|
| BF16 教师 | 100.0% | 100.0% |
| LAMQ 12.8GB | 100.5% | 101.5% |
| LAMQ 11.2GB | 101.1% | 98.7% |
| LAMQ 8.9GB | 101.1% | 94.6% |
| LAMQ 5.4GB | 98.4% | 85.7% |
| LAMQ 4.7GB | 96.3% | 74.9% |
| LAMQ 3.9GB | 92.0% | 66.1% |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-ink-lamq-dark.svg"><img src="assets/bench_matrix/bm-ink-lamq.svg" alt="Inkling-2-Mini · LookAtMyQuant（个人仓库）"></picture>

<p align="center"><sub>作者单人自测，样本仅 200/164 题，噪声大；同一模型卡另列 thinking 上限 960 的更高分（如 5.4GB 达 93.5%/85.4%），本表统一取 unmodified 列，不混用两种口径。</sub></p>

<a id="p8"></a>
## 8. Qwen3.8-27B · KLX GGUF（个人仓库）

- 协议：同一 harness：AIME 2025+2026 合并集 / IFEval / MATH-500，thinking on。KLX 五档 + BF16（约54GB）。同表附与 Unsloth/ISTA 同尺寸文件的配对差值（±1 SE）。
- 来源：[KarLexAI](https://huggingface.co/KarLexAI/Qwen3.8-27B-GGUF)
- 注意：AIME 是 2025+2026 合并集，与 ISTA 的 AIME25 不同子集；与 Unsloth 的配对在 10–11 月 UD3.1 更新后，三档旧文件对比尚未重跑。

### 8.1 绝对分数

| 量化版本 | AIME 25+26<br><sub>分</sub> | IFEval<br><sub>分</sub> | MATH-500<br><sub>分</sub> |
|---|---:|---:|---:|
| BF16 原模型 <sub>(基线)</sub><br><sub>54 GB</sub> | **96** | 93.4 | **99.2** |
| KLX IQ1_S<br><sub>6.19 GB</sub> | 53.8 | 50.5 | 87.8 |
| KLX IQ2_XXS<br><sub>7.21 GB</sub> | 82.7 | 88.5 | 98.4 |
| KLX IQ2_XS<br><sub>8 GB</sub> | 89.4 | 93.5 | 97.8 |
| KLX IQ3_XXS <sub>(近满血)</sub><br><sub>10.93 GB</sub> | 94.2 | **94.3** | 99 |
| KLX IQ4_XS <sub>(最接近)</sub><br><sub>14.25 GB</sub> | 95.2 | **94.3** | 98.8 |

### 8.2 相对基线 %（连线图数据）

| 量化版本 | AIME 25+26 | IFEval | MATH-500 |
|---|---:|---:|---:|
| BF16 原模型 | 100.0% | 100.0% | 100.0% |
| KLX IQ1_S | 56.0% | 54.1% | 88.5% |
| KLX IQ2_XXS | 86.1% | 94.8% | 99.2% |
| KLX IQ2_XS | 93.1% | 100.1% | 98.6% |
| KLX IQ3_XXS | 98.1% | 101.0% | 99.8% |
| KLX IQ4_XS | 99.2% | 101.0% | 99.6% |

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-q27-klx-dark.svg"><img src="assets/bench_matrix/bm-q27-klx.svg" alt="Qwen3.8-27B · KLX GGUF（个人仓库）"></picture>

<p align="center"><sub>AIME 是 2025+2026 合并集，与 ISTA 的 AIME25 不同子集；与 Unsloth 的配对在 10–11 月 UD3.1 更新后，三档旧文件对比尚未重跑。</sub></p>

<a id="p9"></a>
## 9. Qwen3.8-27B · 300任务 + Agentic 阶梯（个人评测）

- 协议：300 冻结任务通过率（maximum thinking, 配对 BF16）+ 独立 240 任务 agentic 阶梯（满分720，噪声底约3分）。
- 来源：[@superalesha](https://vramcalculator.com/qwen-3-8-27b-quantization)
- 注意：agentic 阶梯 BF16 未跑；通过率中三档空缺（未跑该集合）。p 值显示 4bit 以上与 BF16 差异无统计显著性。

### 9.1 绝对分数

| 量化版本 | 300任务通过率<br><sub>%</sub> | Agentic /720<br><sub>分</sub> |
|---|---:|---:|
| BF16 原模型 <sub>(基线)</sub><br><sub>54.7 GB</sub> | 80.3 | — |
| FP8<br><sub>30.9 GB</sub> | **81.3** | 647 |
| UD-Q6_K_M<br><sub>23.1 GB</sub> | 80.8 | — |
| UD-Q4_K_XL <sub>(阶梯最高)</sub><br><sub>17.6 GB</sub> | 79.6 | **660** |
| UD-Q4_K_M<br><sub>16.5 GB</sub> | — | 652 |
| UD-IQ4_XS<br><sub>14.3 GB</sub> | — | 650 |
| UD-Q3_K_XL<br><sub>13.1 GB</sub> | 79.9 | 643 |
| UD-Q2_K_XL<br><sub>9.8 GB</sub> | 79.4 | 629 |
| UD-IQ2_S<br><sub>8.4 GB</sub> | — | — |
| UD-IQ2_XXS <sub>(avoid)</sub><br><sub>7.3 GB</sub> | — | — |
| UD-IQ1_M <sub>(非压缩模型)</sub><br><sub>6.7 GB</sub> | 43 | — |

### 9.2 相对基线 %（连线图数据）

| 量化版本 | 300任务通过率 | Agentic /720 |
|---|---:|---:|
| BF16 原模型 | 100.0% | — |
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

<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-q27-superalesha-dark.svg"><img src="assets/bench_matrix/bm-q27-superalesha.svg" alt="Qwen3.8-27B · 300任务 + Agentic 阶梯（个人评测）"></picture>

<p align="center"><sub>agentic 阶梯 BF16 未跑；通过率中三档空缺（未跑该集合）。p 值显示 4bit 以上与 BF16 差异无统计显著性。</sub></p>

## ⚠️ 口径警告

- Qwen4-35B-A3B 官方只发布 4 项汇总准确率（GSM8K/MATH-500/CRUXEval-O/MMLU-Pro, 300题×4采样），没有分项，因此不能与 AIME25/GPQA-D 等单项测试拼在同一行。
- ISTA 面板中的 UD 行是 ISTA 在自家协议下复测的 Unsloth 文件，不是 Unsloth 原始数字；Unsloth 公开反驳：AIME25 单次 100% 在其 14 次重复中只有 93–96%，LCB 用 96K 上下文预算（UD 用 128K）。
- Inkling QUASAR 面板的参考是 Q8_0 而非 BF16；LookAtMyQuant 面板 reasoning off、贪心、GSM8K 仅 200 题，噪声大。
- KLX 面板测试是 AIME 2025+2026 合并集与 MATH-500，与 ISTA 的 AIME25 不是同一子集，不可跨面板比。
- Qwen4 官方四模型表是 BF16 原权重（非量化），作为「原模型参照」列，用于回答「哪个模型在哪个测试上有优势」。

## 结论速览

- **Qwen4 新增 ISTA 粉红面板**：GSQ-RCO IQ3_XXS 以 14.03GB 显存权重保留 99.6% 三项任务均值，IQ3_S 15.11GB 保留 99.1%；两者差异在误差内，另需系统内存中的 40.96GB n-gram 表。
- **4bit 是拐点**：27B 的 GSQ IQ3_S（3.5bpw, 11.8GB）在 AIME25/LCB 上与 BF16 完全持平；Flash-Next IQ3_S 三项任务均值 93.26 反超 BF16 93.12。
- **同体积差 10 分**：27B 同为 8.4GB，GSQ IQ2_XS 的 AIME25 96.67 对 UD-IQ2_S 86.67（但双方对测试口径有公开争议）。
- **小模型别压太狠**：Inkling LAMQ 5.4GB 的 HumanEval 76.8% 对 BF16 89.6%，8.9GB 保持在 84.8%；这是同一 harness 的 unmodified 口径。
- **1bit 不是压缩**：27B UD-IQ1_M 6.7GB 通过率 43.0%，BF16 是 80.3%（p<0.0001）。
- **个人仓库有亮点**：KLX IQ3_XXS 10.93GB 在 IFEval 上 94.3 反超 BF16 93.4；LAMQ 8.9GB 在 GSM8K 追平 BF16。
- **原模型对比**：Qwen4-35B-A3B 在 DeepSWE/NL2Repo/Work360 领先；Flash-Next 在 Terminal Bench/FrontierCode/GPQA/Elo 领先。

# LLM Quant Benchmarks · 数据来源台账

> 采集日期：2026-12-06 · 共 22 组数据、462 个可核对数值、6 项缺口说明 · 交互版见 [sources.html](sources.html)

## 原则

每个数字都可回溯到一个发布方的原始页面与明确协议。跨曲线只比形状与拐点，不比绝对高度。

台账按「数据组」登记：一组 = 一个发布方 + 一套协议 + 一张原始表。表格里的「覆盖 / 数字」是该组实际入库的数值个数；每个数值同时保存在 `assets/` 的 JSON 中，可用 `tools/` 下的生成器重建。

## 本轮补齐

- QUASAR Inkling-2-Mini 六项基准表由 4 档补齐为 8 档（Q4_K_M / Q4_K_XL / Q5_K_M / Q6_K），保真度表由 4 档补到 12 档；均来自原模型卡。
- Qwen3.8-27B 新增 bartowski imatrix 24 档 KLD / Top-1 文本表，作为 Unsloth 图片数据的可复现替代。
- Inkling-2-Mini 新增 Unsloth UD v3.1 九档 KLD / Top-1（参考 UD-Q8_K_XL）。
- Qwen4-35B-A3B 新增 ngquocvinh 29 档与 bartowski 24 档保真度表；同档位跨发布方数值不可横比。
- 新增 ISTA-DASLab Qwen4-35B-A3B GSQ-RCO 面板（粉红）：IQ2_S / Q2_K_XL / IQ3_XXS / IQ3_S 四档，AIME25 / GPQA-D / LCB v6 / 任务均值；体积为 On GPU 权重，另需系统内存中的 n-gram 表。

## 数据来源明细

| 模型 | 发布方 | 数据集 | 覆盖 / 数字 | 协议 | 原始出处 | 核验镜像 | 状态 |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B | Unsloth UD v3.1 | 量化保真度曲线 | 21 quant tiers / 21 个数值 | B200 llama-bench; Top-1/KLD vs BF16 over 11 eval sets; accuracy = 300 Q GSM8K/MATH-500/CRUXEval-O/MMLU-Pro, thinking on<br>resident weights (engram 11.5GB on SSD, not counted) | [原文](https://unsloth.ai/docs/models/qwen4) | 原页直读 | 已核对（文本表） || Qwen4-35B-A3B | ngquocvinh imatrix (b12973) | 量化保真度曲线 | 29 quant tiers / 29 个数值 | WikiText-2 valid+test, 4 chunks x 2048 tokens, llama.cpp b12973, BF16 reference<br>GGUF file size, decimal GB (bytes / 1e9) | [原文](https://huggingface.co/ngquocvinh/Qwen4-35B-A3B-GGUF) | [镜像](https://cdn-avatars.qwak.ai/ngquocvinh/Qwen4-35B-A3B-GGUF) | 已核对（文本表） || Qwen4-35B-A3B | bartowski imatrix (b12969) | 量化保真度曲线 | 24 quant tiers / 24 个数值 | wiki.test.raw, 100 chunks, BF16 reference, llama.cpp b12969; base PPL 7.5358 +/- 0.12713<br>GGUF file size (decimal GB) | [原文](https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF) | [镜像](https://cdn-avatars.qwak.ai/bartowski/Qwen4-35B-A3B-GGUF/raw/main/README.md) | 已核对（文本表） || Qwen3.8-27B | AtomicChat AD | 量化保真度曲线 | 10 quant tiers / 10 个数值 | H100, self BF16 reference, held-out technical corpus; 60x2048 tokens per corpus<br>GGUF file size | [原文](https://huggingface.co/AtomicChat/Qwen3.8-27B-GGUF) | 原页直读 | 已核对（文本表） || Qwen3.8-27B | Bartowski + SINQ | 量化保真度曲线 | 12 quant tiers / 12 个数值 | Wikitext-2 full test, 64K context, 297,193 aligned targets, BF16 reference, BeeLlama.cpp v0.5.0<br>GGUF file size | [原文](https://huggingface.co/Anbeeld/Qwen3.8-27B-GGUF-Bartowski-SINQ) | 原页直读 | 已核对（文本表） || Inkling-2-Mini | AtomicChat AD | 量化保真度曲线 | 9 quant tiers / 9 个数值 | H100, self BF16 reference, 4096-token neutral windows<br>GGUF file size | [原文](https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF) | 原页直读 | 已核对（文本表） || Inkling-2-Mini | QUASAR-QAT | 量化保真度曲线 | 12 quant tiers / 12 个数值 | A6000, ggml BF16 reference, WikiText-2 test ctx512 (40 chunks) + 90 held-out thinking chats ctx2048<br>GGUF file size | [原文](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF) | [镜像](https://cdn-avatars.qwak.ai/QUASAR-QAT/Inkling-2-Mini-GGUF) | 已核对（文本表） || Inkling-2-Mini | Unsloth UD v3.1 | 量化保真度曲线 | 9 quant tiers / 9 个数值 | Mean KLD and same-top-token vs UD-Q8_K_XL reference (22.87 GB); Unsloth Dynamic 3.1<br>UD-Q8_K_XL (22.87 GB) | [原文](https://huggingface.co/unsloth/Inkling-2-Mini-GGUF) | [镜像](https://cdn-avatars.qwak.ai/unsloth/Inkling-2-Mini-GGUF) | 已核对（文本表） || Qwen3.8-Flash-Next | Unsloth D3.1 | 量化保真度曲线 | 10 quant tiers / 10 个数值 | BF16 full reference; mean KLD & Top-1 recovery over 10 quants (official qwen3.8-next table, 3-dec top-1 / 6-dec KLD)<br>total size incl. n-gram shard | [原文](https://www.unsloth.ai/docs/zh/mo-xing/qwen3.8-next) | 原页直读 | 已核对（文本表） || Qwen3.8-Flash-Next | ISTA GSQ-RCO | 量化保真度曲线 | 4 quant tiers / 4 个数值 | BF16 354GB reference, dev-set KLD + AIME25/GPQA-D/LiveCodeBench v6, task mean 93.12<br>total download incl. n-gram shard | [原文](https://huggingface.co/pfeifferj/Qwen3.8-Flash-Next-GSQ-RCO-GGUF) | 原页直读 | 已核对（文本表） || DeepSeek-V4.1-Flash-1214 | Unsloth UD v3.1 | 量化保真度曲线 | 9 quant tiers / 9 个数值 | Top-1/KLD vs BF16 (lossless) over ~418K tokens / 12 domains (Wikipedia, web, code, multilingual, long-context, chat, math, code-reasoning, tool-calling); avg6 = AIME25 + HMMT Feb26 + GPQA-D + MMLU-Pro + IFEval + LCB v6(32K); acc = avg of 6 (BF16/UD-Q8_K_XL ref = 87.68)<br>disk total (weights + Engram table on SSD); Engram-only basis: IQ1_S 122.4 / IQ1_M 139.8 / IQ2_XXS 165.3 / Q2_K_XL 199.6 / IQ3_XXS 233.5 / IQ3_S 262.3 / Q3_K_XL 282.3 / Q4_K_XL 297.9 / Q8_K_XL 305.6 | [原文](https://unsloth.ai/docs/models/deepseek-v4.1-flash) | 原页直读 | 已核对（文本表） || DeepSeek-V4.1-Flash-1214 | GSQ-RCO | 量化保真度曲线 | 3 quant tiers / 3 个数值 | Same avg6 protocol; claimed vs measured restoration with 95% CI and p-values (IQ1_M 98.70 claimed / 97.24 measured; IQ2_XXS 100.0 / 98.38; IQ2_XS 99.8 / 99.54)<br>disk total (weights + Engram on SSD) | [原文](https://unsloth.ai/docs/models/deepseek-v4.1-flash) | 原页直读 | 已核对（文本表） || Mistral 5 Nano (NemoChonk) | Magnitude 官方 GGUF | 量化保真度曲线 | 3 quant tiers / 3 个数值 | Forward KL and Top-1 agreement vs native MXFP4, 24,325 assistant-token positions across 34 held-out prompts (40 turns); MTP drafter + Pixtral vision<br>disk size (GGUF + embedded MTP; Engram/vision separate) | [原文](https://huggingface.co/magnitudedev/NemoChonk-Nano-95B-A7B-Preview-GGUF) | 原页直读 | 已核对（文本表） || Qwen3.8-27B | ISTA-DASLab | 同测试绝对分数矩阵 | 8 variants x 7 tests / 56 个数值 | 发布方自评：3 项推理基准 AIME25 / GPQA-Diamond / LiveCodeBench v6，加 Wikitext2/C4/FineWeb-Edu PPL 与 5 项 zero-shot 均分。基线为同卡 BF16（53.8GB）。UD 三档为 ISTA 同协议复测对照。<br>UD 行数字来自 ISTA 协议，Unsloth 对 AIME25/LCB 结论有异议（见 caveats）。 | [原文](https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF) | [镜像](https://unsloth.ai/docs/models/qwen3.8.md) | 已核对（发布方文本表） || Qwen3.8-Flash-Next | ISTA-DASLab | 同测试绝对分数矩阵 | 5 variants x 5 tests / 24 个数值 | 同 27B 面板：AIME25 / GPQA-Diamond / LiveCodeBench v6 + 三项任务均值 + 5 项 zero-shot 均分。基线 BF16（354GB，含 n-gram 分片）。xhigh 推理强度。<br>IQ3_S 的 zero-shot 未评测；ZS/任务均值略超 100% 属一个标准误内方差，应读作追平。 | [原文](https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF) | 原页直读 | 已核对（发布方文本表） || Qwen4-35B-A3B | Unsloth | 同测试绝对分数矩阵 | 22 variants x 4 tests / 66 个数值 | 三类测试同协议（A100/B200, thinking on）：① 4-Bench 准确率 = GSM8K+MATH-500+CRUXEval-O+MMLU-Pro 汇总 300题×4采样，BF16=95.3；② BFCL v3 AST 工具调用 200题×2；③ 视觉 ChartQA/DocVQA/TextVQA 各100题。后两项参考为 UD-Q8_K_XL。<br>Qwen4 官方未发布 AIME25/GPQA 等分项量化分，只有 4 项汇总；故不能与 ISTA 单项面板拼接。BFCL/视觉基线为 UD-Q8_K_XL 非 BF16。 | [原文](https://unsloth.ai/docs/models/qwen4) | 原页直读 | 已核对（发布方文本表） || Qwen4-35B-A3B | ISTA-DASLab | 同测试绝对分数矩阵 | 5 variants x 4 tests / 20 个数值 | 发布方自评：AIME25（10 次）/ GPQA-Diamond（3 次）/ LiveCodeBench v6（3 次）+ 三项任务均值，reasoning effort xhigh；基线为同卡 BF16（95.33 / 88.72 / 70.86，任务均值 84.97）。体积列取 llama.cpp -ngl 99 的 On GPU 权重，不含系统内存中的 1.02GB token embedding 与 40.96GB n-gram 表；GGUF 模型文件另大 1.51GB。<br>每个量化档还需一个共享 n-gram 表：BF16 40.96GB 或 Q8_0 21.76GB，常驻系统内存而非显存；本卡所有结果均用 BF16 表，Q8_0 表未评测。IQ3_XXS 与 IQ3_S 的任务均值差 0.35 分，在误差范围内；体积列是 VRAM 权重，不是下载体积。 | [原文](https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF) | [镜像](https://github.com/IST-DASLab/GSQ-RCO-eval) | 已核对（发布方文本表） || 四大模型原权重 | Qwen 官方 | 同测试绝对分数矩阵 | 4 variants x 12 tests / 48 个数值 | 四个模型的 BF16 原权重，同一套 agentic / 通用基准（Qwen 官方发布，Unsloth 整理）。这是「原模型参照」面板，回答「哪个模型在哪个测试上有优势」。<br>这些是 BF16 原模型分数，不是量化版；AA-Briefcase 是 Elo 分（量纲不同，连线图中单独归一化）。 | [原文](https://unsloth.ai/docs/models/qwen4) | 原页直读 | 已核对（发布方文本表） || Inkling-2-Mini | QUASAR-QAT | 同测试绝对分数矩阵 | 8 variants x 6 tests / 48 个数值 | 6 项通用基准：GSM8K / MMLU-Pro / IFEval / HumanEval+ / MBPP+ / GPQA-Diamond。参考为 Q8_0（27.82GB），非 BF16。<br>参考是 Q8_0；IQ4_XS 在 6 项上与 Q8_0 差异在误差范围内，但 IFEval 略低（91.7 vs 93.5）。 | [原文](https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF) | 原页直读 | 已核对（发布方文本表） || Inkling-2-Mini | ShinMegamiBoson | 同测试绝对分数矩阵 | 7 variants x 2 tests / 14 个数值 | 同一 harness：GSM8K test[:200] 与 HumanEval 164 题，贪心，reasoning off（unmodified）与 thinking 上限 960 两档；基线为 BF16 教师 18.89GB。本表取 unmodified 列，与自身基线同口径。<br>作者单人自测，样本仅 200/164 题，噪声大；同一模型卡另列 thinking 上限 960 的更高分（如 5.4GB 达 93.5%/85.4%），本表统一取 unmodified 列，不混用两种口径。 | [原文](https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB) | 原页直读 | 已核对（发布方文本表） || Qwen3.8-27B | KarLexAI | 同测试绝对分数矩阵 | 6 variants x 3 tests / 18 个数值 | 同一 harness：AIME 2025+2026 合并集 / IFEval / MATH-500，thinking on。KLX 五档 + BF16（约54GB）。同表附与 Unsloth/ISTA 同尺寸文件的配对差值（±1 SE）。<br>AIME 是 2025+2026 合并集，与 ISTA 的 AIME25 不同子集；与 Unsloth 的配对在 10–11 月 UD3.1 更新后，三档旧文件对比尚未重跑。 | [原文](https://huggingface.co/KarLexAI/Qwen3.8-27B-GGUF) | 原页直读 | 已核对（发布方文本表） || Qwen3.8-27B | @superalesha | 同测试绝对分数矩阵 | 11 variants x 2 tests / 13 个数值 | 300 冻结任务通过率（maximum thinking, 配对 BF16）+ 独立 240 任务 agentic 阶梯（满分720，噪声底约3分）。<br>agentic 阶梯 BF16 未跑；通过率中三档空缺（未跑该集合）。p 值显示 4bit 以上与 BF16 差异无统计显著性。 | [原文](https://vramcalculator.com/qwen-3-8-27b-quantization) | 原页直读 | 已核对（发布方文本表） |

## 未能补齐的缺口

### Qwen3.8-27B · Unsloth UD3.1 逐档 KLD / Top-1 完整表

- 状态: 未补齐（官方仅图片）
- 原因: 官方页面只把曲线作为图片发布，没有可引用的逐档文本数字；仅有零散锚点（UD-IQ1_S 6.2GB 约 72% top-1、UD-Q2_K_XL 9.83GB 比次优高约 8%）。本项目不从事图片反读数字，避免引入不可复现的误差。
- 出处: https://unsloth.ai/docs/models/qwen3.8
- 替代: 同模型已有 bartowski imatrix（wiki.test.raw / 100 chunks）24 档文本表作为可复现替代，见台账条目 q27-bartowski。

### Qwen3.8-Flash-Next · GSQ-RCO IQ3_S 的 zero-shot 5 项均分

- 状态: 未发布（官方 n/a）
- 原因: ISTA 官方结果表对 IQ3_S 明确写为 n/a，未发布该数值，不是遗漏。
- 出处: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF

### Qwen4-35B-A3B · Unsloth 部分档位的 BFCL / 视觉分数

- 状态: 未测（官方表未覆盖）
- 原因: Unsloth 官方 BFCL 表只覆盖 14 个档位，视觉表只覆盖 8 个档位；BF16 未给工具调用与视觉分。空缺是官方未测，不是抓取失败。
- 出处: https://unsloth.ai/docs/models/qwen4

### Qwen3.8-27B · 300 任务 + Agentic 阶梯面板的若干空格

- 状态: 未测（作者未发布）
- 原因: 作者自测面板中三档未跑 300 任务集合，BF16 与部分档位未跑 agentic 阶梯；原仓库未发布这些数字。
- 出处: https://vramcalculator.com/qwen-3-8-27b-quantization

### Qwen3.8-Flash-Next · 社区 AWQ / GPTQ 的 KLD / Top-1 / 基准分

- 状态: 未发布（公开渠道为零）
- 原因: yobo2u、wtdcode、leoncca 三个 selective-AWQ 仓库给出详尽量化配方，但未发布任何保真度或任务分数；FitMyLLM 的百分比是估算，不是实测，因此不入库。
- 出处: https://huggingface.co/yobo2u/Qwen3.8-Flash-Next-AWQ

### 全部四模型 · 量化档位的下游任务基准分（Q4 档 GPQA / Terminal-Bench / DeepSWE 等）

- 状态: 结构性缺口
- 原因: 除 ISTA GSQ-RCO 与 Unsloth Qwen4 4-Bench / BFCL / 视觉外，发布方普遍只发 BF16 原模型分数。跨模型补齐会混用不同 harness，违反本仓库「一条曲线一个协议」原则。
- 出处: https://unsloth.ai/docs/models/qwen3.8


## 逐项复核（2026-12-06）

> 复核方法：逐组访问发布方原始页面（HuggingFace 模型卡直连 / qwak 只读镜像 / Unsloth 官方文档），把本地 JSON 的每个数值与原文表格逐项比对。KLD 按数值容差匹配，top-1 与任务分按原文精度核对。

共复核 19 组数据源：16 组数值完全一致，1 组修正末位精度，1 组重建错误数据，1 组无法独立核实。

### 完全一致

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

### 已修正

- `fn-ud31` Flash-Next · Unsloth D3.1 保真度：原为「Top-1 截断 2 位（77.33）、KLD 截断 5 位」；现为「官方 3 位 Top-1（77.325）与 6 位 KLD（0.396070），10 档全部改为官方精确值」。仅用于质量曲线，不参与估算分；已重跑生成器 · [出处](https://www.unsloth.ai/docs/zh/mo-xing/qwen3.8-next)
- `ink-lamq` Inkling · LookAtMyQuant 面板：原为「6 行含 3 行 Unsloth UD 对比，基线 73.5/40.2，全部数值在官方原文中不存在」；现为「按官方 unmodified 列重建为 7 行 LAMQ 自研档，基线 94.0/89.6；移除无出处的 UD 对比行」。影响 GSM8K/HumanEval 面板与相关文案；已重跑全部生成器；不影响四模型综合估算 · [出处](https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-5.4GB)

### 未能独立核实

- `q27-superalesha` 27B · superalesha 300 任务 + Agentic：站点有 Cloudflare 人机验证，直连与只读镜像均无法取得原文；数值保留但在台账标注「未能独立核实」，引用需谨慎 · [出处](https://vramcalculator.com/qwen-3-8-27b-quantization)

## 口径提醒

- Top-1 只看单 token argmax，不能代表推理能力；
- KLD 的参考基线有 BF16 / Q8_0 / UD-Q8_K_XL 多种，语料窗口从 512 到 64K 不等，同名量化档跨发布方数值不可直接比较；
- 表格中的空格表示发布方未发布或未测，不以估算值填充。

> 数据核对：2026-12-06。引用数字请以「原始出处」链接为准。

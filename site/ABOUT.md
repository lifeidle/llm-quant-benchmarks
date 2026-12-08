# GitHub 仓库元数据 · llm-quant-benchmarks

> 本文件供维护者在 GitHub 仓库页手动填写 **About** 与 **Topics** 时复制使用。
> 仓库名：`llm-quant-benchmarks`

---

## 一、About（仓库描述）

GitHub 的 About 字段上限 **350 字符**。以下三个版本都未超限，按场景选一个粘贴。

### 版本 A · 中文优先（推荐，搜索词最全）

```
GGUF 量化模型质量对比与选型决策：保真度（KLD / Top-1 / PPL）、能力保留率、帕累托前沿与「斩杀区 kill zone」分析。覆盖 Qwen4-35B-A3B、Qwen3.8-27B、Flash-Next、Inkling-2-Mini；19 组可核对数据源、447 个数值、中英双语报告与来源台账。
```

### 版本 B · 中英混合（兼顾国内外搜索）

```
量化模型选型决策 / LLM quantization benchmarks: KLD, Top-1, PPL 保真度 + 能力保留率 + Pareto frontier 帕累托前沿 + 斩杀区 kill zone。GGUF 四模型 60 档，19 组可核对数据源与 447 个数值，中英双语报告 + 来源台账。
```

### 版本 C · 英文优先（国际受众）

```
GGUF quantization quality & model selection: KLD / Top-1 / PPL fidelity, benchmark retention, Pareto frontier and kill-zone analysis. 4 local LLMs, 60 quant tiers, 19 verified sources, 447 numbers, bilingual reports + provenance ledger.
```

**关键词覆盖检查**（三个版本合起来）：`GGUF` `量化` `quantization` `KLD` `Top-1` `PPL` `保真度` `能力保留` `benchmark` `帕累托前沿` `Pareto frontier` `斩杀区` `kill zone` `选型决策` `model selection` `Qwen4` `Qwen3.8` `Inkling` `本地大模型` `数据来源台账` `provenance ledger`。

---

## 二、Topics（仓库标签）

GitHub 最多 **20 个** topic。这些是用户「按标签发现」的入口，比 About 更容易被搜到。建议按此顺序填（前 5 个权重最高）：

```
llm  quantization  gguf  benchmark  model-selection
llama-cpp  ollama  perplexity  pareto-frontier  llm-evaluation
qwen  local-llm  kld  quantization-benchmark  quantization-quality
data-provenance  open-source-llm  model-compression  llm-benchmarks  kill-zone
```

> 说明：`kill-zone` 和 `data-provenance` 不是标准标签，但 topic 允许自定义，前者强化品牌记忆，后者突出台账这一差异点。

---

## 三、Website 字段

仓库 Settings → General → Website 字段填：

```
https://models.specul.com/benchmark/
```

这是本项目的在线基准分析站：12 项基准各有独立交互页，可按模型 / 机构 / 显存档位筛选，附完整来源台账与口径缺口说明。

**四维选型矩阵在线直达**（可实际使用，推荐放进 Website 或 README）：

```
https://models.specul.com/benchmark/matrix4d.html
```

在线交互页：先选模型，再按显存档位 × 量化档 × 发布方/评测口径逐层收窄，筛选结果即时重绘为体积 × 保真度点阵图。README 顶部保持紧凑，让读者第一屏就看到图表；完整站点入口放在 `site/index.html` 与各交互页面里（均已加入在线站点链接）。

---

## 四、Description 与 README 的关系

- **About / Topics**：给用户第一眼印象和 GitHub 搜索命中，关键词密集，不展开解释。
- **README**：进仓库后的落地页，以图为主，解释方法和证据边界。

两处都写「斩杀区 / kill zone」是为了让这个概念既有搜索入口，也有视觉解释。

# LLM Quant Benchmarks

> 量化大模型选型：保真度 · 能力保留 · 帕累托前沿 · **斩杀区（kill zone）**
>
> `GGUF` `quantization` `KLD` `Top-1` `PPL` `benchmark` `Pareto frontier` `model selection` `Qwen4` `Qwen3.8` `Inkling` `本地大模型` `数据来源台账`

<!-- 网站地址占位：把 {{SITE_URL}} 替换为最终网址后，下面这行即可点击 -->
🌐 **在线站点**：[打开交互网站]({{SITE_URL}}) · 本地可直接双击 `index.html` 离线浏览

> 所有图片均为 PNG（每张底部标注仓库地址），可直接转发微信。

---

## 快速结论

![跨模型 Top-1 一致率与体积前沿](assets/quality/quality-top1-vs-size.png)

每条曲线 = 一个发布方 + 一套协议。横轴 GGUF 体积，纵轴 Top-1 一致率，虚线为 24GB 显存上限。
**跨曲线只看形状、拐点和相对位置，不比绝对高度**——语料、窗口与参考基线各家不同。

![KLD 与体积](assets/quality/quality-kld-vs-size.png)

KLD 越低越接近原模型。注意参照对象不同（BF16 / FP16 / Q8_0 / 禁版自身），不可直接横比。

![Qwen4 全 21 档保真度](assets/quality/quality-qwen4-21tiers.png)

同一模型、同一协议下的逐档曲线，才是可靠的选型依据。

---

## 按基准看估算性能

> **读法**：每个基准一张图。四模型官方 BF16 原权重分为参考虚线，各量化档按「官方分 × 该档保真度」估算其在该基准下的性能。
> 保真度 = 该档在自身发布方面板内逐测试保持率的几何平均（100 = 追平本面板基线）。**跨模型口径不同，只判方向不引用绝对分**。

### GPQA

![GPQA 估算性能](assets/benchmark_est/gpqa.png)

唯一同时有官方四模型分与量化实测的基准：官方 GPQA 与 ISTA GPQA-D 题目子集不同，两图分开读。

### DeepSWE v1.1

![DeepSWE 估算性能](assets/benchmark_est/ds.png)

### Terminal Bench 4.1

![Terminal Bench 估算性能](assets/benchmark_est/tb.png)

### APEX Agents 1.1

![APEX Agents 估算性能](assets/benchmark_est/apex.png)

### FrontierCode 2.0

![FrontierCode 估算性能](assets/benchmark_est/fc.png)

### NL2Repo

![NL2Repo 估算性能](assets/benchmark_est/nl.png)

### Work360

![Work360 估算性能](assets/benchmark_est/work.png)

### AutomationBench-AA

![AutomationBench 估算性能](assets/benchmark_est/auto.png)

### HealthBench Pro

![HealthBench 估算性能](assets/benchmark_est/health.png)

### Chartography

![Chartography 估算性能](assets/benchmark_est/chart.png)

### VideoIndex

![VideoIndex 估算性能](assets/benchmark_est/video.png)

### AA-Briefcase（Elo）

![AA-Briefcase 估算性能](assets/benchmark_est/brief.png)

Elo 分（约 1200–1600）量纲不同于百分制，按比例折算仅供方向参考。

---

## 按模型看真实实测

> 上面是跨基准估算，下面是**同协议面板内的实测分**，用于判断「某个模型内部 Q4 还是 Q5」。

### Qwen4-35B-A3B · Unsloth UD v3.1

![Qwen4 UD 实测](assets/bench_matrix/bm-qwen4-ud.png)

### Qwen4 官方四模型同协议

![四模型官方基准](assets/bench_matrix/bm-qwen4-official.png)

### Qwen3.8-27B · ISTA GSQ-RCO

![27B ISTA 实测](assets/bench_matrix/bm-q27-gsq.png)

### Qwen3.8-27B · KLX

![27B KLX 实测](assets/bench_matrix/bm-q27-klx.png)

### Qwen3.8-27B · superalesha

![27B superalesha 实测](assets/bench_matrix/bm-q27-superalesha.png)

### Qwen3.8-Flash-Next · ISTA GSQ

![Flash-Next ISTA 实测](assets/bench_matrix/bm-flash-gsq.png)

### Inkling-2-Mini · QUASAR 六项

![Inkling QUASAR 实测](assets/bench_matrix/bm-ink-quasar.png)

### Inkling-2-Mini · LAMQ

![Inkling LAMQ 实测](assets/bench_matrix/bm-ink-lamq.png)

### 能力保留率与体积

![能力保留率](assets/quality/quality-retention-vs-size.png)

「斩杀区」指被更小、更快或更准的模型全面支配的区域。给定显存预算，只有帕累托前沿上的点值得选。

---

## 交互工具

- [`decision.html`](decision.html) — 选型对决器：任意两个候选直接对决，双口径切换 + 「赢家当前分 > 输家理论上限」稳健性判定（4 模型 / 55 档 / 8 面板）
- [`test-explorer.html`](test-explorer.html) — 测试维度探索器：32 个测试逐个成页，官方分与各机构保持率分图展示
- [`index.html`](index.html) — 全部 8 个探索器的入口

> ⚠️ 估算分是**跨口径拼接的方向性结果**，只判断「谁明显更好 / 是否接近」，不可当可引用的绝对分。
> 官方 12 项与量化实测的唯一交集是 GPQA，且题目子集仍不同；其余测试缺口照实标注，不补估算值。

---

## 报告与台账

| 文档 | 内容 |
|---|---|
| [`QUALITY_COMPARISON.md`](QUALITY_COMPARISON.md) / [EN](QUALITY_COMPARISON.en.md) | 跨模型量化质量完整数据表与来源 |
| [`BENCHMARK_MATRIX.md`](BENCHMARK_MATRIX.md) / [EN](BENCHMARK_MATRIX.en.md) | 同测试绝对分数矩阵明细 |
| [`SOURCES.md`](SOURCES.md) / [EN](SOURCES.en.md) / [交互版](sources.html) | **数据来源台账**：18 组数据、425 个可核对数值、6 项缺口说明 |
| [`METHODS.md`](METHODS.md) | **方法台账**：指标定义、估算公式、适用边界 |
| [`TOOLS.md`](TOOLS.md) | **工具台账**：生成器输入输出与重跑命令 |
| [`ABOUT.md`](ABOUT.md) | 仓库 About / Topics 元数据与关键词 |

---

## 方法论：为什么没有一张「总排行榜」

核查 16 家量化发布方后发现：**没有任何一个测试被全部发布方用同一口径测过**。

> **一条曲线锁定一个发布方的单一协议。跨曲线只看形状、拐点与相对位置，不比绝对高度。**

详见 [`METHODS.md`](METHODS.md)。

---

## 开源协议

- **代码（`/tools`）**：[MIT](LICENSE) — 宽松、可商用、仅需保留署名。
- **数据（`/assets` 与报告）**：[CC BY 4.0](LICENSE-DATA.md) — 数字来自各发布方原始页面，需署名原始出处；见 [`SOURCES.md`](SOURCES.md) 逐条归属。
- **不在本项目内**：原始模型权重与 benchmark 题目，版权归各自发布方。

---

## 数据与工具

<details>
<summary><b>重跑全部生成器</b></summary>

```bash
python tools/gen_quality_charts.py
python tools/gen_quality_doc.py
python tools/gen_bench_matrix.py
python tools/gen_single_metric.py
python tools/gen_unsloth_compare.py
python tools/gen_model_family_data.py
python tools/gen_decision.py
python tools/gen_test_explorer.py
python tools/gen_benchmark_est.py
python tools/sync_embedded_data.py
python tools/gen_provenance.py
python tools/gen_png.py   # 需要 Chrome/Edge + Pillow
```

- `assets/` — 9 组数据源（JSON）、52 张 SVG 与 52 张带仓库水印的 PNG
- `tools/` — 12 个 Python 生成器 + 2 个页面模板

完整逐项说明见 [`TOOLS.md`](TOOLS.md)。

</details>

---

## 状态

**已完成**

- 中英报告与静态 SVG 快照同步；英文矩阵报告使用独立英文 SVG，双语字段写在数据源中，重跑生成器不退化。
- 2026-12-06 补数：QUASAR Inkling 六项基准补齐到 8 档、保真度到 12 档；新增 bartowski 27B、Unsloth Inkling、ngquocvinh / bartowski Qwen4 共 4 组可核对文本表。
- 2026-12-06 新增选型对决器与测试探索器：把两级估算方法落到 70 行量化数据；官方 12 项与机构自测只有 GPQA 一项交集，探索器按 32 个测试分别展示并对 31 项缺口照实标注。
- 2026-12-06 新增按基准估算图：12 张 PNG，每张含四模型量化档的「官方分 × 保真度」估算曲线；全站 52 张图转 PNG 并加仓库地址水印，可直接微信转发。
- 所有 HTML 内嵌数据由 `tools/sync_embedded_data.py` 从 JSON 同步，离线页面不会与数据源脱节。

**无法补齐（已在台账记录原因）**

1. Qwen3.8-27B Unsloth UD3.1 逐档 KLD/Top-1 — 官方仅发图片；已用 bartowski imatrix 24 档文本表作为可复现替代。
2. ISTA Flash-Next IQ3_S 的 zero-shot 均分 — 官方明示 `n/a`。
3. 量化档位的下游任务基准分 — 除 ISTA 与 Unsloth Qwen4 外，发布方普遍只给 BF16 分，跨模型拼接会混用协议。

> 数据核对时间：2026-12-06。引擎与量化档更新很快，引用数字请以链接原文为准。

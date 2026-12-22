> [!IMPORTANT]
> **本仓库已迁移至 [speai/llm-quantization-benchmark](https://github.com/speai/llm-quantization-benchmark)，不再更新。** 后续的模型、量化档位、各基准独立页与来源台账，都会在新仓库和新网站发布。
>
> - 🆕 **新仓库**：https://github.com/speai/llm-quantization-benchmark
> - 🌐 **新网站（中文）**：https://quant.specul.com/
> - 🌐 **新网站（English）**：https://quant.specul.com/en/
> - 📊 **15 项基准独立页**：https://quant.specul.com/benchmark/
> - 🧾 **来源台账**：https://quant.specul.com/benchmark/#ledger
>
> 本仓库保留为旧版（6 模型 / 78 档）只读存档，[旧在线站](https://models.specul.com/benchmark/) 仍可访问。

### 新仓库首图 · 5 模型 × 15 项基准综合总览

<p align="center">
<a href="https://quant.specul.com/"><picture>
<source media="(prefers-color-scheme: dark)" srcset="site/assets/migration/overview-dark.png">
<source media="(prefers-color-scheme: light)" srcset="site/assets/migration/overview.png">
<img src="site/assets/migration/overview.png" alt="新仓库首图：5 模型 × 15 项基准综合总览，统一档 Unsloth UD-Q2_K_XL" width="100%">
</picture></a>
</p>

点图进入新在线站 · [新仓库](https://github.com/speai/llm-quantization-benchmark) · [15 项基准独立页](https://quant.specul.com/benchmark/) · [来源台账](https://quant.specul.com/benchmark/#ledger)

---

# LLM Quant Benchmarks

[English](README.md) · 简体中文 · 量化大模型选型：保真度 · 能力保留 · 帕累托前沿 · **斩杀区（kill zone）**

`GGUF` `quantization` `KLD` `Top-1` `PPL` `benchmark` `Pareto frontier` `model selection` `Qwen4` `Qwen3.8` `Inkling` `本地大模型` `数据来源台账`

---

## 选型总览

### 本地量化选型统一基线（四仓共用：本仓 + qwen4 / nano / muse）

> 所有 Benchmark 仓的首张图统一为这张：X=GGUF 体积（对数轴）、Y=**量化后推测跑分**（满血跑分 × 该档保真度）。这才回答"量化后大概能跑到原来多少分"，能直接看出各模型量化后的性能差异；实心圆是量化档、空心圈是满血基准，24GB 竖线是消费级单卡上限。各仓后面的硬件地图 / 引擎矩阵 / 质量台账是在这张基线之上按本仓侧重点展开。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/unified/local-quant/unified-quant-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/unified/local-quant/unified-quant-light.png">
  <img src="site/assets/unified/local-quant/unified-quant-light.png" alt="量化后推测跑分：体积 × 官方跑分 × 保真度">
</picture>

> 算法（四仓统一、也是各仓全景图口径）：满血跑分取 AA v5.0.2 六项共同分项（AutomationBench / GDP.pdf / FrontierCode / Terminal-Bench 4.1 / TB-Science / HLE-Diamond），逐项以全体最强=100 归一化后几何平均——几何平均惩罚短板，比单一综合分更全面；逐档保真度取 Unsloth 官方 GGUF 实测 Top-1（vs 各自 lossless/BF16）；推测分=前者×后者/100。Qwen3.8-27B 因 TB-Science=0.5 被拉低（index 23.4）、且无逐档表，仅示满血基准点。数据每项有出处、可复算；est 是方向性估算非实测。六款模型体积与来源见 [data.json](site/assets/unified/local-quant/data.json)。



<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/overview/overview-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/overview/overview.png">
  <img alt="六模型 12 项基准综合选型总览：分组柱状图与综合达成率" src="site/assets/overview/overview.png">
</picture>

> **读法**：每个基准以官方最高分记为 100，柱高是该模型在 24GB 内最优档的估算达成率。柱越接近 100，量化后越接近该基准的顶级表现；底部综合条是 12 项达成率的平均，用于快速筛选。
> **2026-12-20 扩展**：新增 Muse Glimmer 1.5-30B（Meta 官方同协议表 5 项：tb / ds / fc / brief / auto）与 Mistral 5 Nano 95B（AA v5.0.2 官方表 3 项：tb / fc / auto），缺项留空不补；底部另列「新增模型（部分覆盖）」并在图内给出共同 3 项（tb / fc / auto）均值——只有这 3 项与新模型同项同协议，12 项全量均值仅对原系列有效。
> **跨模型保真度口径不同，只判方向，不引用绝对分**。Flash-Next 最低档 66GB、Nano 最低档 26.8GB，均超出 24GB 单卡；Muse 在 24GB 内取 UD-Q5_K_XL 21.78GB。Muse / Nano 的保真度取 Unsloth Top-1（无逐档下游基准保持率文本表），与原四模型下游保持率不同层。
> 📊 **更细的分模型 / 分机构 / 分档位对比**：[在线基准分析站](https://models.specul.com/benchmark/) 提供 12 项基准的独立交互页与完整来源台账。

### 开放模型官方分全景（10+ 模型，跨评测集情报参考）

> 把 Muse Glimmer 1.5、Mistral 5 Nano / Flash、DeepSeek V4.1-Flash、Kimi K3.1 Pro、Amazon Ergo、腾讯 Hy4 等主要开放模型与本仓四款放在一起，一眼看清谁在哪些基准有分、谁高谁低。**这些分数来自不同发布方 / 推理档 / harness，不是同一把尺子，只作情报参考、不引用绝对分横向拍板**；空白=未公布，不编造。例外：Muse 的 tb / ds / fc / brief / auto 5 项与 Nano 的 tb / fc / auto 3 项为同名同协议，已以虚线加入下方「按基准看估算性能」图（保真度为 Unsloth Top-1，仅判方向）。

**[▶ 打开交互全景视图](site/open-models.html)**（模型 × 基准热力矩阵，可切归一化 / 原始分、可筛本仓模型、逐模型看来源与证据等级）：

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/model_universe/matrix-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/model_universe/matrix.png">
  <img alt="开放模型官方分全景：模型 × 基准热力矩阵" src="site/assets/model_universe/matrix.png">
</picture>

> 数据、来源 URL 与证据等级见 [model_universe/data.json](site/assets/model_universe/data.json)。严谨的同口径估算仍以本页 overview 与各单一基准图为准。

---

## 分层选型矩阵（先选模型）

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/matrix4d/overview-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/matrix4d/overview.png">
  <img alt="四模型分层选型矩阵：先选模型，再按显存档位、量化档、发布方与评测口径收窄" src="site/assets/matrix4d/overview.png">
</picture>

> 🚀 **在线直接体验（推荐）**：[四维选型矩阵 · 在线交互版](https://models.specul.com/benchmark/matrix4d.html) — 无需下载，浏览器里直接选模型与筛选，点阵图实时重绘。
> **读法**：先在[离线交互页](site/matrix4d.html)选一个模型，下面的标签组只会显示该模型实际有的值；再按 L1 显存档位 × L2 量化族/位宽 × L3 发布方/评测口径收窄。层内多选为「或」，层间为「且」。筛选结果会即时重绘为一张大型**体积 × 保真度点阵图**（绿区=24GB 内且保真度≥98%，彩色点带标签避让，悬停看详情、点击锁定到表格）；表头可排序，每行都可跳回同协议图与来源。
> 60 档全部来自现有权威台账，不新增数字；跨模型口径不同，只判方向。

---

## 按基准看估算性能

> **读法**：每个基准一张图。原四模型官方 BF16 原权重分为参考虚线，各量化档按「官方分 × 该档保真度」估算其在该基准下的性能。
> **2026-12-20 新增**：Muse Glimmer 1.5-30B（Meta 官方同协议表，仅 tb / ds / fc / brief / auto 5 项同名同协议；chart、video 口径不同、其余未公布）与 Mistral 5 Nano 95B（AA v5.0.2 官方表，仅 tb / fc / auto 3 项；brief 为百分制非 Elo）以**虚线**加入对应基准图；缺项留空不补，其余 7 / 9 个基准仍只有四模型。两模型无逐档下游基准保持率表，保真度取 Unsloth UD 的 Top-1 一致率，与四模型的下游准确率保持率不是同一层，只判方向。
> 保真度 = 该档在自身发布方面板内逐测试保持率的几何平均（100 = 追平本面板基线）；新模型 Top-1 为 token 级一致率（Muse vs BF16；Nano vs UD-Q8_K_XL 无损）。**跨模型口径不同，只判方向不引用绝对分**。

### GPQA

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/gpqa-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/gpqa.png">
  <img alt="GPQA 估算性能：官方分乘以量化保真度" src="site/assets/benchmark_est/gpqa.png">
</picture>

唯一同时有官方四模型分与量化实测的基准：官方 GPQA 与 ISTA GPQA-D 题目子集不同，两图分开读。

### DeepSWE v1.1

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/ds-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/ds.png">
  <img alt="DeepSWE v1.1 估算性能图" src="site/assets/benchmark_est/ds.png">
</picture>

### Terminal Bench 4.1

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/tb-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/tb.png">
  <img alt="Terminal Bench 4.1 估算性能图" src="site/assets/benchmark_est/tb.png">
</picture>

### APEX Agents 1.1

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/apex-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/apex.png">
  <img alt="APEX Agents 1.1 估算性能图" src="site/assets/benchmark_est/apex.png">
</picture>

### FrontierCode 2.0

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/fc-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/fc.png">
  <img alt="FrontierCode 2.0 估算性能图" src="site/assets/benchmark_est/fc.png">
</picture>

### NL2Repo

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/nl-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/nl.png">
  <img alt="NL2Repo 估算性能图" src="site/assets/benchmark_est/nl.png">
</picture>

### Work360

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/work-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/work.png">
  <img alt="Work360 估算性能图" src="site/assets/benchmark_est/work.png">
</picture>

### AutomationBench-AA

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/auto-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/auto.png">
  <img alt="AutomationBench-AA 估算性能图" src="site/assets/benchmark_est/auto.png">
</picture>

### HealthBench Pro

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/health-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/health.png">
  <img alt="HealthBench Pro 估算性能图" src="site/assets/benchmark_est/health.png">
</picture>

### Chartography

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/chart-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/chart.png">
  <img alt="Chartography 估算性能图" src="site/assets/benchmark_est/chart.png">
</picture>

### VideoIndex

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/video-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/video.png">
  <img alt="VideoIndex 估算性能图" src="site/assets/benchmark_est/video.png">
</picture>

### AA-Briefcase（Elo）

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/brief-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/brief.png">
  <img alt="AA-Briefcase Elo 估算性能图" src="site/assets/benchmark_est/brief.png">
</picture>

Elo 分（约 1200–1600）量纲不同于百分制，按比例折算仅供方向参考。

---

## 按模型看真实实测

> 上面是跨基准估算，下面是**同协议面板内的实测分**，用于判断「某个模型内部 Q4 还是 Q5」。

### Qwen4-35B-A3B · Unsloth UD v3.1

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/bench_matrix/bm-qwen4-ud-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/bench_matrix/bm-qwen4-ud.png">
  <img alt="Qwen4 UD 各量化档同协议实测分" src="site/assets/bench_matrix/bm-qwen4-ud.png">
</picture>

### Qwen4-35B-A3B · ISTA GSQ-RCO（粉红新增）

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/bench_matrix/bm-qwen4-gsq-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/bench_matrix/bm-qwen4-gsq.png">
  <img alt="Qwen4 ISTA GSQ-RCO 四档同协议实测分，粉红色区分" src="site/assets/bench_matrix/bm-qwen4-gsq.png">
</picture>

### Qwen4 官方四模型同协议

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/bench_matrix/bm-qwen4-official-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/bench_matrix/bm-qwen4-official.png">
  <img alt="Qwen4 官方四模型同协议基准分" src="site/assets/bench_matrix/bm-qwen4-official.png">
</picture>

### Qwen3.8-27B · ISTA GSQ-RCO

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/bench_matrix/bm-q27-gsq-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/bench_matrix/bm-q27-gsq.png">
  <img alt="Qwen3.8-27B ISTA 各档实测分" src="site/assets/bench_matrix/bm-q27-gsq.png">
</picture>

### Qwen3.8-27B · KLX

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/bench_matrix/bm-q27-klx-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/bench_matrix/bm-q27-klx.png">
  <img alt="Qwen3.8-27B KLX 各档实测分" src="site/assets/bench_matrix/bm-q27-klx.png">
</picture>

### Qwen3.8-27B · superalesha

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/bench_matrix/bm-q27-superalesha-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/bench_matrix/bm-q27-superalesha.png">
  <img alt="Qwen3.8-27B superalesha 各档实测分" src="site/assets/bench_matrix/bm-q27-superalesha.png">
</picture>

### Qwen3.8-Flash-Next · ISTA GSQ

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/bench_matrix/bm-flash-gsq-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/bench_matrix/bm-flash-gsq.png">
  <img alt="Qwen3.8-Flash-Next ISTA 各档实测分" src="site/assets/bench_matrix/bm-flash-gsq.png">
</picture>

### Inkling-2-Mini · QUASAR 六项

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/bench_matrix/bm-ink-quasar-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/bench_matrix/bm-ink-quasar.png">
  <img alt="Inkling-2-Mini QUASAR 六项各档实测分" src="site/assets/bench_matrix/bm-ink-quasar.png">
</picture>

### Inkling-2-Mini · LAMQ

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/bench_matrix/bm-ink-lamq-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/bench_matrix/bm-ink-lamq.png">
  <img alt="Inkling-2-Mini LAMQ 各档实测分" src="site/assets/bench_matrix/bm-ink-lamq.png">
</picture>

### 能力保留率与体积

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/quality/quality-retention-vs-size-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/quality/quality-retention-vs-size.png">
  <img alt="能力保留率与 GGUF 体积的帕累托前沿" src="site/assets/quality/quality-retention-vs-size.png">
</picture>

「斩杀区」指被更小、更快或更准的模型全面支配的区域。给定显存预算，只有帕累托前沿上的点值得选。

---

## 交互工具

- 🌐 [在线基准分析站](https://models.specul.com/benchmark/) — 12 项基准各有独立页，可按模型 / 机构 / 显存档位筛选，附完整来源台账与口径缺口说明
- 🚀 [在线四维选型矩阵](https://models.specul.com/benchmark/matrix4d.html) / [`site/matrix4d.html`](site/matrix4d.html) — **分层选型矩阵**：先选模型，再按显存档位 × 量化档 × 发布方/评测口径三层联动筛选，筛选即时重绘体积×保真度点阵图（60 档，可排序溯源）
- [`site/decision.html`](site/decision.html) — 选型对决器：任意两个候选直接对决，双口径切换 + 「赢家当前分 > 输家理论上限」稳健性判定（4 模型 / 60 档 / 9 面板）
- [`site/test-explorer.html`](site/test-explorer.html) — 测试维度探索器：32 个测试逐个成页，官方分与各机构保持率分图展示
- [`site/index.html`](site/index.html) — 全部 8 个探索器的入口

> ⚠️ 估算分是**跨口径拼接的方向性结果**，只判断「谁明显更好 / 是否接近」，不可当可引用的绝对分。
> 官方 12 项与量化实测的唯一交集是 GPQA，且题目子集仍不同；其余测试缺口照实标注，不补估算值。

---

## 报告与台账

| 文档 | 内容 |
|---|---|
| [`site/QUALITY_COMPARISON.md`](site/QUALITY_COMPARISON.md) / [EN](site/QUALITY_COMPARISON.en.md) | 跨模型量化质量完整数据表与来源 |
| [`site/BENCHMARK_MATRIX.md`](site/BENCHMARK_MATRIX.md) / [EN](site/BENCHMARK_MATRIX.en.md) | 同测试绝对分数矩阵明细 |
| [`site/SOURCES.md`](site/SOURCES.md) / [EN](site/SOURCES.en.md) / [交互版](site/sources.html) | **数据来源台账**：22 组数据、462 个可核对数值、6 项缺口说明 |
| [`site/DATA-LEDGER.md`](site/DATA-LEDGER.md) | **权威数据总台账（单一文件）**：全部准确数值 + 每项官方出处 + 复核修正记录 + 在线站点同步清单；供外部 AI 直接核对使用 |
| [`site/PROJECT-SUMMARY.md`](site/PROJECT-SUMMARY.md) | **项目总结**：定位、现状快照、核心结论、里程碑与已知缺口 |
| [`site/AI-HANDOFF.md`](site/AI-HANDOFF.md) | **AI 交接文档**：硬规则、数据模型、重跑命令、常见任务 SOP、校验清单与历史坑 |
| [`site/METHODS.md`](site/METHODS.md) | **方法台账**：指标定义、估算公式、适用边界 |
| [`site/TOOLS.md`](site/TOOLS.md) | **工具台账**：生成器输入输出与重跑命令 |
| [`site/ABOUT.md`](site/ABOUT.md) | 仓库 About / Topics 元数据与关键词 |

---

## 方法论：为什么没有一张「总排行榜」

核查 16 家量化发布方后发现：**没有任何一个测试被全部发布方用同一口径测过**。

> **一条曲线锁定一个发布方的单一协议。跨曲线只看形状、拐点与相对位置，不比绝对高度。**

详见 [`site/METHODS.md`](site/METHODS.md)。

---

## 开源协议

- **代码（`site/tools`）**：[MIT](site/LICENSE) — 宽松、可商用、仅需保留署名。
- **数据（`site/assets` 与报告）**：[CC BY 4.0](site/LICENSE-DATA.md) — 数字来自各发布方原始页面，需署名原始出处；见 [`site/SOURCES.md`](site/SOURCES.md) 逐条归属。
- **不在本项目内**：原始模型权重与 benchmark 题目，版权归各自发布方。

---

## 数据与工具

<details>
<summary><b>重跑全部生成器</b></summary>

```bash
cd site
python tools/gen_quality_charts.py
python tools/gen_quality_doc.py
python tools/gen_bench_matrix.py
python tools/gen_single_metric.py
python tools/gen_unsloth_compare.py
python tools/gen_model_family_data.py
python tools/gen_decision.py
python tools/gen_test_explorer.py
python tools/gen_benchmark_est.py
python tools/gen_overview.py
python tools/gen_provenance.py
python tools/gen_ledger.py    # 生成 DATA-LEDGER.md 权威数据总台账
python tools/gen_matrix4d.py  # 分层选型矩阵数据（60 档重组）
python tools/gen_matrix4d_html.py
python tools/gen_matrix4d_overview.py
python tools/sync_embedded_data.py
python tools/sync_site_link.py
python tools/gen_png.py   # 需要 Chrome/Edge + Pillow，输出透明明暗 PNG
```

- `site/assets/` — 12 组数据目录（JSON）、100 张 SVG 与 100 张带仓库水印的透明 PNG
- `site/tools/` — 19 个 Python 生成器 + 3 个页面模板

完整逐项说明见 [`site/TOOLS.md`](site/TOOLS.md)。

</details>

---

## 补充：质量与体积曲线

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/quality/quality-top1-vs-size-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/quality/quality-top1-vs-size.png">
  <img alt="跨模型 Top-1 一致率与 GGUF 体积前沿，虚线为 24GB 显存上限" src="site/assets/quality/quality-top1-vs-size.png">
</picture>

每条曲线 = 一个发布方 + 一套协议。横轴 GGUF 体积，纵轴 Top-1 一致率，虚线为 24GB 显存上限。
**跨曲线只看形状、拐点和相对位置，不比绝对高度**——语料、窗口与参考基线各家不同。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/quality/quality-kld-vs-size-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/quality/quality-kld-vs-size.png">
  <img alt="KLD 与 GGUF 体积关系图" src="site/assets/quality/quality-kld-vs-size.png">
</picture>

KLD 越低越接近原模型。注意参照对象不同（BF16 / FP16 / Q8_0 / 禁版自身），不可直接横比。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/quality/quality-qwen4-21tiers-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/quality/quality-qwen4-21tiers.png">
  <img alt="Qwen4 全 21 档保真度逐档曲线" src="site/assets/quality/quality-qwen4-21tiers.png">
</picture>

同一模型、同一协议下的逐档曲线，才是可靠的选型依据。

---

## 状态

**已完成**

- 中英报告与静态 SVG 快照同步；英文矩阵报告使用独立英文 SVG，双语字段写在数据源中，重跑生成器不退化。
- 2026-12-06 补数：QUASAR Inkling 六项基准补齐到 8 档、保真度到 12 档；新增 bartowski 27B、Unsloth Inkling、ngquocvinh / bartowski Qwen4 共 4 组可核对文本表。
- 2026-12-06 新增选型对决器与测试探索器：把两级估算方法落到 76 行量化数据；官方 12 项与机构自测只有 GPQA 一项交集，探索器按 32 个测试分别展示并对 31 项缺口照实标注。
- 2026-12-06 新增按基准估算图：12 项基准 × 中英/明暗 4 版本；全站 100 张图均为透明 PNG 并带仓库地址水印，随 GitHub 主题自动切换。
- 2026-12-06 新增综合选型总览：12 基准 × 5 系列（四原模型 + 粉红 Qwen4 ISTA GSQ-RCO）的分组柱状图，归一化到官方最高分=100，并给出 24GB 内平均达成率排名，放在页面最前便于快速筛选。
- 2026-12-06 新增 `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` 四档实测（IQ2_S / Q2_K_XL / IQ3_XXS / IQ3_S），在所有相关图表中用粉红色 `#d6336c` 与 Unsloth UD 橙色线区分；体积列按 On GPU 权重，n-gram 表单列为系统内存需求。
- 2026-12-06 逐项复核全部 19 组数据源：16 组与官方原文完全一致，1 组修正末位精度，1 组重建无出处数据（LAMQ），1 组因 Cloudflare 无法独立核实；详见 [来源台账的「逐项复核」](site/SOURCES.md)。
- 2026-12-08 新增分层选型矩阵：借鉴 `qwen4-35b-a3b-benchmarks` 的三层分类，把**模型**作为前置维度，做成 60 档的「模型 → 显存档位 → 量化档 → 发布方/评测口径」联动筛选页与静态总览图；只重组既有数据，不新增数字。
- 2026-12-20 新增模型进入估算图：Muse Glimmer 1.5-30B（tb/ds/fc/brief/auto 5 项）与 Mistral 5 Nano 95B（tb/fc/auto 3 项）按同名同协议官方分加入 12 张单基准估算图（`gen_benchmark_est.py`，虚线 + Top-1 保真度）与综合总览（`gen_overview.py`，7 系列 + 全 12 项 / 部分覆盖 / 共同 3 项均值）；其余缺失项留空不补。
- 2026-12-20 新增开放模型官方分全景：把 Muse Glimmer / Mistral Nano+Flash / DeepSeek V4.1-Flash / Kimi K3.1 Pro / Amazon Ergo / 腾讯 Hy4 等主要开放模型与本仓四款放在一张「模型 × 基准」热力矩阵，含交互视图 `open-models.html` 与中英明暗静态图。严格标注跨评测集/推理档/harness 不同，只作情报参考、不进估算线；空白=未公布不编造；证据等级🟢一手/🟡线索。生成器 `tools/gen_model_universe.py`，数据 `assets/model_universe/data.json`。
- 所有 HTML 内嵌数据由 `tools/sync_embedded_data.py` 从 JSON 同步，离线页面不会与数据源脱节。

**无法补齐（已在台账记录原因）**

1. Qwen3.8-27B Unsloth UD3.1 逐档 KLD/Top-1 — 官方仅发图片；已用 bartowski imatrix 24 档文本表作为可复现替代。
2. ISTA Flash-Next IQ3_S 的 zero-shot 均分 — 官方明示 `n/a`。
3. 量化档位的下游任务基准分 — 除 ISTA 与 Unsloth Qwen4 外，发布方普遍只给 BF16 分，跨模型拼接会混用协议。

> 数据核对时间：2026-12-20。引擎与量化档更新很快，引用数字请以链接原文为准。

**姊妹基准仓：** [qwen4-35b-a3b-benchmarks](https://github.com/lifeidle/qwen4-35b-a3b-benchmarks) · [mistral-5-nano-nemochonk-95b-benchmarks](https://github.com/lifeidle/mistral-5-nano-nemochonk-95b-benchmarks) · [muse-glimmer-1.5-30b-benchmarks](https://github.com/lifeidle/muse-glimmer-1.5-30b-benchmarks) · [llm-quant-benchmarks](https://github.com/lifeidle/llm-quant-benchmarks) · [qwen4-27b-flash-air-forecast](https://github.com/lifeidle/qwen4-27b-flash-air-forecast)

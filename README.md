> [!IMPORTANT]
> **This repository has been migrated to [speai/llm-quantization-benchmark](https://github.com/speai/llm-quantization-benchmark) and is no longer updated.** All future updates — models, quantization tiers, benchmark pages and the source ledger — live in the new repository and its site.
>
> - 🆕 **New repository**: https://github.com/speai/llm-quantization-benchmark
> - 🌐 **New live site (English)**: https://quant.specul.com/en/
> - 🌐 **New live site (中文)**: https://quant.specul.com/
> - 📊 **15 benchmark pages**: https://quant.specul.com/en/benchmark/
> - 🧾 **Source ledger**: https://quant.specul.com/en/benchmark/#ledger
>
> This repository remains online as a read-only archive of the earlier 6-model / 78-tier version ([old site](https://models.specul.com/benchmark/)).

### New repository lead chart · 5 models × 15 benchmarks

<p align="center">
<a href="https://quant.specul.com/en/"><picture>
<source media="(prefers-color-scheme: dark)" srcset="site/assets/migration/overview-en-dark.png">
<source media="(prefers-color-scheme: light)" srcset="site/assets/migration/overview-en.png">
<img src="site/assets/migration/overview-en.png" alt="New repository lead chart: 5 models × 15 benchmarks overview at unified tier Unsloth UD-Q2_K_XL" width="100%">
</picture></a>
</p>

Click the chart to open the new live site · [New repository](https://github.com/speai/llm-quantization-benchmark) · [15 benchmark pages](https://quant.specul.com/en/benchmark/) · [Source ledger](https://quant.specul.com/en/benchmark/#ledger)

---

# LLM Quant Benchmarks

**English** · [中文](README.zh.md) · Quantized LLM selection: fidelity · capability retention · Pareto frontier · the **kill zone**

`GGUF` `quantization` `KLD` `Top-1` `PPL` `benchmark` `Pareto frontier` `model selection` `Qwen4` `Qwen3.8` `Inkling` `local LLM` `provenance ledger`

---

## Selection overview

### Unified local-quant baseline (shared across repos)

> Every Benchmark repo leads with the same chart: X = GGUF size (log scale), Y = **estimated score after quantization** (full model score x tier fidelity). This answers "how much of the original score survives quantization" and shows the performance gap between models after quantizing; filled dots are quant tiers, hollow rings are the full-precision baseline, and the 24GB line marks a common single-GPU ceiling. Each repo's hardware map / engine matrix / quality ledger builds on this baseline with its own focus.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/unified/local-quant/unified-quant-dark-en.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/unified/local-quant/unified-quant-light-en.png">
  <img src="site/assets/unified/local-quant/unified-quant-light-en.png" alt="Estimated score after quantization: size x official score x fidelity">
</picture>

> Method (shared by all four benchmark repos and their panorama charts): full score = geometric mean of 6 common AA v5.0.2 subtests (AutomationBench / GDP.pdf / FrontierCode / Terminal-Bench 4.1 / TB-Science / HLE-Diamond), each normalized to best=100 - geometric mean penalizes weak spots, more comprehensive than a single composite; tier fidelity = Unsloth official GGUF Top-1 (vs each model's lossless/BF16); estimate = former x latter / 100. Qwen3.8-27B is dragged down by TB-Science=0.5 (index 23.4) and has no per-tier table, shown as full baseline only. Every input has a citable source; est is directional, not measured. All six models' sizes and sources in [data.json](site/assets/unified/local-quant/data.json).



<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/overview/overview-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/overview/overview-en.png">
  <img alt="Six-model overview across 12 benchmarks: grouped bars and average attainment" src="site/assets/overview/overview-en.png">
</picture>

> **How to read**: the best official score on each benchmark is 100; each bar is the model's estimated attainment with its best tier within 24GB. Bars near 100 stay close to the top performance on that benchmark; the average bars below rank models at a glance.
> **2026-12-20 extension**: Muse Glimmer 1.5-30B (Meta official same-protocol table, 5 aligned items: tb / ds / fc / brief / auto) and Mistral 5 Nano 95B (AA v5.0.2 official table, 3 items: tb / fc / auto) are added where they published an aligned score; gaps stay blank. The bottom block lists the new models' partial-coverage averages separately, and the chart also prints a like-for-like common-3 (tb / fc / auto) mean — only those 3 items are aligned across all series; the full-12 mean applies to the original series only.
> **Fidelity protocols differ across models — direction only, not citable absolute scores**. Flash-Next starts at 66GB and Nano at 26.8GB, both over a single 24GB card; Muse uses UD-Q5_K_XL 21.78GB within 24GB. Muse / Nano fidelity uses Unsloth Top-1 (no per-tier downstream-retention text table), a different layer from the four models' downstream retention.
> 📊 **For finer per-model / per-provider / per-tier comparisons:** [online benchmark site](https://models.specul.com/benchmark/) — 12 dedicated interactive benchmark pages with the full provenance ledger.

### Open-model official-score panorama (10+ models, cross-protocol reference)

> Muse Glimmer 1.5, Mistral 5 Nano / Flash, DeepSeek V4.1-Flash, Kimi K3.1 Pro, Amazon Ergo, Tencent Hy4 and the four in-repo models on one board - see at a glance who has scores on which benchmark and who leads. **These scores come from different publishers / reasoning efforts / harnesses, not one ruler - reference only, no citable absolute comparison**; blank = not published, never fabricated. Exception: Muse's tb / ds / fc / brief / auto (5 items) and Nano's tb / fc / auto (3 items) are same-name / same-protocol and enter the per-benchmark estimate charts below as dashed series (Unsloth Top-1 fidelity, direction only).

**[▶ Open the interactive panorama](site/open-models.html)** (model x benchmark heatmap; toggle normalized / raw, filter to in-repo models, per-model sources and evidence grades):

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/model_universe/matrix-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/model_universe/matrix-en.png">
  <img alt="Open-model official-score panorama: model x benchmark heatmap" src="site/assets/model_universe/matrix-en.png">
</picture>

> Data, source URLs and evidence grades in [model_universe/data.json](site/assets/model_universe/data.json). The rigorous same-protocol estimates remain the overview and per-benchmark charts above.

---

## Layered selection matrix (pick a model first)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/matrix4d/overview-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/matrix4d/overview-en.png">
  <img alt="Four-model layered selection matrix: pick a model, then narrow by VRAM tier, quantization and publisher/protocol" src="site/assets/matrix4d/overview-en.png">
</picture>

> 🚀 **Try it online (recommended)**: [Layered Selection Matrix · live demo](https://models.specul.com/benchmark/matrix4d.html) — no download needed; pick models and filters right in the browser and watch the dot plot redraw in real time.
> **How to read**: pick a model in the [offline interactive page](site/matrix4d.html) first; the tag groups below then show only values that model actually has. Narrow further by L1 VRAM tier x L2 quant family/bit width x L3 publisher/protocol. Multiple tags inside one layer are OR; across layers are AND. The filtered set is instantly redrawn as a large **size x fidelity dot plot** (green zone = within 24GB and fidelity >= 98%, color-coded points with label avoidance; hover for details, click to lock to the table). Headers are sortable and every row links back to its same-protocol chart and source.
> All 60 tiers come from the existing authoritative ledger — no new numbers. Fidelity protocols differ across models, so compare direction only.

---

## Estimated performance by benchmark

> **How to read**: one chart per benchmark. The four original models' official BF16 scores are drawn as dashed reference lines; each quantization tier is estimated as *official score × that tier's fidelity*.
> **2026-12-20 addition**: Muse Glimmer 1.5-30B (Meta official table; only tb / ds / fc / brief / auto are same-name / same-protocol; chart and video use different protocols, others unpublished) and Mistral 5 Nano 95B (AA v5.0.2 table; only tb / fc / auto; brief is percent-scale, not Elo) are drawn as **dashed series** on the aligned benchmarks; gaps stay blank, and the other 7 / 9 charts still show only the four models. Neither has a per-tier downstream-retention text table, so their fidelity is Unsloth UD Top-1 agreement — a different layer from the four models' downstream accuracy retention; direction only.
> Fidelity is the geometric mean of the tier's per-test retention inside its own publisher panel (100 = parity with that panel's baseline); for the new models Top-1 is token-level agreement (Muse vs BF16; Nano vs UD-Q8_K_XL lossless). **Protocols differ across models — direction only, not quotable absolute scores.**

### GPQA

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/gpqa-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/gpqa-en.png">
  <img alt="Estimated GPQA performance from official scores times quantization fidelity" src="site/assets/benchmark_est/gpqa-en.png">
</picture>

The only benchmark with both official four-model scores and quantization measurements; official GPQA and ISTA GPQA-D use different question subsets, so read them separately.

### DeepSWE v1.1

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/ds-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/ds-en.png">
  <img alt="Estimated DeepSWE v1.1 performance" src="site/assets/benchmark_est/ds-en.png">
</picture>

### Terminal Bench 4.1

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/tb-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/tb-en.png">
  <img alt="Estimated Terminal Bench 4.1 performance" src="site/assets/benchmark_est/tb-en.png">
</picture>

### APEX Agents 1.1

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/apex-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/apex-en.png">
  <img alt="Estimated APEX Agents 1.1 performance" src="site/assets/benchmark_est/apex-en.png">
</picture>

### FrontierCode 2.0

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/fc-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/fc-en.png">
  <img alt="Estimated FrontierCode 2.0 performance" src="site/assets/benchmark_est/fc-en.png">
</picture>

### NL2Repo

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/nl-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/nl-en.png">
  <img alt="Estimated NL2Repo performance" src="site/assets/benchmark_est/nl-en.png">
</picture>

### Work360

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/work-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/work-en.png">
  <img alt="Estimated Work360 performance" src="site/assets/benchmark_est/work-en.png">
</picture>

### AutomationBench-AA

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/auto-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/auto-en.png">
  <img alt="Estimated AutomationBench-AA performance" src="site/assets/benchmark_est/auto-en.png">
</picture>

### HealthBench Pro

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/health-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/health-en.png">
  <img alt="Estimated HealthBench Pro performance" src="site/assets/benchmark_est/health-en.png">
</picture>

### Chartography

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/chart-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/chart-en.png">
  <img alt="Estimated Chartography performance" src="site/assets/benchmark_est/chart-en.png">
</picture>

### VideoIndex

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/video-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/video-en.png">
  <img alt="Estimated VideoIndex performance" src="site/assets/benchmark_est/video-en.png">
</picture>

### AA-Briefcase (Elo)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/benchmark_est/brief-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/benchmark_est/brief-en.png">
  <img alt="Estimated AA-Briefcase Elo performance" src="site/assets/benchmark_est/brief-en.png">
</picture>

Elo scores (~1200–1600) use a different scale from percentages; proportional conversion is directional only.

---

## Measured results by model

> The section above is cross-benchmark estimation. Below are **measured scores inside a single-protocol panel**, for decisions such as Q4 versus Q5 within one model.

### Qwen4-35B-A3B · Unsloth UD v3.1

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/bench_matrix/bm-qwen4-ud-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/bench_matrix/bm-qwen4-ud-en.png">
  <img alt="Measured scores for Qwen4 Unsloth UD quantization tiers" src="site/assets/bench_matrix/bm-qwen4-ud-en.png">
</picture>

### Qwen4-35B-A3B · ISTA GSQ-RCO (new, pink)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/bench_matrix/bm-qwen4-gsq-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/bench_matrix/bm-qwen4-gsq-en.png">
  <img alt="Measured scores for four Qwen4 ISTA GSQ-RCO tiers, shown in pink" src="site/assets/bench_matrix/bm-qwen4-gsq-en.png">
</picture>

### Qwen4 official four-model same-protocol table

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/bench_matrix/bm-qwen4-official-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/bench_matrix/bm-qwen4-official-en.png">
  <img alt="Official same-protocol benchmark scores for four Qwen4-family models" src="site/assets/bench_matrix/bm-qwen4-official-en.png">
</picture>

### Qwen3.8-27B · ISTA GSQ-RCO

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/bench_matrix/bm-q27-gsq-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/bench_matrix/bm-q27-gsq-en.png">
  <img alt="Measured scores for Qwen3.8-27B ISTA tiers" src="site/assets/bench_matrix/bm-q27-gsq-en.png">
</picture>

### Qwen3.8-27B · KLX

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/bench_matrix/bm-q27-klx-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/bench_matrix/bm-q27-klx-en.png">
  <img alt="Measured scores for Qwen3.8-27B KLX tiers" src="site/assets/bench_matrix/bm-q27-klx-en.png">
</picture>

### Qwen3.8-27B · superalesha

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/bench_matrix/bm-q27-superalesha-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/bench_matrix/bm-q27-superalesha-en.png">
  <img alt="Measured scores for Qwen3.8-27B superalesha tiers" src="site/assets/bench_matrix/bm-q27-superalesha-en.png">
</picture>

### Qwen3.8-Flash-Next · ISTA GSQ

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/bench_matrix/bm-flash-gsq-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/bench_matrix/bm-flash-gsq-en.png">
  <img alt="Measured scores for Qwen3.8-Flash-Next ISTA tiers" src="site/assets/bench_matrix/bm-flash-gsq-en.png">
</picture>

### Inkling-2-Mini · QUASAR, six tasks

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/bench_matrix/bm-ink-quasar-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/bench_matrix/bm-ink-quasar-en.png">
  <img alt="Measured scores for Inkling-2-Mini QUASAR tiers" src="site/assets/bench_matrix/bm-ink-quasar-en.png">
</picture>

### Inkling-2-Mini · LAMQ

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/bench_matrix/bm-ink-lamq-en-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/bench_matrix/bm-ink-lamq-en.png">
  <img alt="Measured scores for Inkling-2-Mini LAMQ tiers" src="site/assets/bench_matrix/bm-ink-lamq-en.png">
</picture>

### Capability retention versus size

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/quality/quality-retention-vs-size-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/quality/quality-retention-vs-size.png">
  <img alt="Capability retention versus GGUF size and the Pareto frontier" src="site/assets/quality/quality-retention-vs-size.png">
</picture>

The "kill zone" is the region dominated on every axis by something smaller, faster or more accurate. For a fixed VRAM budget, only points on the Pareto frontier are worth choosing.

---

## Interactive tools

- 🌐 [Online benchmark site](https://models.specul.com/benchmark/) — 12 benchmarks, each with its own page; filter by model, provider and VRAM tier, with the full provenance ledger and gap notes
- 🚀 [Live layered matrix](https://models.specul.com/benchmark/matrix4d.html) / [`site/matrix4d.html`](site/matrix4d.html) — **layered selection matrix**: pick a model first, then narrow by VRAM tier x quant tier x publisher/protocol; filters instantly redraw a size x fidelity dot plot (60 sortable, source-linked tiers)
- [`site/decision.html`](site/decision.html) — head-to-head selector: compare any two candidates, switch between two scoring lenses, and test whether the winner's current score beats the loser's theoretical ceiling (4 models / 60 tiers / 9 panels)
- [`site/test-explorer.html`](site/test-explorer.html) — test-dimension explorer: 32 tests, one page each, official scores and publisher retention shown side by side
- [`site/index.html`](site/index.html) — entry point for all eight explorers

> ⚠️ Estimated scores splice together different protocols. Use them only to judge "clearly better / close enough", never as citable absolutes.
> The only overlap between the 12 official tasks and quantization measurements is GPQA, and even there the question subsets differ. Every other gap is marked as such rather than filled with an estimate.

---

## Reports and ledger

| Document | Contents |
|---|---|
| [`site/QUALITY_COMPARISON.en.md`](site/QUALITY_COMPARISON.en.md) / [ZH](site/QUALITY_COMPARISON.md) | Full cross-model quality tables with sources |
| [`site/BENCHMARK_MATRIX.en.md`](site/BENCHMARK_MATRIX.en.md) / [ZH](site/BENCHMARK_MATRIX.md) | Same-test absolute score matrix |
| [`site/SOURCES.en.md`](site/SOURCES.en.md) / [ZH](site/SOURCES.md) / [interactive](site/sources.html) | **Provenance ledger**: 22 source groups, 462 verifiable numbers, 6 documented gaps |
| [`site/DATA-LEDGER.md`](site/DATA-LEDGER.md) | **Authoritative data ledger (single file)**: every adopted number with its official source, audit corrections, and an online-site sync checklist — for direct AI cross-checking |
| [`site/PROJECT-SUMMARY.md`](site/PROJECT-SUMMARY.md) | **Project summary** (Chinese): positioning, current snapshot, key conclusions, milestones and gaps |
| [`site/AI-HANDOFF.md`](site/AI-HANDOFF.md) | **AI handoff** (Chinese): hard rules, data model, rerun commands, task SOPs, checks and historical traps |
| [`site/METHODS.md`](site/METHODS.md) | **Method ledger**: metric definitions, estimation formula, limits |
| [`site/TOOLS.md`](site/TOOLS.md) | **Tool ledger**: generator inputs, outputs and rerun commands |
| [`site/ABOUT.md`](site/ABOUT.md) | Repository About / Topics metadata and keywords |

---

## Why there is no single leaderboard

After checking 16 quantization publishers: **no single test was run by every publisher under the same protocol**.

> **One curve locks to one publisher's single protocol. Across curves, read shape, knees and relative position — never absolute height.**

See [`site/METHODS.md`](site/METHODS.md).

---

## License

- **Code (`site/tools`)**: [MIT](site/LICENSE) — permissive, commercial use allowed, attribution required.
- **Data (`site/assets` and reports)**: [CC BY 4.0](site/LICENSE-DATA.md) — numbers come from publishers' original pages and must credit them; see the per-item attribution in [`site/SOURCES.md`](site/SOURCES.md).
- **Not included**: original model weights and benchmark tasks, which remain the property of their respective publishers.

---

## Data and tools

<details>
<summary><b>Rerun every generator</b></summary>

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
python tools/gen_ledger.py    # builds DATA-LEDGER.md, the authoritative data ledger
python tools/gen_matrix4d.py  # layered matrix data (60 tiers regrouped)
python tools/gen_matrix4d_html.py
python tools/gen_matrix4d_overview.py
python tools/sync_embedded_data.py
python tools/sync_site_link.py
python tools/gen_png.py   # Chrome/Edge + Pillow; writes transparent light/dark PNGs
```

- `site/assets/` — 12 data directories (JSON), 100 SVGs and 100 transparent PNGs with the repo watermark
- `site/tools/` — 19 Python generators and 3 page templates

Full per-tool details are in [`site/TOOLS.md`](site/TOOLS.md).

</details>

---

## Appendix: quality and size curves

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/quality/quality-top1-vs-size-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/quality/quality-top1-vs-size.png">
  <img alt="Cross-model Top-1 agreement versus GGUF file size, with the 24GB VRAM ceiling marked" src="site/assets/quality/quality-top1-vs-size.png">
</picture>

Each curve is one publisher plus one protocol. X-axis: GGUF size; Y-axis: Top-1 agreement; dashed line: 24GB VRAM ceiling.
**Across curves, read only shape, knees and relative position — never absolute height**: corpora, context windows and reference baselines differ.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/quality/quality-kld-vs-size-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/quality/quality-kld-vs-size.png">
  <img alt="KLD versus GGUF file size across quantization tiers" src="site/assets/quality/quality-kld-vs-size.png">
</picture>

Lower KLD means closer to the source model. The reference itself differs (BF16 / FP16 / Q8_0 / the banned release itself), so direct comparison is not valid.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="site/assets/quality/quality-qwen4-21tiers-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="site/assets/quality/quality-qwen4-21tiers.png">
  <img alt="Tier-by-tier fidelity curve for all 21 Qwen4 quantization tiers" src="site/assets/quality/quality-qwen4-21tiers.png">
</picture>

Only a tier-by-tier curve under the same model and the same protocol is a reliable basis for a decision.

---

## Status

**Done**

- Chinese/English reports and static SVG snapshots stay in sync; the English matrix report uses its own English SVGs, bilingual fields live in the data sources, and rerunning generators does not regress them.
- 2026-12-06 data fill: QUASAR Inkling expanded to 8 tiers across six benchmarks and 12 fidelity tiers; four new verifiable text tables (bartowski 27B, Unsloth Inkling, ngquocvinh / bartowski Qwen4).
- 2026-12-06 added the decision matcher and test explorer: the two-level estimation method applied to 76 quantization rows; only GPQA overlaps between the 12 official tasks and publisher self-tests, and the explorer pages out 32 tests with 31 gaps explicitly marked.
- 2026-12-06 added per-benchmark estimates: 12 benchmarks × zh/en × light/dark; all 100 charts are transparent PNGs stamped with the repository address and switch with the GitHub theme.
- 2026-12-06 added the selection overview: a grouped bar chart of 12 benchmarks x 5 series (four original models plus the new pink Qwen4 ISTA GSQ-RCO) normalized to best-official=100, plus an average-attainment ranking within 24GB, placed first for quick screening.
- 2026-12-06 added `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` with four measured tiers (IQ2_S / Q2_K_XL / IQ3_XXS / IQ3_S), drawn in pink `#d6336c` to distinguish it from the orange Unsloth UD line across every chart; sizes are On GPU weights, with the n-gram table listed separately as system-RAM demand.
- 2026-12-06 re-audited all 19 source groups: 16 matched the official tables exactly, 1 precision-corrected, 1 rebuilt after its figures could not be traced (LAMQ), 1 not independently verifiable behind Cloudflare — see the ledger's [re-audit section](site/SOURCES.en.md).
- 2026-12-08 added the layered selection matrix: borrowing the three-tier approach from `qwen4-35b-a3b-benchmarks` and putting **model** in front, the 60 tiers can now be filtered as model -> VRAM tier -> quant -> publisher/protocol, with an interactive page and static overview. Data is regrouped only; no new numbers.
- 2026-12-20: New models enter the estimate charts - Muse Glimmer 1.5-30B (5 aligned items: tb/ds/fc/brief/auto) and Mistral 5 Nano 95B (3 items: tb/fc/auto) are added to the 12 per-benchmark estimate charts (`gen_benchmark_est.py`, dashed series with Top-1 fidelity) and the selection overview (`gen_overview.py`, 7 series + full-12 / partial-coverage / common-3 means); missing items stay blank, never imputed.
- 2026-12-20: Added open-model official-score panorama - Muse Glimmer / Mistral Nano+Flash / DeepSeek V4.1-Flash / Kimi K3.1 Pro / Amazon Ergo / Tencent Hy4 alongside the four in-repo models in a model x benchmark heatmap, with interactive `open-models.html` and zh/en light/dark static charts. Cross-protocol differences flagged; reference only, excluded from estimate lines; blanks = not published; evidence grades green/yellow. Generator `tools/gen_model_universe.py`, data `assets/model_universe/data.json`.
- All embedded HTML data is synchronized from JSON by `tools/sync_embedded_data.py`, so offline pages never drift from the data sources.

**Cannot be filled (reasons recorded in the ledger)**

1. Qwen3.8-27B Unsloth UD3.1 per-tier KLD/Top-1 — the publisher released images only; bartowski's imatrix 24-tier text table is used as a reproducible substitute.
2. ISTA Flash-Next IQ3_S zero-shot mean — explicitly marked `n/a` by the publisher.
3. Downstream benchmark scores for quantized tiers — apart from ISTA and Unsloth Qwen4, publishers generally publish BF16 only; cross-model splicing would mix protocols.

> Data checked 2026-12-20. Engines and quantization tiers move quickly — always cite the linked original source.

**Sister benchmark repos:** [qwen4-35b-a3b-benchmarks](https://github.com/lifeidle/qwen4-35b-a3b-benchmarks) · [mistral-5-nano-nemochonk-95b-benchmarks](https://github.com/lifeidle/mistral-5-nano-nemochonk-95b-benchmarks) · [muse-glimmer-1.5-30b-benchmarks](https://github.com/lifeidle/muse-glimmer-1.5-30b-benchmarks) · [llm-quant-benchmarks](https://github.com/lifeidle/llm-quant-benchmarks) · [qwen4-27b-flash-air-forecast](https://github.com/lifeidle/qwen4-27b-flash-air-forecast)

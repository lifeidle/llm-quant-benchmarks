# 工具台账 · Tools Ledger

> 19 个 Python 生成器 + 3 个页面模板。全部在仓库根目录运行，无第三方 Python 依赖（标准库即可）。
> 版本：2026-12-06

---

## 一、依赖关系

```
assets/bench_matrix/data.json
   ├─→ gen_bench_matrix.py ──→ 9 面板 SVG（中英 × 明暗）+ BENCHMARK_MATRIX.md/.en.md
   ├─→ gen_single_metric.py ──→ assets/single_metric/data.json
   │      └─→ gen_model_family_data.py ──→ assets/model_family/data.json
   └─→ gen_decision.py ──→ assets/decision/data.json → decision.html

assets/quality/data.json
   ├─→ gen_quality_charts.py ──→ quality SVG × 8 + quality-explorer.html
   └─→ gen_quality_doc.py ──→ QUALITY_COMPARISON.md/.en.md

手工核实数据 ──→ gen_unsloth_compare.py ──→ assets/unsloth_compare/data.json
assets/quant_orgs/data.json ──→ quant-orgs.html（无生成器，数据直接内嵌）

assets/decision/data.json ──→ tools/decision_template.html ──→ decision.html
assets/test_explorer/data.json ──→ tools/test-explorer-template.html ──→ test-explorer.html

全部 JSON ──→ gen_provenance.py ──→ assets/provenance/data.json + SOURCES.md/.en.md + sources.html
6 组 JSON ──→ sync_embedded_data.py ──→ 同步进 6 个旧 HTML 的 const DATA 块

assets/decision/data.json + bench_matrix + provenance
   ├─→ gen_matrix4d.py ──→ assets/matrix4d/data.json（60 档，模型前置 + 三层标签）
   │      ├─→ gen_matrix4d_html.py + matrix4d_template.html ──→ matrix4d.html
   │      └─→ gen_matrix4d_overview.py ──→ assets/matrix4d/overview*.svg（中英 × 明暗）
```

> `decision.html` / `test-explorer.html` 用 `const D`，由各自生成器内嵌，不被 `sync_embedded_data.py` 覆盖。

---

## 二、逐项说明

| # | 生成器 | 输入 | 输出 | 作用 |
|---|---|---|---|---|
| 1 | `gen_quality_charts.py` | `assets/quality/data.json` | 4 组质量 SVG（明暗各 4）+ `quality-explorer.html` | 跨模型 Top-1 / KLD / 保持率 / 准确率曲线；超轴档位断线跳过 |
| 2 | `gen_quality_doc.py` | `assets/quality/data.json` | `QUALITY_COMPARISON.md` / `.en.md` | 双语质量明细表，按语言取 `caveats` / `caveatsEn` 等字段 |
| 3 | `gen_bench_matrix.py` | `assets/bench_matrix/data.json` | 36 张基准 SVG + `BENCHMARK_MATRIX.md` / `.en.md` | 9 面板绝对分矩阵 + 相对基线表 + 连线图；PPL 方向单独处理 |
| 4 | `gen_single_metric.py` | `assets/bench_matrix/data.json` | `assets/single_metric/data.json` | 重排为「单测试 → 体积 × 得分多模型曲线」 |
| 5 | `gen_unsloth_compare.py` | 脚本内核实数据 | `assets/unsloth_compare/data.json` | Unsloth 同源四模型量化质量对比 |
| 6 | `gen_model_family_data.py` | `assets/single_metric/data.json` | `assets/model_family/data.json` | 四主模型 + 第三方派生模型逐测试图数据 |
| 7 | `gen_decision.py` | bench + quality data | `assets/decision/data.json` + `decision.html` | 两级估算对决器，4 模型 / 60 档 / 9 面板 / 40 同源点 |
| 8 | `gen_test_explorer.py` | bench + quality data | `assets/test_explorer/data.json` + `test-explorer.html` | 32 测试逐个成页，官方分与量化保持率分图展示 |
| 9 | `sync_embedded_data.py` | 6 组 JSON | 6 个 HTML 的 `const DATA` 块 | 保证离线页面与数据源不脱节；同时做页脚文案修复 |
| 10 | `gen_provenance.py` | 全部数据 JSON | `assets/provenance/data.json` + `SOURCES.md` / `.en.md` + `sources.html` | 数据来源与缺口台账 |
| 11 | `gen_benchmark_est.py` | bench + decision + test_explorer + model_universe + unified data | `assets/benchmark_est/` 48 张 SVG（12 基准 × 中英 × 明暗） | 按基准出图：四模型官方分 × 逐档保真度 = 估算性能；Muse / Nano 同名同协议项（5 / 3 项）以虚线加入（Top-1 保真度，仅对应基准出现） |
| 12 | `gen_overview.py` | bench + decision + test_explorer + model_universe + unified data | `assets/overview/` 4 张 SVG（中英 × 明暗） | 综合选型总览：12 基准 × 7 系列（四原模型 + Qwen4 ISTA + Muse / Nano 部分覆盖）分组柱状图 + 全 12 项均值 / 新模型部分覆盖均值 / 共同 3 项均值，归一化到官方最高分=100 |
| 13 | `gen_png.py` | 全部 SVG | 100 张透明 PNG（带主题化仓库地址水印） | 去掉 SVG 背景矩形与图内仓库地址行后 Chrome 无头透明渲染，Pillow 加亮/暗底部水印；**所有 100 张 SVG 与 100 张 PNG 均含仓库地址**；需 Chrome/Edge + Pillow |
| 14 | `sync_site_link.py` | 12 个 HTML + ABOUT.md | 在线基准分析站链接块 | 幂等注入 `https://models.specul.com/benchmark/` 到所有页面、模板与 Website 字段，标记注释防重复；生成器重跑后需再跑本脚本 |
| 15 | `audit_sources.py` | 本地 quality JSON + 官方原文 markdown | `AUDIT.md` + `audit-results.json` | 核对工具：把本地数值与发布方原文表逐项比对（KLD 数值容差、top-1 精度）；原文需先下载到 `/tmp/verify` |
| 16 | `gen_ledger.py` | 全部数据 JSON + audit.json | `DATA-LEDGER.md` | **权威数据总台账（单一文件）**：官方分、60 档保真度、9 面板逐格值、质量曲线、22 组来源、6 项缺口、复核修正、在线站点同步清单（含可直接替换的 60 档 tiers JSON）；供外部 AI 直接核对 |
| 17 | `gen_matrix4d.py` | decision + bench_matrix + provenance data | `assets/matrix4d/data.json` | 分层选型矩阵唯一数据源：60 档重组为「模型（前置）× L1 显存档位 × L2 量化族/位宽 × L3 发布方/评测口径」，只打标签不新增数字 |
| 18 | `gen_matrix4d_html.py` | `assets/matrix4d/data.json` + `matrix4d_template.html` | `matrix4d.html` | 离线自包含联动页：先选模型，标签组随模型动态重建；层内或、层间且；筛选结果即时重绘为大型体积×保真度点阵图（甜点区/标签避让/悬停详情/点击锁定表格）；表头排序，逐行跳同协议图与来源 |
| 19 | `gen_matrix4d_overview.py` | `assets/matrix4d/data.json` | `assets/matrix4d/` 4 张 SVG（中英 × 明暗） | 静态总览：四模型卡 + 三层标签分布 + 口径红线，供 README 与无 JS 场景阅读 |

### 页面模板

| 模板 | 配套生成器 | 说明 |
|---|---|---|
| `tools/decision_template.html` | `gen_decision.py` | 对决器 HTML 骨架，`const D = __DATA__` 占位 |
| `tools/test-explorer-template.html` | `gen_test_explorer.py` | 测试探索器 HTML 骨架，含 `__DATA__` / `__DATE__` 占位 |
| `tools/matrix4d_template.html` | `gen_matrix4d_html.py` | 分层选型矩阵 HTML 骨架，`const D = __DATA__` 占位 |

---

## 三、重跑命令

```bash
# 仓库根目录
python tools/gen_quality_charts.py
python tools/gen_quality_doc.py
python tools/gen_bench_matrix.py
python tools/gen_single_metric.py
python tools/gen_unsloth_compare.py
python tools/gen_model_family_data.py
python tools/gen_decision.py
python tools/gen_test_explorer.py
python tools/sync_embedded_data.py
python tools/gen_provenance.py
python tools/gen_benchmark_est.py
python tools/gen_overview.py
python tools/gen_ledger.py
python tools/gen_matrix4d.py
python tools/gen_matrix4d_html.py
python tools/gen_matrix4d_overview.py
python tools/sync_site_link.py
python tools/gen_png.py      # 需 Chrome/Edge + Pillow
```

顺序建议：先 1–6（数据与图表），再 7–8（派生页面），最后同步、台账、矩阵与 PNG。
实际上各脚本都直接读 `assets/` 的 JSON，任意顺序均可；但改了源数据后需重跑全部。

---

## 四、数据源清单

| 数据组 | 文件 | 内容 |
|---|---|---|
| 基准矩阵 | `assets/bench_matrix/data.json` | 9 面板、76 版本行的绝对分（含新增粉红 Qwen4 ISTA GSQ-RCO） |
| 质量曲线 | `assets/quality/data.json` | 4 模型 × 多发布方保真度曲线 |
| 单测试 | `assets/single_metric/data.json` | 21 测试项容量 × 得分 |
| 模型家族 | `assets/model_family/data.json` | 24 测试 × 四模型 + 派生 |
| Unsloth 对比 | `assets/unsloth_compare/data.json` | 同源四模型逐档 |
| 组织协议 | `assets/quant_orgs/data.json` | 16 家 × 19 项评测协议共同性 |
| 决策 | `assets/decision/data.json` | 60 档两级估算数据 |
| 测试探索 | `assets/test_explorer/data.json` | 32 测试聚合数据 |
| 台账 | `assets/provenance/data.json` | 22 组数据、462 数值、6 缺口 |
| 分层矩阵 | `assets/matrix4d/data.json` | 60 档按「模型 × L1 显存档位 × L2 量化族/位宽 × L3 发布方/评测口径」重组，不新增数字 |

---

## 五、校验清单

重跑后建议检查：

1. **英文文档无中文残留**：`QUALITY_COMPARISON.en.md` / `BENCHMARK_MATRIX.en.md` / `SOURCES.en.md`
2. **中英表格数值逐行一致**：抽取 `|` 开头行，比较数字序列
3. **内嵌数据同步**：6 个旧 HTML 的 `const DATA` 与对应 JSON 深度相等
4. **本地链接存在**：README / index / sources 中相对路径均可解析
5. **JS 无语法错误**：两个新页面的 `<script>` 可解析

---

## 六、许可

本目录下全部代码遵循 [MIT](LICENSE)；生成的数据遵循 [CC BY 4.0](LICENSE-DATA.md)。

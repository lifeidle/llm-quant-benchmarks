# AI 交接文档 · LLM Quant Benchmarks

> 交接时间：2026-12-09 · 接手 AI 请先完整读本文件，再动手改任何数据或生成器。
> 配套：[`PROJECT-SUMMARY.md`](PROJECT-SUMMARY.md)（项目全貌）、[`DATA-LEDGER.md`](DATA-LEDGER.md)（唯一权威数据快照）、[`METHODS.md`](METHODS.md)（方法边界）、[`TOOLS.md`](TOOLS.md)（生成器逐项说明）。
> 🚀 在线可交互体验：[四维分层选型矩阵](https://models.specul.com/benchmark/matrix4d.html) · [基准分析站](https://models.specul.com/benchmark/)（均未完全同步，见第 8 节，不可当数据源）。

---

## 0. 先读顺序

1. 本文件第 1 节「不可违背的规则」。
2. `DATA-LEDGER.md` 的第 1、3、6、8、9 章：方法、60 档清单、来源、复核修正、在线同步清单。
3. `METHODS.md` 全文。
4. `site/tools/gen_bench_matrix.py` 与 `site/tools/gen_decision.py`：理解面板与两级估算怎么落代码。
5. 仓库根目录的 `README.md` / `README.en.md`：确认对外呈现形状。

**不要先动在线站点。** `https://models.specul.com/benchmark/` 截至 2026-12-09 仍未完全同步（矩阵页有点阵图脚本但文案/配色旧、首页无 Qwen4 ISTA 面板），不是权威源。

---

## 1. 不可违背的规则

1. **不编数字。** 没有一手页面、没有文本表、不能独立访问的数据，宁可留空并写缺口原因。
2. **不从图片反读数字。** 官方只发图片时，标注缺口；可用同类文本表作替代，但要写明替代来源。
3. **一条曲线 = 一个发布方 + 一套协议。** 跨曲线只看形状、拐点和相对位置，不比绝对高度。
4. **跨模型估算只判方向。** `估算分 = 官方分 × 保真度 / 100` 是拼接结果，不可当可引用实测分；不出总排行榜。
5. **`DATA-LEDGER.md` 是对外唯一权威快照，但由 `gen_ledger.py` 生成。** 不要手改；改 JSON 后重跑生成器。
6. **根目录只有 3 项**：`README.md`、`README.en.md`、`site/`。新文档、脚本、临时文件一律放 `site/` 或 `.workbuddy/`。
7. **双语字段必须成对**：新增展示文本时同时写 `xxx` 与 `xxxEn`（如 `name`/`nameEn`、`protocol`/`protocolEn`、`caveat`/`caveatEn`）。英文文档不能有中文残留。
8. **颜色约定固定**，见第 4 节。新增系列必须用可区分颜色，并同时给亮色 / 暗色值。
9. **改源数据后重跑全部生成器**，再跑 `sync_embedded_data.py`、`sync_site_link.py`、`gen_ledger.py`、`gen_png.py`。只跑其中一个会留下不一致。
10. **本地没有 `.git` 目录。** 推送走 GitHub API；令牌只在环境变量里读取，绝不写进仓库或日志。

---

## 2. 目录与数据模型

```text
C:/Users/chenhua/Desktop/llm-kill-zone/
├── README.md                 中文首页，图片优先
├── README.en.md              英文首页
└── site/
    ├── index.html            本地探索器入口首页
    ├── matrix4d.html         分层选型矩阵（模型前置 + 标签联动 + 体积×保真度点阵图）
    ├── decision.html         选型对决器（生成器内嵌 const D）
    ├── test-explorer.html    测试探索器（生成器内嵌 const D）
    ├── benchmark-matrix.html 同协议面板页
    ├── quality-explorer.html 保真度曲线页
    ├── sources.html          来源交互页
    ├── ABOUT.md / TOOLS.md / METHODS.md / SOURCES.md / DATA-LEDGER.md
    ├── assets/
    │   ├── bench_matrix/data.json    9 面板 / 76 版本行
    │   ├── quality/data.json         KLD / Top-1 / 保持率曲线
    │   ├── decision/data.json        60 档两级估算
    │   ├── test_explorer/data.json   32 测试聚合
    │   ├── single_metric/data.json   单测试 → 体积 × 得分
    │   ├── model_family/data.json    四模型 + 派生模型
    │   ├── unsloth_compare/data.json 同源四模型
    │   ├── quant_orgs/data.json      16 家 × 19 项协议共同性
    │   ├── provenance/data.json      22 组来源 / 462 数值 / 6 缺口
    │   ├── provenance/audit.json     逐项复核：exact/fixed/corrected/unverifiable/summary
    │   ├── matrix4d/data.json        60 档四维标签：模型 + L1 显存 + L2 量化 + L3 发布方/口径
    │   └── matrix4d/overview*.png    中英 × 明暗 4 张静态总览
    └── tools/                        19 个生成器 + 3 个 HTML 模板（全部模板都在此，勿放 site/ 根目录）
```

> 备注：`.workbuddy/backups/` 只保留 `push_via_api.py`（推送参考）。2026-12-09 已清理旧 tar.gz 备份、README 重排脚本与 API patch JSON；临时快照在系统 temp `llm-kill-zone-backups-snapshot`。

### 关键 JSON 字段

| 文件 | 关键字段 |
|---|---|
| `bench_matrix/data.json` | `panels[].id/name/nameEn/group/color/provider/protocol/protocolEn/caveat/caveatEn/source/source2/baselineLabel/tests/rows`；`tests[]` 含 `key/name/nameEn/unit/unitEn/better/base`；`rows[]` 含 `name/nameEn/tag/tagEn/size/bpw/color/scores` |
| `quality/data.json` | `benchmark_retention[]`：`id/name/color/protocol/source/points[{q,gb,retention}]/collected` |
| `decision/data.json` | `quants[]`：`model/provider/q/gb/fidelity/panel/color/tag/primary` |
| `test_explorer/data.json` | `tests[].quant.lines[]`：`panel/color/points/model/provider/primary` |
| `provenance/data.json` | `entries[]`（一组 = 一个发布方 + 一套协议 + 一张原始表）、`gaps[]` |
| `provenance/audit.json` | `exact/fixed/corrected/unverifiable` 四组条目 + `summary` |

**数字口径不要混淆**：`SOURCES.md` / `DATA-LEDGER.md` 的 **462** 是入库可核对数值数；`audit.json` 的 **452** 是独立复核比对次数（含新增 Qwen4 ISTA 面板 25 格）。两者不是同一个指标，不要互相覆盖。

---

## 3. 标准重跑命令

在 `site/` 目录下执行：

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
python tools/gen_overview.py
python tools/gen_matrix4d.py
python tools/gen_matrix4d_html.py
python tools/gen_matrix4d_overview.py
python tools/sync_embedded_data.py
python tools/gen_provenance.py
python tools/sync_site_link.py
python tools/gen_ledger.py
python tools/gen_png.py
```

`gen_png.py` 需要 Chrome/Edge + Pillow。Windows 上 `cairosvg` 缺 DLL，历史上已改用 Chrome 无头透明渲染，不要回退。

重跑后目标状态：

```text
9 面板 / 76 版本行 / 60 档 / 22 组来源 / 462 台账数值 / 452 复核数值
100 SVG + 100 PNG
decision.html 4 模型 / 60 档 / 9 面板
```

---

## 4. 颜色与系列约定

| 系列 | 亮色 | 暗色 | 备注 |
|---|---|---|---|
| Qwen4 UD v3.1 | `#e8590c` | `#ff922b` | 原橙色线，不要改 |
| Qwen4 ISTA GSQ-RCO | `#d6336c` | `#ff6b9a` | 2026-12-07 新增，粉红 |
| Qwen3.8-27B | `#1c7ed6` | `#4cc9f0` | 蓝 |
| Flash-Next | `#7048e8` | `#b197fc` | 紫 |
| Inkling-2-Mini | `#2f9e44` | `#51cf66` | 绿 |

代码中的兼容点必须保留：

- `gen_bench_matrix.py` 用行内 `r.color`，不是只按 `PALETTE[idx]`。
- `benchmark-matrix.html` 用 `r.color || PAL[...]`。
- `tools/test-explorer-template.html` 用 `l.color || CMAP[...]`。
- `gen_benchmark_est.py` 按「模型 × 面板」分线，再用档位颜色；不能把两个机构合并成一条线。
- `gen_overview.py` 目前是 **7 系列**：四原模型 + 粉红 Qwen4 ISTA GSQ-RCO + Muse / Nano（仅同名同协议项，部分覆盖）；图例 4 列 × 2 行；新模型用虚线 / † 标识 Top-1 保真度（见 METHODS 第六节）。

---

## 5. 常见任务 SOP

### 5.1 新增一个量化面板 / 发布方

1. **验证来源**：打开官方模型卡或发布方页面，确认有一手文本表；记录 URL、协议、基线、体积口径；若用镜像，记录 `verified_via`。
2. **写入 `bench_matrix/data.json`**：新增唯一 `id`，设置 `group`、颜色、`tests[].base`、`rows[].scores` 和双语文本。体积列必须写明是 GGUF 文件、On GPU 权重还是含系统内存表。
3. **写入 `quality/data.json`**：有保持率数据时加一条 `benchmark_retention` series。
4. **改生成器映射**：
   - `gen_decision.py` 的 `PANEL_RULES`：声明 `model/provider/primary/baseline/note/tests/rule`；
   - `gen_test_explorer.py` 的 `PANEL_MODEL`：声明面板归属；
   - `gen_single_metric.py`：补颜色与系列映射；
   - `gen_benchmark_est.py`、`gen_overview.py`：加系列与颜色，必要时扩画布。
5. **登记复核**：`assets/provenance/audit.json` 加 `exact` 条目并更新 `summary`；`gen_provenance.py` 的 `added` 列表补一行说明。
6. **更新硬编码统计**：`gen_ledger.py` 的目录 / 标题 / 同步说明、`benchmark-matrix.html` 的顶栏、`index.html`、`README.md`、`README.en.md`、`ABOUT.md`、`TOOLS.md`。优先改成动态计算；改不完时全局 grep 旧数字。
7. **重跑全部命令**（第 3 节），再人工看新面板图、overview、benchmark_est、retention 四张 PNG。
8. **推送**（第 7 节），远程核验 `DATA-LEDGER.md`。

### 5.2 修正一个数字

1. 找到该数字所在 JSON，只改源数据，不改生成的 `.md` / `.html` / `.svg` / `.png`。
2. 在 `audit.json` 的 `corrected` 或 `fixed` 中写清「修正前 / 修正后 / 官方出处」。
3. 重跑全部命令并检查数字一致性。
4. 不要顺手「补齐」附近缺失单元格；官方没测就留空。

### 5.3 同步在线站点

1. 以 `DATA-LEDGER.md` 第 9 章为准，不要以线上页面为准。
2. 该章含可直接替换的 60 档 tiers JSON 与同步标记列。
3. 同步后重新抓 `https://models.specul.com/benchmark/` 核对：必须出现 Qwen4 ISTA GSQ-RCO 面板，且档位数、体积、保真度与台账一致。
4. 当前线上差异示例（2026-12-09 实测）：矩阵页 `matrix4d.html` 已有点阵图脚本可交互，但中文文案、98% 甜点线与粉红配色仍是旧版；首页没有 Qwen4 ISTA 面板，也不含 60 档统计。这些是待同步项，不是数据源。
5. 在线直达链接已写入中英 README 与 `ABOUT.md`，供用户直接体验；同步脚本 `sync_site_link.py` 注入的是首页 `https://models.specul.com/benchmark/`，两者不冲突。

### 5.4 维护分层选型矩阵（模型前置）

1. 唯一数据源是 `assets/matrix4d/data.json`，由 `gen_matrix4d.py` 从 decision + bench_matrix + provenance 重组；**不要手改**，也不要在里面新增数字。
2. 新增档位时先改 `assets/decision/data.json`，再重跑 `gen_matrix4d.py`。新量化族 / 位宽需要补 `gen_matrix4d.py` 的 `quant_tags()`，新面板需要补 `PANEL_PROTOCOL` 与 `PANEL_CHART`。
3. 模型是前置维度：`matrix4d.html` 切换模型时会清空已选标签并重建标签组，只显示该模型实际有的值。改动模板时务必保留这个联动逻辑。
3b. 点阵图逻辑写在 `tools/matrix4d_template.html` 内联 JS（`drawChart` / `svgGrid` / `showTip`）：`render()` 在每次筛选后调用 `drawChart(rows)`，坐标轴固定 `AX={x0:0,x1:90,y0:50,y1:105}`，甜点区=24GB 内且保真度≥98%，标签用 6 候选位避让、放不下就不画。改数据范围时需同步 `AX`；点颜色取 `r.modelColor`（粉红 GSQ-RCO 与橙色 UD 保持区分）。
4. `gen_matrix4d_html.py` 每次重跑都会覆盖 `matrix4d.html`，之后必须重跑 `sync_site_link.py` 重新注入在线站点链接。
5. 静态总览由 `gen_matrix4d_overview.py` 出中英 × 明暗 4 张 SVG，再由 `gen_png.py` 出 PNG；`gen_png.py` 的 glob 已包含 `assets/matrix4d/*.svg`。

### 5.5 推送到 GitHub

```bash
# 1. 读取凭证（只取变量，不要打印值）
#    C:\Users\chenhua\.config\gh_api_env\lifeidle.env
#    变量名：GH_TOKEN / GH_ACCOUNT

# 2. 准备暂存目录：只放 README.md、README.en.md、site/
#    例：C:\Users\chenhua\AppData\Local\Temp\llm-quant-stage

# 3. 参考脚本：.workbuddy/backups/push_via_api.py
#    注意：脚本里的 commit message 和默认 STAGE_ROOT 是历史值，必须改。
#    它用 full replacement tree，所以暂存目录必须包含完整仓库内容。

# 4. 推送后核验
#    https://raw.githubusercontent.com/lifeidle/llm-quant-benchmarks/main/site/DATA-LEDGER.md
```

历史原因：`github.com` 代理曾返回 502，`git push` 不可用；改用 GitHub API 写 Git 对象。最近提交：`998ae001`（点阵总图）、`d44e2fff`（在线矩阵链接入 README/ABOUT）、`a63d8333`（目录整理：模板归位 tools/）。

---

## 6. 校验清单

推送前逐条确认：

1. `grep -rn "55 档\|56 档\|8 面板\|66 版本\|18 组\|425 个\|427 个\|92 张"` 无旧统计残留。
2. `find assets -name '*.svg' | wc -l` 与 `*.png` 均为目标数量（当前 100 / 100）。
3. 每张 PNG 底部有仓库地址水印；SVG 内也有地址；不要把图内地址和水印叠成双重。
4. `QUALITY_COMPARISON.en.md` / `BENCHMARK_MATRIX.en.md` / `SOURCES.en.md` 无中文残留。
5. 中英对应表格的数字序列逐行一致。
6. 6 个旧 HTML 的 `const DATA` 与对应 JSON 深度相等；`decision.html` / `test-explorer.html` / `matrix4d.html` 的 `const D` 由各自生成器内嵌，不被覆盖。
7. `DATA-LEDGER.md` 首行统计与 `SOURCES.md`、`audit.json` 对齐；第 9 章同步清单含全部 60 档。
8. 抽查图片：`bm-qwen4-gsq.png`、`overview.png`、`gpqa.png`、`quality-retention-vs-size.png`；看颜色区分、图例拥挤、柱顶数字重叠、文字裁切。
9. 本地链接可解析；在线 raw 地址可被外部读取。
10. 3 个模板都在 `site/tools/`（`decision_template.html` / `test-explorer-template.html` / `matrix4d_template.html`），`site/` 根目录无残留模板；`.workbuddy/backups/` 只有 `push_via_api.py`。

---

## 7. 历史坑与决策记录

| 问题 | 结论 |
|---|---|
| GitHub 不按浏览器语言自动切 README | 顶部放中 / 英手动一键链接 |
| GitHub 亮 / 暗主题 | 用 `<picture>` + `prefers-color-scheme`，不用 JS |
| HF 429 / 502 | 用 `hf-mirror.com` raw、官方 raw 或 jina 代理；找不到可靠镜像就不补 |
| q27-superalesha Cloudflare | 无法独立核实，11 档从台账与图表移除 |
| cairosvg Windows 缺 DLL | 改 Chrome 无头透明渲染 |
| 综合图图例与排名条重叠 | 加大画布高度，图例分两行，柱顶字号调小 |
| benchmark_est 官方分数文字遮挡 | 移除图内分数文字，改由虚线图例说明 |
| PNG 双水印 | `gen_png.py` 先剥离 SVG 背景矩形与图内仓库地址行，再由 Pillow 加统一水印 |
| 根目录被塞脚本 | 用户明确要求根目录只留 README 中英 + `site/` |
| 图片格式 | 全部 PNG、透明、亮 / 暗主题，图下带仓库地址 |

---

## 8. 当前待办与风险

1. **在线站点未完全同步**：矩阵页可交互但文案/配色旧、首页无 Qwen4 ISTA 面板；以 `DATA-LEDGER.md` 第 9 章为准做同步，同步前不要把线上数字写回仓库。在线链接只作为体验入口对外提供。
2. **Qwen4 ISTA GSQ-RCO 口径特殊**：体积是 `On GPU` 权重；GGUF 文件另大 1.51GB；每档还需 40.96GB BF16 n-gram 表常驻系统内存；Q8_0 表未评测；IQ3_XXS 与 IQ3_S 差 0.35 分在误差内。任何新图都要保留这些说明。
3. **六个缺口仍然有效**：27B UD3.1 逐档 KLD/Top-1、Flash-Next IQ3_S zero-shot 均分、Qwen4 BFCL/视觉部分档、q27 300-task/agentic 空缺、社区 AWQ/GPTQ 无保真度、量化档下游任务分普遍缺失。
4. **文档统计硬编码较多**：`gen_ledger.py`、`benchmark-matrix.html`、`index.html`、README 中英、`ABOUT.md`、`TOOLS.md` 都可能出现旧数字；每次改数据后全局 grep。
5. **数据更新很快**：引用数字时以台账里的一手链接原文为准，并注明采集日期。

---

## 9. 交接确认

接手 AI 完成任何修改后，请在回复中明确写出：

- 改了哪些 JSON / 生成器 / 文档；
- 重跑了哪些命令；
- 数值统计从多少变成多少；
- 是否推送、commit SHA、远程核验结果；
- 仍未解决的风险或缺口。

不要把「应该好了」当作完成；以生成器输出、图片抽查和远程 raw 内容为准。

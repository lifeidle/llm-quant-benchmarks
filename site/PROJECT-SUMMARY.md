# LLM Quant Benchmarks · 项目总结

> 版本快照：2026-12-09 · 本地目录 `C:/Users/chenhua/Desktop/llm-kill-zone` · GitHub `lifeidle/llm-quant-benchmarks`
> 本文件给人和 AI 快速理解项目全貌。逐格数字与出处请读 [`DATA-LEDGER.md`](DATA-LEDGER.md)，方法边界请读 [`METHODS.md`](METHODS.md)，接手改造请读 [`AI-HANDOFF.md`](AI-HANDOFF.md)。
> 🚀 在线可直接体验：[四维分层选型矩阵](https://models.specul.com/benchmark/matrix4d.html) · [基准分析站](https://models.specul.com/benchmark/)。

---

## 1. 一句话定位

这是一个**离线静态的 GGUF 量化模型选型分析站**：把「原模型官方分」和「量化档保真度」拼成方向性估算，用图表、对决器和来源台账回答一个具体问题：

> 在 24GB 显存预算下，Qwen4-35B-A3B、Qwen3.8-27B、Flash-Next、Inkling-2-Mini 该选哪个模型、哪个量化档？

它**不发布新的评测**：所有数字来自模型方或量化发布方的一手页面；不同协议之间只比形状、拐点和相对位置，不比绝对高度。

---

## 2. 当前规模

| 维度 | 当前值 |
|---|---|
| 主模型 | 4 个：Qwen4-35B-A3B / Qwen3.8-27B / Qwen3.8-Flash-Next / Inkling-2-Mini |
| 同协议面板 | 9 个 |
| 面板版本行 | 76 行 |
| 保真度档位 | 60 档 |
| 官方基准 | 12 项（四模型同协议，其中 AA-Briefcase 是 Elo） |
| 测试探索器 | 32 个测试，其中仅 1 项两侧都有数据（GPQA，且题目子集不同） |
| 来源组 | 22 组；来源台账登记 462 个可核对数值；独立复核比对 452 次（复核时 19 组） |
| 缺口 | 6 项，逐项写明「官方未测 / 官方 n/a / 仅图片 / 第三方不可采信」 |
| 图表 | 100 张 SVG + 100 张透明 PNG；PNG 随亮/暗主题切换并带仓库水印 |
| 生成器 | 19 个 Python 脚本 + 3 个 HTML 模板 |
| 许可 | 代码 MIT；数据 CC BY 4.0 |

---

## 3. 核心方法与结论

### 3.1 两级估算

```
估算分(M, Q, T) = 官方分(M, T) × 保真度(Q) ÷ 100
```

- **官方分**：Qwen 官方四模型同协议原权重表（BF16），12 项，来自 Unsloth 汇编页。
- **保真度**：每个发布方在自己面板内，逐测试对基线的保留率取几何平均；PPL 类按 `base / score` 处理。
- **方向性结果**：官方 12 项是 agentic / 代码专项，量化侧是各家自测（AIME25 / GPQA-D / LCB / 4-Bench 等），**没有公共任务子集**；唯一字面交集 GPQA 的题目子集也不同。因此不出总排行榜，只判断「谁明显更好 / 是否接近」。

### 3.2 选型结论（方向性）

- **同一模型内部**：先找该模型的同协议面板；拐点常在 3.5–4bpw 附近，继续加体积的边际收益很小。Qwen4 UD 面板里 IQ4_XS 约 20.5GB / 93.2 分，Q5_K_S 约 25.9GB / 93.3 分，多 5.4GB 只多 0.1 分。
- **Qwen4 新增 ISTA GSQ-RCO**：IQ3_XXS 在 14.03GB On GPU 权重下三项任务均值 84.59（基线 84.97，Recovery 99.6%）；IQ3_S 为 15.11GB / 84.24 / 99.1%。两者差 0.35 分，在误差范围内。
- **跨模型**：Flash-Next 最低档约 66GB，**24GB 单卡无法运行**，综合图中它的柱高只作参考。
- **Top-1 不能直接当能力保留**：Qwen4 UD 面板中 `Q4_K_M` Top-1 仅 93.2%，实际 4-Bench 能力保留 99.1%；直接相乘会低估约 6 个百分点。

### 3.3 必须同时说明的口径边界

- 一条曲线锁定一个发布方 + 一套协议；跨曲线只看形状与拐点。
- 保真度 >100% 读作「追平基线」的方差，不读作「超越」。
- KLD 参照对象有 BF16 / FP16 / Q8_0 / 禁版自身四种，不可直接横比。
- ISTA Qwen4 GSQ-RCO 的体积列是 `On GPU` 权重；GGUF 文件另大 1.51GB，且每档还要共享 40.96GB BF16 n-gram 表，**常驻系统内存而非显存**。Q8_0 表未评测。

---

## 4. 产品形态

### 4.1 仓库根目录

刻意保持极简，只有：

```
README.md
README.en.md
site/
```

项目约定：不要在根目录放项目总结、脚本或临时文档；这类文件放 `site/`。

### 4.2 主要页面

| 页面 | 作用 |
|---|---|
| `site/index.html` | 本地探索器入口首页 |
| `site/matrix4d.html` | **分层选型矩阵**（[在线版](https://models.specul.com/benchmark/matrix4d.html)）：先选模型，再按显存档位 × 量化档 × 发布方/评测口径三层联动筛选；筛选结果即时重绘为体积 × 保真度点阵图（甜点区/标签避让/悬停详情/点击锁定），60 档可排序溯源 |
| `site/decision.html` | 选型对决器：任意两档对决，双口径切换，稳健性判定「赢家当前分 > 输家理论上限」 |
| `site/test-explorer.html` | 32 个测试逐个成页；官方分与量化保持率分图展示，缺口留空并说明 |
| `site/benchmark-matrix.html` | 9 面板 × 76 版本行的绝对分 / 相对基线 / 连线图 |
| `site/quality-explorer.html` | KLD / Top-1 / 保持率 / 准确率曲线 |
| `site/sources.html` | 交互式来源台账与逐项复核记录 |

12 项官方基准的独立筛选页在[在线基准分析站](https://models.specul.com/benchmark/)，不在本仓库；仓库内是汇总探索器。

### 4.3 图片

- 所有图先生成 SVG，再由 `tools/gen_png.py` 用 Chrome 无头透明渲染成 PNG。
- 每个基准 / 每个指标都有中英 × 明暗 4 个版本。
- PNG 底部统一英文水印：`github.com/lifeidle/llm-quant-benchmarks · Data: SOURCES · Method: METHODS`。
- README 用 `<picture>` + `prefers-color-scheme` 自动跟 GitHub 主题；语言不自动切换，顶部提供中 / 英一键链接。

---

## 5. 数据来源与可信度

1. **一手优先**：只采信模型方或量化发布方自己的页面；第三方聚合站、媒体转述、图片反读不采信。
2. **逐项复核**：`tools/audit_sources.py` 把本地 JSON 与官方原文逐格比对；KLD 允许数值容差，Top-1 支持 1/2/3 位精度。
3. **修正记录**：
   - Flash-Next 精度被截断 → 改为官方 3 / 6 位；
   - Inkling LAMQ 6 行无出处 → 按官方 unmodified 列重建 7 档；
   - q27-superalesha 被 Cloudflare 阻挡 → 标「未能独立核实」；
   - 新增 ISTA Qwen4 GSQ-RCO → 25 个数值逐格一致。
4. **单一权威快照**：`site/DATA-LEDGER.md` 含 9 章：方法、官方分、60 档清单、9 面板逐格值、KLD/Top-1 曲线、22 组来源、6 项缺口、复核修正、在线站点同步清单。供外部 AI 直接核对。
5. **在线站点另算**：`https://models.specul.com/benchmark/` 是二次发布站，**截至 2026-12-09 仍未完全同步**——矩阵页已有点阵图脚本且可正常交互，但中文文案与粉红 GSQ-RCO 配色还是旧版，首页也不含 Qwen4 ISTA 面板。在线版适合直接体验交互，**不要把它当数据源**；同步清单见 `DATA-LEDGER.md` 第 9 章。

---

## 6. 关键里程碑

- 项目从 `lifeidle/deepseek-v4.1-flash-5090-laptop-24gb-strata` 重命名并完全替换为 `lifeidle/llm-quant-benchmarks`。
- 建立多组数据源 JSON + 生成器体系，README 产品化为「图片优先」。
- 补齐 QUASAR Inkling 六项基准至 8 档、保真度至 12 档；新增 bartowski 27B、Unsloth Inkling、ngquocvinh / bartowski Qwen4 文本表。
- 落地两级估算方法：decision / test-explorer / 按基准估算图 / 综合总览。
- 完成 19 组数据源逐项复核并建立 `DATA-LEDGER.md` 单一权威台账。
- 2026-12-07 新增 ISTA Qwen4 GSQ-RCO 四档，统一用粉红 `#d6336c`（暗色 `#ff6b9a`）与 Unsloth UD 橙色区分；远程提交 `35cbf922` 与 `edb6e129`。
- 2026-12-08 借鉴 `qwen4-35b-a3b-benchmarks` 的三层分类，新增「模型前置」的四维分层选型矩阵：交互页 + 静态总览 + 唯一数据源；60 档只重组不增数。
- 2026-12-08 矩阵页新增「体积 × 保真度」点阵总图：随筛选即时重绘，带甜点区、标签避让、悬停详情与点击锁定；在线直达链接写入中英 README 与 `ABOUT.md`。
- 2026-12-09 整理项目目录：清理 5 个一次性过程文件（旧备份 tar.gz / README 重排脚本 / API patch JSON），把 `test-explorer-template.html` 归位到 `site/tools/`，3 个模板现统一存放；全站校验 100 SVG + 100 PNG / 19 生成器 / 12 JSON 全部有效。

---

## 7. 已知缺口与后续方向

**无法补齐（已记录原因）**

1. Qwen3.8-27B Unsloth UD3.1 逐档 KLD / Top-1 — 官方仅发图片；用 bartowski imatrix 24 档文本表替代。
2. Flash-Next IQ3_S zero-shot 均分 — 官方明示 `n/a`。
3. 大部分量化档的下游任务分 — 除 ISTA 与 Unsloth Qwen4 外，发布方普遍只给 BF16 分。
4. Qwen4 Unsloth 部分档 BFCL / 视觉分 — 官方只覆盖 14 / 8 档，BF16 未给。
5. q27-superalesha — 原始出处不可验证，11 档已从台账和图表移除。
6. 社区 AWQ / GPTQ 构建 — 多数只有配方，无保真度或任务分；FitMyLLM 百分比是估算，不采信。

**下一步建议**

- 优先把在线站点同步到 `DATA-LEDGER.md` 第 9 章的 60 档清单，消除仓库与线上差异。
- 新增发布方数据时，先确认「同协议 + 有文本表 + 可独立访问」三条件，再动生成器。
- 若要做自动更新，可围绕 `gen_ledger.py` 和 `audit_sources.py` 建 CI 校验，而不是抓取图片反读数字。

---

## 8. 快速入口

- 权威数据：[`site/DATA-LEDGER.md`](DATA-LEDGER.md)
- 方法边界：[`site/METHODS.md`](METHODS.md)
- 来源与缺口：[`site/SOURCES.md`](SOURCES.md)
- 生成器说明：[`site/TOOLS.md`](TOOLS.md)
- AI 交接：[`site/AI-HANDOFF.md`](AI-HANDOFF.md)
- 🚀 在线四维选型矩阵：https://models.specul.com/benchmark/matrix4d.html
- GitHub：https://github.com/lifeidle/llm-quant-benchmarks
- 权威 raw 地址：https://raw.githubusercontent.com/lifeidle/llm-quant-benchmarks/main/site/DATA-LEDGER.md

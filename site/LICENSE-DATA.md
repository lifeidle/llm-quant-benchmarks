# 数据许可 · CC BY 4.0

本仓库中以下内容的许可为 **Creative Commons Attribution 4.0 International (CC BY 4.0)**，而非 MIT：

- `assets/` 下全部 JSON 数据源与 SVG 图表
- `QUALITY_COMPARISON.md` / `.en.md`、`BENCHMARK_MATRIX.md` / `.en.md`、`SOURCES.md` / `.en.md` 中的数值表格
- 各 HTML 探索器中内嵌的数据

## 你可以做什么

- **共享** — 复制、分发、展示这些数据
- **改编** — 修改、重组、用于你自己的分析或产品
- **商用** — 包括商业用途，无需额外许可

## 条件

- **署名（Attribution）** — 必须给出适当信用、提供许可链接、说明是否做了修改。
- **无额外限制** — 不得用法律条款或技术手段阻止他人行使上述权利。

完整法律文本：<https://creativecommons.org/licenses/by/4.0/legalcode>

## 署名要求（针对本仓库）

引用任意数字时，请同时给出：

1. 本仓库出处：`llm-quant-benchmarks`
2. **原始发布方** — 具体见 [`SOURCES.md`](SOURCES.md) 的逐条台账（Unsloth、QUASAR-QAT、ISTA-DASLab、bartowski、ngquocvinh、AtomicChat、KarLexAI 等）
3. 协议与采集日期 — 同一发布方、同一协议下的数字才可比

示例：

> 数据来源：llm-quant-benchmarks，原始发布方 Unsloth UD v3.1（<https://unsloth.ai/docs/models/qwen4>），采集于 2026-12-06。

## 不在许可范围内

- **原始模型权重**（Qwen4-35B-A3B、Qwen3.8-27B、Inkling-2-Mini 等）— 版权归各自发布方，遵循其模型卡声明的 license。
- **Benchmark 题目与数据集**（AIME、GPQA、GSM8K、LiveCodeBench 等）— 版权归各自数据集作者。
- 上述内容的商标、名称与标识。

本仓库只是对**公开数字**的整理、核对与可视化，不对原始内容主张权利。

## 为什么用双协议

代码（`/tools`）可以无条件复用；但数据是对第三方公开页面的整理汇编，必须让原始出处始终可见。MIT 覆盖代码，CC BY 4.0 覆盖数据，两者互不冲突。

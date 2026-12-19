#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate QUALITY_COMPARISON.md / .en.md from data.json (single source of truth)."""
import json, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
D = json.load(open(os.path.join(ROOT, 'assets', 'quality', 'data.json'), encoding='utf-8'))

def f(v, n=4):
    if v is None: return '—'
    if isinstance(v, float):
        s = f'{v:.{n}f}'.rstrip('0').rstrip('.')
        return s
    return str(v)

def curve_table(mod, lang='zh'):
    en = lang == 'en'
    lines = []
    for fam in mod['families']:
        lines.append(f"\n#### {mod['name']} / {fam['name']}\n")
        proto = fam.get('protocolEn', fam.get('protocol', '')) if en else fam.get('protocol', '')
        basis = fam.get('sizeBasisEn', fam.get('size_basisEn', fam.get('size_basis', ''))) if en else fam.get('size_basis', '')
        lines.append(f"- {'Protocol' if en else '协议'}：{proto}")
        lines.append(f"- {'Size basis' if en else '体积口径'}：{basis}")
        lines.append(f"- {'Source' if en else '来源'}：[{fam['source'].split('//')[1].split('/')[0]}]({fam['source']})")
        cols = ['Quant','Size GB','Top-1 %','KLD ↓'] if en else ['量化','体积 GB','Top-1 %','KLD ↓']
        has_acc = any('acc' in p for p in fam['points'])
        has_bpw = any('bpw' in p for p in fam['points'])
        if has_bpw: cols.insert(1,'bpw')
        if has_acc: cols.append('Accuracy %' if en else '准确率 %')
        lines.append('| ' + ' | '.join(cols) + ' |')
        lines.append('|' + '|'.join(['---:']*len(cols)) + '|')
        for p in fam['points']:
            row = [p['q'], f(p['gb'],2)]
            if has_bpw: row.append(f(p.get('bpw'),2))
            row.append(f(p.get('top1'),2))
            row.append(f(p.get('kld')))
            if has_acc: row.append(f(p.get('acc'),1))
            lines.append('| ' + ' | '.join(row) + ' |')
    return '\n'.join(lines)

caveats = '\n'.join(f'{i+1}. {c}' for i,c in enumerate(D['caveats']))
caveats_en = '\n'.join(f'{i+1}. {c}' for i,c in enumerate(D.get('caveatsEn', D['caveats'])))

zh = f"""# 跨模型量化质量对比

> 数据核对：{D['meta']['collected']} · 交互式探索器见 [quality-explorer.html](quality-explorer.html) · 机器可读数据见 [assets/quality/data.json](assets/quality/data.json)

## 为什么需要这张图

同一个模型有 2-bit 到 8-bit 二十多个量化档，不同组织（Unsloth、AtomicChat、ISTA-DASLab、Bartowski+SINQ、QUASAR-QAT）又各有自己的量化配方。用户真正想知道的是：**在我的显存约束下，哪个模型的哪个量化档，能在速度和质量之间给出最好的平衡。**

这张图把五个能在本地跑的热门模型按「体积 × 质量」画在一起，风格类似 Artificial Analysis。横轴是体积（对数刻度），24GB 竖线标出主流消费显卡的显存上限。DeepSeek-V4.1-Flash-1214 是 230–515GB 级巨无霸，超出消费显卡语境，单独一图（图 5）。

## ⚠️ 口径警告（务必先读）

{caveats}

**一句话**：跨曲线比较看**形状与拐点**，同曲线内比较看**绝对数值**。想严谨对比两个量化方案，优先看"同尺寸对决"（AP vs Unsloth、SINQ vs Bartowski、Gyro vs ISTA/Unsloth），这类设计有配对置信区间。

## 图 1：Top-1 一致率 vs 体积

每条曲线单一发布方、单一协议。纵轴是"与参考模型（多为 BF16）逐 token 首选一致的概率"。

![Top-1 vs 体积](assets/quality/quality-top1-vs-size.svg)

**拐点读法**：曲线从陡降变平缓处就是甜点。Qwen4 在 20.5GB / IQ4_XS 处 Top-1 达 91.83%，之后每加几 GB 只换零点几个百分点。

## 图 2：Mean KLD vs 体积

KL 散度越低越接近参考分布。注意不同发布方的 KLD 语料与窗口不同（512 / 2K / 32K / 64K），同档位可差 3–5 倍。

![KLD vs 体积](assets/quality/quality-kld-vs-size.svg)

## 图 3：Qwen4 全 21 档

同一次 B200 llama-bench 运行，口径完全一致，这是四张图里唯一可以放心比较绝对数值的。

![Qwen4 21 档](assets/quality/quality-qwen4-21tiers.svg)

BF16 准确率 95.3%。UD-IQ4_XS 用 20.5GB 驻留权重拿到 95.2%，落在 ±1 点噪声带内；UD-Q5_K_S（25.9GB）甚至记录到 95.3%，但已超出 24GB 卡。

## 图 4：基准分保持率 vs 体积

最接近 Artificial Analysis 的"智能指数"视图：把体积对"能力保留百分比"画出来。但只有少数发布方公布绝对基准分，点很稀疏；Inkling 行的参考是 Q8_0 而非 BF16。

![保持率 vs 体积](assets/quality/quality-retention-vs-size.svg)

## 图 5：DeepSeek-V4.1-Flash-1214 专属（230–515GB 轴）

巨无霸模型单列：横轴 200–560GB，24GB 消费显卡竖线对它无意义。Top-1 曲线显示 IQ1_S 只有 88.5%，到 Q3_K_XL（491GB）才爬过 97%；KLD 从 0.16 降到 0.007。GSQ-RCO 面板只有 avg6 准确率（无 Top-1/KLD），三档均低于同体积 Unsloth 档。

![DS Top-1 vs 体积](assets/quality/quality-dsv41flash-vs-size.svg)

![DS KLD vs 体积](assets/quality/quality-dsv41flash-kld-vs-size.svg)

## 图 6：Mistral 5 Nano（NemoChonk，20–70GB 轴）

Magnitude 官方三档保真度：MXFP4（58.5GB，无损参考）、IQ3_XXS（41GB，Top-1 95.04%）、IQ2_XXS（29.7GB，91.10%）。参考是原生 MXFP4 而非 BF16，跨面板只比形状。

![Nano Top-1 vs 体积](assets/quality/quality-mistral5nano-vs-size.svg)

![Nano KLD vs 体积](assets/quality/quality-mistral5nano-kld-vs-size.svg)

## 各模型数据来源明细
"""
for mod in D['models']:
    zh += curve_table(mod)

zh += "\n\n## 基准分保持率明细\n\n"
for r in D['benchmark_retention']:
    zh += f"\n#### {r['name']}\n\n- 协议：{r['protocol']}\n- 来源：[链接]({r['source']})\n"
    zh += "| 量化 | 体积 GB | 保持率 % |\n| --- | ---: | ---: |\n"
    for p in r['points']:
        zh += f"| {p['q']} | {f(p['gb'],2)} | {f(p.get('retention'),1)} |\n"

zh += """
## 按硬件选量化（结合速度与质量）

| 显存 | 推荐模型 + 量化 | 质量依据 | 说明 |
| --- | --- | --- | --- |
| 8–12 GB | Inkling-2-Mini IQ2_M / Qwen3.8-27B IQ2_XXS | Inkling Top-1 85.7%；27B 79.4% | MoE 小模型在这个档位明显优于 27B dense |
| 16 GB | Inkling-2-Mini IQ4_XS；Qwen3.8-27B IQ4_XS | Top-1 95.8% / 95.4% | 4-bit 是两者共同甜点 |
| 24 GB | **Qwen4 UD-IQ4_XS**（20.5GB 驻留） | 准确率 95.2%（BF16 95.3%） | 唯一能整卡驻留且保留近满精度的 Qwen4 档 |
| 32 GB | Qwen4 UD-Q4_K_XL；Qwen3.8-27B Q6_K | Top-1 93.2% / 98.7% | 可给 KV cache 留更多余量 |
| 64 GB+ | Flash-Next GSQ-RCO IQ3_S | 任务均分 93.26≈BF16 93.12 | 大模型只有在 3.5bpw 才追平原版 |
| 192 GB+（巨无霸） | DeepSeek-V4.1-Flash-1214 UD-IQ1_S / IQ1_M | Top-1 88.5 / 91.0；avg6 83.5 / 85.6（参考 87.68） | 230–250GB 磁盘 + Engram 表放 SSD；消费显卡无意义，仅多卡工作站 |

> 质量数据只回答"和原版有多像"，不回答"生成有多快"。本仓库只做质量与效率前沿分析，速度实测见原跑分仓库 `lifeidle/Qwen4-35B-A3B-Benchmarks`；两者的结合方式见本仓库 [README 方法论](README.md)。
"""

open(os.path.join(ROOT, 'QUALITY_COMPARISON.md'), 'w', encoding='utf-8').write(zh)

# ---- English ----
en = f"""# Cross-model quantization quality comparison

> Data checked: {D['meta']['collected']} · Interactive explorer: [quality-explorer.html](quality-explorer.html) · Machine-readable data: [assets/quality/data.json](assets/quality/data.json)

## Why this chart

A single model ships 20+ quant tiers from 2-bit to 8-bit, and different publishers (Unsloth, AtomicChat, ISTA-DASLab, Bartowski+SINQ, QUASAR-QAT) each have their own quant recipe. What users actually want: **under my VRAM budget, which model's which quant gives the best speed/quality balance.**

This chart places five locally-runnable popular models on the same "size × quality" plot, Artificial-Analysis-style. X is size (log scale), and the 24GB line marks the mainstream consumer GPU ceiling. DeepSeek-V4.1-Flash-1214 is a 230–515GB giant beyond the consumer-GPU context, so it gets its own chart (Chart 5).

## ⚠️ Read this caveat first

{caveats_en}

**In short**: compare **shape and knee** across curves, **absolute values** within a curve. For a rigorous two-recipe comparison, look for "identical-bytes showdowns" (AP vs Unsloth, SINQ vs Bartowski, Gyro vs ISTA/Unsloth) which carry paired confidence intervals.

## Chart 1: Top-1 agreement vs size

One curve = one publisher, one protocol. Y is the probability the quantized model picks the same next token as the reference (usually BF16).

![Top-1 vs size](assets/quality/quality-top1-vs-size.svg)

**Reading the knee**: where the curve shifts from steep to flat is the sweet spot. Qwen4 hits 91.83% Top-1 at 20.5GB / IQ4_XS; each additional few GB buys only a fraction of a point.

## Chart 2: Mean KLD vs size

Lower KL divergence is closer to the reference. But each publisher uses a different corpus and window (512 / 2K / 32K / 64K), so the same tier can differ 3–5x.

![KLD vs size](assets/quality/quality-kld-vs-size.svg)

## Chart 3: All 21 Qwen4 tiers

One B200 llama-bench run, identical protocol — the only chart here where absolute values can be compared safely.

![Qwen4 21 tiers](assets/quality/quality-qwen4-21tiers.svg)

BF16 accuracy is 95.3%. UD-IQ4_XS reaches 95.2% with 20.5GB resident weights, inside the ±1-point noise band; UD-Q5_K_S (25.9GB) even records 95.3%, but no longer fits a 24GB card.

## Chart 4: Benchmark retention vs size

The closest view to Artificial Analysis' "intelligence index": size vs capability retained. Few publishers report absolute scores, so points are sparse; the Inkling row uses Q8_0 rather than BF16.

![Retention vs size](assets/quality/quality-retention-vs-size.svg)

## Chart 5: DeepSeek-V4.1-Flash-1214 (own 230–515GB axis)

The giant model on its own axis: 200–560GB, the 24GB consumer line is meaningless here. The Top-1 curve shows IQ1_S at only 88.5%, climbing past 97% only at Q3_K_XL (491GB); KLD drops from 0.16 to 0.007. The GSQ-RCO panel has avg6 accuracy only (no Top-1/KLD), and all three tiers trail the same-size Unsloth tiers.

![DS Top-1 vs size](assets/quality/quality-dsv41flash-vs-size.svg)

![DS KLD vs size](assets/quality/quality-dsv41flash-kld-vs-size.svg)

## Chart 6: Mistral 5 Nano (NemoChonk, own 20–70GB axis)

Magnitude official three tiers: MXFP4 (58.5GB, lossless ref), IQ3_XXS (41GB, Top-1 95.04%), IQ2_XXS (29.7GB, 91.10%). Reference is native MXFP4, not BF16 — compare shape only.

![Nano Top-1 vs size](assets/quality/quality-mistral5nano-vs-size.svg)

![Nano KLD vs size](assets/quality/quality-mistral5nano-kld-vs-size.svg)

## Per-model data sources
"""
for mod in D['models']:
    en += curve_table(mod, 'en')

en += "\n\n## Benchmark retention detail\n"
for r in D['benchmark_retention']:
    proto = r.get('protocolEn', r['protocol'])
    en += f"\n#### {r['name']}\n\n- Protocol: {proto}\n- Source: [link]({r['source']})\n"
    en += "| Quant | Size GB | Retention % |\n| --- | ---: | ---: |\n"
    for p in r['points']:
        en += f"| {p['q']} | {f(p['gb'],2)} | {f(p.get('retention'),1)} |\n"

en += """
## Picking a quant by hardware (speed + quality)

| VRAM | Recommended model + quant | Quality basis | Notes |
| --- | --- | --- | --- |
| 8–12 GB | Inkling-2-Mini IQ2_M / Qwen3.8-27B IQ2_XXS | Inkling Top-1 85.7%; 27B 79.4% | MoE small model clearly beats 27B dense here |
| 16 GB | Inkling-2-Mini IQ4_XS; Qwen3.8-27B IQ4_XS | Top-1 95.8% / 95.4% | 4-bit is the shared sweet spot |
| 24 GB | **Qwen4 UD-IQ4_XS** (20.5GB resident) | 95.2% accuracy (BF16 95.3%) | Only Qwen4 tier that fits fully and keeps near-full accuracy |
| 32 GB | Qwen4 UD-Q4_K_XL; Qwen3.8-27B Q6_K | Top-1 93.2% / 98.7% | More headroom for KV cache |
| 64 GB+ | Flash-Next GSQ-RCO IQ3_S | task mean 93.26≈BF16 93.12 | Large model only matches original at 3.5bpw |
| 192 GB+ (giant) | DeepSeek-V4.1-Flash-1214 UD-IQ1_S / IQ1_M | Top-1 88.5 / 91.0; avg6 83.5 / 85.6 (ref 87.68) | 230–250GB disk + Engram on SSD; meaningless on consumer GPUs, multi-GPU workstation only |

> Quality data only answers "how similar to the original", not "how fast". This repo focuses on quality and efficiency-frontier analysis; speed measurements live in the companion repo `lifeidle/Qwen4-35B-A3B-Benchmarks`. See this repo's [README methodology](README.md) for how the two connect.
"""

open(os.path.join(ROOT, 'QUALITY_COMPARISON.en.md'), 'w', encoding='utf-8').write(en)
print('QUALITY_COMPARISON.md and .en.md written')

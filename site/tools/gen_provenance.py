#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the source ledger (data.json, sources.html, SOURCES.md / .en.md)."""
import json, io, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'provenance')
os.makedirs(OUT, exist_ok=True)
DATE = '2026-12-06'

q = json.load(io.open(os.path.join(ROOT, 'assets', 'quality', 'data.json'), encoding='utf-8'))
b = json.load(io.open(os.path.join(ROOT, 'assets', 'bench_matrix', 'data.json'), encoding='utf-8'))

entries = []
for m in q['models']:
    for f in m['families']:
        n = len(f['points'])
        entries.append({
            'id': f['id'],
            'model': m['name'],
            'publisher': f['name'],
            'dataset': '量化保真度曲线',
            'datasetEn': 'Quantization fidelity curves',
            'metrics': 'Mean KLD, Top-1 agreement' + (', accuracy' if any('acc' in p for p in f['points']) else ''),
            'count': n,
            'coverage': f'{n} quant tiers',
            'protocol': f.get('protocol', ''),
            'protocolEn': f.get('protocol', ''),
            'source': f['source'],
            'verified_via': f.get('verified_via', ''),
            'collected': f.get('collected', DATE),
            'status': '已核对（文本表）',
            'statusEn': 'Verified (text table)',
            'note': f.get('reference', '') or f.get('size_basis', ''),
            'noteEn': f.get('reference', '') or f.get('size_basis', ''),
        })

for p in b['panels']:
    n_scalar = sum(v is not None for r in p['rows'] for v in r['scores'].values())
    entries.append({
        'id': 'panel-' + p['id'],
        'model': p['name'].split(' · ')[0],
        'modelEn': p.get('nameEn', p['name']).split(' · ')[0],
        'publisher': p['provider'],
        'publisherEn': p.get('providerEn', p['provider']),
        'dataset': '同测试绝对分数矩阵',
        'datasetEn': 'Same-benchmark score matrix',
        'metrics': ', '.join(t.get('nameEn', t['name']) for t in p['tests']),
        'count': n_scalar,
        'coverage': f"{len(p['rows'])} variants x {len(p['tests'])} tests",
        'protocol': p['protocol'],
        'protocolEn': p.get('protocolEn', p['protocol']),
        'source': p['source'],
        'verified_via': p.get('source2', ''),
        'collected': DATE,
        'status': '已核对（发布方文本表）',
        'statusEn': 'Verified (publisher text table)',
        'note': p['caveat'],
        'noteEn': p.get('caveatEn', p['caveat']),
    })

gaps = [
    {
        'id': 'gap-unsloth-q27',
        'model': 'Qwen3.8-27B',
        'item': 'Unsloth UD3.1 逐档 KLD / Top-1 完整表',
        'itemEn': 'Unsloth UD3.1 per-tier KLD / Top-1 table',
        'reason': '官方页面只把曲线作为图片发布，没有可引用的逐档文本数字；仅有零散锚点（UD-IQ1_S 6.2GB 约 72% top-1、UD-Q2_K_XL 9.83GB 比次优高约 8%）。本项目不从事图片反读数字，避免引入不可复现的误差。',
        'reasonEn': 'The official page publishes these curves as images only. Only scattered text anchors exist (UD-IQ1_S 6.2GB ~72% top-1; UD-Q2_K_XL 9.83GB about 8 points above the next best). We do not digitize images into numbers.',
        'source': 'https://unsloth.ai/docs/models/qwen3.8',
        'status': '未补齐（官方仅图片）',
        'statusEn': 'Not filled (official images only)',
        'alternative': '同模型已有 bartowski imatrix（wiki.test.raw / 100 chunks）24 档文本表作为可复现替代，见台账条目 q27-bartowski。',
        'alternativeEn': 'A reproducible text-table alternative exists: bartowski imatrix (wiki.test.raw / 100 chunks), 24 tiers; see ledger entry q27-bartowski.',
    },
    {
        'id': 'gap-ista-iq3s-zs',
        'model': 'Qwen3.8-Flash-Next',
        'item': 'GSQ-RCO IQ3_S 的 zero-shot 5 项均分',
        'itemEn': 'GSQ-RCO IQ3_S zero-shot 5-task mean',
        'reason': 'ISTA 官方结果表对 IQ3_S 明确写为 n/a，未发布该数值，不是遗漏。',
        'reasonEn': "ISTA's official results table explicitly marks IQ3_S as n/a; the value was never published.",
        'source': 'https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF',
        'status': '未发布（官方 n/a）',
        'statusEn': 'Not published (official n/a)',
        'alternative': '',
        'alternativeEn': '',
    },
    {
        'id': 'gap-qwen4-bfcl-vis',
        'model': 'Qwen4-35B-A3B',
        'item': 'Unsloth 部分档位的 BFCL / 视觉分数',
        'itemEn': 'Missing BFCL / vision cells for some Unsloth tiers',
        'reason': 'Unsloth 官方 BFCL 表只覆盖 14 个档位，视觉表只覆盖 8 个档位；BF16 未给工具调用与视觉分。空缺是官方未测，不是抓取失败。',
        'reasonEn': 'Unsloth publishes BFCL for 14 tiers and vision for 8 tiers only; BF16 has neither. Blanks mean not measured upstream.',
        'source': 'https://unsloth.ai/docs/models/qwen4',
        'status': '未测（官方表未覆盖）',
        'statusEn': 'Not measured (outside official table)',
        'alternative': '',
        'alternativeEn': '',
    },
    {
        'id': 'gap-superalesha',
        'model': 'Qwen3.8-27B',
        'item': '300 任务 + Agentic 阶梯面板的若干空格',
        'itemEn': 'Blank cells in the 300-task + agentic ladder panel',
        'reason': '作者自测面板中三档未跑 300 任务集合，BF16 与部分档位未跑 agentic 阶梯；原仓库未发布这些数字。',
        'reasonEn': 'The author did not run several tiers on the 300-task set, and BF16 plus some tiers were not run on the agentic ladder.',
        'source': 'https://vramcalculator.com/qwen-3-8-27b-quantization',
        'status': '未测（作者未发布）',
        'statusEn': 'Not measured (author did not publish)',
        'alternative': '',
        'alternativeEn': '',
    },
    {
        'id': 'gap-flash-awq',
        'model': 'Qwen3.8-Flash-Next',
        'item': '社区 AWQ / GPTQ 的 KLD / Top-1 / 基准分',
        'itemEn': 'KLD / Top-1 / benchmark scores for community AWQ / GPTQ builds',
        'reason': 'yobo2u、wtdcode、leoncca 三个 selective-AWQ 仓库给出详尽量化配方，但未发布任何保真度或任务分数；FitMyLLM 的百分比是估算，不是实测，因此不入库。',
        'reasonEn': 'The three selective-AWQ repos document detailed recipes but publish no fidelity or task scores. FitMyLLM percentages are estimates, not measurements, so they are excluded.',
        'source': 'https://huggingface.co/yobo2u/Qwen3.8-Flash-Next-AWQ',
        'status': '未发布（公开渠道为零）',
        'statusEn': 'Not published (no public measurements)',
        'alternative': '',
        'alternativeEn': '',
    },
    {
        'id': 'gap-quant-benchmarks',
        'model': '全部四模型',
        'modelEn': 'All four models',
        'item': '量化档位的下游任务基准分（Q4 档 GPQA / Terminal-Bench / DeepSWE 等）',
        'itemEn': 'Downstream benchmark scores at quantized tiers',
        'reason': '除 ISTA GSQ-RCO 与 Unsloth Qwen4 4-Bench / BFCL / 视觉外，发布方普遍只发 BF16 原模型分数。跨模型补齐会混用不同 harness，违反本仓库「一条曲线一个协议」原则。',
        'reasonEn': 'Except ISTA GSQ-RCO and Unsloth Qwen4 4-Bench/BFCL/vision, publishers report BF16 scores only. Filling across models would mix harnesses and break the one-curve-one-protocol rule.',
        'source': 'https://unsloth.ai/docs/models/qwen3.8',
        'status': '结构性缺口',
        'statusEn': 'Structural gap',
        'alternative': '',
        'alternativeEn': '',
    },
]

added = [
    {'id': 'add-quasar', 'zh': 'QUASAR Inkling-2-Mini 六项基准表由 4 档补齐为 8 档（Q4_K_M / Q4_K_XL / Q5_K_M / Q6_K），保真度表由 4 档补到 12 档；均来自原模型卡。',
     'en': 'QUASAR Inkling-2-Mini: six-benchmark table expanded from 4 to 8 tiers and fidelity table from 4 to 12 tiers, all from the original model card.'},
    {'id': 'add-b27', 'zh': 'Qwen3.8-27B 新增 bartowski imatrix 24 档 KLD / Top-1 文本表，作为 Unsloth 图片数据的可复现替代。',
     'en': 'Added bartowski imatrix 24-tier KLD / Top-1 text table for Qwen3.8-27B as a reproducible alternative to Unsloth image-only data.'},
    {'id': 'add-uink', 'zh': 'Inkling-2-Mini 新增 Unsloth UD v3.1 九档 KLD / Top-1（参考 UD-Q8_K_XL）。',
     'en': 'Added Unsloth UD v3.1 nine-tier KLD / Top-1 for Inkling-2-Mini (reference UD-Q8_K_XL).'},
    {'id': 'add-q4', 'zh': 'Qwen4-35B-A3B 新增 ngquocvinh 29 档与 bartowski 24 档保真度表；同档位跨发布方数值不可横比。',
     'en': 'Added ngquocvinh 29-tier and bartowski 24-tier fidelity tables for Qwen4-35B-A3B; values for the same tier are not comparable across publishers.'},
    {'id': 'add-q4-gsq', 'zh': '新增 ISTA-DASLab Qwen4-35B-A3B GSQ-RCO 面板（粉红）：IQ2_S / Q2_K_XL / IQ3_XXS / IQ3_S 四档，AIME25 / GPQA-D / LCB v6 / 任务均值；体积为 On GPU 权重，另需系统内存中的 n-gram 表。',
     'en': 'Added the pink ISTA-DASLab Qwen4-35B-A3B GSQ-RCO panel: IQ2_S / Q2_K_XL / IQ3_XXS / IQ3_S on AIME25 / GPQA-D / LCB v6 / task mean. Size is On GPU weights; the n-gram table stays in system RAM.'},
]

n_numeric = sum(e['count'] for e in entries)
ledger = {
    'meta': {
        'collected': DATE,
        'title': 'LLM Quant Benchmarks · 数据来源台账',
        'titleEn': 'LLM Quant Benchmarks · Source ledger',
        'principle': '每个数字都可回溯到一个发布方的原始页面与明确协议。跨曲线只比形状与拐点，不比绝对高度。',
        'principleEn': 'Every number traces back to one publisher page and one explicit protocol. Compare curve shape and knees, not absolute heights.',
        'entry_count': len(entries),
        'gap_count': len(gaps),
        'numeric_count': n_numeric,
    },
    'entries': entries,
    'gaps': gaps,
    'added': added,
}
io.open(os.path.join(OUT, 'data.json'), 'w', encoding='utf-8').write(
    json.dumps(ledger, ensure_ascii=False, indent=2) + '\n')

# ---------------- Markdown ----------------
def md_table(en=False):
    head = ('| 模型 | 发布方 | 数据集 | 覆盖 / 数字 | 协议 | 原始出处 | 核验镜像 | 状态 |\n'
            '|---|---|---|---|---|---|---|---|\n') if not en else (
            '| Model | Publisher | Dataset | Coverage | Protocol | Original source | Verified mirror | Status |\n'
            '|---|---|---|---|---|---|---|---|\n')
    lines = [head]
    for e in entries:
        cov = e['coverage'] + (' / ' + str(e['count']) + ' 个数值' if not en else ' / ' + str(e['count']) + ' values')
        proto = (e.get('protocolEn', e['protocol']) if en else e['protocol']).replace('|', '\\|').replace('\n', ' ')
        note = (e.get('noteEn', e['note']) if en else e['note']).replace('|', '\\|').replace('\n', ' ')
        lines.append('| {model} | {pub} | {ds} | {cov} | {proto} | [{srcword}]({src}) | {vm} | {st} |'.format(
            model=e.get('modelEn', e['model']) if en else e['model'],
            pub=e.get('publisherEn', e['publisher']) if en else e['publisher'],
            ds=e['datasetEn'] if en else e['dataset'], cov=cov,
            proto=(proto + ('<br>' + note if note else '')),
            srcword='Source' if en else '原文',
            src=e['source'],
            vm=('[Mirror](%s)' % e['verified_via'] if en else '[镜像](%s)' % e['verified_via']) if e['verified_via'] else ('Direct read' if en else '原页直读'),
            st=e['statusEn'] if en else e['status']))
    return ''.join(lines)

def gaps_md(en=False):
    out = []
    for g in gaps:
        title = g['itemEn'] if en else g['item']
        reason = g['reasonEn'] if en else g['reason']
        alt = g['alternativeEn'] if en else g['alternative']
        out.append(f"### {g.get('modelEn', g['model']) if en else g['model']} · {title}\n\n- {'Status' if en else '状态'}: {g['statusEn'] if en else g['status']}\n- {'Reason' if en else '原因'}: {reason}\n- {'Source' if en else '出处'}: {g['source']}\n" + (f"- {'Alternative' if en else '替代'}: {alt}\n" if alt else ''))
    return '\n'.join(out)

# ---- Independent re-audit (2026-12-06) -------------------------------------
AUDIT = json.load(io.open(os.path.join(OUT, 'audit.json'), encoding='utf-8'))

def audit_md(en=False):
    s = AUDIT['summary']
    if not en:
        out = [f"## 逐项复核（{AUDIT['date']}）", '',
               f"> 复核方法：{AUDIT['method']}", '',
               f"共复核 {s['sources_total']} 组数据源：{s['sources_exact']} 组数值完全一致，"
               f"{s['sources_precision_fixed']} 组修正末位精度，{s['sources_corrected']} 组重建错误数据，"
               f"{s['sources_unverifiable']} 组无法独立核实。", '',
               '### 完全一致', '']
        for x in AUDIT['exact']:
            out.append(f"- `{x['id']}` {x['name']}（{x['n']} 值）— {x['note']} · [出处]({x['source']})")
        out += ['', '### 已修正', '']
        for x in AUDIT['fixed'] + AUDIT['corrected']:
            out.append(f"- `{x['id']}` {x['name']}：原为「{x['before']}」；现为「{x['after']}」。{x['impact']} · [出处]({x['source']})")
        out += ['', '### 未能独立核实', '']
        for x in AUDIT['unverifiable']:
            out.append(f"- `{x['id']}` {x['name']}：{x['reason']} · [出处]({x['source']})")
    else:
        out = [f"## Independent re-audit ({AUDIT['date']})", '',
               f"> Method: {AUDIT['method_en'] if 'method_en' in AUDIT else AUDIT['method']}", '',
               f"Of {s['sources_total']} sources: {s['sources_exact']} matched exactly, "
               f"{s['sources_precision_fixed']} precision-corrected, {s['sources_corrected']} rebuilt, "
               f"{s['sources_unverifiable']} not independently verifiable.", '',
               '### Exact matches', '']
        for x in AUDIT['exact']:
            out.append(f"- `{x['id']}` {x.get('nameEn', x['name'])} ({x['n']} values) — {x.get('noteEn', x['note'])} · [source]({x['source']})")
        out += ['', '### Corrections', '']
        for x in AUDIT['fixed'] + AUDIT['corrected']:
            out.append(f"- `{x['id']}` {x.get('nameEn', x['name'])}: was [{x.get('beforeEn', x['before'])}], now [{x.get('afterEn', x['after'])}]. {x.get('impactEn', x['impact'])} · [source]({x['source']})")
        out += ['', '### Not independently verified', '']
        for x in AUDIT['unverifiable']:
            out.append(f"- `{x['id']}` {x.get('nameEn', x['name'])}: {x.get('reasonEn', x['reason'])} · [source]({x['source']})")
    return '\n'.join(out) + '\n'

AUDIT_ROWS = ''
for x in AUDIT['exact']:
    AUDIT_ROWS += (f"<div class='chip ok'>✓ 一致</div> <b>{x['id']}</b> — {x['name']}（{x['n']} 值）"
                   f" · <a href='{x['source']}' target='_blank' rel='noopener'>出处</a><br>")
for x in AUDIT['fixed'] + AUDIT['corrected']:
    AUDIT_ROWS += (f"<div class='chip warn'>修正</div> <b>{x['id']}</b> — {x['name']}：{x['after']}"
                   f" · <a href='{x['source']}' target='_blank' rel='noopener'>出处</a><br>")
for x in AUDIT['unverifiable']:
    AUDIT_ROWS += (f"<div class='chip warn'>待核</div> <b>{x['id']}</b> — {x['name']}：{x['reason']}"
                   f" · <a href='{x['source']}' target='_blank' rel='noopener'>出处</a><br>")

zh_md = f"""# LLM Quant Benchmarks · 数据来源台账

> 采集日期：{DATE} · 共 {len(entries)} 组数据、{n_numeric} 个可核对数值、{len(gaps)} 项缺口说明 · 交互版见 [sources.html](sources.html)

## 原则

{ledger['meta']['principle']}

台账按「数据组」登记：一组 = 一个发布方 + 一套协议 + 一张原始表。表格里的「覆盖 / 数字」是该组实际入库的数值个数；每个数值同时保存在 `assets/` 的 JSON 中，可用 `tools/` 下的生成器重建。

## 本轮补齐

""" + '\n'.join('- ' + a['zh'] for a in added) + f"""

## 数据来源明细

{md_table(False)}

## 未能补齐的缺口

{gaps_md(False)}

{audit_md(False)}
## 口径提醒

- Top-1 只看单 token argmax，不能代表推理能力；
- KLD 的参考基线有 BF16 / Q8_0 / UD-Q8_K_XL 多种，语料窗口从 512 到 64K 不等，同名量化档跨发布方数值不可直接比较；
- 表格中的空格表示发布方未发布或未测，不以估算值填充。

> 数据核对：{DATE}。引用数字请以「原始出处」链接为准。
"""
io.open(os.path.join(ROOT, 'SOURCES.md'), 'w', encoding='utf-8').write(zh_md)

en_md = f"""# LLM Quant Benchmarks · Source ledger

> Collected: {DATE} · {len(entries)} datasets, {n_numeric} traceable values, {len(gaps)} documented gaps · Interactive: [sources.html](sources.html)

## Principle

{ledger['meta']['principleEn']}

Each row is one publisher + one protocol + one source table. The coverage column counts values actually stored in the repository; every value is also present in the JSON under `assets/` and can be rebuilt with the scripts in `tools/`.

## Added in this pass

""" + '\n'.join('- ' + a['en'] for a in added) + f"""

## Source details

{md_table(True)}

## Gaps that remain

{gaps_md(True)}

{audit_md(True)}
## Caveats

- Top-1 is single-token argmax agreement and does not measure reasoning quality;
- KLD references vary (BF16 / Q8_0 / UD-Q8_K_XL) and corpora span 512 to 64K tokens, so the same quant tier is not comparable across publishers;
- Blank cells mean the publisher never measured or published them; no estimates are substituted.

> Data checked: {DATE}. Always cite the original source links.
"""
io.open(os.path.join(ROOT, 'SOURCES.en.md'), 'w', encoding='utf-8').write(en_md)

# ---------------- HTML ----------------
rows = []
for e in entries:
    search = ' '.join([e['model'], e['publisher'], e['dataset'], e['datasetEn'], e['status'], e['statusEn'], e['protocol']]).lower()
    vm = ('<a href="%s" target="_blank" rel="noopener">核验镜像</a>' % e['verified_via']) if e['verified_via'] else '原页直读'
    rows.append(
        '<tr data-search="{s}"><td>{model}</td><td>{pub}</td><td>{ds}<div class="sub">{metrics}</div></td>'
        '<td class="num">{n}</td><td class="proto">{proto}</td><td><a href="{src}" target="_blank" rel="noopener">原始出处</a></td>'
        '<td>{vm}</td><td><span class="chip {cls}">{st}</span></td></tr>'.format(
            s=search.replace('"', '&quot;'), model=e['model'], pub=e['publisher'],
            ds=e['dataset'], metrics=e['metrics'], n=e['count'],
            proto=e['protocol'].replace('<', '&lt;'), src=e['source'], vm=vm,
            st=e['status'], cls='ok' if e['status'].startswith('已核对') else 'warn'))

gap_rows = []
for g in gaps:
    gap_rows.append(
        '<div class="gap"><div class="gap-h"><b>{model}</b> · {item}<span class="chip warn">{st}</span></div>'
        '<p>{reason}</p><p class="alt">{alt}</p><a href="{src}" target="_blank" rel="noopener">官方出处</a></div>'.format(
            model=g['model'], item=g['item'], st=g['status'], reason=g['reason'],
            alt=g['alternative'], src=g['source']))

payload = json.dumps(ledger, ensure_ascii=False, indent=2)
html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>LLM Quant Benchmarks · 数据来源台账</title>
<style>
:root{--bg:#f6f7f9;--card:#fff;--text:#1b1f24;--muted:#606c7b;--border:#e2e7ee;--accent:#2563eb;--soft:#eef4ff;--ok:#1b7a4b;--okbg:#e9f7ef;--warn:#8a6100;--warnbg:#fff6df;--shadow:0 1px 2px rgba(16,24,40,.05),0 4px 12px rgba(16,24,40,.04)}
@media(prefers-color-scheme:dark){:root{--bg:#0e1116;--card:#181c23;--text:#e9ecf1;--muted:#98a3b2;--border:#2a303a;--accent:#82aaff;--soft:#1b2535;--ok:#7ee2a8;--okbg:#143026;--warn:#e6c982;--warnbg:#2b2416;--shadow:0 1px 2px rgba(0,0,0,.3),0 4px 12px rgba(0,0,0,.2)}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;line-height:1.55}
.wrap{max-width:1240px;margin:0 auto;padding:40px 20px 64px}
header h1{font-size:30px;margin:0 0 6px;letter-spacing:-.4px}
header p{color:var(--muted);margin:0;font-size:14px}
.stats{display:flex;flex-wrap:wrap;gap:10px;margin:24px 0}
.stat{background:var(--card);border:1px solid var(--border);border-radius:10px;padding:10px 16px;box-shadow:var(--shadow)}
.stat b{display:block;font-size:21px;font-variant-numeric:tabular-nums}.stat span{font-size:12px;color:var(--muted)}
.card{background:var(--card);border:1px solid var(--border);border-radius:12px;padding:18px 20px;box-shadow:var(--shadow);margin:18px 0}
h2{font-size:18px;margin:0 0 12px;padding-bottom:8px;border-bottom:1px solid var(--border)}
input{width:100%;padding:9px 12px;border:1px solid var(--border);border-radius:8px;background:var(--bg);color:var(--text);font-size:14px;margin-bottom:12px}
.scroll{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:12.5px}
th,td{border-bottom:1px solid var(--border);padding:9px 8px;text-align:left;vertical-align:top}
th{color:var(--muted);font-weight:600;white-space:nowrap}
td.num{text-align:right;font-variant-numeric:tabular-nums}
.sub{color:var(--muted);font-size:11px;margin-top:3px}
.proto{max-width:330px;color:var(--muted)}
.chip{display:inline-block;padding:2px 8px;border-radius:20px;font-size:11px;white-space:nowrap}
.chip.ok{background:var(--okbg);color:var(--ok)}.chip.warn{background:var(--warnbg);color:var(--warn)}
.gap{border-left:3px solid var(--warn);padding:2px 0 14px 14px;margin:14px 0}
.gap-h{font-size:14px}.gap-h .chip{margin-left:8px}
.gap p{margin:6px 0;color:var(--muted);font-size:13px}.gap .alt{color:var(--text)}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
.note{background:var(--soft);border-radius:8px;padding:12px 16px;font-size:13px;color:var(--muted)}
footer{margin-top:30px;color:var(--muted);font-size:12px;border-top:1px solid var(--border);padding-top:14px}
</style>
</head>
<body>
<div class="wrap">
<header><h1>数据来源台账</h1><p>每个数字都可回溯到一个发布方的原始页面与明确协议 · 采集 __DATE__ · <a href="index.html">返回首页</a></p></header>
<div class="stats">
<div class="stat"><b>__ENTRIES__</b><span>数据组</span></div>
<div class="stat"><b>__VALUES__</b><span>可核对数值</span></div>
<div class="stat"><b>__GAPS__</b><span>缺口说明</span></div>
<div class="stat"><b>__QUANTS__</b><span>量化版本</span></div>
</div>
<div class="note">一条曲线锁定一个发布方的单一协议；跨曲线只看形状与拐点，不比绝对高度。表格中的数值均写入 <code>assets/</code> 的 JSON，可用 <code>tools/</code> 重建。</div>
<div class="card">
<h2>来源明细 · Sources</h2>
<input id="q" placeholder="搜索模型 / 发布方 / 协议 / 状态…">
<div class="scroll"><table>
<thead><tr><th>模型</th><th>发布方</th><th>数据集</th><th>数值</th><th>协议</th><th>出处</th><th>核验</th><th>状态</th></tr></thead>
<tbody id="tb">__ROWS__</tbody>
</table></div>
</div>
<div class="card"><h2>未能补齐的缺口 · Gaps</h2>__GAPS_HTML__</div>
<div class="card"><h2>逐项复核 · Re-audit __DATE__</h2><div class="note">__AUDIT_SUMMARY__</div><div style="margin-top:12px">__AUDIT_ROWS__</div></div>
<footer>数据核对 __DATE__ · 引用数字请以「原始出处」链接为准 · 文本版 <a href="SOURCES.md">SOURCES.md</a> / <a href="SOURCES.en.md">English</a></footer>
</div>
<script>
const LEDGER = __PAYLOAD__;
const q=document.getElementById('q'), tb=document.getElementById('tb');
q.addEventListener('input',()=>{
  const v=q.value.trim().toLowerCase();
  [...tb.rows].forEach(r=>{r.style.display=(!v||r.dataset.search.includes(v))?'':'none';});
});
function count(){return LEDGER.entries.length;}
</script>
</body>
</html>
"""
html = (html.replace('__DATE__', DATE)
        .replace('__ENTRIES__', str(len(entries)))
        .replace('__VALUES__', str(n_numeric))
        .replace('__GAPS__', str(len(gaps)))
        .replace('__QUANTS__', str(sum(len(f['points']) for m in q['models'] for f in m['families'])))
        .replace('__ROWS__', '\n'.join(rows))
        .replace('__GAPS_HTML__', '\n'.join(gap_rows))
        .replace('__AUDIT_SUMMARY__', f"{AUDIT['summary']['sources_exact']} 组完全一致 / "
                  f"{AUDIT['summary']['sources_precision_fixed']} 组精度修正 / "
                  f"{AUDIT['summary']['sources_corrected']} 组重建 / "
                  f"{AUDIT['summary']['sources_unverifiable']} 组待核 · 方法：{AUDIT['method']}")
        .replace('__AUDIT_ROWS__', AUDIT_ROWS)
        .replace('__PAYLOAD__', payload))
io.open(os.path.join(ROOT, 'sources.html'), 'w', encoding='utf-8').write(html)
print('ledger entries', len(entries), 'values', n_numeric, 'gaps', len(gaps))

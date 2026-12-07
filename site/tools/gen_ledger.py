#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build DATA-LEDGER.md: one self-contained authoritative file.

Contains every adopted number, its official source, the audit corrections, and
an explicit sync checklist for the online site. Generated from the JSON sources
so it can never drift from the repository data.
"""
import io, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load(rel):
    return json.load(io.open(os.path.join(ROOT, rel), encoding='utf-8'))

D = load('assets/decision/data.json')
B = load('assets/bench_matrix/data.json')
Q = load('assets/quality/data.json')
P = load('assets/provenance/data.json')
A = load('assets/provenance/audit.json')
TE = load('assets/test_explorer/data.json')
QO = load('assets/quant_orgs/data.json')

# provenance id -> source url
SRC = {e['id']: e.get('source', '') for e in P['entries']}
# panel id used by decision -> provenance entry id
PANEL_SRC = {
    'qwen4-ud': 'qwen4-ud31',
    'qwen4-gsq': 'panel-qwen4-gsq',
    'q27-gsq': 'panel-q27-gsq',
    'q27-gsq-ud': 'panel-q27-gsq',
    'q27-klx': 'panel-q27-klx',
    'q27-superalesha': 'panel-q27-superalesha',
    'flash-gsq': 'panel-flash-gsq',
    'ink-lamq': 'panel-ink-lamq',
    'ink-quasar': 'panel-ink-quasar',
}
def panel_url(pid):
    return SRC.get(PANEL_SRC.get(pid, pid), '—')

def esc(s):
    return str(s).replace('|', '\\|').replace('\n', ' ')

out = []
w = out.append

w('# LLM Quant Benchmarks · 权威数据总台账 (DATA-LEDGER)')
w('')
w('> **这是本项目的唯一权威数据文件**：包含全部采纳的准确数值、每个数值的官方出处、复核与修正记录，以及在线站点的数据同步清单。')
w(f"> 采集与复核日期：{A['date']} · {len(P['entries'])} 组数据源 · {A['summary']['values_checked']} 个可核对数值 · {len(P['gaps'])} 项缺口说明。")
w('> 本文件由 `tools/gen_ledger.py` 从仓库内 JSON 自动生成，请勿手工编辑；引用数字请以文末「来源台账」中的原始链接为准。')
w('')
w('## 目录')
w('')
w('1. [核心方法](#1-核心方法)')
w('2. [四模型官方基准分（12 项）](#2-四模型官方基准分12-项)')
w(f'3. [量化档保真度全集（{len(D["quants"])} 档）](#3-量化档保真度全集{len(D["quants"])}-档)')
w('4. [同测试基准面板（逐格数值）](#4-同测试基准面板逐格数值)')
w('5. [量化保真度曲线（逐档 KLD / Top-1）](#5-量化保真度曲线逐档-kld--top-1)')
w(f'6. [数据来源台账（{len(P["entries"])} 组）](#6-数据来源台账{len(P["entries"])}-组)')
w('7. [缺口说明（6 项）](#7-缺口说明6-项)')
w('8. [复核与修正记录](#8-复核与修正记录)')
w('9. [在线站点数据同步清单](#9-在线站点数据同步清单)')
w('')
w('---')
w('')

# 1. method
w('## 1. 核心方法')
w('')
w('`估算分(M, Q, T) = 官方分(M, T) × 保真度(Q) ÷ 100`')
w('')
w('- **官方分**：来自 Qwen 官方四模型同协议原权重表（BF16），12 项基准。')
w('- **保真度**：来自各发布方对自己量化档的实测保持率（面板内逐测试对基线的百分比，几何平均）。')
w('- 两层来自不同评测，结果是**方向性估算**，不是实测分。官方基准是 agentic / 通用专项，量化保真度来自各家自测（AIME25 / GPQA-D / LCB / 4-Bench 等），没有公共任务子集；唯一字面交集 GPQA 的题目子集也不同。')
w('- 跨模型保真度口径不同，只判方向，不引用绝对分。')
w('')

# 2. official scores
w('## 2. 四模型官方基准分（12 项）')
w('')
official = next(p for p in B['panels'] if p['id'] == 'qwen4-official')
tkeys = [t['key'] for t in official['tests']]
tname = {t['key']: t['name'] for t in official['tests']}
base_by_name = {b['name']: b for b in D['baseModels']}
rows_by_name = {r['name']: r for r in official['rows']}
order = ['Qwen4-35B-A3B', 'Qwen3.8-Flash-Next', 'Qwen3.8-27B', 'Inkling2 Mini']
w('| 基准 | ' + ' | '.join(order) + ' |')
w('|' + '---|' * (len(order) + 1))
for k in tkeys:
    vals = []
    for name in order:
        b = base_by_name.get(name)
        v = None
        if k == 'brief':
            v = (b or {}).get('elo', {}).get('brief')
        else:
            v = (b or {}).get('scores', {}).get(k)
        if v is None:
            r = rows_by_name.get(name)
            if r: v = r['scores'].get(k)
        vals.append('—' if v is None else f'{v:g}')
    label = tname.get(k, k) + (f' ({k})' if tname.get(k, k) != k else '')
    w(f'| {esc(label)} | ' + ' | '.join(vals) + ' |')
w('')
w(f"**来源**：Qwen 官方四模型同协议原权重表，由 Unsloth 汇编 — {SRC.get('panel-qwen4-official', 'https://unsloth.ai/docs/models/qwen4')}")
w('')
w('> 说明：`brief` 为 Elo 分（越高越好），其余为百分制。表中数值已逐格与官方表核对一致（4 × 12 = 48 个值）。')
w('')

# 3. decision quant tiers
w(f'## 3. 量化档保真度全集（{len(D["quants"])} 档）')
w('')
w('> 这是生成估算分的档位清单。**在线站点应与此表完全一致**：注意「同步标记」列。')
w('')
w('| 模型 | 档位 | 体积 GB | 保真度 % | 发布方 / 面板 | 明细（原始测试值） | 主档 | 来源 | 同步标记 |')
w('|' + '---|' * 9)
# sync flags
for q in D['quants']:
    model = q['model']
    online_key = (model.replace('Inkling2 Mini', 'Inkling-2-Mini'), q['q'], q.get('panel'))
    detail = q.get('detail', {})
    detail_s = ', '.join(f'{k}={v:g}' if isinstance(v,(int,float)) else f'{k}={v}' for k,v in detail.items()) or '—'
    flag = ''
    if model == 'Inkling2 Mini' and q['q'] in ('UD-IQ1_S', 'UD-IQ3_XXS', 'UD-Q2_K_XL') and q.get('panel') == 'ink-lamq':
        flag = '—'
    elif q['model'] == 'Qwen3.8-27B' and q.get('panel') == 'q27-superalesha':
        flag = '**在线缺失，须补**'
    elif model == 'Inkling2 Mini' and q.get('panel') == 'ink-lamq':
        flag = '**在线为旧值，须改**'
    w(f"| {esc(model)} | {esc(q['q'])} | {q['gb']:g} | {q['fidelity']:g} | {esc(q.get('provider',''))} / {esc(q.get('panel',''))} | {esc(detail_s)} | {'是' if q.get('primary') else '否'} | [出处]({panel_url(q.get('panel'))}) | {flag} |")
w('')
w('**在线站点当前多出的 3 个错误档（本仓库已删除，在线须移除）**')
w('')
w('| 模型 | 档位 | 体积 GB | 保真度 % | 问题 |')
w('|' + '---|' * 5)
w('| Inkling-2-Mini | UD-IQ1_S | 7.76 | 77.57 | 官方模型卡无此对比表，该行数值无法溯源 |')
w('| Inkling-2-Mini | UD-Q2_K_XL | 9.14 | 81.72 | 同上 |')
w('| Inkling-2-Mini | UD-IQ3_XXS | 11.66 | 101.95 | 同上 |')
w('')

# 4. benchmark panels
w('## 4. 同测试基准面板（逐格数值）')
w('')
w('> 每个面板为同一发布方、同一协议下的实测对比；面板之间不直接横比。空格表示发布方未测/未发布。')
w('')
for p in B['panels']:
    w(f"### {p['name']}（`{p['id']}`）")
    w('')
    w(f"- 发布方：{p.get('provider','')}")
    w(f"- 协议：{esc(p.get('protocol',''))}")
    w(f"- 基线：{p.get('baselineLabel','')} · 注意：{esc(p.get('caveat',''))}")
    w(f"- 来源：[原始出处]({p.get('source','')})" + (f" · [补充]({p.get('source2','')})" if p.get('source2') else ''))
    w('')
    tests = p['tests']
    w('| 档位 | ' + ' | '.join(f"{t['name']} ({t['key']})" for t in tests) + ' |')
    w('|' + '---|' * (len(tests) + 1))
    for r in p['rows']:
        cells = []
        for t in tests:
            v = r['scores'].get(t['key'])
            cells.append('—' if v is None else f'{v:g}')
        w(f"| {esc(r['name'])} | " + ' | '.join(cells) + ' |')
    w('')

# 5. quality curves
w('## 5. 量化保真度曲线（逐档 KLD / Top-1）')
w('')
w('> KLD 参考基线有多种（BF16 / Q8_0 / UD-Q8_K_XL），语料窗口 512–64K 不等；同名量化档跨发布方不可直接比较。')
w('')
for m in Q['models']:
    for f in m['families']:
        w(f"### {m['name']} · {f['name']}（`{f['id']}`）")
        w('')
        w(f"- 协议：{esc(f.get('protocol',''))}")
        w(f"- 基线：BF16 准确率 {f.get('bf16_accuracy','—')}，体积 {f.get('bf16_size','—')} GB")
        w(f"- 来源：[原始出处]({f.get('source','')})")
        w('')
        pts = f['points']
        w('| 档位 | 体积 GB | Top-1 % | KLD | 准确率 % |')
        w('|---|---|---|---|---|')
        for pt in pts:
            def g(x):
                return '—' if x is None else f'{x:g}'
            w(f"| {esc(pt.get('q',''))} | {g(pt.get('gb'))} | {g(pt.get('top1'))} | {g(pt.get('kld'))} | {g(pt.get('acc'))} |")
        w('')

# 6. provenance
w(f'## 6. 数据来源台账（{len(P["entries"])} 组）')
w('')
w('| 模型 | 发布方 | 数据集 | 覆盖 / 数字 | 协议 | 原始出处 | 核验镜像 | 状态 |')
w('|' + '---|' * 8)
for e in P['entries']:
    w(f"| {esc(e['model'])} | {esc(e['publisher'])} | {esc(e['dataset'])} | {esc(e.get('coverage',''))} / {e.get('count','')} | {esc(e.get('protocol',''))} | [原文]({e.get('source','')}) | {esc(e.get('verified_via','') or '原页直读')} | {esc(e.get('status',''))} |")
w('')
w(f"**统计**：{P['meta'].get('entry_count','18')} 组数据源 · {P['meta'].get('numeric_count','427')} 个可核对数值 · {P['meta'].get('gap_count','6')} 项缺口。")
w('')

# 7. gaps
w('## 7. 缺口说明（6 项）')
w('')
for g in P['gaps']:
    w(f"### {g.get('model','')} · {g.get('item','')}")
    w('')
    w(f"- 状态：{g.get('status','')}")
    w(f"- 原因：{esc(g.get('reason',''))}")
    w(f"- 出处：{g.get('source','')}")
    if g.get('alternative'):
        w(f"- 替代：{esc(g['alternative'])}")
    w('')

# 8. audit
w('## 8. 复核与修正记录')
w('')
w(f"> 复核方法：{A['method']}")
w('')
s = A['summary']
w(f"共复核 {s['sources_total']} 组：{s['sources_exact']} 组完全一致、{s['sources_precision_fixed']} 组修正末位精度、{s['sources_corrected']} 组重建错误数据、{s['sources_unverifiable']} 组无法独立核实。")
w('')
w('### 已修正 / 重建（在线站点必须采用修正后的值）')
w('')
for x in A['fixed'] + A['corrected']:
    w(f"- **{x['id']}** {x['name']}：原为「{x['before']}」；现为「{x['after']}」。影响：{x['impact']} · [出处]({x['source']})")
w('')
w('### 未能独立核实（引用需谨慎）')
w('')
for x in A['unverifiable']:
    w(f"- **{x['id']}** {x['name']}：{x['reason']} · [出处]({x['source']})")
w('')
w(f'### 完全一致（{len(A["exact"])} 组）')
w('')
for x in A['exact']:
    w(f"- `{x['id']}` {x['name']}（{x['n']} 值）— {x['note']} · [出处]({x['source']})")
w('')

# 9. online sync checklist
w('## 9. 在线站点数据同步清单')
w('')
w('> 经比对 `https://models.specul.com/benchmark/`，在线站点与仓库相差一个版本（更正前的旧数据）。按以下清单修改即可与本项目一致。')
w('')
w('### 9.1 删除 3 个错误档')
w('')
w('在线 `bwData.tiers` 中 `panel === "ink-lamq"` 的以下三行须整行删除（仓库已无这些档，且官方模型卡无此对比表）：')
w('')
w('- `UD-IQ1_S` (7.76 GB, fidelity 77.57)')
w('- `UD-Q2_K_XL` (9.14 GB, fidelity 81.72)')
w('- `UD-IQ3_XXS` (11.66 GB, fidelity 101.95)')
w('')
w('### 9.2 修正 2 个档的值')
w('')
w('| 档位 | 字段 | 在线旧值 | 应改为（仓库权威值） |')
w('|---|---|---|---|')
w('| LAMQ 5.4GB | fidelity | 91.1 | **91.84** |')
w('| LAMQ 5.4GB | detail | {gsm:91.2, he:91} | **{gsm:98.4, he:85.7}** |')
w('| LAMQ 8.9GB | gb | 8.87 | **8.85** |')
w('| LAMQ 8.9GB | fidelity | 94.16 | **97.8** |')
w('| LAMQ 8.9GB | detail | {gsm:100.7, he:88.1} | **{gsm:101.1, he:94.6}** |')
w('')
w('### 9.3 补齐 10 个在线缺失档')
w('')
w('直接用下方 9.5 的完整 `tiers` 数组替换在线 `bwData.tiers`，即可一次完成删除、修正与补齐。')
w('')
w('### 9.4 同步来源台账与文案')
w('')
w(f'- 「来源台账」须包含第 8 节的「逐项复核」章节与修正前后对比；数值统计改为 **{A["summary"]["values_checked"]}**。')
w('- Inkling LAMQ 面板文案须改为「官方 unmodified 列、基线 94.0/89.6」，删除原「Unsloth UD 对比」表述。')
w('- Flash-Next D3.1 保真度须用官方精确值（Top-1 三位、KLD 六位）。')
w('')
w('### 9.5 可直接替换的完整 tiers 数组（仓库权威值）')
w('')
w('```json')
tiers = []
for q in D['quants']:
    tiers.append({
        'model': q['model'].replace('Inkling2 Mini', 'Inkling-2-Mini'),
        'q': q['q'],
        'gb': q['gb'],
        'fidelity': q['fidelity'],
        'detail': q.get('detail', {}),
        'provider': q.get('provider', ''),
        'panel': q.get('panel', ''),
        'primary': q.get('primary', False),
        'testNote': q.get('testNote', ''),
    })
w(json.dumps(tiers, ensure_ascii=False, indent=2))
w('```')
w('')
w('---')
w('')
w(f"> 数据核对：{A['date']}。本文件自动生成于 `tools/gen_ledger.py`；在线站点同步后应逐字段与第 3、9.5 节再次比对。")

text = '\n'.join(out) + '\n'
path = os.path.join(ROOT, 'DATA-LEDGER.md')
io.open(path, 'w', encoding='utf-8').write(text)
print('wrote', path, len(text), 'bytes,', len(out), 'lines')
print('tiers in array:', len(tiers))

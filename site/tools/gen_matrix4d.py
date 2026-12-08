# -*- coding: utf-8 -*-
"""四维联动选型矩阵数据源：模型(前置) × 显存档位 × 量化档 × 发布方/评测口径。

唯一输入是已经逐项复核过的 assets/decision/data.json（60 档），
外加 bench_matrix 的面板测试名与 provenance 的来源链接。
本脚本只做重组与打标签，不引入任何新数字。
"""
import io
import json
import os
import re
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

D = json.load(io.open(os.path.join(ROOT, 'assets', 'decision', 'data.json'), encoding='utf-8'))
B = json.load(io.open(os.path.join(ROOT, 'assets', 'bench_matrix', 'data.json'), encoding='utf-8'))
P = json.load(io.open(os.path.join(ROOT, 'assets', 'provenance', 'data.json'), encoding='utf-8'))

MODELS = [
    ('Qwen4-35B-A3B', 'Qwen4 35B', '#e8590c'),
    ('Qwen3.8-27B', 'Qwen3.8 27B', '#1c7ed6'),
    ('Qwen3.8-Flash-Next', 'Flash-Next', '#7048e8'),
    ('Inkling2 Mini', 'Inkling Mini', '#2f9e44'),
]
MODEL_SHORT = {m: s for m, s, _ in MODELS}
MODEL_COLOR = {m: c for m, _, c in MODELS}

VRAM_TIERS = ['≤8GB', '8–12GB', '12–16GB', '16–24GB', '24–32GB', '32–66GB', '≥66GB']

TEST_LABEL = {
    'acc': '4-Bench准确率', 'bfcl': 'BFCL', 'vis': '视觉', 'top1': 'Top-1',
    'aime25': 'AIME25', 'gpqa': 'GPQA-D', 'lcb': 'LCB v6', 'taskavg': '3-task均值',
    'zs': '零样本5项', 'wiki2': 'WikiText2', 'c4': 'C4', 'fwe': 'FineWebEdu',
    'gsm': 'GSM8K', 'mmlu': 'MMLU-Pro', 'ifeval': 'IFEval', 'he': 'HumanEval+',
    'mbpp': 'MBPP+', 'aime': 'AIME', 'math': 'MATH-500',
    'pass': '300任务', 'agent': 'Agentic阶梯',
}

PROVIDER_GROUP = {
    'Unsloth Dynamic v3.1': 'Unsloth UD v3.1',
    'Unsloth Dynamic v3.1（ISTA 同协议复测）': 'Unsloth UD（ISTA复测）',
    'ISTA-DASLab GSQ-RCO': 'ISTA GSQ-RCO',
    'QUASAR-QAT': 'QUASAR-QAT',
    'superalesha（300任务+Agentic，个人评测）': '@superalesha（个人）',
    'LookAtMyQuant（个人仓库）': 'LAMQ（个人）',
    'KarLexAI KLX（个人仓库）': 'KLX（个人）',
}

PANEL_CHART = {
    'qwen4-ud': 'assets/bench_matrix/bm-qwen4-ud.png',
    'qwen4-gsq': 'assets/bench_matrix/bm-qwen4-gsq.png',
    'q27-gsq': 'assets/bench_matrix/bm-q27-gsq.png',
    'q27-gsq-ud': 'assets/bench_matrix/bm-q27-gsq.png',
    'q27-klx': 'assets/bench_matrix/bm-q27-klx.png',
    'q27-superalesha': 'assets/bench_matrix/bm-q27-superalesha.png',
    'flash-gsq': 'assets/bench_matrix/bm-flash-gsq.png',
    'ink-quasar': 'assets/bench_matrix/bm-ink-quasar.png',
    'ink-lamq': 'assets/bench_matrix/bm-ink-lamq.png',
}

PANEL_PROTOCOL = {
    'qwen4-ud': '4-Bench / BFCL / 视觉 / Top-1',
    'qwen4-gsq': 'AIME25 / GPQA-D / LCB v6 / 3-task均值',
    'q27-gsq': 'AIME25 / GPQA-D / LCB v6 / 零样本 / PPL',
    'q27-gsq-ud': 'AIME25 / GPQA-D / LCB v6 / 零样本 / PPL',
    'flash-gsq': 'AIME25 / GPQA-D / LCB v6 / 3-task均值 / 零样本',
    'ink-quasar': 'GSM8K / MMLU-Pro / IFEval / HumanEval+ / MBPP+ / GPQA-D',
    'ink-lamq': 'GSM8K / HumanEval',
    'q27-klx': 'AIME / IFEval / MATH-500',
    'q27-superalesha': '300任务 / Agentic阶梯',
}


def vram_tier(gb):
    if gb <= 8:
        return VRAM_TIERS[0]
    if gb <= 12:
        return VRAM_TIERS[1]
    if gb <= 16:
        return VRAM_TIERS[2]
    if gb <= 24:
        return VRAM_TIERS[3]
    if gb <= 32:
        return VRAM_TIERS[4]
    if gb <= 66:
        return VRAM_TIERS[5]
    return VRAM_TIERS[6]


def quant_tags(q):
    s = q.upper()
    if s.startswith('UD-IQ'):
        fam = 'UD-IQ'
    elif s.startswith('UD-Q'):
        fam = 'UD-Q'
    elif s.startswith('GSQ'):
        fam = 'GSQ-RCO'
    elif s.startswith('KLX'):
        fam = 'KLX'
    elif s.startswith('LAMQ'):
        fam = 'LAMQ'
    elif s.startswith('FP8'):
        fam = 'FP8'
    elif s.startswith('IQ'):
        fam = 'IQ'
    elif 'Q3_K' in s:
        fam = 'Q3_K'
    elif 'Q4_K' in s:
        fam = 'Q4_K'
    elif 'Q5_K' in s:
        fam = 'Q5_K'
    elif 'Q6_K' in s:
        fam = 'Q6_K'
    else:
        fam = '其他'
    m = re.search(r'(?:IQ|Q)([1-8])', s)
    if m:
        bits = m.group(1) + '-bit'
    elif fam == 'FP8':
        bits = 'FP'
    elif fam == 'LAMQ':
        bits = '自定义'
    else:
        bits = '—'
    return fam, bits


source_by_panel = {e['id'].replace('panel-', '', 1): e for e in P['entries'] if e['id'].startswith('panel-')}
panel_tests = {p['id']: p.get('tests', []) for p in B['panels']}

records = []
for i, q in enumerate(D['quants'], 1):
    panel = q['panel']
    src = source_by_panel.get(panel, {})
    fam, bits = quant_tags(q['q'])
    provider = PROVIDER_GROUP.get(q['provider'], q['provider'])
    protocol = PANEL_PROTOCOL.get(panel)
    if not protocol:
        protocol = ' / '.join(TEST_LABEL.get(t.get('key'), t.get('name', '')) for t in panel_tests.get(panel, []))
    unverified = panel == 'q27-superalesha'
    records.append({
        'id': 'T%02d' % i,
        'model': q['model'],
        'modelShort': MODEL_SHORT[q['model']],
        'modelColor': q.get('color', MODEL_COLOR[q['model']]),
        'q': q['q'],
        'gb': q['gb'],
        'vramTier': vram_tier(q['gb']),
        'fits24': q['gb'] <= 24,
        'quantFamily': fam,
        'bits': bits,
        'provider': provider,
        'providerFull': q['provider'],
        'panel': panel,
        'protocol': protocol,
        'fidelity': q['fidelity'],
        'tests': q.get('tests', 0),
        'detail': q.get('detail', {}),
        'primary': bool(q.get('primary', False)),
        'unverified': unverified,
        'source': '未能独立核实（第三方聚合，见台账）' if unverified else (src.get('source') or q['provider']),
        'sourceUrl': src.get('source', ''),
        'chart': PANEL_CHART.get(panel, ''),
    })


def ordered(field, extra=None):
    c = Counter(r[field] for r in records)
    vals = [v for v in c if v]
    if extra:
        vals = [v for v in extra if v in c] + [v for v in vals if v not in extra]
    else:
        vals = sorted(vals, key=lambda v: (-c[v], v))
    return vals


out = {
    'meta': {
        'title': '四模型 · 分层选型矩阵',
        'subtitle': '先选模型，再按 显存档位 × 量化档 × 发布方/口径 逐层收窄',
        'repo': 'https://github.com/lifeidle/llm-quant-benchmarks',
        'updated': '2026-12-08',
        'sourceLedger': 'DATA-LEDGER.md',
        'layers': {
            'L0': {'name': '模型层', 'nameEn': 'Model', 'desc': '前置维度：先锁定一个模型，下面的标签组只显示该模型实际有的值'},
            'L1': {'name': '显存档位层', 'nameEn': 'VRAM tier', 'desc': 'GGUF 体积所在区间，以及是否落在 24GB 单卡预算内'},
            'L2': {'name': '模型量化层', 'nameEn': 'Quantization', 'desc': '量化族与位宽；同一档位跨发布方数值不可横比'},
            'L3': {'name': '发布方 / 评测口径层', 'nameEn': 'Publisher & protocol', 'desc': '面板发布方 + 该面板实际测过的任务，决定保真度怎么算'},
        },
        'models': [{'id': m, 'short': s, 'color': c, 'count': sum(1 for r in records if r['model'] == m)}
                   for m, s, c in MODELS],
        'vramTiers': ordered('vramTier', VRAM_TIERS),
        'quantFamilies': ordered('quantFamily'),
        'bitWidths': ordered('bits', ['1-bit', '2-bit', '3-bit', '4-bit', '5-bit', '6-bit', '8-bit', 'FP', '自定义', '—']),
        'providers': ordered('provider'),
        'protocols': ordered('protocol'),
        'note': '保真度 = 该档在自身面板内逐测试对基线的几何平均；跨模型口径不同，只判方向。>100% 读作追平基线的方差。',
    },
    'records': records,
}

path = os.path.join(ROOT, 'assets', 'matrix4d', 'data.json')
os.makedirs(os.path.dirname(path), exist_ok=True)
io.open(path, 'w', encoding='utf-8').write(json.dumps(out, ensure_ascii=False, indent=2) + '\n')
print('written', path, 'records', len(records))
print('families', out['meta']['quantFamilies'])
print('bits', out['meta']['bitWidths'])
print('providers', out['meta']['providers'])
print('vram', out['meta']['vramTiers'])

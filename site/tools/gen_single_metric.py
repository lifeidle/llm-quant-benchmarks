# -*- coding: utf-8 -*-
"""把 bench_matrix/data.json 重组为「单测试项 -> 体积x得分 多模型曲线」结构。"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'assets', 'bench_matrix', 'data.json')
OUT = os.path.join(ROOT, 'assets', 'single_metric', 'data.json')

d = json.load(open(SRC, encoding='utf-8'))

# panel -> series 定义: (series_id, model, label, color, dash, is_base)
def series_of(panel_id, row):
    tag = row.get('tag', '')
    if panel_id == 'q27-gsq':
        if tag == '基线': return ('q27-bf16', 'Qwen3.8-27B', 'BF16 原权重', '#1c7ed6', True, True)
        if tag.startswith('ISTA'): return ('q27-gsq', 'Qwen3.8-27B', 'GSQ-RCO (ISTA)', '#1c7ed6', False, False)
        if 'Unsloth' in tag: return ('q27-ud', 'Qwen3.8-27B', 'Unsloth UD 3.1 (@ISTA 复测)', '#1c7ed6', True, False)
    if panel_id == 'flash-gsq':
        if tag == '基线': return ('flash-bf16', 'Qwen3.8-Flash-Next', 'BF16 原权重', '#7048e8', True, True)
        return ('flash-gsq', 'Qwen3.8-Flash-Next', 'GSQ-RCO (ISTA)', '#7048e8', False, False)
    if panel_id == 'qwen4-ud':
        if tag.startswith('acc'): return ('q4-bf16', 'Qwen4-35B-A3B', 'BF16 原权重', '#e8590c', True, True)
        return ('q4-ud', 'Qwen4-35B-A3B', 'Unsloth UD 3.1', '#e8590c', False, False)
    if panel_id == 'qwen4-gsq':
        if tag == '基线': return None  # 与 UD 面板共用原权重基线，不再重复画一条
        return ('q4-gsq', 'Qwen4-35B-A3B', 'GSQ-RCO (ISTA)', '#d6336c', False, False)
    if panel_id == 'ink-quasar':
        if tag == '参考': return ('ink-q8', 'Inkling-2-Mini', 'Q8_0 参考', '#2f9e44', True, True)
        return ('ink-quasar', 'Inkling-2-Mini', 'QUASAR-QAT', '#2f9e44', False, False)
    if panel_id == 'ink-lamq':
        if tag == '基线': return ('ink-bf16', 'Inkling-2-Mini', 'BF16 教师', '#2f9e44', True, True)
        if tag == 'SQYFR': return ('ink-lamq', 'Inkling-2-Mini', 'LAMQ SQYFR', '#2f9e44', True, False)
    if panel_id == 'q27-klx':
        if tag == '基线': return ('q27-bf16', 'Qwen3.8-27B', 'BF16 原权重', '#1c7ed6', True, True)
        return ('q27-klx', 'Qwen3.8-27B', 'KLX GGUF', '#1c7ed6', True, False)
    if panel_id == 'q27-superalesha':
        if tag == '基线': return ('q27-bf16', 'Qwen3.8-27B', 'BF16 原权重', '#1c7ed6', True, True)
        return ('q27-comm', 'Qwen3.8-27B', 'Unsloth UD (社区复测)', '#1c7ed6', False, False)
    return None

# 测试项元信息（key -> name/unit/better/note）；note 说明覆盖与口径
META = {
    'lcb':   ('LiveCodeBench v6', '分', 'high',
              '覆盖 Qwen3.8-27B + Flash-Next + Qwen4 ISTA GSQ-RCO 三个模型。前两家为 ISTA 同协议；Qwen4 新面板体积是 On GPU 权重，另需系统内存 n-gram 表，只比同面板趋势。'),
    'aime25':('AIME25', '分', 'high',
              '覆盖 27B + Flash-Next + Qwen4 ISTA GSQ-RCO。注意 BF16=100 为满分上限，多项量化也达 100（天花板效应，难分高下）。'),
    'gpqa':  ('GPQA-Diamond', '分', 'high',
              '覆盖 27B + Flash-Next + Inkling + Qwen4 ISTA GSQ-RCO。混了 ISTA 与 QUASAR 两套口径（Inkling 参考 Q8_0 而非 BF16）；Qwen4 新面板用粉红区分，体积为 VRAM 权重。'),
    'taskavg':('三项任务均值', '分', 'high',
              '仅 Qwen4 ISTA GSQ-RCO 新面板：AIME25 / GPQA-Diamond / LCB v6 三项均值，4 档 + BF16。不同机构的任务均值口径不同，只比同一面板内的趋势。'),
    'zs':    ('Zero-shot 5 项均分', '分', 'high',
              '27B + Flash-Next 两个模型、12 个版本，ISTA 同协议。Flash-Next IQ3_S 未评测。'),
    'wiki2': ('WikiText-2 PPL', 'PPL', 'low',
              '27B + Flash-Next，ISTA 同协议。PPL 越低越好，非百分制得分。'),
    'c4':    ('C4 PPL', 'PPL', 'low',
              '27B + Flash-Next，ISTA 同协议。PPL 越低越好。'),
    'fwe':   ('FineWeb-Edu PPL', 'PPL', 'low',
              '27B + Flash-Next，ISTA 同协议。PPL 越低越好。'),
    'acc':   ('4-Bench 准确率', '%', 'high',
              '仅 Qwen4-35B-A3B，但有完整 21 档 + BF16（22 点），是量化档位最全的一条曲线。其他模型无同款测试。'),
    'top1':  ('Top-1 一致率', '%', 'high',
              '仅 Qwen4，22 点，与 BF16 的 token 一致率，基线=100。量化保真度曲线，非任务得分。'),
    'bfcl':  ('BFCL v3 工具调用', '分', 'high',
              '仅 Qwen4，14 点（部分档未评测），基线为 UD-Q8_K_XL 而非 BF16。'),
    'vis':   ('视觉 3 项总分', '分', 'high',
              '仅 Qwen4，8 点（仅 Q4 及以上档），基线为 UD-Q8_K_XL。'),
    'gsm':   ('GSM8K', '%', 'high',
              '仅 Inkling，12 点，但混 QUASAR（reasoning on，96–97%）与 LAMQ（reasoning off，200 题，86–95%）两套口径——数值不可直接比，连线仅看各自趋势。'),
    'mmlu':  ('MMLU-Pro', '分', 'high',
              '仅 Inkling QUASAR，4 点（IQ3_XXS / Q3_K_M / IQ4_XS / Q8_0）。'),
    'ifeval':('IFEval', '分', 'high',
              '2 模型：Inkling QUASAR（4 点）+ 27B KLX（6 点），两套口径，数值不可直接比。'),
    'he':    ('HumanEval', '%', 'high',
              '仅 Inkling，10 点，混 QUASAR(HumanEval+) 与 LAMQ(reasoning off,164题) 两套口径。'),
    'mbpp':  ('MBPP+', '分', 'high',
              '仅 Inkling QUASAR，4 点。'),
    'aime':  ('AIME 25+26', '分', 'high',
              '仅 27B KLX，6 点。合并集，与 ISTA 的 AIME25 不同子集。'),
    'math':  ('MATH-500', '分', 'high',
              '仅 27B KLX，6 点。'),
    'pass':  ('300 任务通过率', '%', 'high',
              '仅 27B 社区复测，7 点（部分档未跑）。BF16=80.3，UD-IQ1_M=43。'),
    'agent': ('Agentic /720', '分', 'high',
              '仅 27B 社区复测，6 点，BF16 未跑该阶梯。'),
}

# 聚合: metric_key -> {series_id -> {series meta, points}}
agg = {}
for p in d['panels']:
    pid = p['id']
    if pid == 'qwen4-official':
        continue  # 原权重无体积数据，无法画体积轴
    for t in p['tests']:
        key = t['key']
        if key not in META:
            continue
        for r in p['rows']:
            v = r['scores'].get(key)
            size = r.get('size')
            if v is None or size is None:
                continue
            sm = series_of(pid, r)
            if not sm:
                continue
            sid, model, label, color, dash, is_base = sm
            agg.setdefault(key, {})
            s = agg[key].setdefault(sid, {
                'id': sid, 'model': model, 'label': label, 'color': color,
                'dash': dash, 'isBase': is_base, 'protocol': p['name'],
                'points': []
            })
            # 去重: 同 size 且同 q 不重复
            if any(abs(pt['size'] - size) < 1e-6 for pt in s['points']):
                continue
            s['points'].append({'q': r['name'], 'size': round(size, 2), 'score': v})

metrics = []
for key, (name, unit, better, note) in META.items():
    if key not in agg:
        continue
    series = list(agg[key].values())
    for s in series:
        s['points'].sort(key=lambda x: x['size'])
    models = sorted({s['model'] for s in series})
    points = sum(len(s['points']) for s in series)
    protocols = sorted({s['protocol'] for s in series})
    metrics.append({
        'key': key, 'name': name, 'unit': unit, 'better': better,
        'coverage': {'models': models, 'modelCount': len(models),
                     'seriesCount': len(series), 'pointCount': points,
                     'protocols': protocols, 'protocolCount': len(protocols)},
        'note': note, 'series': series
    })

# 按覆盖模型数降序、再按点数降序，便于用户看到哪个测试最广
metrics.sort(key=lambda m: (-m['coverage']['modelCount'], -m['coverage']['pointCount']))

out = {
    'meta': {
        'collected': '2026-12-06',
        'title': '单测试项 · 容量-得分曲线',
        'axis': '横轴 = 量化文件体积 (GB)，纵轴 = 该测试绝对得分',
        'principle': '一个测试项一张图；同一模型同一发布方的各量化档按体积连成一条线；基线与量化线分开。',
        'source': 'assets/bench_matrix/data.json（各发布方公开模型卡）'
    },
    'metrics': metrics
}
json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)

print('metrics:', len(metrics))
for m in metrics:
    c = m['coverage']
    print(f"  {m['key']:8s} {m['name'][:16]:18s} models={c['modelCount']} series={c['seriesCount']} pts={c['pointCount']} protocols={c['protocolCount']}")

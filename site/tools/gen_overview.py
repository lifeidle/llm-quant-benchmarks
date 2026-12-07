#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the cross-model selection overview chart (zh/en x light/dark).

A grouped bar chart: 12 official benchmarks x 5 series (four original models
plus a separate Qwen4 ISTA GSQ-RCO line). Each bar is the series' estimated
score under 24GB, normalized so that the best official score on that benchmark
= 100. This makes benchmarks with different scales (percentage and Elo)
comparable in one view.

estimated = official_score * tier_fidelity / 100
normalized = estimated / best_official_on_benchmark * 100

The representative tier per model is the highest-fidelity tier that fits in
24GB; if none fits, the smallest available tier is used and flagged as
over-budget. Fidelity comes from each publisher's own panel, so cross-model
comparison is directional only.

Outputs 4 SVGs into assets/overview/. gen_png.py turns them into PNGs.
"""
import json, io, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OUT = os.path.join(ROOT, 'assets', 'overview')
os.makedirs(OUT, exist_ok=True)

REPO = 'github.com/lifeidle/llm-quant-benchmarks'
DATE = '2026-12-06'

D = json.load(io.open(os.path.join(ROOT, 'assets', 'decision', 'data.json'), encoding='utf-8'))
B = json.load(io.open(os.path.join(ROOT, 'assets', 'bench_matrix', 'data.json'), encoding='utf-8'))
T = json.load(io.open(os.path.join(ROOT, 'assets', 'test_explorer', 'data.json'), encoding='utf-8'))

official = next(p for p in B['panels'] if p['id'] == 'qwen4-official')
rows = {r['name']: r['scores'] for r in official['rows']}
test_meta = {t['id']: t for t in T['tests']}

MODELS = ['Qwen4-35B-A3B', 'Qwen4-ISTA-GSQ', 'Qwen3.8-Flash-Next', 'Qwen3.8-27B', 'Inkling2 Mini']
OFFICIAL_MODELS = ['Qwen4-35B-A3B', 'Qwen3.8-Flash-Next', 'Qwen3.8-27B', 'Inkling2 Mini']
SERIES_DEF = {
    'Qwen4-35B-A3B': dict(official='Qwen4-35B-A3B', panel='qwen4-ud'),
    'Qwen4-ISTA-GSQ': dict(official='Qwen4-35B-A3B', panel='qwen4-gsq'),
    'Qwen3.8-Flash-Next': dict(official='Qwen3.8-Flash-Next', panel=None),
    'Qwen3.8-27B': dict(official='Qwen3.8-27B', panel=None),
    'Inkling2 Mini': dict(official='Inkling2 Mini', panel=None),
}
SHORT = {
    'Qwen4-35B-A3B': 'Qwen4 35B',
    'Qwen4-ISTA-GSQ': 'Qwen4 ISTA',
    'Qwen3.8-Flash-Next': 'Flash-Next',
    'Qwen3.8-27B': 'Qwen3.8 27B',
    'Inkling2 Mini': 'Inkling Mini',
}
SERIES_LIGHT = {
    'Qwen4-35B-A3B': '#e8590c', 'Qwen4-ISTA-GSQ': '#d6336c',
    'Qwen3.8-Flash-Next': '#7048e8', 'Qwen3.8-27B': '#1c7ed6',
    'Inkling2 Mini': '#2f9e44',
}
SERIES_DARK = {
    'Qwen4-35B-A3B': '#ff922b', 'Qwen4-ISTA-GSQ': '#ff6b9a',
    'Qwen3.8-Flash-Next': '#b197fc', 'Qwen3.8-27B': '#4cc9f0',
    'Inkling2 Mini': '#51cf66',
}

# representative tier per series; Qwen4 gets two separate publisher lines
BEST = {}
for m, cfg in SERIES_DEF.items():
    qs = [q for q in D['quants'] if q['model'] == cfg['official']
          and (cfg['panel'] is None or q.get('panel') == cfg['panel'])]
    fits = [q for q in qs if q['gb'] <= 24]
    q = max(fits, key=lambda x: x['fidelity']) if fits else min(qs, key=lambda x: x['gb'])
    BEST[m] = q

# normalized data per benchmark
DATA = []
for key in ['tb', 'ds', 'fc', 'nl', 'apex', 'work', 'brief', 'auto', 'health', 'gpqa', 'chart', 'video']:
    meta = test_meta.get(key, {})
    name = meta.get('name', key)
    official_vals = {m: rows[m].get(key) for m in OFFICIAL_MODELS}
    if any(v is None for v in official_vals.values()):
        continue
    mx = max(official_vals.values())
    DATA.append({
        'key': key,
        'name': name,
        'short': meta.get('short') or name,
        'unit': meta.get('unit', ''),
        'vals': {m: official_vals[cfg['official']] * BEST[m]['fidelity'] / 100 / mx * 100
                 for m, cfg in SERIES_DEF.items()},
    })


def esc(s):
    return (str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            .replace('"', '&quot;'))


def palette(dark):
    if dark:
        return {'bg': '#0d1117', 'title': '#e6edf3', 'muted': '#8b949e',
                'warn': '#ff7b72', 'grid': '#30363d', 'tick': '#6e7681',
                'foot': '#6e7681', 'bar_bg': '#161b22', 'ok': '#d29922',
                'series': SERIES_DARK}
    return {'bg': '#ffffff', 'title': '#1f2328', 'muted': '#656d76',
            'warn': '#cf222e', 'grid': '#e6e8eb', 'tick': '#8c959f',
            'foot': '#8c959f', 'bar_bg': '#f6f8fa', 'ok': '#9a6700',
            'series': SERIES_LIGHT}


UI = {
    'zh': {
        'title': '四模型 + Qwen4 ISTA GSQ · 12 项基准综合选型总览',
        'sub': '每基准官方最高分 = 100；柱高 = 该系列 24GB 内最优档的估算达成率；粉红 = 新增 ISTA GSQ-RCO',
        'warn': '⚠ 跨模型保真度来自各自发布方不同面板，口径不同，仅作方向性筛选，不可当可引用绝对分',
        'avg': '综合平均达成率',
        'legend': '代表档（24GB 内最优）',
        'over': '超出 24GB',
        'y': '相对官方最高分 %',
        'foot': '· 估算 = 官方分 × 保真度 · 数据核对 ' + DATE,
        'note': 'Flash-Next 全档 66GB+，无 24GB 版本，柱高仅供参考，单卡 24GB 不可运行',
        'elo': 'Elo 项按比例归一化，量纲与百分制不同',
    },
    'en': {
        'title': 'Four models + Qwen4 ISTA GSQ · 12-benchmark selection overview',
        'sub': 'Best official score per benchmark = 100; bar = estimated attainment of the series’ best 24GB tier; pink = new ISTA GSQ-RCO',
        'warn': 'Estimated only: fidelity comes from each publisher’s own panel, so protocols differ — directional screening only',
        'avg': 'Average attainment',
        'legend': 'Representative tier (best within 24GB)',
        'over': 'over 24GB',
        'y': '% of best official score',
        'foot': '· estimated = official x fidelity · data checked ' + DATE,
        'note': 'Flash-Next ships only 66GB+ tiers — no 24GB build; bars are indicative only, not runnable on a single 24GB card',
        'elo': 'Elo normalized proportionally; different scale from percentages',
    },
}


def chart(lang='zh', dark=False):
    L = UI[lang]
    P = palette(dark)
    W, H = 1320, 1060
    ml, mr, mt, mb = 78, 28, 108, 400
    pw, ph = W - ml - mr, H - mt - mb
    s = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(L["title"])}">',
        f'<rect width="{W}" height="{H}" fill="{P["bg"]}"/>',
        f'<text x="{ml}" y="34" font-family="system-ui,-apple-system,Segoe UI,sans-serif" font-size="22" font-weight="700" fill="{P["title"]}">{esc(L["title"])}</text>',
        f'<text x="{ml}" y="58" font-family="system-ui,sans-serif" font-size="13" fill="{P["muted"]}">{esc(L["sub"])}</text>',
        f'<text x="{ml}" y="78" font-family="system-ui,sans-serif" font-size="12" fill="{P["warn"]}">{esc(L["warn"])}</text>',
        f'<text x="{ml}" y="96" font-family="system-ui,sans-serif" font-size="11.5" fill="{P["muted"]}">{esc(L["note"])}</text>',
    ]
    # y grid 0..110
    for v in range(0, 111, 20):
        y = mt + ph - v / 110 * ph
        s.append(f'<line x1="{ml}" y1="{y:.1f}" x2="{ml+pw}" y2="{y:.1f}" stroke="{P["grid"]}" stroke-width="1"/>')
        s.append(f'<text x="{ml-8}" y="{y+4:.1f}" font-family="system-ui,sans-serif" font-size="11" fill="{P["muted"]}" text-anchor="end">{v}</text>')
    s.append(f'<text x="18" y="{mt+ph/2:.1f}" font-family="system-ui,sans-serif" font-size="12" fill="{P["muted"]}" text-anchor="middle" transform="rotate(-90 18 {mt+ph/2:.1f})">{esc(L["y"])}</text>')

    group_w = pw / len(DATA)
    bar_w = group_w * 0.13
    for gi, d in enumerate(DATA):
        gx = ml + gi * group_w
        for mi, m in enumerate(MODELS):
            v = min(d['vals'][m], 110)
            bh = v / 110 * ph
            x = gx + group_w * 0.06 + mi * (bar_w + group_w * 0.025)
            y = mt + ph - bh
            c = P['series'][m]
            over = BEST[m]['gb'] > 24
            op = '0.62' if over else '0.94'
            s.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_w:.1f}" height="{bh:.1f}" fill="{c}" opacity="{op}" rx="2"><title>{esc(m)} / {esc(d["name"])} / {v:.1f}</title></rect>')
            s.append(f'<text x="{x+bar_w/2:.1f}" y="{y-4-(mi%2)*9:.1f}" font-family="system-ui,sans-serif" font-size="8.5" fill="{c}" text-anchor="middle">{v:.0f}</text>')
        # x label rotated
        sx = gx + group_w / 2
        lbl = d['short'][:16]
        s.append(f'<text x="{sx:.1f}" y="{mt+ph+16:.1f}" font-family="system-ui,sans-serif" font-size="11" fill="{P["muted"]}" text-anchor="end" transform="rotate(-38 {sx:.1f} {mt+ph+16:.1f})">{esc(lbl)}</text>')

    # average attainment strip at bottom
    ay = mt + ph + 100
    s.append(f'<text x="{ml}" y="{ay}" font-family="system-ui,sans-serif" font-size="14" font-weight="700" fill="{P["title"]}">{esc(L["avg"])}</text>')
    avgs = []
    for m in MODELS:
        vs = [d['vals'][m] for d in DATA]
        avg = sum(vs) / len(vs)
        avgs.append((avg, m))
    avgs.sort(reverse=True)
    for i, (avg, m) in enumerate(avgs):
        c = P['series'][m]
        y = ay + 26 + i * 26
        s.append(f'<text x="{ml}" y="{y+11}" font-family="system-ui,sans-serif" font-size="12" fill="{c}">{esc(SHORT[m])}</text>')
        bx = ml + 130
        bw = (pw - 300) * min(avg, 110) / 110
        s.append(f'<rect x="{bx}" y="{y}" width="{pw-300:.1f}" height="15" fill="{P["bar_bg"]}" rx="3"/>')
        s.append(f'<rect x="{bx}" y="{y}" width="{bw:.1f}" height="15" fill="{c}" opacity="0.9" rx="3"/>')
        s.append(f'<text x="{bx+bw+8:.1f}" y="{y+12}" font-family="system-ui,sans-serif" font-size="12" font-weight="700" fill="{c}">{avg:.1f}</text>')

    # legend: two rows of three so five series stay readable
    ly = H - 68
    s.append(f'<text x="{ml}" y="{ly}" font-family="system-ui,sans-serif" font-size="11.5" font-weight="700" fill="{P["muted"]}">{esc(L["legend"])}</text>')
    for i, m in enumerate(MODELS):
        q = BEST[m]
        c = P['series'][m]
        flag = f' ({L["over"]})' if q['gb'] > 24 else ''
        txt = f'{SHORT[m]}: {q["q"]} {q["gb"]:g}GB{flag}'
        lx = ml + 190 + (i % 3) * 400
        y = ly + (i // 3) * 20
        s.append(f'<text x="{lx}" y="{y}" font-family="system-ui,sans-serif" font-size="10" fill="{c}">● {esc(txt)}</text>')
    s.append(f'<text x="{ml}" y="{H-16}" font-family="system-ui,sans-serif" font-size="10" fill="{P["foot"]}">{REPO} {esc(L["foot"])}</text>')
    s.append('</svg>')
    return '\n'.join(s)


count = 0
for lang, suffix in [('zh', ''), ('zh', '-dark'), ('en', '-en'), ('en', '-en-dark')]:
    svg = chart(lang=lang, dark=suffix.endswith('dark'))
    io.open(os.path.join(OUT, 'overview' + suffix + '.svg'), 'w', encoding='utf-8').write(svg)
    count += 1
print('overview SVGs:', count)

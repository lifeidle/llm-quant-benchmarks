#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the cross-model selection overview chart (zh/en x light/dark).

A grouped bar chart: 12 official benchmarks x 7 series (four original models,
the separate Qwen4 ISTA GSQ-RCO line, and the two new models Muse Glimmer
1.5-30B / Mistral 5 Nano 95B on the benchmarks where they published an aligned
official score). Each bar is the series' estimated score under 24GB, normalized
so that the best official score on that benchmark = 100.

estimated = official_score * tier_fidelity / 100
normalized = estimated / best_official_on_benchmark * 100

The representative tier per model is the highest-fidelity tier that fits in
24GB; if none fits, the smallest available tier is used and flagged as
over-budget. Fidelity for the four original models comes from each publisher's
own per-test retention panel; Muse/Nano use Unsloth Top-1 fidelity (a different
layer; dashed in per-benchmark charts). Cross-model comparison is directional.

Outputs 4 SVGs into assets/overview/. gen_png.py turns them into PNGs.
"""
import json, io, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OUT = os.path.join(ROOT, 'assets', 'overview')
os.makedirs(OUT, exist_ok=True)

REPO = 'github.com/lifeidle/llm-quant-benchmarks'
DATE = '2026-12-20'

D = json.load(io.open(os.path.join(ROOT, 'assets', 'decision', 'data.json'), encoding='utf-8'))
B = json.load(io.open(os.path.join(ROOT, 'assets', 'bench_matrix', 'data.json'), encoding='utf-8'))
T = json.load(io.open(os.path.join(ROOT, 'assets', 'test_explorer', 'data.json'), encoding='utf-8'))
MU = json.load(io.open(os.path.join(ROOT, 'assets', 'model_universe', 'data.json'), encoding='utf-8'))
UN = json.load(io.open(os.path.join(ROOT, 'assets', 'unified', 'local-quant', 'data.json'), encoding='utf-8'))
MU_BY_ID = {m['id']: m for m in MU['models']}
UN_BY_ID = {m['id']: m for m in UN['models']}

official = next(p for p in B['panels'] if p['id'] == 'qwen4-official')
rows = {r['name']: r['scores'] for r in official['rows']}
test_meta = {t['id']: t for t in T['tests']}

MODELS = ['Qwen4-35B-A3B', 'Qwen4-ISTA-GSQ', 'Qwen3.8-Flash-Next', 'Qwen3.8-27B',
          'Inkling2 Mini', 'Muse Glimmer 1.5-30B', 'Mistral 5 Nano 95B']
SERIES_DEF = {
    'Qwen4-35B-A3B': dict(official='Qwen4-35B-A3B', panel='qwen4-ud'),
    'Qwen4-ISTA-GSQ': dict(official='Qwen4-35B-A3B', panel='qwen4-gsq'),
    'Qwen3.8-Flash-Next': dict(official='Qwen3.8-Flash-Next', panel=None),
    'Qwen3.8-27B': dict(official='Qwen3.8-27B', panel=None),
    'Inkling2 Mini': dict(official='Inkling2 Mini', panel=None),
}
# new models: official scores from their own tables, restricted to same-name /
# same-protocol cells; quant tiers from Unsloth Top-1 (unified/local-quant)
EXTRA = {
    'Muse Glimmer 1.5-30B': dict(mu='muse', un='muse', keys=['tb', 'ds', 'fc', 'brief', 'auto']),
    'Mistral 5 Nano 95B': dict(mu='nano', un='nano', keys=['tb', 'fc', 'auto']),
}
SHORT = {
    'Qwen4-35B-A3B': 'Qwen4 35B',
    'Qwen4-ISTA-GSQ': 'Qwen4 ISTA',
    'Qwen3.8-Flash-Next': 'Flash-Next',
    'Qwen3.8-27B': 'Qwen3.8 27B',
    'Inkling2 Mini': 'Inkling Mini',
    'Muse Glimmer 1.5-30B': 'Muse 1.5',
    'Mistral 5 Nano 95B': 'Mistral Nano',
}
SERIES_LIGHT = {
    'Qwen4-35B-A3B': '#e8590c', 'Qwen4-ISTA-GSQ': '#d6336c',
    'Qwen3.8-Flash-Next': '#7048e8', 'Qwen3.8-27B': '#1c7ed6',
    'Inkling2 Mini': '#2f9e44',
    'Muse Glimmer 1.5-30B': '#0ca678', 'Mistral 5 Nano 95B': '#e03131',
}
SERIES_DARK = {
    'Qwen4-35B-A3B': '#ff922b', 'Qwen4-ISTA-GSQ': '#ff6b9a',
    'Qwen3.8-Flash-Next': '#b197fc', 'Qwen3.8-27B': '#4cc9f0',
    'Inkling2 Mini': '#51cf66',
    'Muse Glimmer 1.5-30B': '#20c997', 'Mistral 5 Nano 95B': '#ff8787',
}

# representative tier per series; Qwen4 gets two separate publisher lines
BEST = {}
for m, cfg in SERIES_DEF.items():
    qs = [q for q in D['quants'] if q['model'] == cfg['official']
          and (cfg['panel'] is None or q.get('panel') == cfg['panel'])]
    fits = [q for q in qs if q['gb'] <= 24]
    q = max(fits, key=lambda x: x['fidelity']) if fits else min(qs, key=lambda x: x['gb'])
    BEST[m] = dict(q=q['q'], gb=q['gb'], fidelity=q['fidelity'], top1=False)
for m, cfg in EXTRA.items():
    pts = [dict(q=p['q'], gb=p['gb'], fidelity=p['top1'])
           for p in UN_BY_ID[cfg['un']]['points']]
    fits = [p for p in pts if p['gb'] <= 24]
    q = max(fits, key=lambda x: x['fidelity']) if fits else min(pts, key=lambda x: x['gb'])
    BEST[m] = dict(q=q['q'], gb=q['gb'], fidelity=q['fidelity'], top1=True)


def official_score(m, key):
    if m in SERIES_DEF:
        return rows[SERIES_DEF[m]['official']].get(key)
    cfg = EXTRA[m]
    if key not in cfg['keys']:
        return None
    v = MU_BY_ID[cfg['mu']]['scores'].get(key)
    return v if isinstance(v, (int, float)) else None


# normalized data per benchmark
DATA = []
for key in ['tb', 'ds', 'fc', 'nl', 'apex', 'work', 'brief', 'auto', 'health', 'gpqa', 'chart', 'video']:
    meta = test_meta.get(key, {})
    name = meta.get('name', key)
    offs = {}
    for m in MODELS:
        v = official_score(m, key)
        if isinstance(v, (int, float)):
            offs[m] = v
    if not offs:
        continue
    mx = max(offs.values())
    DATA.append({
        'key': key,
        'name': name,
        'short': meta.get('short') or name,
        'unit': meta.get('unit', ''),
        'vals': {m: offs[m] * BEST[m]['fidelity'] / 100 / mx * 100 for m in offs},
    })

COVER = {m: sum(1 for d in DATA if m in d['vals']) for m in MODELS}
FULL = [m for m in MODELS if COVER[m] == len(DATA)]
PART = [m for m in MODELS if COVER[m] < len(DATA)]
COMMON_KEYS = [d['key'] for d in DATA if all(m in d['vals'] for m in MODELS)]


def avg(vals):
    vals = [v for v in vals if v is not None]
    return sum(vals) / len(vals) if vals else None


AVG_FULL = sorted(((avg([d['vals'][m] for d in DATA if m in d['vals']]), m) for m in FULL), reverse=True)
AVG_PART = sorted(((avg([d['vals'][m] for d in DATA if m in d['vals']]), m, COVER[m]) for m in PART), reverse=True)
AVG_COMMON = [(m, avg([d['vals'][m] for d in DATA if d['key'] in COMMON_KEYS])) for m in MODELS]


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
        'title': '六模型 · 12 项基准综合选型总览',
        'sub': '每基准官方最高分 = 100；柱 = 24GB 内最优档官方分 × 保真度；新增 Muse 5 项 / Nano 3 项同名同协议分，缺项留空不补',
        'warn': '⚠ 估算仅判方向：保真度来自各自发布方面板；Muse / Nano 为 Unsloth Top-1 口径（与四模型下游保持率不同层），不引用绝对分',
        'avg': '综合平均达成率（全 12 项 · 原四模型 + ISTA）',
        'avgPartial': '新增模型 · 部分覆盖（仅按已公开同名项平均，不与上栏直接比较）',
        'common': '共同 3 项（tb / fc / auto）平均达成率',
        'commonNote': '↑ 新模型只有 tb / fc / auto 与四模型同项同协议，3 项均值才是同口径横比；12 项全量均值仅对原系列有效',
        'legend': '代表档（24GB 内最优；无则用最小档并标 †）',
        'over': '超出 24GB',
        'y': '相对官方最高分 %',
        'foot': '· 估算 = 官方分 × 保真度 · Muse / Nano 用 Top-1 保真度（†） · 数据核对 ' + DATE,
        'note': 'Flash-Next 最低档 66GB+、Nano 最低档 26.8GB：均超 24GB，柱高仅供参考、单卡 24GB 不可运行',
        'elo': 'Elo 项按比例归一化，量纲与百分制不同',
        'ref': '仅参考',
        'cover': '{} / 12 项',
    },
    'en': {
        'title': 'Six models · 12-benchmark selection overview',
        'sub': 'Best official score per benchmark = 100; bar = estimated attainment of the best tier within 24GB (official x fidelity); Muse 5 / Nano 3 aligned items, gaps left blank',
        'warn': 'Estimated only: fidelity comes from each publisher’s own panel; Muse / Nano use Unsloth Top-1 (a different layer from the four models’ downstream retention) — directional only',
        'avg': 'Average attainment (all 12 benchmarks · four original models + ISTA)',
        'avgPartial': 'New models · partial coverage (averaged over published aligned items only; not directly comparable with the block above)',
        'common': 'Common 3 benchmarks (tb / fc / auto) average attainment',
        'commonNote': '↑ Only tb / fc / auto are aligned for the new models; the 3-item mean is the like-for-like comparison; full-12 means apply to original series only',
        'legend': 'Representative tier (best within 24GB; else smallest, marked †)',
        'over': 'over 24GB',
        'y': '% of best official score',
        'foot': '· estimated = official x fidelity · Muse / Nano use Top-1 fidelity (†) · data checked ' + DATE,
        'note': 'Flash-Next starts at 66GB+ and Nano at 26.8GB — both over 24GB; bars are indicative only, not runnable on a single 24GB card',
        'elo': 'Elo normalized proportionally; different scale from percentages',
        'ref': 'reference only',
        'cover': '{} / 12 items',
    },
}


def chart(lang='zh', dark=False):
    L = UI[lang]
    P = palette(dark)
    W, H = 1440, 1180
    ml, mr, mt, ph = 78, 26, 124, 540
    pw = W - ml - mr
    plot_bottom = mt + ph
    s = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(L["title"])}">',
        f'<rect width="{W}" height="{H}" fill="{P["bg"]}"/>',
        f'<text x="{ml}" y="34" font-family="system-ui,-apple-system,Segoe UI,sans-serif" font-size="22" font-weight="700" fill="{P["title"]}">{esc(L["title"])}</text>',
        f'<text x="{ml}" y="58" font-family="system-ui,sans-serif" font-size="13" fill="{P["muted"]}">{esc(L["sub"])}</text>',
        f'<text x="{ml}" y="78" font-family="system-ui,sans-serif" font-size="11.5" fill="{P["warn"]}">{esc(L["warn"])}</text>',
        f'<text x="{ml}" y="97" font-family="system-ui,sans-serif" font-size="11" fill="{P["muted"]}">{esc(L["note"])}</text>',
        f'<text x="{ml}" y="113" font-family="system-ui,sans-serif" font-size="10.5" fill="{P["muted"]}">{esc(L["elo"])}</text>',
    ]
    # y grid 0..110
    for v in range(0, 111, 20):
        y = plot_bottom - v / 110 * ph
        s.append(f'<line x1="{ml}" y1="{y:.1f}" x2="{ml+pw}" y2="{y:.1f}" stroke="{P["grid"]}" stroke-width="1"/>')
        s.append(f'<text x="{ml-8}" y="{y+4:.1f}" font-family="system-ui,sans-serif" font-size="11" fill="{P["muted"]}" text-anchor="end">{v}</text>')
    s.append(f'<text x="18" y="{mt+ph/2:.1f}" font-family="system-ui,sans-serif" font-size="12" fill="{P["muted"]}" text-anchor="middle" transform="rotate(-90 18 {mt+ph/2:.1f})">{esc(L["y"])}</text>')

    group_w = pw / len(DATA)
    bar_w = group_w * 0.098
    gap = group_w * 0.018
    for gi, d in enumerate(DATA):
        gx = ml + gi * group_w
        for mi, m in enumerate(MODELS):
            if m not in d['vals']:
                continue
            v = min(d['vals'][m], 110)
            bh = v / 110 * ph
            x = gx + group_w * 0.08 + mi * (bar_w + gap)
            y = plot_bottom - bh
            c = P['series'][m]
            over = BEST[m]['gb'] > 24
            op = '0.62' if over else '0.94'
            s.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_w:.1f}" height="{bh:.1f}" fill="{c}" opacity="{op}" rx="2"><title>{esc(m)} / {esc(d["name"])} / {v:.1f}</title></rect>')
            s.append(f'<text x="{x+bar_w/2:.1f}" y="{y-4-(mi%2)*9:.1f}" font-family="system-ui,sans-serif" font-size="7.6" fill="{c}" text-anchor="middle">{v:.0f}</text>')
        # x label rotated
        sx = gx + group_w / 2
        lbl = d['short'][:16]
        s.append(f'<text x="{sx:.1f}" y="{plot_bottom+18:.1f}" font-family="system-ui,sans-serif" font-size="11" fill="{P["muted"]}" text-anchor="end" transform="rotate(-38 {sx:.1f} {plot_bottom+18:.1f})">{esc(lbl)}</text>')

    # ---- average attainment strip: full-coverage series first ----
    ay = plot_bottom + 118
    s.append(f'<text x="{ml}" y="{ay}" font-family="system-ui,sans-serif" font-size="14" font-weight="700" fill="{P["title"]}">{esc(L["avg"])}</text>')
    for i, (avg_v, m) in enumerate(AVG_FULL):
        c = P['series'][m]
        y = ay + 22 + i * 25
        s.append(f'<text x="{ml}" y="{y+11}" font-family="system-ui,sans-serif" font-size="12" fill="{c}">{esc(SHORT[m])}</text>')
        bx = ml + 150
        bw = (pw - 360) * min(avg_v, 110) / 110
        s.append(f'<rect x="{bx}" y="{y}" width="{pw-360:.1f}" height="15" fill="{P["bar_bg"]}" rx="3"/>')
        s.append(f'<rect x="{bx}" y="{y}" width="{bw:.1f}" height="15" fill="{c}" opacity="0.9" rx="3"/>')
        s.append(f'<text x="{bx+bw+8:.1f}" y="{y+12}" font-family="system-ui,sans-serif" font-size="12" font-weight="700" fill="{c}">{avg_v:.1f}</text>')

    # ---- partial-coverage new models ----
    py = ay + 22 + len(AVG_FULL) * 25 + 18
    s.append(f'<text x="{ml}" y="{py}" font-family="system-ui,sans-serif" font-size="13" font-weight="700" fill="{P["title"]}">{esc(L["avgPartial"])}</text>')
    for i, (avg_v, m, cov) in enumerate(AVG_PART):
        c = P['series'][m]
        y = py + 22 + i * 25
        label = f'{SHORT[m]} · {cov}/12'
        s.append(f'<text x="{ml}" y="{y+11}" font-family="system-ui,sans-serif" font-size="12" fill="{c}">{esc(label)}</text>')
        bx = ml + 150
        bw = (pw - 360) * min(avg_v, 110) / 110
        s.append(f'<rect x="{bx}" y="{y}" width="{pw-360:.1f}" height="15" fill="{P["bar_bg"]}" rx="3"/>')
        s.append(f'<rect x="{bx}" y="{y}" width="{bw:.1f}" height="15" fill="{c}" opacity="0.78" rx="3"/>')
        s.append(f'<text x="{bx+bw+8:.1f}" y="{y+12}" font-family="system-ui,sans-serif" font-size="12" font-weight="700" fill="{c}">{avg_v:.1f}  <tspan font-size="10" font-weight="400" fill="{P["muted"]}">{esc(L["ref"])}</tspan></text>')

    # ---- like-for-like common 3-benchmark mean ----
    cy = py + 22 + len(AVG_PART) * 25 + 22
    parts = ' · '.join(f'{SHORT[m]} {v:.1f}' for m, v in AVG_COMMON)
    s.append(f'<text x="{ml}" y="{cy}" font-family="system-ui,sans-serif" font-size="10.5" font-weight="600" fill="{P["title"]}">{esc(L["common"])}: {esc(parts)}</text>')
    s.append(f'<text x="{ml}" y="{cy+16}" font-family="system-ui,sans-serif" font-size="9.5" fill="{P["muted"]}">{esc(L["commonNote"])}</text>')

    # ---- legend: header on its own line, then 4 columns x 2 rows ----
    ly = H - 88
    s.append(f'<text x="{ml}" y="{ly}" font-family="system-ui,sans-serif" font-size="11.5" font-weight="700" fill="{P["muted"]}">{esc(L["legend"])}</text>')
    for i, m in enumerate(MODELS):
        q = BEST[m]
        c = P['series'][m]
        flag = f' ({L["over"]})' if q['gb'] > 24 else ''
        tag = ' †' if q['top1'] else ''
        gbpart = '' if 'GB' in str(q['q']) else f' {q["gb"]:g}GB'
        txt = f'{SHORT[m]}: {q["q"]}{gbpart}{tag}{flag}'
        lx = ml + (i % 4) * 338
        y = ly + 19 + (i // 4) * 18
        s.append(f'<text x="{lx}" y="{y}" font-family="system-ui,sans-serif" font-size="9.5" fill="{c}">● {esc(txt)}</text>')
    s.append(f'<text x="{ml}" y="{H-14}" font-family="system-ui,sans-serif" font-size="10" fill="{P["foot"]}">{REPO} {esc(L["foot"])}</text>')
    s.append('</svg>')
    return '\n'.join(s)


count = 0
for lang, suffix in [('zh', ''), ('zh', '-dark'), ('en', '-en'), ('en', '-en-dark')]:
    svg = chart(lang=lang, dark=suffix.endswith('dark'))
    io.open(os.path.join(OUT, 'overview' + suffix + '.svg'), 'w', encoding='utf-8').write(svg)
    count += 1
print('overview SVGs:', count)

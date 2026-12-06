#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate per-benchmark estimated-performance charts (zh/en x light/dark).

estimated score = official BF16 score x tier fidelity / 100
where fidelity is the tier's geometric-mean retention inside its own publisher
panel (100 = parity). Four SVGs per benchmark: .svg, -dark.svg, -en.svg,
-en-dark.svg. PNG conversion is done by gen_png.py.
"""
import json, io, math, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OUT = os.path.join(ROOT, 'assets', 'benchmark_est')
os.makedirs(OUT, exist_ok=True)

REPO = 'github.com/lifeidle/llm-quant-benchmarks'
DATE = '2026-12-06'

D = json.load(io.open(os.path.join(ROOT, 'assets', 'decision', 'data.json'), encoding='utf-8'))
B = json.load(io.open(os.path.join(ROOT, 'assets', 'bench_matrix', 'data.json'), encoding='utf-8'))
T = json.load(io.open(os.path.join(ROOT, 'assets', 'test_explorer', 'data.json'), encoding='utf-8'))

official = next(p for p in B['panels'] if p['id'] == 'qwen4-official')
tests = {t['key']: t for t in official['tests']}
test_meta = {t['id']: t for t in T['tests']}

MODELS = {
    'Qwen4-35B-A3B': 'Qwen4-35B-A3B',
    'Qwen3.8-Flash-Next': 'Qwen3.8-Flash-Next',
    'Qwen3.8-27B': 'Qwen3.8-27B',
    'Inkling2 Mini': 'Inkling2 Mini',
}
SERIES_LIGHT = {
    'Qwen4-35B-A3B': '#e8590c',
    'Qwen3.8-Flash-Next': '#7048e8',
    'Qwen3.8-27B': '#1c7ed6',
    'Inkling2 Mini': '#2f9e44',
}
SERIES_DARK = {
    'Qwen4-35B-A3B': '#ff922b',
    'Qwen3.8-Flash-Next': '#b197fc',
    'Qwen3.8-27B': '#4cc9f0',
    'Inkling2 Mini': '#51cf66',
}


def palette(dark):
    if dark:
        return {
            'bg': '#0d1117', 'title': '#e6edf3', 'muted': '#8b949e',
            'warn': '#ff7b72', 'note': '#d29922', 'grid': '#30363d',
            'tick': '#6e7681', 'foot': '#6e7681', 'accent': '#d29922',
            'series': SERIES_DARK,
        }
    return {
        'bg': '#ffffff', 'title': '#1f2328', 'muted': '#656d76',
        'warn': '#cf222e', 'note': '#9a6700', 'grid': '#e6e8eb',
        'tick': '#8c959f', 'foot': '#8c959f', 'accent': '#9a6700',
        'series': SERIES_LIGHT,
    }


UI = {
    'zh': {
        'title': ' · 官方分 × 量化保真度 = 估算性能',
        'sub': '四模型 BF16 原权重官方分 → 各量化档以自身保真度折算；虚线为官方原权重参考线',
        'warn': '⚠ 估算值：保真度来自各机构不同面板（100 = 追平本面板基线），跨模型口径不同，只判方向不引用绝对分',
        'elo': '注：AA-Briefcase 为 Elo 分（约 1200–1600），量纲不同于百分制，估算按比例折算。',
        'x': 'GGUF 文件体积（GB，对数）',
        'y': '估算 {}',
        'official': '官方 {} {}',
        'legend': '模型 / 官方分',
        'official_short': '官方 {}',
        'fid1': '保真度 = 各机构面板内',
        'fid2': '逐测试保持率的几何平均',
        'foot': '· 数据核对 {} · 方法与出处见 METHOD/SOURCES',
        'aria': ' estimated performance',
        'score': '得分',
    },
    'en': {
        'title': ' · Official score x quant fidelity = estimated score',
        'sub': "Official BF16 scores for four models; each quant tier is scaled by its own fidelity. Dashed lines mark official reference scores.",
        'warn': "Estimated only: fidelity comes from each publisher's own panel (100 = panel baseline). Protocols differ across models - direction only.",
        'elo': 'Note: AA-Briefcase uses Elo (~1200-1600), not a percentage scale; proportional conversion is directional only.',
        'x': 'GGUF file size (GB, log scale)',
        'y': 'Estimated {}',
        'official': 'Official {} {}',
        'legend': 'Model / official score',
        'official_short': 'Official {}',
        'fid1': 'Fidelity = geometric mean',
        'fid2': 'of per-test retention',
        'foot': '· Data checked {} · See METHODS / SOURCES',
        'aria': ' estimated performance (English)',
        'score': 'score',
    },
}


def esc(s):
    return (str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            .replace('"', '&quot;'))


rows = {r['name']: r for r in official['rows']}
quants = {}
for q in D['quants']:
    quants.setdefault(q['model'], []).append(q)
for k in quants:
    quants[k] = sorted(quants[k], key=lambda x: x['gb'])


def chart(key, lang='zh', dark=False):
    L = UI[lang]
    P = palette(dark)
    t = tests[key]
    meta = test_meta.get(key, {})
    name = meta.get('nameEn' if lang == 'en' else 'name') or meta.get('name') or t['name']
    unit = meta.get('unitEn') or meta.get('unit') or ('' if lang == 'en' else '分')
    if lang == 'en' and unit == '分':
        unit = 'score'
    is_elo = key == 'brief'
    off = {}
    for m, rowname in MODELS.items():
        v = rows[rowname]['scores'].get(key)
        if isinstance(v, (int, float)):
            off[m] = v
    if len(off) < 4:
        return None
    series = []
    for m, base in off.items():
        pts = []
        for q in quants.get(m, []):
            pts.append({'gb': q['gb'], 'q': q['q'], 'est': base * q['fidelity'] / 100.0,
                        'fid': q['fidelity'], 'provider': q['provider']})
        if pts:
            series.append({'model': m, 'base': base, 'pts': pts})

    W, H = 1000, 560
    ml, mr, mt, mb = 92, 210, 92, 92
    pw, ph = W - ml - mr, H - mt - mb
    vals = [p['est'] for s in series for p in s['pts']] + list(off.values())
    vmin, vmax = min(vals), max(vals)
    pad = (vmax - vmin) * 0.10 or 1
    vmin, vmax = vmin - pad, vmax + pad
    lo, hi = math.log10(7), math.log10(220)

    def lx(g):
        return ml + (math.log10(max(g, 7)) - lo) / (hi - lo) * pw

    def ly(v):
        return mt + ph - (v - vmin) / (vmax - vmin) * ph

    s = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(name)}{L["aria"]}">',
        f'<rect width="{W}" height="{H}" fill="{P["bg"]}"/>',
        f'<text x="{ml}" y="34" font-family="system-ui,-apple-system,Segoe UI,sans-serif" font-size="20" font-weight="700" fill="{P["title"]}">{esc(name)}{esc(L["title"])}</text>',
        f'<text x="{ml}" y="58" font-family="system-ui,sans-serif" font-size="12.5" fill="{P["muted"]}">{esc(L["sub"])}</text>',
        f'<text x="{ml}" y="76" font-family="system-ui,sans-serif" font-size="11.5" fill="{P["warn"]}">{esc(L["warn"])}</text>',
    ]
    if is_elo:
        s.append(f'<text x="{ml}" y="90" font-family="system-ui,sans-serif" font-size="11" fill="{P["note"]}">{esc(L["elo"])}</text>')

    for i in range(6):
        v = vmin + (vmax - vmin) * i / 5
        y = ly(v)
        s.append(f'<line x1="{ml}" y1="{y:.1f}" x2="{ml+pw}" y2="{y:.1f}" stroke="{P["grid"]}" stroke-width="1"/>')
        s.append(f'<text x="{ml-8}" y="{y+4:.1f}" font-family="system-ui,sans-serif" font-size="11" fill="{P["muted"]}" text-anchor="end">{v:.0f}</text>')
    for g in [8, 10, 16, 24, 40, 64, 100, 160]:
        x = lx(g)
        s.append(f'<line x1="{x:.1f}" y1="{mt+ph}" x2="{x:.1f}" y2="{mt+ph+5}" stroke="{P["tick"]}"/>')
        s.append(f'<text x="{x:.1f}" y="{mt+ph+20}" font-family="system-ui,sans-serif" font-size="11" fill="{P["muted"]}" text-anchor="middle">{g}</text>')
    s.append(f'<text x="{ml+pw/2:.1f}" y="{H-30}" font-family="system-ui,sans-serif" font-size="12.5" fill="{P["title"]}" text-anchor="middle">{esc(L["x"])}</text>')
    s.append(f'<text x="24" y="{mt+ph/2:.1f}" font-family="system-ui,sans-serif" font-size="12" fill="{P["title"]}" text-anchor="middle" transform="rotate(-90 24 {mt+ph/2:.1f})">{esc(L["y"].format(unit or L["score"]))}</text>')

    x24 = lx(24)
    s.append(f'<line x1="{x24:.1f}" y1="{mt}" x2="{x24:.1f}" y2="{mt+ph}" stroke="{P["accent"]}" stroke-width="1.3" stroke-dasharray="4 4"/>')
    s.append(f'<text x="{x24+5:.1f}" y="{mt+14}" font-family="system-ui,sans-serif" font-size="10.5" fill="{P["accent"]}">24GB</text>')

    ref_lines = []
    for ser in series:
        ref_lines.append((ly(ser['base']), ser['model'], P['series'][ser['model']], ser['base']))
    ref_lines.sort()
    box_y = mt + 4
    for y, m, c, base in ref_lines:
        s.append(f'<line x1="{ml}" y1="{y:.1f}" x2="{ml+pw}" y2="{y:.1f}" stroke="{c}" stroke-width="1" stroke-dasharray="5 5" opacity="0.5"/>')
        s.append(f'<text x="{ml+6}" y="{box_y:.1f}" font-family="system-ui,sans-serif" font-size="10" fill="{c}" opacity="0.95">{esc(L["official"].format(m, f"{base:g}"))}</text>')
        box_y += 14

    for ser in series:
        c = P['series'][ser['model']]
        pts = sorted(ser['pts'], key=lambda p: p['gb'])
        coords = [(lx(p['gb']), ly(p['est'])) for p in pts]
        d = 'M ' + ' L '.join(f'{x:.1f},{y:.1f}' for x, y in coords)
        s.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2.2" stroke-linejoin="round"/>')
        for (x, y), p in zip(coords, pts):
            s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{c}"><title>{esc(ser["model"])} / {esc(p["q"])} / {p["gb"]:g}GB / fidelity {p["fid"]:.1f}% / estimated {p["est"]:.1f}</title></circle>')

    lx0, ly0 = ml + pw + 18, mt + 6
    s.append(f'<text x="{lx0}" y="{ly0}" font-family="system-ui,sans-serif" font-size="12.5" font-weight="700" fill="{P["title"]}">{esc(L["legend"])}</text>')
    ly0 += 20
    for m in MODELS:
        s.append(f'<text x="{lx0}" y="{ly0}" font-family="system-ui,sans-serif" font-size="11" fill="{P["series"][m]}">● {esc(m)}</text>')
        ly0 += 17
        suffix = ' Elo' if is_elo else ''
        s.append(f'<text x="{lx0+12}" y="{ly0}" font-family="system-ui,sans-serif" font-size="9.5" fill="{P["muted"]}">{esc(L["official_short"].format(f"{off[m]:g}{suffix}"))}</text>')
        ly0 += 22
    s.append(f'<text x="{lx0}" y="{ly0+4}" font-family="system-ui,sans-serif" font-size="10" fill="{P["muted"]}">{esc(L["fid1"])}</text>')
    ly0 += 17
    s.append(f'<text x="{lx0}" y="{ly0+4}" font-family="system-ui,sans-serif" font-size="10" fill="{P["muted"]}">{esc(L["fid2"])}</text>')
    ly0 += 17
    seen = set()
    for ser in series:
        for p in ser['pts']:
            provider = p['provider']
            if provider in seen:
                continue
            seen.add(provider)
            if len(seen) > 6 or ly0 > H - 118:
                break
            short = provider.split('（')[0].split('(')[0][:26]
            s.append(f'<text x="{lx0}" y="{ly0+4}" font-family="system-ui,sans-serif" font-size="9" fill="{P["tick"]}">· {esc(short)}</text>')
            ly0 += 15

    s.append(f'<text x="{ml}" y="{H-10}" font-family="system-ui,sans-serif" font-size="10" fill="{P["foot"]}">{REPO} {esc(L["foot"].format(DATE))}</text>')
    s.append('</svg>')
    return '\n'.join(s)


count = 0
for key in ['tb', 'ds', 'fc', 'nl', 'apex', 'work', 'brief', 'auto', 'health', 'gpqa', 'chart', 'video']:
    for lang, suffix in [('zh', ''), ('zh', '-dark'), ('en', '-en'), ('en', '-en-dark')]:
        svg = chart(key, lang=lang, dark=suffix.endswith('dark'))
        if not svg:
            print('skip', key, suffix, 'insufficient official coverage')
            continue
        io.open(os.path.join(OUT, key + suffix + '.svg'), 'w', encoding='utf-8').write(svg)
        count += 1
print('benchmark estimate SVGs:', count)

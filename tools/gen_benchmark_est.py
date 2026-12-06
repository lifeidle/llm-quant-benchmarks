#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate per-benchmark estimated-performance charts.

For each official benchmark, plot all four models and their quant tiers:
    estimated score = official BF16 score x tier fidelity / 100
where fidelity is that tier's geometric-mean retention inside its own publisher
panel (100 = parity). Each model's official score is drawn as a horizontal
reference line.

Only official benchmarks are used because they are the only same-protocol
four-model table. Elo (AA-Briefcase) is plotted with its own scale and flagged.

Outputs one SVG per benchmark into assets/benchmark_est/.
PNG conversion + repo-address watermark is done by gen_png.py.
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

# canonical model name -> official row name
MODELS = {
    'Qwen4-35B-A3B': 'Qwen4-35B-A3B',
    'Qwen3.8-Flash-Next': 'Qwen3.8-Flash-Next',
    'Qwen3.8-27B': 'Qwen3.8-27B',
    'Inkling2 Mini': 'Inkling2 Mini',
}
COLORS = {
    'Qwen4-35B-A3B': '#e8590c',
    'Qwen3.8-Flash-Next': '#7048e8',
    'Qwen3.8-27B': '#1c7ed6',
    'Inkling2 Mini': '#2f9e44',
}
rows = {r['name']: r for r in official['rows']}
quants = {}
for q in D['quants']:
    quants.setdefault(q['model'], []).append(q)
for k in quants:
    quants[k] = sorted(quants[k], key=lambda x: x['gb'])


def esc(s):
    return (str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            .replace('"', '&quot;'))


def chart(key):
    t = tests[key]
    meta = test_meta.get(key, {})
    name = meta.get('name', t['name'])
    unit = meta.get('unit', '')
    is_elo = key == 'brief'
    # official scores for all four models
    off = {}
    for m, rowname in MODELS.items():
        v = rows[rowname]['scores'].get(key)
        if isinstance(v, (int, float)):
            off[m] = v
    if len(off) < 4:
        return None
    # all estimated points
    series = []
    for m, base in off.items():
        pts = []
        for q in quants.get(m, []):
            est = base * q['fidelity'] / 100.0
            pts.append({'gb': q['gb'], 'q': q['q'], 'est': est,
                        'fid': q['fidelity'], 'provider': q['provider'],
                        'panel': q['panel']})
        if pts:
            series.append({'model': m, 'base': base, 'pts': pts})

    W, H = 1000, 560
    ml, mr, mt, mb = 92, 210, 92, 92
    pw, ph = W - ml - mr, H - mt - mb
    bg = '#ffffff'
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
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(name)} estimated performance">',
        f'<rect width="{W}" height="{H}" fill="{bg}"/>',
        f'<text x="{ml}" y="34" font-family="system-ui,-apple-system,Segoe UI,sans-serif" font-size="20" font-weight="700" fill="#1f2328">{esc(name)} · 官方分 × 量化保真度 = 估算性能</text>',
        f'<text x="{ml}" y="58" font-family="system-ui,sans-serif" font-size="12.5" fill="#656d76">四模型 BF16 原权重官方分 → 各量化档以自身保真度折算；虚线为官方原权重参考线</text>',
        f'<text x="{ml}" y="76" font-family="system-ui,sans-serif" font-size="11.5" fill="#cf222e">⚠ 估算值：保真度来自各机构不同面板（100 = 追平本面板基线），跨模型口径不同，只判方向不引用绝对分</text>',
    ]
    if is_elo:
        s.append(f'<text x="{ml}" y="90" font-family="system-ui,sans-serif" font-size="11" fill="#9a6700">注：AA-Briefcase 为 Elo 分（约 1200–1600），量纲不同于百分制，估算按比例折算。</text>')

    # grid
    for i in range(6):
        v = vmin + (vmax - vmin) * i / 5
        y = ly(v)
        s.append(f'<line x1="{ml}" y1="{y:.1f}" x2="{ml+pw}" y2="{y:.1f}" stroke="#e6e8eb" stroke-width="1"/>')
        s.append(f'<text x="{ml-8}" y="{y+4:.1f}" font-family="system-ui,sans-serif" font-size="11" fill="#656d76" text-anchor="end">{v:.0f}</text>')
    for g in [8, 10, 16, 24, 40, 64, 100, 160]:
        x = lx(g)
        s.append(f'<line x1="{x:.1f}" y1="{mt+ph}" x2="{x:.1f}" y2="{mt+ph+5}" stroke="#8c959f"/>')
        s.append(f'<text x="{x:.1f}" y="{mt+ph+20}" font-family="system-ui,sans-serif" font-size="11" fill="#656d76" text-anchor="middle">{g}</text>')
    s.append(f'<text x="{ml+pw/2:.1f}" y="{H-30}" font-family="system-ui,sans-serif" font-size="12.5" fill="#1f2328" text-anchor="middle">GGUF 文件体积（GB，对数）</text>')
    s.append(f'<text x="24" y="{mt+ph/2:.1f}" font-family="system-ui,sans-serif" font-size="12" fill="#1f2328" text-anchor="middle" transform="rotate(-90 24 {mt+ph/2:.1f})">估算 {esc(unit or "得分")}</text>')

    # 24GB ceiling
    x24 = lx(24)
    s.append(f'<line x1="{x24:.1f}" y1="{mt}" x2="{x24:.1f}" y2="{mt+ph}" stroke="#d29922" stroke-width="1.3" stroke-dasharray="4 4"/>')
    s.append(f'<text x="{x24+5:.1f}" y="{mt+14}" font-family="system-ui,sans-serif" font-size="10.5" fill="#9a6700">24GB</text>')

    # 100% parity lines = official scores; labels stacked in a side box
    ref_lines = []
    for ser in series:
        m = ser['model']
        c = COLORS[m]
        y = ly(ser['base'])
        ref_lines.append((y, m, c, ser['base']))
    ref_lines.sort()
    box_y = mt + 4
    for y, m, c, base in ref_lines:
        s.append(f'<line x1="{ml}" y1="{y:.1f}" x2="{ml+pw}" y2="{y:.1f}" stroke="{c}" stroke-width="1" stroke-dasharray="5 5" opacity="0.5"/>')
        s.append(f'<text x="{ml+6}" y="{box_y:.1f}" font-family="system-ui,sans-serif" font-size="10" fill="{c}" opacity="0.95">官方 {m} {base:g}</text>')
        box_y += 14

    # curves
    for ser in series:
        m = ser['model']
        c = COLORS[m]
        pts = sorted(ser['pts'], key=lambda p: p['gb'])
        coords = [(lx(p['gb']), ly(p['est'])) for p in pts]
        d = 'M ' + ' L '.join(f'{x:.1f},{y:.1f}' for x, y in coords)
        s.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2.2" stroke-linejoin="round"/>')
        for (x, y), p in zip(coords, pts):
            s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{c}"><title>{esc(m)} / {esc(p["q"])} / {p["gb"]:g}GB / 保真度 {p["fid"]:.1f}% / 估算 {p["est"]:.1f}</title></circle>')

    # legend with fidelity source note
    lx0, ly0 = ml + pw + 18, mt + 6
    s.append(f'<text x="{lx0}" y="{ly0}" font-family="system-ui,sans-serif" font-size="12.5" font-weight="700" fill="#1f2328">模型 / 官方分</text>')
    ly0 += 20
    for m in MODELS:
        c = COLORS[m]
        s.append(f'<text x="{lx0}" y="{ly0}" font-family="system-ui,sans-serif" font-size="11" fill="{c}">● {esc(m)}</text>')
        ly0 += 17
        official_val = off[m]
        suffix = ' Elo' if is_elo else ''
        s.append(f'<text x="{lx0+12}" y="{ly0}" font-family="system-ui,sans-serif" font-size="9.5" fill="#656d76">官方 {official_val:g}{suffix}</text>')
        ly0 += 22
    s.append(f'<text x="{lx0}" y="{ly0+4}" font-family="system-ui,sans-serif" font-size="10" fill="#656d76">保真度 = 各机构面板内</text>')
    ly0 += 17
    s.append(f'<text x="{lx0}" y="{ly0+4}" font-family="system-ui,sans-serif" font-size="10" fill="#656d76">逐测试保持率的几何平均</text>')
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
            s.append(f'<text x="{lx0}" y="{ly0+4}" font-family="system-ui,sans-serif" font-size="9" fill="#8c959f">· {esc(short)}</text>')
            ly0 += 15

    # repo watermark inside chart
    s.append(f'<text x="{ml}" y="{H-10}" font-family="system-ui,sans-serif" font-size="10" fill="#8c959f">{REPO} · 数据核对 {DATE} · 方法与出处见 METHOD/SOURCES</text>')
    s.append('</svg>')
    return '\n'.join(s)


count = 0
for key in ['tb', 'ds', 'fc', 'nl', 'apex', 'work', 'brief', 'auto', 'health', 'gpqa', 'chart', 'video']:
    svg = chart(key)
    if not svg:
        print('skip', key, 'insufficient official coverage')
        continue
    io.open(os.path.join(OUT, key + '.svg'), 'w', encoding='utf-8').write(svg)
    count += 1

print('benchmark estimate SVGs:', count)

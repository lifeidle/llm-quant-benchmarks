#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate per-benchmark estimated-performance charts (zh/en x light/dark).

estimated score = official BF16 score x tier fidelity / 100
where fidelity is the tier's geometric-mean retention inside its own publisher
panel (100 = parity). Four original models come from the Qwen official panel and
decision/data.json; the two new models (Muse Glimmer 1.5-30B, Mistral 5 Nano 95B)
use only their officially published same-protocol cells and Unsloth Top-1
fidelity, drawn as dashed lines (a different fidelity layer, direction only).
SVG outputs: .svg, -dark.svg, -en.svg, -en-dark.svg. PNG via gen_png.py.
"""
import json, io, math, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
OUT = os.path.join(ROOT, 'assets', 'benchmark_est')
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
tests = {t['key']: t for t in official['tests']}
test_meta = {t['id']: t for t in T['tests']}
rows = {r['name']: r for r in official['rows']}

MODELS = {
    'Qwen4-35B-A3B': 'Qwen4-35B-A3B',
    'Qwen3.8-Flash-Next': 'Qwen3.8-Flash-Next',
    'Qwen3.8-27B': 'Qwen3.8-27B',
    'Inkling2 Mini': 'Inkling2 Mini',
}
# New models: official scores from their own official tables, restricted to the
# cells that share the same benchmark name/version with the Qwen official 12.
EXTRA_MODELS = {
    'Muse Glimmer 1.5-30B': dict(
        id='muse', keys=['tb', 'ds', 'fc', 'brief', 'auto'],
        provider='Unsloth UD v3.1（Top-1）',
        label='Muse 1.5 · Unsloth UD v3.1（Top-1）',
        official_src='Meta 官方同协议表（xhigh）'),
    'Mistral 5 Nano 95B': dict(
        id='nano', keys=['tb', 'fc', 'auto'],
        provider='Unsloth UD（Top-1）',
        label='Mistral Nano · Unsloth UD（Top-1）',
        official_src='AA v5.0.2 官方表'),
}
ALL_MODEL_NAMES = list(MODELS) + list(EXTRA_MODELS)

SERIES_LIGHT = {
    'Qwen4-35B-A3B': '#e8590c',
    'Qwen3.8-Flash-Next': '#7048e8',
    'Qwen3.8-27B': '#1c7ed6',
    'Inkling2 Mini': '#2f9e44',
    'Muse Glimmer 1.5-30B': '#0ca678',
    'Mistral 5 Nano 95B': '#e03131',
}
SERIES_DARK = {
    'Qwen4-35B-A3B': '#ff922b',
    'Qwen3.8-Flash-Next': '#b197fc',
    'Qwen3.8-27B': '#4cc9f0',
    'Inkling2 Mini': '#51cf66',
    'Muse Glimmer 1.5-30B': '#20c997',
    'Mistral 5 Nano 95B': '#ff8787',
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
        'sub_new': '四模型 + Muse / Nano（仅同名同协议项）官方分 → 各量化档折算；虚线为官方原权重参考线',
        'warn': '⚠ 估算值：保真度来自各机构不同面板（100 = 追平本面板基线），跨模型口径不同，只判方向不引用绝对分',
        'elo': '注：AA-Briefcase 为 Elo 分（约 1200–1600），量纲不同于百分制，估算按比例折算。',
        'x': 'GGUF 文件体积（GB，对数）',
        'y': '估算 {}',
        'official': '官方 {} {}',
        'legend': '模型 / 官方分',
        'official_short': '官方 {}',
        'fid1': '保真度 = 各机构面板内',
        'fid2': '逐测试保持率的几何平均',
        'note_new1': '† 虚线为新模型：Muse 仅 Meta 表 5 项（tb/ds/fc/brief/auto），Nano 仅 AA 表 3 项（tb/fc/auto）；保真度取 Unsloth Top-1（非下游保持率）',
        'note_new2': '缺项不补估；Muse / Nano 与四模型保真度不是同一层，只判方向',
        'foot': '· 数据核对 {} · 方法与出处见 METHOD/SOURCES',
        'aria': ' estimated performance',
        'score': '得分',
    },
    'en': {
        'title': ' · Official score x quant fidelity = estimated score',
        'sub': "Official BF16 scores for four models; each quant tier is scaled by its own fidelity. Dashed lines mark official reference scores.",
        'sub_new': "Four models + Muse / Nano (aligned items only) official scores; each tier scaled by its fidelity. Dashed lines = official reference.",
        'warn': "Estimated only: fidelity comes from each publisher's own panel (100 = panel baseline). Protocols differ across models - direction only.",
        'elo': 'Note: AA-Briefcase uses Elo (~1200-1600), not a percentage scale; proportional conversion is directional only.',
        'x': 'GGUF file size (GB, log scale)',
        'y': 'Estimated {}',
        'official': 'Official {} {}',
        'legend': 'Model / official score',
        'official_short': 'Official {}',
        'fid1': 'Fidelity = geometric mean',
        'fid2': 'of per-test retention',
        'note_new1': '† Dashed = new models: Muse (Meta table, 5 aligned items: tb/ds/fc/brief/auto), Nano (AA table, 3 items: tb/fc/auto); fidelity = Unsloth Top-1 (not downstream retention)',
        'note_new2': 'Missing items are not imputed; a different fidelity layer from the four models - direction only',
        'foot': '· Data checked {} · See METHODS / SOURCES',
        'aria': ' estimated performance (English)',
        'score': 'score',
    },
}


def esc(s):
    return (str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            .replace('"', '&quot;'))


def wrap(s, maxw):
    """Wrap by approximate display width (CJK=2, ASCII=1)."""
    out, cur, w = [], '', 0
    for ch in str(s):
        cw = 2 if ord(ch) > 127 else 1
        if w + cw > maxw and cur:
            out.append(cur)
            cur, w = '', 0
        cur += ch
        w += cw
    if cur:
        out.append(cur)
    return out


quant_groups = {}
for q in D['quants']:
    key = (q['model'], q.get('panel', ''))
    quant_groups.setdefault(key, []).append(q)
for k in quant_groups:
    quant_groups[k] = sorted(quant_groups[k], key=lambda x: x['gb'])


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
    # official reference lines: four original models from the Qwen official panel
    off = {}
    for m, rowname in MODELS.items():
        v = rows[rowname]['scores'].get(key)
        if isinstance(v, (int, float)):
            off[m] = v
    # new models: only published same-protocol cells
    for m, cfg in EXTRA_MODELS.items():
        if key not in cfg['keys']:
            continue
        v = MU_BY_ID[cfg['id']]['scores'].get(key)
        if isinstance(v, (int, float)):
            off[m] = v
    if len(off) < 4:
        return None
    extra_present = any(m in off for m in EXTRA_MODELS)
    series = []
    for (m, pid), qs in quant_groups.items():
        if m not in off:
            continue
        base = off[m]
        pts = []
        for q in qs:
            pts.append({'gb': q['gb'], 'q': q['q'], 'est': base * q['fidelity'] / 100.0,
                        'fid': q['fidelity'], 'provider': q['provider']})
        if pts:
            series.append({'model': m, 'panel': pid, 'provider': qs[0].get('provider', ''),
                           'color': qs[0].get('color') or P['series'][m],
                           'base': base, 'pts': pts})
    # new-model quant curves: Unsloth Top-1 fidelity from unified/local-quant
    for m, cfg in EXTRA_MODELS.items():
        if m not in off:
            continue
        base = off[m]
        pts = []
        for p in sorted(UN_BY_ID[cfg['id']]['points'], key=lambda x: x['gb']):
            pts.append({'gb': p['gb'], 'q': p['q'], 'est': base * p['top1'] / 100.0,
                        'fid': p['top1'], 'provider': cfg['provider']})
        if pts:
            series.append({'model': m, 'panel': cfg['id'], 'provider': cfg['provider'],
                           'label': cfg['label'], 'color': P['series'][m],
                           'base': base, 'pts': pts, 'extra': True})

    W, H = 1080, 640
    ml, mr, mt, mb = 92, 265, 96, 96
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
        f'<text x="{ml}" y="58" font-family="system-ui,sans-serif" font-size="12.5" fill="{P["muted"]}">{esc(L["sub_new"] if extra_present else L["sub"])}</text>',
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

    for m, base in off.items():
        y = ly(base)
        c = P['series'][m]
        s.append(f'<line x1="{ml}" y1="{y:.1f}" x2="{ml+pw}" y2="{y:.1f}" stroke="{c}" stroke-width="1" stroke-dasharray="5 5" opacity="0.5"/>')

    for ser in series:
        c = ser['color']
        pts = sorted(ser['pts'], key=lambda p: p['gb'])
        coords = [(lx(p['gb']), ly(p['est'])) for p in pts]
        d = 'M ' + ' L '.join(f'{x:.1f},{y:.1f}' for x, y in coords)
        dash = ' stroke-dasharray="6 3"' if ser.get('extra') else ''
        s.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2.2" stroke-linejoin="round"{dash}/>')
        for (x, y), p in zip(coords, pts):
            s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{c}"><title>{esc(ser["model"])} / {esc(p["q"])} / {p["gb"]:g}GB / fidelity {p["fid"]:.1f}% / estimated {p["est"]:.1f}</title></circle>')

    lx0, ly0 = ml + pw + 18, mt + 6
    s.append(f'<text x="{lx0}" y="{ly0}" font-family="system-ui,sans-serif" font-size="12.5" font-weight="700" fill="{P["title"]}">{esc(L["legend"])}</text>')
    ly0 += 20
    for m in ALL_MODEL_NAMES:
        if m not in off:
            continue
        dagger = ' †' if m in EXTRA_MODELS else ''
        s.append(f'<text x="{lx0}" y="{ly0}" font-family="system-ui,sans-serif" font-size="11" fill="{P["series"][m]}">▬ {esc(m)}{dagger} · {esc(L["official_short"].format(f"{off[m]:g}"))}</text>')
        ly0 += 16
    ly0 += 6
    s.append(f'<text x="{lx0}" y="{ly0}" font-family="system-ui,sans-serif" font-size="10" font-weight="700" fill="{P["muted"]}">{"量化线 / 面板" if lang == "zh" else "Quant lines / panels"}</text>')
    ly0 += 16
    for ser in series:
        if ly0 > H - 96:
            break
        if ser.get('extra'):
            label = ser['label']
        else:
            label = f'{ser["model"]} · {ser["provider"].split("（")[0].split("(")[0][:22]}'
        s.append(f'<text x="{lx0}" y="{ly0}" font-family="system-ui,sans-serif" font-size="9.5" fill="{ser["color"]}">● {esc(label)}</text>')
        ly0 += 15
    s.append(f'<text x="{lx0}" y="{ly0+4}" font-family="system-ui,sans-serif" font-size="10" fill="{P["muted"]}">{esc(L["fid1"])}</text>')
    ly0 += 14
    s.append(f'<text x="{lx0}" y="{ly0+4}" font-family="system-ui,sans-serif" font-size="10" fill="{P["muted"]}">{esc(L["fid2"])}</text>')
    ly0 += 18
    if extra_present:
        for line in wrap(L['note_new1'], 44) + wrap(L['note_new2'], 44):
            if ly0 > H - 26:
                break
            s.append(f'<text x="{lx0}" y="{ly0}" font-family="system-ui,sans-serif" font-size="9" fill="{P["muted"]}">{esc(line)}</text>')
            ly0 += 12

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

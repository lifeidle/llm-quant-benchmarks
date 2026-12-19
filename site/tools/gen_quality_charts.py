#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate theme-aware SVG quality charts + a self-contained interactive HTML explorer.
Data source: assets/quality/data.json
"""
import json, math, os, html

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
QDIR = os.path.join(ROOT, 'assets', 'quality')
with open(os.path.join(QDIR, 'data.json'), encoding='utf-8') as f:
    D = json.load(f)

# ---- palettes -------------------------------------------------------------
LIGHT = dict(bg='#ffffff', panel='#f6f8fa', grid='#d8dee4', axis='#57606a',
             text='#1f2328', sub='#656d76', band='#f0f3f6', mark24='#d29922')
DARK = dict(bg='#0d1117', panel='#161b22', grid='#30363d', axis='#8b949e',
            text='#e6edf3', sub='#8b949e', band='#161b22', mark24='#d29922')

# ---- svg helpers ----------------------------------------------------------
def esc(s):
    return html.escape(str(s), quote=True)

def log_x(gb, lo, hi, x0, x1):
    return x0 + (math.log10(gb) - math.log10(lo)) / (math.log10(hi) - math.log10(lo)) * (x1 - x0)

def lin_y(v, vmin, vmax, y0, y1):
    return y1 - (v - vmin) / (vmax - vmin) * (y1 - y0)

def ticks_log(lo, hi):
    out = []
    e = int(math.floor(math.log10(lo)))
    while 10 ** e <= hi * 1.0001:
        for m in (1, 2, 5):
            v = m * 10 ** e
            if lo * 0.999 <= v <= hi * 1.0001:
                out.append(v)
        e += 1
    return sorted(set(out))

def ticks_lin(vmin, vmax, n=5):
    span = vmax - vmin
    step = span / n
    return [round(vmin + i * step, 4) for i in range(n + 1)]

def chart_svg(series, metric, title, subtitle, path, lo=6, hi=210, vmin=None, vmax=None,
              refline=None, note=None, width=960, height=560):
    m = D['metrics'][metric]
    if vmin is None: vmin = m['min']
    if vmax is None: vmax = m['max']
    for theme_name, T in (('light', LIGHT), ('dark', DARK)):
        L, R, Top, B = 78, 250, 74, 78
        x0, x1 = L, width - R
        y0, y1 = Top, height - B
        p = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="100%" role="img" aria-label="{esc(title)}">']
        p.append(f'<rect width="{width}" height="{height}" fill="{T["bg"]}"/>')
        p.append(f'<text x="{L}" y="30" font-size="19" font-weight="700" fill="{T["text"]}">{esc(title)}</text>')
        p.append(f'<text x="{L}" y="52" font-size="12" fill="{T["sub"]}">{esc(subtitle)}</text>')
        # y grid
        for v in ticks_lin(vmin, vmax, 5):
            y = lin_y(v, vmin, vmax, y0, y1)
            p.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x1}" y2="{y:.1f}" stroke="{T["grid"]}" stroke-width="1"/>')
            lab = f'{v:.3f}'.rstrip('0').rstrip('.') if abs(v) < 1 else (f'{v:.0f}' if float(v).is_integer() else f'{v:.1f}')
            p.append(f'<text x="{x0-10}" y="{y+4:.1f}" font-size="12" fill="{T["sub"]}" text-anchor="end">{lab}</text>')
        # x grid
        for g in ticks_log(lo, hi):
            x = log_x(g, lo, hi, x0, x1)
            p.append(f'<line x1="{x:.1f}" y1="{y0}" x2="{x:.1f}" y2="{y1}" stroke="{T["grid"]}" stroke-width="1" stroke-dasharray="2,4"/>')
            p.append(f'<text x="{x:.1f}" y="{y1+20}" font-size="12" fill="{T["sub"]}" text-anchor="middle">{g:g}</text>')
        # 24GB marker
        if lo <= 24 <= hi:
            x24 = log_x(24, lo, hi, x0, x1)
            p.append(f'<line x1="{x24:.1f}" y1="{y0}" x2="{x24:.1f}" y2="{y1}" stroke="{T["mark24"]}" stroke-width="1.5" stroke-dasharray="5,4"/>')
            p.append(f'<text x="{x24+5:.1f}" y="{y0+13}" font-size="11" fill="{T["mark24"]}">24GB VRAM</text>')
        # axes
        p.append(f'<line x1="{x0}" y1="{y1}" x2="{x1}" y2="{y1}" stroke="{T["axis"]}" stroke-width="1.5"/>')
        p.append(f'<line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="{T["axis"]}" stroke-width="1.5"/>')
        p.append(f'<text x="{(x0+x1)/2:.1f}" y="{height-26}" font-size="13" fill="{T["text"]}" text-anchor="middle">Model size (GB, log scale)</text>')
        p.append(f'<text x="20" y="{(y0+y1)/2:.1f}" font-size="13" fill="{T["text"]}" text-anchor="middle" transform="rotate(-90 20 {(y0+y1)/2:.1f})">{esc(m["label"])}</text>')
        # reference line
        if refline is not None:
            rv, rlab = refline
            y = lin_y(rv, vmin, vmax, y0, y1)
            p.append(f'<line x1="{x0}" y1="{y:.1f}" x2="{x1}" y2="{y:.1f}" stroke="{T["axis"]}" stroke-width="1" stroke-dasharray="6,3"/>')
            p.append(f'<text x="{x1-4}" y="{y-6:.1f}" font-size="11" fill="{T["sub"]}" text-anchor="end">{esc(rlab)}</text>')
        # series (skip out-of-axis points and break the line there)
        for s in series:
            color = s.get('color', '#888')
            dash = s.get('dash')
            da = f' stroke-dasharray="{dash}"' if dash else ''
            ordered = sorted(s['points'], key=lambda x: x['gb'])
            segments, cur = [], []
            for pt in ordered:
                v = pt.get(metric)
                if isinstance(v, (int, float)) and vmin <= v <= vmax:
                    cur.append(pt)
                elif cur:
                    segments.append(cur); cur = []
            if cur: segments.append(cur)
            for segpts in segments:
                coords = [(log_x(pt['gb'], lo, hi, x0, x1),
                           lin_y(pt[metric], vmin, vmax, y0, y1)) for pt in segpts]
                if len(coords) > 1:
                    dstr = 'M ' + ' L '.join(f'{cx:.1f},{cy:.1f}' for cx, cy in coords)
                    p.append(f'<path d="{dstr}" fill="none" stroke="{color}" stroke-width="2.2"{da} stroke-linejoin="round"/>')
                for (cx, cy), pt in zip(coords, segpts):
                    p.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="3.2" fill="{color}"><title>{esc(s["name"])} / {esc(pt["q"])} / {pt["gb"]} GB / {metric}={pt[metric]}</title></circle>')
        # legend
        lx, ly = x1 + 16, y0 + 6
        p.append(f'<text x="{lx}" y="{ly}" font-size="12" font-weight="700" fill="{T["text"]}">Curves</text>')
        ly += 18
        for s in series:
            if not any(isinstance(pt.get(metric), (int, float)) and vmin <= pt[metric] <= vmax for pt in s['points']): continue
            color = s.get('color', '#888')
            dash = s.get('dash')
            da = f' stroke-dasharray="{dash}"' if dash else ''
            p.append(f'<line x1="{lx}" y1="{ly-4}" x2="{lx+26}" y2="{ly-4}" stroke="{color}" stroke-width="2.4"{da}/>')
            p.append(f'<text x="{lx+32}" y="{ly}" font-size="11.5" fill="{T["text"]}">{esc(s["name"])}</text>')
            ly += 20
        if note:
            ly += 10
            # simple wrap
            words = note.split()
            line = ''
            for w in words:
                if len(line) + len(w) > 34:
                    p.append(f'<text x="{lx}" y="{ly}" font-size="10.5" fill="{T["sub"]}">{esc(line)}</text>')
                    ly += 14; line = w
                else:
                    line = (line + ' ' + w).strip()
            if line:
                p.append(f'<text x="{lx}" y="{ly}" font-size="10.5" fill="{T["sub"]}">{esc(line)}</text>')
        p.append(f'<text x="{x0}" y="{height-8}" font-size="10" fill="{T["sub"]}">github.com/lifeidle/llm-quant-benchmarks · data checked 2026-12-06 · SOURCES / METHODS</text>')
        p.append('</svg>')
        out = path if theme_name == 'light' else path.replace('.svg', '-dark.svg')
        with open(out, 'w', encoding='utf-8') as f:
            f.write('\n'.join(p))
        print('wrote', out)

# ---- build series lists ---------------------------------------------------
def flat_series(include_retention=False):
    out = []
    for mod in D['models']:
        for fam in mod['families']:
            s = dict(fam)
            s['name'] = f"{mod['name']} / {fam['name']}"
            s.setdefault('color', mod['color'])
            out.append(s)
    if include_retention:
        out.extend(D['benchmark_retention'])
    return out

allf = flat_series()
chart_svg(allf, 'top1',
          'Quantization quality frontier - Top-1 agreement',
          'Each curve = one publisher, one protocol. Compare curve shape / knee, not absolute height. Dotted = 24GB VRAM ceiling.',
          os.path.join(QDIR, 'quality-top1-vs-size.svg'),
          refline=(100, 'BF16 = 100%'),
          note='Cross-protocol caveat: reference corpus, context and baseline differ per publisher. Out-of-axis points are omitted in the chart but kept in the tables and the source ledger.')
chart_svg(allf, 'kld',
          'Quantization quality frontier - Mean KLD',
          'Lower is better. Each curve = one publisher, one protocol. KL baselines differ across curves.',
          os.path.join(QDIR, 'quality-kld-vs-size.svg'),
          refline=(0.05, '~4-bit band'),
          note='Mean KLD is dominated by rare spike tokens; compare within a curve. Out-of-axis points are omitted in the chart but kept in the tables and the source ledger.')
chart_svg(D['benchmark_retention'], 'retention',
          'Benchmark score retained vs BF16',
          'Sparse absolute-score points only. Artificial-Analysis-style: size vs capability retained.',
          os.path.join(QDIR, 'quality-retention-vs-size.svg'),
          vmin=60, vmax=105, refline=(100, 'BF16 baseline'),
          note='Inkling row uses Q8_0 as reference, not BF16. Points above 100% are variance.')

# DeepSeek-V4.1-Flash: own chart (230-515GB axis; 24GB marker meaningless here)
ds_mod = next(m for m in D['models'] if m['id'] == 'dsv41flash')
ds_fams = [dict(f, color=ds_mod['color']) for f in ds_mod['families']]
ds_note = ('DeepSeek-V4.1-Flash-1214 is a 230-515GB giant (incl. Engram table on SSD). '
           'The 24GB consumer axis does not apply; curves start at IQ1_S. '
           'acc = Unsloth avg6 (AIME25/HMMT/GPQA-D/MMLU-Pro/IFEval/LCB), ref = UD-Q8_K_XL 87.68.')
chart_svg(ds_fams, 'top1',
          'DeepSeek-V4.1-Flash-1214: quality frontier (own axis)',
          'Top-1 agreement vs BF16 (lossless), ~418K tokens / 12 domains. GSQ-RCO panel shows accuracy (avg6) only.',
          os.path.join(QDIR, 'quality-dsv41flash-vs-size.svg'),
          lo=200, hi=560, refline=(100, 'BF16 = 100%'),
          note=ds_note)
chart_svg(ds_fams, 'kld',
          'DeepSeek-V4.1-Flash-1214: Mean KLD (own axis)',
          'Lower is better. KLD vs BF16 (lossless) over ~418K tokens / 12 domains.',
          os.path.join(QDIR, 'quality-dsv41flash-kld-vs-size.svg'),
          lo=200, hi=560, refline=(0.05, '~4-bit band'),
          note=ds_note)

# Mistral 5 Nano: own chart (20-60GB axis; reference is native MXFP4, not BF16)
nano_mod = next(m for m in D['models'] if m['id'] == 'mistral5nano')
nano_fams = [dict(f, color=nano_mod['color']) for f in nano_mod['families']]
nano_note = ('Mistral 5 Nano: Top-1/KLD vs native MXFP4 (not BF16), 24,325 assistant-token positions. '
             'Cross-protocol with other panels — compare shape only.')
chart_svg(nano_fams, 'top1',
          'Mistral 5 Nano: quality frontier (own axis)',
          'Top-1 agreement vs native MXFP4. MXFP4 = lossless reference at 100%.',
          os.path.join(QDIR, 'quality-mistral5nano-vs-size.svg'),
          lo=20, hi=70, refline=(100, 'MXFP4 = 100%'),
          note=nano_note)
chart_svg(nano_fams, 'kld',
          'Mistral 5 Nano: Mean KLD (own axis)',
          'Lower is better. KLD vs native MXFP4.',
          os.path.join(QDIR, 'quality-mistral5nano-kld-vs-size.svg'),
          lo=20, hi=70, refline=(0.05, '~4-bit band'),
          note=nano_note)

# Qwen4-only 21 tier multi-metric chart (accuracy in % as a second top1-like metric)
q4 = D['models'][0]['families'][0]
q4acc = dict(q4)
q4acc['name'] = 'Qwen4 / accuracy (300Q)'
q4acc = {'name': 'Qwen4 / accuracy (300Q)', 'color': '#e8590c',
         'points': [{'q': p['q'], 'gb': p['gb'], 'acc': p['acc']} for p in q4['points']]}
# reuse top1 axis but map acc field -> need metric named top1; make synthetic series
acc_as_top1 = {'name': 'Qwen4 / accuracy (300Q)', 'color': '#0969da',
               'points': [{'q': p['q'], 'gb': p['gb'], 'top1': p['acc']} for p in q4['points']]}
chart_svg([q4, acc_as_top1], 'top1',
          'Qwen4-35B-A3B: all 21 Unsloth UD v3.1 tiers',
          'Same B200 llama-bench run. Orange = Top-1 agreement vs BF16; blue = 300-question accuracy (BF16 = 95.3%).',
          os.path.join(QDIR, 'quality-qwen4-21tiers.svg'),
          lo=8, hi=48, vmin=76, vmax=97,
          refline=(95.3, 'BF16 accuracy 95.3%'),
          note='Sweet spot: IQ4_XS at 20.5GB keeps 95.2% accuracy.')

print('SVG charts done.')

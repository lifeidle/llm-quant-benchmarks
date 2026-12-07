# -*- coding: utf-8 -*-
"""Generate static SVG profile charts + bilingual detailed matrix docs from assets/bench_matrix/data.json."""
import json, io, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(io.open(os.path.join(ROOT, 'assets', 'bench_matrix', 'data.json'), encoding='utf-8'))
P = D['panels']
OUT = os.path.join(ROOT, 'assets', 'bench_matrix')

PALETTE = ['#e8590c', '#1c7ed6', '#2f9e44', '#7048e8', '#f08c00', '#0ca678',
           '#e64980', '#495057', '#ae3ec9', '#1098ad', '#c92a2a', '#5c7cfa']


def norm(score, test):
    """relative-to-baseline percent; 100 = parity"""
    if score is None:
        return None
    b = test['base']
    if b == 0:
        return None
    return score / b * 100 if test['better'] == 'high' else b / score * 100


def fmt(v, test):
    if v is None:
        return '—'
    if test['unit'].startswith('PPL'):
        return f'{v:.2f}'
    if test['unit'] == 'Elo':
        return str(int(v))
    if test['unit'] == '分' and v < 2:
        return f'{v:.3f}'
    return f'{v:g}'


def esc(s):
    return html.escape(str(s), quote=True)


# ---------- SVG profile chart ----------
def svg_chart(panel, dark=False, en=False):
    W, H = 980, 470
    ml, mr, mt, mb = 96, 250, 58, 82
    pw, ph = W - ml - mr, H - mt - mb
    tests = panel['tests']
    tname = lambda t: t.get('nameEn', t['name']) if en else t['name']
    rname = lambda r: r.get('nameEn', r['name']) if en else r['name']
    rtag = lambda r: r.get('tagEn', r.get('tag', '')) if en else r.get('tag', '')
    n = len(tests)
    xs = [ml + (i + .5) * pw / n for i in range(n)]

    vals = []
    for r in panel['rows']:
        for t in tests:
            v = norm(r['scores'].get(t['key']), t)
            if v is not None:
                vals.append(v)
    lo = max(0, min(vals) - 6) if vals else 80
    hi = max(vals) + 6 if vals else 110
    lo, hi = min(lo, 94), max(hi, 106)
    if hi - lo < 20:
        mid = (hi + lo) / 2
        lo, hi = mid - 10, mid + 10

    def y(v):
        return mt + ph - (v - lo) / (hi - lo) * ph

    bg = '#0d1117' if dark else '#ffffff'
    fg = '#e6edf3' if dark else '#1f2328'
    mut = '#8b949e' if dark else '#6e7781'
    grid = '#30363d' if dark else '#e6e8eb'
    base_c = '#f08c00'

    title = panel.get('nameEn', panel['name']) if en else panel['name']
    subtitle = ('Relative to baseline % · 100 = parity with the original model · higher is better'
                if en else '相对基线得分 % · 100 = 追平原模型 · 曲线越高越好')
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(title)} profile chart">',
         f'<rect width="{W}" height="{H}" fill="{bg}"/>',
         f'<text x="{ml}" y="30" font-family="system-ui,-apple-system,Segoe UI,sans-serif" font-size="17" font-weight="700" fill="{fg}">{esc(title)}</text>',
         f'<text x="{ml}" y="49" font-family="system-ui,sans-serif" font-size="11.5" fill="{mut}">{subtitle}</text>']

    # y grid
    step = 10 if hi - lo > 45 else 5
    g = int(lo // step * step)
    while g <= hi:
        if lo <= g <= hi:
            yy = y(g)
            s.append(f'<line x1="{ml}" y1="{yy:.1f}" x2="{ml+pw}" y2="{yy:.1f}" stroke="{grid}" stroke-width="1"/>')
            s.append(f'<text x="{ml-10}" y="{yy+4:.1f}" text-anchor="end" font-family="system-ui,sans-serif" font-size="11" fill="{mut}">{g}</text>')
        g += step
    # parity line 100
    if lo <= 100 <= hi:
        yy = y(100)
        s.append(f'<line x1="{ml}" y1="{yy:.1f}" x2="{ml+pw}" y2="{yy:.1f}" stroke="{base_c}" stroke-width="1.6" stroke-dasharray="6,4"/>')
        s.append(f'<text x="{ml+pw+4}" y="{yy+4:.1f}" font-family="system-ui,sans-serif" font-size="10.5" fill="{base_c}">100 {"baseline" if en else "基线"}</text>')

    # x labels (wrap long names)
    for i, t in enumerate(tests):
        nm = tname(t).replace(' ', '\n')
        parts = nm.split('\n')
        for j, part in enumerate(parts[:2]):
            s.append(f'<text x="{xs[i]:.1f}" y="{mt+ph+22+j*14:.1f}" text-anchor="middle" font-family="system-ui,sans-serif" font-size="10.5" fill="{mut}">{esc(part)}</text>')

    # limit lines drawn in the chart for readability
    for idx, r in enumerate(panel['rows']):
        col = r.get('color') or PALETTE[idx % len(PALETTE)]
        pts = []
        for i, t in enumerate(tests):
            v = norm(r['scores'].get(t['key']), t)
            if v is not None:
                pts.append((xs[i], y(v)))
        if not pts:
            continue
        if len(pts) > 1:
            d = 'M' + ' L'.join(f'{x:.1f},{yy:.1f}' for x, yy in pts)
            s.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2" stroke-linejoin="round"/>')
        for x, yy in pts:
            s.append(f'<circle cx="{x:.1f}" cy="{yy:.1f}" r="3.4" fill="{col}" stroke="{bg}" stroke-width="1"/>')

    # legend right
    lx, ly = ml + pw + 18, mt + 8
    s.append(f'<text x="{lx}" y="{ly}" font-family="system-ui,sans-serif" font-size="11.5" font-weight="700" fill="{fg}">{"Quant variants" if en else "量化版本"}</text>')
    ly += 20
    for idx, r in enumerate(panel['rows']):
        col = r.get('color') or PALETTE[idx % len(PALETTE)]
        s.append(f'<line x1="{lx}" y1="{ly-4}" x2="{lx+16}" y2="{ly-4}" stroke="{col}" stroke-width="2.4"/>')
        s.append(f'<circle cx="{lx+8}" cy="{ly-4}" r="3" fill="{col}"/>')
        label = rname(r)
        if r.get('size'):
            label += f" · {r['size']:g}GB"
        s.append(f'<text x="{lx+22}" y="{ly}" font-family="system-ui,sans-serif" font-size="11" fill="{fg}">{esc(label)}</text>')
        if r.get('tag'):
            s.append(f'<text x="{lx+22}" y="{ly+11}" font-family="system-ui,sans-serif" font-size="9.5" fill="{mut}">{esc(rtag(r))}</text>')
            ly += 25
        else:
            ly += 17
    s.append(f'<text x="{ml}" y="{H-12}" font-family="system-ui,sans-serif" font-size="10" fill="{mut}">github.com/lifeidle/llm-quant-benchmarks · {"data checked" if en else "数据核对"} 2026-12-06 · SOURCES / METHODS</text>')
    s.append('</svg>')
    return '\n'.join(s)


def write_svg(panel):
    for en in (False, True):
        for dark in (False, True):
            name = 'bm-' + panel['id'] + ('-en' if en else '') + ('-dark' if dark else '') + '.svg'
            io.open(os.path.join(OUT, name), 'w', encoding='utf-8').write(svg_chart(panel, dark, en))


# ---------- Docs ----------
def matrix_table(panel, lang):
    tests = panel['tests']
    en = lang == 'en'
    tname = lambda t: t.get('nameEn', t['name']) if en else t['name']
    tunit = lambda t: t.get('unitEn', t['unit']) if en else t['unit']
    rname = lambda r: r.get('nameEn', r['name']) if en else r['name']
    rtag = lambda r: r.get('tagEn', r.get('tag', '')) if en else r.get('tag', '')
    out = ['| ' + ('Quant variant' if en else '量化版本') + ' | ' + ' | '.join(tname(t) + (f"<br><sub>{tunit(t)}</sub>" if t['unit'] else '') for t in tests) + ' |',
           '|---' + '|---:' * len(tests) + '|']
    for r in panel['rows']:
        cells = []
        for t in tests:
            v = r['scores'].get(t['key'])
            rel = norm(v, t)
            txt = fmt(v, t)
            # best absolute in column
            pool = [rr['scores'].get(t['key']) for rr in panel['rows'] if rr['scores'].get(t['key']) is not None]
            best = max(pool) if pool else None
            if t['better'] == 'low':
                best = min(pool) if pool else None
            if v is not None and best is not None and abs(v - best) < 1e-9:
                txt = f'**{txt}**'
            cells.append(txt)
        nm = rname(r)
        if r.get('tag'):
            nm += f" <sub>({rtag(r)})</sub>"
        if r.get('size'):
            nm += f"<br><sub>{r['size']:g} GB</sub>"
        out.append('| ' + nm + ' | ' + ' | '.join(cells) + ' |')
    return '\n'.join(out)


def profile_table(panel, lang):
    tests = panel['tests']
    en = lang == 'en'
    out = ['| ' + ('Quant variant' if en else '量化版本') + ' | ' + ' | '.join(t.get('nameEn', t['name']) if en else t['name'] for t in tests) + ' |',
           '|---' + '|---:' * len(tests) + '|']
    for r in panel['rows']:
        cells = []
        for t in tests:
            v = norm(r['scores'].get(t['key']), t)
            cells.append('—' if v is None else f'{v:.1f}%')
        name = r.get('nameEn', r['name']) if en else r['name']
        out.append('| ' + name + ' | ' + ' | '.join(cells) + ' |')
    return '\n'.join(out)


def source_block(p, zh):
    proto = p['protocol'] if zh else p.get('protocolEn', p['protocol'])
    caveat = p['caveat'] if zh else p.get('caveatEn', p['caveat'])
    a = f"- {'协议' if zh else 'Protocol'}：{proto}"
    provider = p['provider'] if zh else p.get('providerEn', p['provider'])
    b = f"- {'来源' if zh else 'Source'}：[{provider}]({p['source']})"
    c = f"- {'注意' if zh else 'Caveat'}：{caveat}"
    if p.get('source2'):
        b += f" · [{'Unsloth 反驳' if zh else 'Unsloth rebuttal'}]({p['source2']})"
    return a + '\n' + b + '\n' + c


def gen_doc(zh):
    L = []
    if zh:
        L += ['# 跨模型量化质量 · 同测试绝对分数矩阵', '',
              f"> 采集：{D['meta']['collected']} · {len(P)} 个同协议面板 · {sum(len(p['rows']) for p in P)} 个版本行 · {len(set(p['group'] for p in P if p['group'] != '原模型参照'))} 个模型", '',
              '## 为什么是「面板」而不是一张大表', '',
              '没有任何一个发布方用同一套测试同时测过所有模型 × 所有量化档。把不同来源的分数硬塞进一张表会造成**跨协议混算**——AIME25 单次 100% 和 14 次重复的 93–96% 不是一回事，96K 上下文的 LiveCodeBench 和 128K 的也不是一回事。', '',
              f'因此本文档拆成 **{len(P)} 个面板**，每个面板锁定一个发布方的**同一测试协议**；面板内可以严格横比，面板间只比形状和拐点。', '',
              '两张表各有用途：', '',
              '- **绝对分数表**：原始分，格子里的数值就是官方公布的分数（**加粗** = 该列最优）。',
              '- **相对基线表**：每格 = 分数 ÷ 基线（PPL 取倒数）×100，**100% = 追平原模型**，>100% = 反超。连线图用的就是这一套数值，所以不同量纲（分 / PPL / Elo）能画在同一张图上。', '',
              '⚠️ 完整口径警告见文末。', '']
    else:
        L += ['# Cross-model quantization quality · same-benchmark absolute score matrix', '',
              f"> Collected {D['meta']['collected']} · {len(P)} same-protocol panels · {sum(len(p['rows']) for p in P)} version rows · {len(set(p['group'] for p in P if p['group'] != '原模型参照'))} models", '',
              '## Why panels instead of one big table', '',
              'No single publisher has tested every model × every quant with one identical harness. Merging numbers from different sources means **cross-protocol mixing** — a single-run AIME25 100% is not the same as 93–96% over 14 repeats, and LiveCodeBench at 96K context differs from 128K.', '',
              f'So this doc is split into **{len(P)} panels**, each locking one publisher and one **test protocol**. Rows inside a panel are strictly comparable; across panels compare only shape and turning points.', '',
              'Two tables serve different needs:', '',
              '- **Absolute-score table**: raw published numbers (**bold** = best in column).',
              '- **Relative-baseline table**: score ÷ baseline ×100 (PPL inverted); **100% = parity**, >100% = beats the source model. The profile charts use these values so different units (points / PPL / Elo) can share one axis.', '',
              '⚠️ Full caveats at the end.', '']

    # quick index
    L += ['## ' + ('面板索引' if zh else 'Panel index'), '',
          '| # | ' + ('面板' if zh else 'Panel') + ' | ' + ('测试数' if zh else 'Tests') + ' | ' + ('版本数' if zh else 'Variants') + ' | ' + ('基线' if zh else 'Baseline') + ' |',
          '|---:|---|---:|---:|---|']
    for i, p in enumerate(P, 1):
        nm = p['name'] if zh else p.get('nameEn', p['name'])
        bl = p['baselineLabel'] if zh else p.get('baselineLabelEn', p['baselineLabel'])
        L.append(f"| {i} | [{nm}](#p{i}) | {len(p['tests'])} | {len(p['rows'])} | {bl} |")
    L.append('')

    for i, p in enumerate(P, 1):
        nm = p['name'] if zh else p['nameEn']
        L += [f'<a id="p{i}"></a>', f'## {i}. {nm}', '']
        L += [source_block(p, zh), '',
              f"### {i}.1 " + ('绝对分数' if zh else 'Absolute scores'), '',
              matrix_table(p, 'zh' if zh else 'en'), '',
              f"### {i}.2 " + ('相对基线 %（连线图数据）' if zh else 'Relative to baseline % (chart data)'), '',
              profile_table(p, 'zh' if zh else 'en'), '',
              f'<picture><source media="(prefers-color-scheme: dark)" srcset="assets/bench_matrix/bm-{p["id"]}{"-en" if not zh else ""}-dark.svg"><img src="assets/bench_matrix/bm-{p["id"]}{"-en" if not zh else ""}.svg" alt="{esc(nm)}"></picture>', '',
              f'<p align="center"><sub>{esc(p["caveat"] if zh else p.get("caveatEn", p["caveat"]))}</sub></p>', '']

    if zh:
        L += ['## ⚠️ 口径警告', '']
        for c in D['meta']['caveats']:
            L.append('- ' + c)
        L += ['', '## 结论速览', '',
              '- **Qwen4 新增 ISTA 粉红面板**：GSQ-RCO IQ3_XXS 以 14.03GB 显存权重保留 99.6% 三项任务均值，IQ3_S 15.11GB 保留 99.1%；两者差异在误差内，另需系统内存中的 40.96GB n-gram 表。',
              '- **4bit 是拐点**：27B 的 GSQ IQ3_S（3.5bpw, 11.8GB）在 AIME25/LCB 上与 BF16 完全持平；Flash-Next IQ3_S 三项任务均值 93.26 反超 BF16 93.12。',
              '- **同体积差 10 分**：27B 同为 8.4GB，GSQ IQ2_XS 的 AIME25 96.67 对 UD-IQ2_S 86.67（但双方对测试口径有公开争议）。',
              '- **小模型别压太狠**：Inkling LAMQ 5.4GB 的 HumanEval 76.8% 对 BF16 89.6%，8.9GB 保持在 84.8%；这是同一 harness 的 unmodified 口径。',
              '- **1bit 不是压缩**：27B UD-IQ1_M 6.7GB 通过率 43.0%，BF16 是 80.3%（p<0.0001）。',
              '- **个人仓库有亮点**：KLX IQ3_XXS 10.93GB 在 IFEval 上 94.3 反超 BF16 93.4；LAMQ 8.9GB 在 GSM8K 追平 BF16。',
              '- **原模型对比**：Qwen4-35B-A3B 在 DeepSWE/NL2Repo/Work360 领先；Flash-Next 在 Terminal Bench/FrontierCode/GPQA/Elo 领先。']
    else:
        L += ['## ⚠️ Caveats', '']
        for c in D['meta'].get('caveatsEn', D['meta']['caveats']):
            L.append('- ' + c)
        L += ['', '## Takeaways', '',
              '- **New pink Qwen4 ISTA panel**: GSQ-RCO IQ3_XXS keeps 99.6% of the 3-task mean at 14.03GB VRAM weights, while IQ3_S keeps 99.1% at 15.11GB; the gap is within noise, and a 40.96GB n-gram table stays in system RAM.',
              '- **4-bit is the knee**: 27B GSQ IQ3_S (3.5bpw, 11.8GB) matches BF16 exactly on AIME25/LCB; Flash-Next IQ3_S task mean 93.26 edges out BF16 93.12.',
              '- **10 points at the same size**: at 8.4GB, 27B GSQ IQ2_XS scores 96.67 AIME25 vs UD-IQ2_S 86.67 (both sides dispute the harness).',
              '- **Don\'t crush small models**: Inkling LAMQ 5.4GB HumanEval 76.8% vs BF16 89.6%, 8.9GB holds 84.8%; same-harness unmodified column only.',
              '- **1-bit is not compression**: 27B UD-IQ1_M at 6.7GB scores 43.0% pass vs BF16 80.3% (p<0.0001).',
              '- **Personal repos shine**: KLX IQ3_XXS 10.93GB beats BF16 on IFEval (94.3 vs 93.4); LAMQ 8.9GB ties BF16 on GSM8K.',
              '- **Original models**: Qwen4-35B-A3B leads on DeepSWE/NL2Repo/Work360; Flash-Next leads on Terminal Bench/FrontierCode/GPQA/Elo.']
    return '\n'.join(L) + '\n'


for p in P:
    write_svg(p)

io.open(os.path.join(ROOT, 'BENCHMARK_MATRIX.md'), 'w', encoding='utf-8').write(gen_doc(True))
io.open(os.path.join(ROOT, 'BENCHMARK_MATRIX.en.md'), 'w', encoding='utf-8').write(gen_doc(False))
print('generated', len(P) * 2, 'svg + 2 docs')

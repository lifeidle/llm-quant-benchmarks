# -*- coding: utf-8 -*-
"""四维选型矩阵静态总览：先选模型，再沿 L1/L2/L3 三层收窄。中英 × 明暗 4 张 SVG。"""
import io
import json
import os
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(io.open(os.path.join(ROOT, 'assets', 'matrix4d', 'data.json'), encoding='utf-8'))
R = D['records']
M = D['meta']
W, H = 1320, 690

L = {
    'zh': {
        'title': '四模型 · 分层选型矩阵',
        'sub': '先选模型，再按 显存档位 × 量化档 × 发布方/评测口径 收窄 ｜ 共 %d 档' % len(R),
        'model': '第 0 步 · 先选模型',
        'modelSub': '模型是前置维度；选中后，下面三组标签只显示该模型实际有的值',
        'tiers': '档位',
        'read': '怎么读',
        'read1': '层内多选为「或」，层间为「且」；主档是该模型同协议面板的优先推荐。',
        'read2': '跨模型保真度口径不同，只判方向；>100% 读作追平基线的方差，不是超越。',
        'foot': '数据重组自 DATA-LEDGER.md 的 60 档，不新增数字 · @superalesha 面板未能独立核实',
        'groups': [
            ('L1', '显存档位层', 'GGUF 体积区间 × 24GB 预算', '#0969da', '#58a6ff',
             [('显存档位', 'vramTier', M['vramTiers']),
              ('预算', 'budget', ['24GB内', '超24GB'])]),
            ('L2', '模型量化层', '量化族 × 位宽', '#2f9e44', '#51cf66',
             [('量化族', 'quantFamily', M['quantFamilies']),
              ('位宽', 'bits', M['bitWidths'])]),
            ('L3', '发布方 / 口径层', '面板发布方 × 实际评测任务', '#7048e8', '#b197fc',
             [('发布方', 'provider', M['providers']),
              ('评测口径', 'protocol', M['protocols'])]),
        ],
    },
    'en': {
        'title': 'Four models · layered selection matrix',
        'sub': 'Pick a model first, then narrow by VRAM tier x quant x publisher/protocol | %d tiers' % len(R),
        'model': 'Step 0 · Pick a model',
        'modelSub': 'Model is the leading dimension; the tag groups below show only values that model actually has',
        'tiers': 'tiers',
        'read': 'How to read',
        'read1': 'Multiple tags inside one layer are OR; across layers are AND. Primary marks the preferred same-protocol tier.',
        'read2': 'Fidelity protocols differ across models: directional only. Values above 100% mean parity variance, not superiority.',
        'foot': 'Regrouped from the 60 tiers in DATA-LEDGER.md; no new numbers. @superalesha panel is not independently verified.',
        'groups': [
            ('L1', 'VRAM tier', 'GGUF size band x 24GB budget', '#0969da', '#58a6ff',
             [('Size band', 'vramTier', M['vramTiers']),
              ('Budget', 'budget', ['24GB内', '超24GB'])]),
            ('L2', 'Quantization', 'Quant family x bit width', '#2f9e44', '#51cf66',
             [('Family', 'quantFamily', M['quantFamilies']),
              ('Bits', 'bits', M['bitWidths'])]),
            ('L3', 'Publisher / protocol', 'Panel publisher x tasks actually measured', '#7048e8', '#b197fc',
             [('Publisher', 'provider', M['providers']),
              ('Protocol', 'protocol', M['protocols'])]),
        ],
    },
}


def esc(s):
    return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def values(field, r):
    if field == 'budget':
        return ['24GB内' if r['fits24'] else '超24GB']
    return [r[field]]


def draw(lang, dark):
    t = L[lang]
    bg = '#0d1117' if dark else '#ffffff'
    fg = '#e6edf3' if dark else '#1f2328'
    muted = '#9198a1' if dark else '#57606a'
    border = '#30363d' if dark else '#d0d7de'
    card = '#161b22' if dark else '#f6f8fa'
    warn = '#d29922' if dark else '#9a6700'
    h = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,PingFang SC,Microsoft YaHei,sans-serif">' % (W, H, W, H)]
    h.append('<rect width="%d" height="%d" fill="%s"/>' % (W, H, bg))
    h.append('<text x="32" y="42" font-size="23" font-weight="700" fill="%s">%s</text>' % (fg, esc(t['title'])))
    h.append('<text x="32" y="66" font-size="12" fill="%s">%s</text>' % (muted, esc(t['sub'])))

    # model row
    h.append('<text x="32" y="98" font-size="11" font-weight="700" fill="%s">%s</text>' % (muted, esc(t['model'])))
    h.append('<text x="188" y="98" font-size="11" fill="%s">%s</text>' % (muted, esc(t['modelSub'])))
    x = 32
    for m in M['models']:
        c = m['color'] if not dark else {'#e8590c': '#ff922b', '#1c7ed6': '#4cc9f0', '#7048e8': '#b197fc', '#2f9e44': '#51cf66'}.get(m['color'], m['color'])
        w = 250
        h.append('<rect x="%d" y="110" width="%d" height="58" rx="9" fill="%s" stroke="%s"/>' % (x, w, card, border))
        h.append('<rect x="%d" y="110" width="4" height="58" rx="2" fill="%s"/>' % (x, c))
        h.append('<circle cx="%d" cy="139" r="6" fill="%s"/>' % (x + 20, c))
        h.append('<text x="%d" y="136" font-size="13.5" font-weight="700" fill="%s">%s</text>' % (x + 34, fg, esc(m['short'])))
        h.append('<text x="%d" y="155" font-size="11" fill="%s">%d %s</text>' % (x + 34, muted, m['count'], esc(t['tiers'])))
        x += w + 14

    # three layer cards
    cw = 414
    y0 = 196
    for idx, (tagname, title, sub, light_c, dark_c, groups) in enumerate(t['groups']):
        x = 32 + idx * (cw + 12)
        col = dark_c if dark else light_c
        h.append('<rect x="%d" y="%d" width="%d" height="346" rx="10" fill="%s" stroke="%s"/>' % (x, y0, cw, card, border))
        h.append('<rect x="%d" y="%d" width="4" height="346" rx="2" fill="%s"/>' % (x, y0, col))
        h.append('<text x="%d" y="%d" font-size="15" font-weight="700" fill="%s">%s · %s</text>' % (x + 16, y0 + 26, fg, tagname, esc(title)))
        h.append('<text x="%d" y="%d" font-size="11" fill="%s">%s</text>' % (x + 16, y0 + 45, muted, esc(sub)))
        yy = y0 + 62
        for label, field, vals in groups:
            h.append('<text x="%d" y="%d" font-size="11" font-weight="700" fill="%s">%s</text>' % (x + 16, yy, col, esc(label)))
            yy += 6
            cm = Counter(v for r in R for v in values(field, r))
            items = [(v, cm[v]) for v in vals if cm.get(v)]
            colw = (cw - 32) / 2
            for i, (v, n) in enumerate(items):
                cx = x + 16 + (i % 2) * colw
                cy = yy + 18 + (i // 2) * 23
                h.append('<rect x="%.0f" y="%.0f" width="%.0f" height="19" rx="5" fill="%s" stroke="%s"/>' % (cx, cy - 14, colw - 8, bg, border))
                short = v if len(v) <= 17 else v[:16] + '…'
                h.append('<text x="%.0f" y="%.0f" font-size="10.5" fill="%s">%s</text>' % (cx + 6, cy, fg, esc(short)))
                h.append('<text x="%.0f" y="%.0f" font-size="10" fill="%s" text-anchor="end">%d</text>' % (cx + colw - 14, cy, muted, n))
            yy += 18 + ((len(items) + 1) // 2) * 23 + 8

    # footer
    h.append('<rect x="32" y="558" width="%d" height="90" rx="8" fill="%s" stroke="%s"/>' % (W - 64, card, border))
    h.append('<text x="48" y="582" font-size="12" font-weight="700" fill="%s">%s</text>' % (fg, esc(t['read'])))
    h.append('<text x="48" y="602" font-size="11" fill="%s">%s</text>' % (muted, esc(t['read1'])))
    h.append('<text x="48" y="620" font-size="11" fill="%s">%s</text>' % (warn, esc(t['read2'])))
    h.append('<text x="48" y="638" font-size="10" fill="%s">%s</text>' % (muted, esc(t['foot'])))
    h.append('<text x="%d" y="638" font-size="10" fill="%s" text-anchor="end">github.com/lifeidle/llm-quant-benchmarks</text>' % (W - 48, muted))
    h.append('</svg>')
    return '\n'.join(h)


outdir = os.path.join(ROOT, 'assets', 'matrix4d')
os.makedirs(outdir, exist_ok=True)
for lang in ('zh', 'en'):
    for dark in (False, True):
        name = 'overview%s%s.svg' % ('-' + lang if lang == 'en' else '', '-dark' if dark else '')
        p = os.path.join(outdir, name)
        io.open(p, 'w', encoding='utf-8').write(draw(lang, dark))
        print('written', p)

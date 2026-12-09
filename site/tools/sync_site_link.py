#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Insert the live benchmark site link into every HTML page and templates.

Idempotent: marks injected blocks with an HTML comment so reruns never duplicate.
Also updates ABOUT.md's Website field so the repo metadata points to the site.
"""
import io, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE_URL = 'https://models.specul.com/benchmark/'
MARK = '<!-- LIVE_SITE_LINK -->'

HTML_FILES = [
    'index.html', 'decision.html', 'test-explorer.html',
    'tools/decision_template.html', 'tools/test-explorer-template.html',
    'benchmark-matrix.html', 'model-family.html', 'quality-explorer.html',
    'quant-orgs.html', 'single-metric.html', 'unsloth-compare.html', 'sources.html',
    'matrix4d.html',
]

BLOCK = (MARK + '\n'
    '<div style="margin:18px 0;padding:12px 16px;border:1px solid var(--border,#e2e7ee);'
    'border-radius:9px;background:var(--accent-soft,#eef4ff);font-size:13.5px;line-height:1.6">'
    '📊 ' + '<a href="' + SITE_URL + '" target="_blank" rel="noopener" '
    'style="color:var(--accent,#2563eb);font-weight:600">在线基准分析站 →</a>'
    '　更多更详细的对比分析：12 项基准独立交互页，可按模型 / 机构 / 显存档位筛选，附完整来源台账与口径缺口说明。'
    '</div>')

for rel in HTML_FILES:
    p = os.path.join(ROOT, rel)
    if not os.path.exists(p):
        print('skip (missing)', rel)
        continue
    s = io.open(p, encoding='utf-8').read()
    if MARK in s:
        print('unchanged', rel)
        continue
    # Insert before the first <footer> if present so the banner sits above the footer;
    # otherwise before </body>, or before </div></body> fallback.
    if '<footer' in s:
        s = re.sub(r'(<footer\b)', BLOCK + '\n\1', s, count=1)
    elif '</body>' in s:
        s = s.replace('</body>', BLOCK + '\n</body>', 1)
    else:
        print('WARN no anchor', rel)
        continue
    io.open(p, 'w', encoding='utf-8').write(s)
    print('injected', rel)

# ABOUT.md Website field
ap = os.path.join(ROOT, 'ABOUT.md')
s = io.open(ap, encoding='utf-8').read()
old = ('仓库 Settings → General → Website 字段留空即可。**等在线站点地址确定后**，'
       '把地址填进这里即可。README 已刻意不放站点链接，保持顶部紧凑，让读者第一屏就看到图表；'
       '站点入口放在 `site/index.html` 与各交互页面里。')
new = ('仓库 Settings → General → Website 字段填：\n\n```\n' + SITE_URL + '\n```\n\n'
       '这是本项目的在线基准分析站：12 项基准各有独立交互页，可按模型 / 机构 / 显存档位筛选，'
       '附完整来源台账与口径缺口说明。README 顶部保持紧凑，让读者第一屏就看到图表；'
       '完整站点入口放在 `site/index.html` 与各交互页面里（均已加入在线站点链接）。')
if old in s:
    s = s.replace(old, new, 1)
    io.open(ap, 'w', encoding='utf-8').write(s)
    print('updated ABOUT.md')
elif SITE_URL not in s:
    print('WARN ABOUT.md Website paragraph not found and URL absent')
else:
    print('ABOUT.md already has URL')

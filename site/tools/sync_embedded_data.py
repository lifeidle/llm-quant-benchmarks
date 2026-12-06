#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Sync the embedded `const DATA = {...}` blocks in offline HTML pages from assets/*/data.json."""
import json, io, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAIRS = {
    'benchmark-matrix.html': 'assets/bench_matrix/data.json',
    'model-family.html': 'assets/model_family/data.json',
    'quality-explorer.html': 'assets/quality/data.json',
    'quant-orgs.html': 'assets/quant_orgs/data.json',
    'single-metric.html': 'assets/single_metric/data.json',
    'unsloth-compare.html': 'assets/unsloth_compare/data.json',
}
FIXES = {
    'quality-explorer.html': [
        ('数据核对时间：2026-12-06 · 引擎与量化档更新很快，引用数字请以链接原文为准。',
         '数据来源见 <a href="sources.html">数据台账</a> · 数据核对时间：2026-12-06 · 引擎与量化档更新很快，引用数字请以链接原文为准。'),
    ],
}

for html_rel, json_rel in PAIRS.items():
    hp = os.path.join(ROOT, html_rel)
    jp = os.path.join(ROOT, json_rel)
    src = io.open(hp, encoding='utf-8').read()
    src = re.sub(r'(数据来源见 <a href="sources\.html">数据台账</a> · )+', r'\1', src)
    for old, repl in FIXES.get(html_rel, []):
        if old in src and repl not in src:
            src = src.replace(old, repl)
    data = json.load(io.open(jp, encoding='utf-8'))
    payload = json.dumps(data, ensure_ascii=False, indent=2)
    new, n = re.subn(r'const DATA = \{.*?\n\};', 'const DATA = ' + payload + ';\n', src, count=1, flags=re.S)
    if n != 1:
        raise SystemExit(f'{html_rel}: embedded DATA block not found')
    if new != src:
        io.open(hp, 'w', encoding='utf-8').write(new)
        print('synced', html_rel)
    else:
        print('unchanged', html_rel)

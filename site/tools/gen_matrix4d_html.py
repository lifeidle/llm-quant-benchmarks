# -*- coding: utf-8 -*-
"""把 assets/matrix4d/data.json 内嵌进模板，产出离线自包含的 matrix4d.html。"""
import io
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TPL = os.path.join(ROOT, 'tools', 'matrix4d_template.html')
DATA = os.path.join(ROOT, 'assets', 'matrix4d', 'data.json')
OUT = os.path.join(ROOT, 'matrix4d.html')

d = json.load(io.open(DATA, encoding='utf-8'))
s = io.open(TPL, encoding='utf-8').read()
assert '__DATA__' in s, 'template missing __DATA__ placeholder'
payload = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
s = s.replace('__DATA__', payload, 1)
io.open(OUT, 'w', encoding='utf-8').write(s)
print('written', OUT, 'bytes', len(s.encode('utf-8')), 'records', len(d['records']))

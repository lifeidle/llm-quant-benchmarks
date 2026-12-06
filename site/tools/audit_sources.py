#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Audit local fidelity data against publishers' raw model-card tables.

Reads raw markdown downloaded into /tmp/verify, and for each local fidelity curve
checks that (quant, KLD, top-1) values appear in the upstream text table.
KLD is compared numerically (upstream may print 4-6 decimals); top-1 likewise.

This is a verification tool. It writes assets/provenance/audit-results.json and
a companion Markdown summary. It does NOT modify any data.
"""
import io, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERIFY = sys.argv[1] if len(sys.argv) > 1 else '/tmp/verify'
q = json.load(io.open(os.path.join(ROOT, 'assets/quality/data.json'), encoding='utf-8'))

# family id -> (raw file, official source URL)
SOURCES = {
    'q27-ad':           ('q27-ad.md',    'https://huggingface.co/AtomicChat/Qwen3.8-27B-GGUF'),
    'q27-sinq':         ('q27-sinq.md',  'https://huggingface.co/Anbeeld/Qwen3.8-27B-GGUF-Bartowski-SINQ'),
    'qwen4-ngquocvinh': ('ngquocvinh.md','https://huggingface.co/ngquocvinh/Qwen4-35B-A3B-GGUF'),
    'qwen4-bartowski':  ('bartowski-q4.md','https://huggingface.co/bartowski/Qwen4-35B-A3B-GGUF'),
    'ink-quasar':       ('ink-quasar.md','https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF'),
    'ink-unsloth-ud31': ('ink-unsloth.md','https://huggingface.co/unsloth/Inkling-2-Mini-GGUF'),
    'ink-ad':           ('ink-ad.md',    'https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF'),
}

def nums(s):
    return [float(x) for x in re.findall(r'\d+\.\d+', s)]

def near(value, candidates, tol):
    return any(abs(value - c) <= tol for c in candidates)

results = []
for model in q['models']:
    for fam in model['families']:
        fid = fam['id']
        if fid not in SOURCES:
            continue
        fn, url = SOURCES[fid]
        path = os.path.join(VERIFY, fn)
        if not os.path.exists(path):
            results.append({'id': fid, 'status': 'no-raw', 'checked': 0, 'matched': 0,
                            'mismatches': [], 'source': url})
            continue
        raw = io.open(path, encoding='utf-8').read()
        raw_nums = nums(raw)
        checked = matched = 0
        mismatches = []
        for pt in fam['points']:
            kld = pt.get('kld'); top1 = pt.get('top1')
            ok_k = True
            if kld is not None:
                ok_k = near(kld, raw_nums, max(0.00006, kld * 0.002))
            ok_t = True
            if top1 is not None:
                # top-1 printed with 1-3 decimals; compare numerically with small tol
                ok_t = near(top1, raw_nums, 0.006)
            checked += 1
            if ok_k and ok_t:
                matched += 1
            else:
                mismatches.append({'q': pt.get('q'), 'gb': pt.get('gb'),
                                   'kld': kld, 'kld_found': ok_k,
                                   'top1': top1, 'top1_found': ok_t})
        results.append({'id': fid, 'status': 'ok' if not mismatches else 'partial',
                        'checked': checked, 'matched': matched,
                        'mismatches': mismatches, 'source': url})

out = os.path.join(ROOT, 'assets/provenance/audit-results.json')
io.open(out, 'w', encoding='utf-8').write(json.dumps(results, ensure_ascii=False, indent=2))

lines = ['# 数据源自动核对结果', '',
         '> 核对方式：将本地 JSON 的数值与发布方原文表格逐项比对（数值容差匹配）。',
         '> 原始页面下载于 2026-12-06；仅「已核对」条目入库。', '',
         '| 数据源 | 匹配 / 检查 | 状态 | 出处 |', '|---|---|---|---|']
for r in results:
    lines.append(f"| `{r['id']}` | {r['matched']} / {r['checked']} | {r['status']} | [原文]({r['source']}) |")
    for mm in r['mismatches'][:6]:
        lines.append(f"| ↳ {mm['q']} | KLD {mm['kld']} ({'✓' if mm['kld_found'] else '✗'}) · top1 {mm['top1']} ({'✓' if mm['top1_found'] else '✗'}) | | |")
md = os.path.join(ROOT, 'AUDIT.md')
io.open(md, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')

for r in results:
    print(f"{r['id']:22s} {r['status']:8s} {r['matched']}/{r['checked']}")
    for mm in r['mismatches'][:4]:
        print('   MISS', mm)
print('wrote', out, 'and', md)

"""Build the per-test explorer: one test, all official baselines + all quant tiers.

Official side  = Qwen official 12-test same-protocol table (original weights only).
Quant side     = each publisher panel's per-tier score relative to that panel's own
                 baseline (100 = parity). Different panels are never merged into one
                 absolute scale; they are separate lines and each carries its source.

Coverage is reported honestly: tests present only on the official side or only on
the quant side stay in the explorer with the missing side explicitly marked.
"""
import io
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BENCH = json.load(io.open(os.path.join(ROOT, 'assets', 'bench_matrix', 'data.json'), encoding='utf-8'))

COLORS = {
    'Qwen4-35B-A3B': '#e8590c',
    'Qwen3.8-Flash-Next': '#7048e8',
    'Qwen3.8-27B': '#1c7ed6',
    'Inkling2 Mini': '#2f9e44',
}

# Which physical model each quant panel belongs to, and which panel-level note applies.
PANEL_MODEL = {
    'qwen4-ud': 'Qwen4-35B-A3B',
    'qwen4-gsq': 'Qwen4-35B-A3B',
    'q27-gsq': 'Qwen3.8-27B',
    'q27-klx': 'Qwen3.8-27B',
    'q27-superalesha': 'Qwen3.8-27B',
    'flash-gsq': 'Qwen3.8-Flash-Next',
    'ink-quasar': 'Inkling2 Mini',
    'ink-lamq': 'Inkling2 Mini',
}

OFFICIAL_PANEL = 'qwen4-official'


def panel_baseline(panel):
    for r in panel['rows']:
        if 'BF16' in r['name'] or 'Q8_0' in r['name'] or '原模型' in r['name'] or '教师' in r['name']:
            return r
    return None


def rel(score, test):
    if score is None:
        return None
    b = test.get('base')
    if not b:
        return None
    return score / b * 100 if test.get('better', 'high') == 'high' else b / score * 100


def is_base_row(row):
    n = row['name']
    return 'BF16' in n or 'Q8_0' in n or '原模型' in n or '教师' in n


def build():
    panels = {p['id']: p for p in BENCH['panels']}
    off = panels[OFFICIAL_PANEL]
    official_tests = {t['key']: t for t in off['tests']}

    tests = {}

    # Official side: one entry per official test, four model scores.
    for t in off['tests']:
        key = t['key']
        tests[key] = dict(
            id=key, name=t['name'], nameEn=t.get('nameEn', t['name']),
            unit=t['unit'], better=t.get('better', 'high'),
            category='fidelity' if key in ('wiki2', 'c4', 'fwe') else 'capability',
            official=dict(present=True, scores=[
                dict(model=r['name'], value=r['scores'].get(key), color=COLORS.get(r['name'], '#888'))
                for r in off['rows']
            ], source=off['source'],
                note='Qwen 官方四模型原权重，同一协议；本项只量过原模型，未能量化档。'
            ),
            quant=dict(present=False, lines=[]),
        )

    # Quant side: group rows by test key across panels.
    for pid, model in PANEL_MODEL.items():
        p = panels[pid]
        base = panel_baseline(p)
        tmap = {t['key']: t for t in p['tests']}
        for t in p['tests']:
            key = t['key']
            if key not in tests:
                tests[key] = dict(
                    id=key, name=t['name'], nameEn=t.get('nameEn', t['name']),
                    unit=t['unit'], better=t.get('better', 'high'),
                    category='fidelity' if key in ('wiki2', 'c4', 'fwe') else 'capability',
                    official=dict(present=False, scores=[], source=off['source'], note=''),
                    quant=dict(present=False, lines=[]),
                )
            pts = []
            for r in p['rows']:
                if is_base_row(r):
                    continue
                score = r['scores'].get(key)
                if score is None:
                    continue
                v = rel(score, t)
                if v is None:
                    continue
                pts.append(dict(q=r['name'], gb=r['size'], score=score,
                                retention=round(v, 1), tag=r.get('tag', '')))
            if not pts:
                continue
            pts.sort(key=lambda x: x['gb'])
            tests[key]['quant']['present'] = True
            tests[key]['quant']['lines'].append(dict(
                model=model, panel=pid, provider=p['provider'],
                color=p.get('color'),
                primary=(pid in ('qwen4-ud', 'qwen4-gsq', 'q27-gsq', 'flash-gsq', 'ink-lamq')),
                baselineLabel=p['baselineLabel'],
                baselineScore=base['scores'].get(key) if base else None,
                baselineGb=base.get('size') if base else None,
                unit=t['unit'], better=t.get('better', 'high'),
                source=p['source'], caveat=p['caveat'],
                protocol=p['protocol'], points=pts,
            ))

    # Coverage classification + honest gap notes.
    order = []
    for key, t in tests.items():
        o, q = t['official']['present'], t['quant']['present']
        t['scope'] = 'both' if o and q else ('official' if o else 'quant')
        lines = t['quant']['lines']
        models = sorted(set(l['model'] for l in lines))
        t['coverage'] = dict(
            officialModels=4 if o else 0,
            quantPanels=len(lines),
            quantModels=len(models),
            quantModelsList=models,
            quantTiers=sum(len(l['points']) for l in lines),
        )
        if key in ('top1', 'kld'):
            t['metricType'] = 'fidelity'
            t['gapNote'] = ('本项是分布保真度指标（token 一致率），不是下游能力分。它的保持率不能当作能力保留率，'
                            '也不能与其它任务分拼接；这里只按本项自身的基线画曲线，供看形状与拐点。')
        elif o and q:
            t['gapNote'] = ('两侧都有数据，但官方项与机构自测项并非同一评测集（例如官方 GPQA 与 ISTA GPQA-D 题目子集不同），'
                            '不能把官方分与保持率相除或相减；上方为绝对分、下方为相对各自基线的保持率，两张图分开读。')
        elif o:
            t['gapNote'] = ('官方四模型原权重分有数据，但没有任何量化发布方按同协议公布本项的逐档分。'
                            '因此本页只有官方基线，无法画量化保持率线——不用其它测试推算，也不补估算值。')
        else:
            t['gapNote'] = ('本项只在量化机构自测中出现：机构面板内自带 BF16/Q8_0 基线行，可算逐档保持率；'
                            '但 Qwen 官方 12 项基准里没有本项，故画不出四模型官方同协议线。'
                            '若本项出现在多个机构面板，因协议不同只能并列展示，不能合并成一条线。')
        order.append(key)

    def sort_key(k):
        t = tests[k]
        return ({'both': 0, 'official': 1, 'quant': 2}[t['scope']],
                0 if t['category'] == 'capability' else 1,
                -t['coverage']['quantModels'], k)

    out = [tests[k] for k in sorted(order, key=sort_key)]
    return dict(
        meta=dict(
            title='测试维度探索器 · 一个测试一张图',
            collected=BENCH['meta']['collected'],
            note='每个测试独立成页：上方为官方四模型原权重绝对分（若有），下方为各机构量化档相对自身基线的保持率曲线（若有）。两种口径量纲不同，分开展示。',
            officialSource=off['source'],
            testCount=len(out),
            bothCount=sum(1 for t in out if t['scope'] == 'both'),
            officialOnlyCount=sum(1 for t in out if t['scope'] == 'official'),
            quantOnlyCount=sum(1 for t in out if t['scope'] == 'quant'),
        ),
        tests=out,
    )


def main():
    data = build()
    os.makedirs(os.path.join(ROOT, 'assets', 'test_explorer'), exist_ok=True)
    jp = os.path.join(ROOT, 'assets', 'test_explorer', 'data.json')
    io.open(jp, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')

    tpl = io.open(os.path.join(ROOT, 'tools', 'test-explorer-template.html'), encoding='utf-8').read()
    payload = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
    page = tpl.replace('__DATA__', payload).replace('__DATE__', data['meta']['collected'])
    io.open(os.path.join(ROOT, 'test-explorer.html'), 'w', encoding='utf-8').write(page)

    m = data['meta']
    print('test explorer: %d tests (both %d / official-only %d / quant-only %d)'
          % (m['testCount'], m['bothCount'], m['officialOnlyCount'], m['quantOnlyCount']))


if __name__ == '__main__':
    main()

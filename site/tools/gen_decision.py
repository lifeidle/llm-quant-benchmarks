"""Build the decision-duel data and page from this repo's own sources.

Two-level estimate:
  base model strength  = Qwen official 12-test same-protocol table, per-test
                         normalized to best=100, then geometric mean (Elo excluded)
  quant tier fidelity  = within one publisher panel, geometric mean of each task's
                         relative-to-baseline percent (100 = parity)
  estimated score      = base index * fidelity / 100

Every panel keeps its own baseline and protocol; cross-panel absolute scores are
never compared. Output: assets/decision/data.json + decision.html (data inlined).
"""
import io
import json
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'decision')

BENCH = json.load(io.open(os.path.join(ROOT, 'assets', 'bench_matrix', 'data.json'), encoding='utf-8'))
QUAL = json.load(io.open(os.path.join(ROOT, 'assets', 'quality', 'data.json'), encoding='utf-8'))

COLORS = {
    'Qwen4-35B-A3B': '#e8590c',
    'Qwen3.8-Flash-Next': '#7048e8',
    'Qwen3.8-27B': '#1c7ed6',
    'Inkling2 Mini': '#2f9e44',
}
TAGS = {
    'Qwen4-35B-A3B': '35B-A3B MoE · 24GB 可跑',
    'Qwen3.8-Flash-Next': '125B MoE · 需 66GB+',
    'Qwen3.8-27B': '27B Dense · 24GB 可跑',
    'Inkling2 Mini': '26B MoE-A3.4B · 小体积',
}

# panel -> (model, publisher, primary, baseline label, note, tests used for fidelity, split rule)
PANEL_RULES = {
    'qwen4-ud': dict(model='Qwen4-35B-A3B', provider='Unsloth Dynamic v3.1', primary=True,
        baseline='BF16 原模型', note='11 评测集汇总准确率（4-Bench），相对 BF16；该面板 BFCL 无 BF16 基线、Top-1 是 token 指标，均未纳入',
        tests=['acc'], rule='all'),
    'qwen4-gsq': dict(model='Qwen4-35B-A3B', provider='ISTA-DASLab GSQ-RCO', primary=True,
        baseline='BF16 原模型', note='AIME25 / GPQA-D / LCB v6 / 三项任务均值，相对 BF16；体积为 On GPU 权重，n-gram 表 40.96GB 常驻系统内存，不是下载体积',
        tests=['aime25', 'gpqa', 'lcb', 'taskavg'], rule='all', source='qwen4-gsq', color='#d6336c'),
    'q27-gsq': dict(model='Qwen3.8-27B', provider='ISTA-DASLab GSQ-RCO', primary=True,
        baseline='BF16 原模型', note='AIME25/GPQA-D/LCB v6 + Wikitext2/C4/FineWeb PPL，相对 BF16；同场含 UD 复测',
        tests=['aime25', 'gpqa', 'lcb', 'wiki2', 'c4', 'fwe'], rule='gsq', source='q27-gsq'),
    'q27-gsq-ud': dict(model='Qwen3.8-27B', provider='Unsloth Dynamic v3.1（ISTA 同协议复测）', primary=True,
        baseline='BF16 原模型', note='ISTA 用同协议复测的 UD 档，相对 BF16；官方逐档表为图片，此为第三方复测',
        tests=['aime25', 'gpqa', 'lcb', 'wiki2', 'c4', 'fwe'], rule='ud', source='q27-gsq'),
    'q27-klx': dict(model='Qwen3.8-27B', provider='KarLexAI KLX（个人仓库）', primary=False,
        baseline='BF16 原模型', note='AIME / IFEval / MATH 三项，相对 BF16；个人仓库，样本窄',
        tests=['aime', 'ifeval', 'math'], rule='all'),
    'q27-superalesha': dict(model='Qwen3.8-27B', provider='superalesha（300任务+Agentic，个人评测）', primary=False,
        baseline='BF16 原模型', note='仅 pass@1 单项可用（agent 项 BF16 基线缺失），单指标有噪声、可能 >100%，参考为主',
        tests=['pass'], rule='all'),
    'flash-gsq': dict(model='Qwen3.8-Flash-Next', provider='ISTA-DASLab GSQ-RCO', primary=True,
        baseline='BF16 原模型', note='AIME25/GPQA-D/LCB v6 + 任务均分，相对 BF16',
        tests=['aime25', 'gpqa', 'lcb', 'taskavg'], rule='all'),
    'ink-lamq': dict(model='Inkling2 Mini', provider='LookAtMyQuant（个人仓库）', primary=True,
        baseline='BF16 教师', note='GSM8K(200)/HumanEval(164)，相对 BF16 教师（非该模型官方 BF16）',
        tests=['gsm', 'he'], rule='all'),
    'ink-quasar': dict(model='Inkling2 Mini', provider='QUASAR-QAT', primary=False,
        baseline='Q8_0', note='6 项基准，相对自身 Q8_0 档（非 BF16），故保持率口径略宽松',
        tests=['gsm', 'mmlu', 'ifeval', 'he', 'mbpp', 'gpqa'], rule='all'),
}

GAPS = [
    dict(model='Qwen4-35B-A3B',
         orgs=['Bartowski', 'huihui-ai', 'mradermacher', 'ikawrakow', 'AtomicChat'],
         reason='这些发布方有 Qwen4-35B-A3B 的 GGUF/AWQ 仓库，但未公布可按同一协议逐档换算成"相对原模型保持率"的实测分（多为 PPL/KLD 单指标或一致率，口径与任务分不同），故未纳入保真度散点。'),
]


def gm(values):
    values = [v for v in values if v is not None and v > 0]
    if not values:
        return None
    return math.exp(sum(math.log(v) for v in values) / len(values))


def rel(score, test):
    if score is None:
        return None
    b = test['base']
    if not b:
        return None
    return score / b * 100 if test['better'] == 'high' else b / score * 100


def build_base():
    panel = next(p for p in BENCH['panels'] if p['id'] == 'qwen4-official')
    keys = [t['key'] for t in panel['tests'] if t['key'] != 'brief']
    names = {t['key']: t['name'] for t in panel['tests']}
    norm_max = {k: max(r['scores'][k] for r in panel['rows']) for k in keys}
    out = []
    for r in panel['rows']:
        scores = {k: r['scores'][k] for k in keys}
        norm = {k: round(scores[k] / norm_max[k] * 100, 1) for k in keys}
        out.append(dict(name=r['name'], color=COLORS.get(r['name'], '#888'),
                        tag=TAGS.get(r['name'], ''), scores=scores,
                        elo={'brief': r['scores'].get('brief')},
                        fidName=r['name'], norm=norm,
                        index=round(gm(norm.values()), 1),
                        meanNorm=round(sum(norm.values()) / len(norm), 1)))
    return out, norm_max, keys, names


def is_ud(name):
    return name.startswith('UD-')


def build_quants():
    quants, panels = [], []
    for pid, rule in PANEL_RULES.items():
        panel = next(p for p in BENCH['panels'] if p['id'] == rule.get('source', pid))
        tmap = {t['key']: t for t in panel['tests']}
        test_keys = [k for k in rule['tests'] if k in tmap]
        rows = []
        for r in panel['rows']:
            if 'BF16' in r['name'] or 'Q8_0' in r['name'] or '原模型' in r['name'] or '教师' in r['name']:
                continue
            if rule['rule'] == 'gsq' and is_ud(r['name']):
                continue
            if rule['rule'] == 'ud' and not is_ud(r['name']):
                continue
            detail, vals = {}, []
            for k in test_keys:
                v = r['scores'].get(k)
                if v is None:
                    continue
                pv = rel(v, tmap[k])
                if pv is None:
                    continue
                detail[k] = round(pv, 1)
                vals.append(pv)
            if not vals:
                continue
            fid = gm(vals)
            if fid is None:
                continue
            rows.append(dict(model=rule['model'], q=r['name'], gb=r['size'],
                             fidelity=round(fid, 2), tests=len(vals), detail=detail,
                             tag=r.get('tag', ''), color=rule.get('color', COLORS[rule['model']]),
                             provider=rule['provider'], testNote=rule['note'],
                             panel=pid, primary=rule['primary']))
        rows.sort(key=lambda x: x['gb'])
        quants.extend(rows)
        panels.append(dict(model=rule['model'], panel=pid, provider=rule['provider'],
                           note=rule['note'], primary=rule['primary'],
                           color=rule.get('color', COLORS[rule['model']]),
                           baseline=rule['baseline'], tiers=len(rows)))
    return quants, panels


def build_unsloth_view():
    """Same-publisher, same-algorithm Top-1 curves from the quality source."""
    src = {
        'Qwen4-35B-A3B': ('qwen4', 'qwen4-ud31', 'BF16', 11, 'https://unsloth.ai/docs/models/qwen4'),
        'Inkling-2-Mini': ('inkling2mini', 'ink-unsloth-ud31', 'UD-Q8_K_XL', 7, 'https://unsloth.ai/docs/models/inkling-2-mini'),
        'Qwen3.8-Flash-Next': ('flashnext', 'fn-ud31', 'Q8_0', None, 'https://www.unsloth.ai/docs/zh/ji-chu/dynamic-3.0-ggufs'),
    }
    gaps = []
    lines = []
    for model, (mid, fid, ref, nsets, url) in src.items():
        mod = next((m for m in QUAL['models'] if m['id'] == mid), None)
        fam = next((f for f in mod['families'] if f['id'] == fid), None) if mod else None
        if not fam:
            gaps.append(dict(model=model))
            continue
        pts = []
        for p in sorted(fam['points'], key=lambda x: x['gb']):
            pts.append(dict(q=p['q'], gb=p['gb'], top1=p.get('top1'),
                            kld=p.get('kld'), acc=p.get('acc')))
        lines.append(dict(model=model, color=COLORS.get({
            'Qwen4-35B-A3B': 'Qwen4-35B-A3B',
            'Inkling-2-Mini': 'Inkling2 Mini',
            'Qwen3.8-Flash-Next': 'Qwen3.8-Flash-Next'}[model], '#888'),
            ref=ref, evalSets=nsets, protocol=fam.get('protocol', ''),
            source=url, points=pts))
    return dict(title='Unsloth Dynamic v3.1 · 同一发布方同源模型',
                yLabel='Top-1 一致率（%）',
                note='同一发布方 Unsloth、同一 Dynamic v3.1 算法、同类 token 一致率指标——这是模型之间最"同源"的一把尺子。但参照基线不同（Qwen4=BF16 / Inkling=UD-Q8_K_XL / Flash=Q8_0）、评测集数不同，所以只比曲线形状与拐点，不比绝对高度。',
                lines=lines,
                gaps=gaps + [dict(model='Qwen3.8-27B')],
                sources=[dict(model=l['model'], source=l['source']) for l in lines])


def main():
    os.makedirs(OUT, exist_ok=True)
    models, norm_max, keys, names = build_base()
    quants, panels = build_quants()
    uv = build_unsloth_view()
    data = {
        'meta': {
            'title': '选型对决器 · 同一把尺子下的量化档取舍',
            'collected': QUAL['meta']['collected'],
            'method': [
                '第一步（选模型）：Qwen 官方四模型原权重基准表，12 项同协议，逐项以最强=100 归一化后几何平均 = 同侪综合位置。这是唯一同时量过四款模型的尺子。',
                '第二步（选档位）：各发布方对该模型量化的保真度实测（面板内每测试相对基线的保持率，跨测试几何平均），只在【同一面板/机构内部】可比。',
                '估算可比质量分 = 原权重归一化位置 × 该档保真度/100。两层拼接，方向性估算，非实测绝对分。',
            ],
            'rulerLogic': '拍板看不等式：若两模型原权重综合差距 > 两者量化损失之和，则量化档翻不了盘，原模型强的一方胜出且结论稳健。',
            'warning': [
                '原权重分与量化保真度来自不同评测集：前者是 Qwen 官方 agentic/通用基准，后者是各家自测（Unsloth 汇总准确率 / ISTA 六项 / KLX 三项 / QUASAR 六项 / LAMQ 两项）。相乘是跨口径拼接，只给方向与量级，不给可 Reported 的绝对分。',
                '每个保真度点都标注来源机构、面板与参与测试数；不同机构面板的绝对分绝不互相比大小，只比较"相对各自原模型的保持率"。',
                '每项归一化=该项四模型最高分，故"最强=100"是相对这四款而言，不是理论满分。Elo（AA-Briefcase）量纲不同，已排除。',
                'superalesha 面板只有 pass@1 单项可用，噪声大、个别档 >100%；KLX 为个人仓库；Inkling QUASAR 基线是自身 Q8_0 而非 BF16——这些点在悬停提示里都单独标注，权重应低于主机构面板。',
                'Qwen4-35B-A3B 现在有 Unsloth UD 3.1 与 ISTA GSQ-RCO（粉红）两家可逐档换算的保真度面板；ISTA 面板体积是 -ngl 99 的 On GPU 权重，另需 40.96GB 系统内存 n-gram 表，不能与下载体积直接混读。其它量化机构虽有仓库，但无同协议实测，未编造补入。',
                '口径 B（Unsloth 同源）用 Top-1 一致率，只反映 token 级一致性，不是能力保留率，不可与口径 A 的估算可比分混算或相减；只用于看同源曲线形状与拐点。',
            ],
            'testKeys': keys,
            'testNames': names,
        },
        'baseModels': models,
        'normMax': norm_max,
        'quants': quants,
        'panels': panels,
        'gaps': GAPS,
        'unslothView': uv,
    }
    jp = os.path.join(OUT, 'data.json')
    io.open(jp, 'w', encoding='utf-8').write(json.dumps(data, ensure_ascii=False, indent=2) + '\n')

    tpl = io.open(os.path.join(ROOT, 'tools', 'decision_template.html'), encoding='utf-8').read()
    payload = json.dumps(data, ensure_ascii=False, separators=(',', ':'))
    page = tpl.replace('__DATA__', payload)
    io.open(os.path.join(ROOT, 'decision.html'), 'w', encoding='utf-8').write(page)

    print('decision data: %d base models, %d quant tiers, %d panels, %d Unsloth points'
          % (len(models), len(quants), len(panels),
             sum(len(l['points']) for l in uv['lines'])))


if __name__ == '__main__':
    main()

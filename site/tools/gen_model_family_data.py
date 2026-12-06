# -*- coding: utf-8 -*-
"""构建四主模型 + 第三方派生模型 + 量化版本的「每测试一张图」数据集。
数据来自已核实的官方模型卡 / 白皮书 / 第三方评测，逐 series 锁定协议。
"""
import json, io, copy, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
base = json.load(io.open(os.path.join(ROOT, 'assets', 'single_metric', 'data.json'), encoding='utf-8'))
metrics = {m['key']: m for m in base['metrics']}

def S(id, model, label, color, points, protocol, dash=False, isBase=False, group='main'):
    return {'id': id, 'model': model, 'label': label, 'color': color, 'dash': dash,
            'isBase': isBase, 'protocol': protocol, 'group': group, 'points': points}
def P(q, size, score, src=None):
    p = {'q': q, 'size': size, 'score': score}
    if src: p['src'] = src
    return p

SRC = {
    'daisy': 'https://huggingface.co/RadixArk/DaisyRose-27B',
    'bonsai25': 'https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF',
    'bonsai8': 'https://github.com/PrismML-Eng/Bonsai-demo/blob/main/ternary-bonsai-8b-whitepaper.pdf',
    'orca': 'https://huggingface.co/orcarouter/OrcaSAQ-2-27B',
    'quasar': 'https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF',
    'qwenoff': 'https://qwen.ai/blog?id=qwen3.8-flash-next',
}

# ---------- 新增：GPQA-Diamond 派生模型组 ----------
# DaisyRose vs 27B 同 harness（simple-evals, 198题×8重复）—— 已在 base gpqa 里的 27B BF16=89.9
gpqa = metrics['gpqa']
gpqa['series'] += [
    S('daisy-gpqa', 'DaisyRose-27B', 'DaisyRose (RL 派生)', '#e8590c',
      [P('BF16 55.6GB', 55.6, 90.7, SRC['daisy']), P('FP8 29.4GB', 29.4, 90.7, SRC['daisy']),
       P('NVFP4 16.7GB', 16.7, 90.7, SRC['daisy'])],
      'RadixArk · simple-evals 198题×8重复（BF16/FP8取高，差<1分）', group='derived'),
    S('bonsai25-gpqa', 'Ternary-Bonsai-2.5-27B', 'Bonsai 2.5 (三值派生)', '#7048e8',
      [P('PTQ1_0 5.93GB', 5.93, 83.5, SRC['bonsai25'])],
      'PrismML 白皮书 · 同查询与主模型并列（注：非 simple-evals，跨协议）', group='derived'),
]

# ---------- 新增：Terminal-Bench 2.1 派生模型组 ----------
lcb = metrics['lcb']
# 新增一个 tbench 指标（从零建）
tbench = {
    'key': 'tbench', 'name': 'Terminal-Bench 2.1', 'unit': '分', 'better': 'high',
    'note': '27B 基础/DaisyRose 用 Terminus2 harness（5次均值）；Bonsai/Orca/Inkling 为各自自报，跨协议只比形状。Terminal-Bench 4.1 是另一套，不入本图。',
    'series': [
        S('q27-tb', 'Qwen3.8-27B', 'BF16 原权重', '#1c7ed6',
          [P('BF16 53.8GB', 53.8, 73.0, SRC['daisy'])],
          'RadixArk · Terminus2 harness 5次均值', dash=True, isBase=True),
        S('daisy-tb', 'DaisyRose-27B', 'DaisyRose (RL 派生)', '#e8590c',
          [P('BF16 55.6GB', 55.6, 75.5, SRC['daisy']), P('FP8 29.4GB', 29.4, 75.5, SRC['daisy']),
           P('NVFP4 16.7GB', 16.7, 75.5, SRC['daisy'])],
          'RadixArk · Terminus2 harness 5次均值', group='derived'),
        S('bonsai25-tb', 'Ternary-Bonsai-2.5-27B', 'Bonsai 2.5 (三值派生)', '#7048e8',
          [P('PTQ1_0 5.93GB', 5.93, 60.1, SRC['bonsai25'])],
          'PrismML 白皮书 · thinking xhigh（异 harness）', group='derived'),
        S('bonsai2-tb', 'Ternary-Bonsai-2-27B', 'Bonsai 2 (三值派生)', '#9775fa',
          [P('Q2_0 5.93GB', 5.93, 52.8, SRC['bonsai25'])],
          'PrismML 白皮书 · thinking xhigh（异 harness）', group='derived'),
        S('orca-tb', 'OrcaSAQ-2-27B', 'OrcaSAQ2 (量化派生)', '#f76707',
          [P('12.3GB', 12.3, 58.4, SRC['orca'])],
          'orcarouter 自报 · 明确标注非同 harness', group='derived'),
        S('ink-tb', 'Inkling-2-Mini', '官方 checkpoint', '#0ca678',
          [P('NVFP4 20GB', 20.0, 71.6)], 'Thinking Machines 官方', group='main'),
    ]
}

# ---------- 新增：SWE-bench Verified ----------
sweb = {
    'key': 'sweb', 'name': 'SWE-bench Verified', 'unit': '分', 'better': 'high',
    'note': '27B 官方 86.0 来自 vals.ai；Bonsai 2.5 用 PrismML thinking xhigh；OrcaSAQ2 明确声明非同 harness。跨协议只比形状与相对位置。',
    'series': [
        S('q27-sweb', 'Qwen3.8-27B', '官方 (vals.ai)', '#1c7ed6',
          [P('BF16 53.8GB', 53.8, 86.0)], 'vals.ai 汇编', dash=True, isBase=True),
        S('bonsai25-sweb', 'Ternary-Bonsai-2.5-27B', 'Bonsai 2.5 (三值派生)', '#7048e8',
          [P('PTQ1_0 5.93GB', 5.93, 75.6, SRC['bonsai25'])], 'PrismML 白皮书', group='derived'),
        S('bonsai2-sweb', 'Ternary-Bonsai-2-27B', 'Bonsai 2 (三值派生)', '#9775fa',
          [P('Q2_0 5.93GB', 5.93, 60.8, SRC['bonsai25'])], 'PrismML 白皮书', group='derived'),
        S('orca-sweb', 'OrcaSAQ-2-27B', 'OrcaSAQ2 (量化派生)', '#f76707',
          [P('12.3GB', 12.3, 70.0, SRC['orca'])], 'orcarouter 自报 · 非同 harness', group='derived'),
        S('ink-sweb', 'Inkling-2-Mini', '官方 checkpoint', '#0ca678',
          [P('NVFP4 20GB', 20.0, 79.2)], 'Thinking Machines 官方 · bash-only', group='main'),
    ]
}

# ---------- 新增：GSM8K —— 加入 Bonsai 8B/4B/1.7B 六项套件 + 主模型 ----------
gsm = metrics['gsm']
gsm['series'] += [
    S('bonsai8-gsm', 'Ternary-Bonsai-8B', 'Bonsai 8B (三值派生)', '#7048e8',
      [P('Q2_0 1.75GB', 1.75, 90.5, SRC['bonsai8'])], 'PrismML 白皮书 Table 7-10', group='derived'),
    S('bonsai4-gsm', 'Ternary-Bonsai-4B', 'Bonsai 4B (三值派生)', '#9775fa',
      [P('Q2_0 0.8GB', 0.8, 90.5, SRC['bonsai8'])], 'PrismML 白皮书 Table 7-10', group='derived'),
    S('bonsai17-gsm', 'Ternary-Bonsai-1.7B', 'Bonsai 1.7B (三值派生)', '#b197fc',
      [P('Q2_0 0.7GB', 0.7, 74.2, SRC['bonsai8'])], 'PrismML 白皮书 Table 7-10', group='derived'),
    S('q38base-gsm', 'Qwen3.8-Flash-Next', 'Flash-Next Base', '#1098ad',
      [P('BF16 ~360GB', 360.0, 93.29, SRC['qwenoff'])], 'Qwen 官方 Base 版', group='main'),
]

# ---------- 新增：MMLU-Pro / MMLU-Redux —— 复用 mmlu 指标，补 Bonsai 与主模型 ----------
mmlu = metrics['mmlu']
mmlu['name'] = 'MMLU-Redux / Pro'
mmlu['note'] = '⚠️ 混合 MMLU-Redux（Bonsai/Flash Base）与 MMLU-Pro（Inkling QUASAR）。两者不同子集，只比形状。'
mmlu['series'] += [
    S('bonsai8-mmlu', 'Ternary-Bonsai-8B', 'Bonsai 8B (三值派生)', '#7048e8',
      [P('Q2_0 1.75GB', 1.75, 78.7, SRC['bonsai8'])], 'PrismML 白皮书 · MMLU-Redux', group='derived'),
    S('bonsai4-mmlu', 'Ternary-Bonsai-4B', 'Bonsai 4B (三值派生)', '#9775fa',
      [P('Q2_0 0.8GB', 0.8, 69.7, SRC['bonsai8'])], 'PrismML 白皮书 · MMLU-Redux', group='derived'),
    S('bonsai17-mmlu', 'Ternary-Bonsai-1.7B', 'Bonsai 1.7B (三值派生)', '#b197fc',
      [P('Q2_0 0.7GB', 0.7, 52.9, SRC['bonsai8'])], 'PrismML 白皮书 · MMLU-Redux', group='derived'),
    S('q38base-mmlu', 'Qwen3.8-Flash-Next', 'Flash-Next Base', '#1098ad',
      [P('BF16 ~360GB', 360.0, 90.68, SRC['qwenoff'])], 'Qwen 官方 · MMLU-Redux', group='main'),
    S('q27base-mmlu', 'Qwen3.8-27B', '27B Base', '#1c7ed6',
      [P('BF16 53.8GB', 53.8, 87.26, SRC['qwenoff'])], 'Qwen 官方 · MMLU-Redux', dash=True, isBase=True, group='main'),
]

# ---------- 新增：HumanEval —— Bonsai 8B/4B/1.7B ----------
he = metrics['he']
he['series'] += [
    S('bonsai8-he', 'Ternary-Bonsai-8B', 'Bonsai 8B (三值派生)', '#7048e8',
      [P('Q2_0 1.75GB', 1.75, 78.7, SRC['bonsai8'])], 'PrismML 白皮书 · HumanEval+', group='derived'),
    S('bonsai4-he', 'Ternary-Bonsai-4B', 'Bonsai 4B (三值派生)', '#9775fa',
      [P('Q2_0 0.8GB', 0.8, 78.7, SRC['bonsai8'])], 'PrismML 白皮书 · HumanEval+', group='derived'),
    S('bonsai17-he', 'Ternary-Bonsai-1.7B', 'Bonsai 1.7B (三值派生)', '#b197fc',
      [P('Q2_0 0.7GB', 0.7, 51.8, SRC['bonsai8'])], 'PrismML 白皮书 · HumanEval+', group='derived'),
]

# ---------- 新增：IFEval —— Bonsai 8B/4B/1.7B ----------
ifeval = metrics['ifeval']
ifeval['series'] += [
    S('bonsai8-if', 'Ternary-Bonsai-8B', 'Bonsai 8B (三值派生)', '#7048e8',
      [P('Q2_0 1.75GB', 1.75, 72.1, SRC['bonsai8'])], 'PrismML 白皮书 · IFEval', group='derived'),
    S('bonsai4-if', 'Ternary-Bonsai-4B', 'Bonsai 4B (三值派生)', '#9775fa',
      [P('Q2_0 0.8GB', 0.8, 72.1, SRC['bonsai8'])], 'PrismML 白皮书 · IFEval', group='derived'),
    S('bonsai17-if', 'Ternary-Bonsai-1.7B', 'Bonsai 1.7B (三值派生)', '#b197fc',
      [P('Q2_0 0.7GB', 0.7, 70.1, SRC['bonsai8'])], 'PrismML 白皮书 · IFEval', group='derived'),
]

# ---------- 新增：BFCL v3 —— Bonsai 2.5 系列横评（同 harness！） ----------
bfcl = metrics['bfcl']
bfcl['series'] += [
    S('bonsai25-bfcl', 'Ternary-Bonsai-2.5-27B', 'Bonsai 2.5 (三值派生)', '#7048e8',
      [P('PTQ1_0 5.93GB', 5.93, 72.6, SRC['bonsai25'])], 'PrismML 白皮书 · 同 harness', group='derived'),
    S('bonsai2-bfcl', 'Ternary-Bonsai-2-27B', 'Bonsai 2 (三值派生)', '#9775fa',
      [P('Q2_0 5.93GB', 5.93, 70.3, SRC['bonsai25'])], 'PrismML 白皮书 · 同 harness', group='derived'),
    S('q27-bfcl', 'Qwen3.8-27B', 'FP16 原权重', '#1c7ed6',
      [P('FP16 53.8GB', 53.8, 71.2, SRC['bonsai25'])], 'PrismML 白皮书 · 同 harness', dash=True, isBase=True, group='main'),
    S('gsq-bfcl', 'Qwen3.8-27B', 'GSQ-RCO IQ3_XXS', '#845ef7',
      [P('IQ3_XXS 10.1GB', 10.1, 71.6, SRC['bonsai25'])], 'PrismML 白皮书 · 同 harness', group='main'),
    S('ud-bfcl', 'Qwen3.8-27B', 'Unsloth UD-IQ2_XS', '#3b5bdb',
      [P('UD-IQ2_XS 7.6GB', 7.6, 71.5, SRC['bonsai25'])], 'PrismML 白皮书 · 同 harness', group='main'),
]

# ---------- 新增：LiveCodeBench —— Bonsai 2.5 横评 ----------
lcb['series'] += [
    S('bonsai25-lcb', 'Ternary-Bonsai-2.5-27B', 'Bonsai 2.5 (三值派生)', '#7048e8',
      [P('PTQ1_0 5.93GB', 5.93, 83.0, SRC['bonsai25'])], 'PrismML 白皮书 · LiveCodeBench v6', group='derived'),
    S('bonsai8-lcb', 'Ternary-Bonsai-8B', 'Bonsai 8B (三值派生)', '#9775fa',
      [P('Q2_0 1.75GB', 1.75, 74.55, SRC['bonsai25'])], 'PrismML 白皮书 · Coding 2项均值', group='derived'),
]

# ---------- 新增：DeepSWE v1.1 ----------
deepswe = {
    'key': 'deepswe', 'name': 'DeepSWE v1.1', 'unit': '分', 'better': 'high',
    'note': 'DaisyRose/27B 用 mini-swe-agent 8次均值（同 harness）；Bonsai 用 PrismML thinking xhigh（异 harness）。跨协议只比形状。',
    'series': [
        S('q27-ds', 'Qwen3.8-27B', 'BF16 原权重', '#1c7ed6',
          [P('BF16 53.8GB', 53.8, 42.2, SRC['daisy'])], 'RadixArk · mini-swe-agent 8次均值', dash=True, isBase=True),
        S('daisy-ds', 'DaisyRose-27B', 'DaisyRose (RL 派生)', '#e8590c',
          [P('BF16 55.6GB', 55.6, 46.2, SRC['daisy'])], 'RadixArk · mini-swe-agent 8次均值', group='derived'),
        S('bonsai25-ds', 'Ternary-Bonsai-2.5-27B', 'Bonsai 2.5 (三值派生)', '#7048e8',
          [P('PTQ1_0 5.93GB', 5.93, 27.0, SRC['bonsai25'])], 'PrismML 白皮书（异 harness）', group='derived'),
        S('bonsai2-ds', 'Ternary-Bonsai-2-27B', 'Bonsai 2 (三值派生)', '#9775fa',
          [P('Q2_0 5.93GB', 5.93, 0.0, SRC['bonsai25'])], 'PrismML 白皮书（异 harness）', group='derived'),
        S('ink-ds', 'Inkling-2-Mini', '官方 checkpoint', '#0ca678',
          [P('NVFP4 20GB', 20.0, 48.2)], 'Thinking Machines 官方', group='main'),
        S('qwen4-ds', 'Qwen4-35B-A3B', 'BF16 原权重', '#f03e3e',
          [P('BF16 ~112GB', 112.0, 61.8)], 'Qwen 官方', dash=True, isBase=True, group='main'),
    ]
}

# ---------- 新增：MATH-500 —— Bonsai 8B/4B/1.7B + KLX 27B ----------
math = metrics['math']
math['series'] += [
    S('bonsai8-math', 'Ternary-Bonsai-8B', 'Bonsai 8B (三值派生)', '#7048e8',
      [P('Q2_0 1.75GB', 1.75, 76.8, SRC['bonsai8'])], 'PrismML 白皮书 · MATH-500', group='derived'),
    S('bonsai4-math', 'Ternary-Bonsai-4B', 'Bonsai 4B (三值派生)', '#9775fa',
      [P('Q2_0 0.8GB', 0.8, 76.8, SRC['bonsai8'])], 'PrismML 白皮书 · MATH-500', group='derived'),
    S('bonsai17-math', 'Ternary-Bonsai-1.7B', 'Bonsai 1.7B (三值派生)', '#b197fc',
      [P('Q2_0 0.7GB', 0.7, 54.4, SRC['bonsai8'])], 'PrismML 白皮书 · MATH-500', group='derived'),
]

# ---------- 新增：AIME —— Bonsai 2.5 横评 + Flash/Inkling 官方 ----------
aime = metrics['aime']
aime['series'] += [
    S('bonsai25-aime', 'Ternary-Bonsai-2.5-27B', 'Bonsai 2.5 (三值派生)', '#7048e8',
      [P('PTQ1_0 5.93GB', 5.93, 90.10, SRC['bonsai25'])], 'PrismML 白皮书 · AIME26+HMMT26 均值（非单项）', group='derived'),
    S('q38-aime', 'Qwen3.8-Flash-Next', '官方 Instruct', '#1098ad',
      [P('BF16 ~360GB', 360.0, 92.5)], '官方汇编', group='main'),
    S('ink-aime', 'Inkling-2-Mini', '官方', '#0ca678',
      [P('NVFP4 20GB', 20.0, 92.5)], 'llmrun 汇编 AIME24/25', group='main'),
]

# ---------- 新增：MuSR —— Bonsai 8B/4B/1.7B ----------
musr = {
    'key': 'musr', 'name': 'MuSR', 'unit': '分', 'better': 'high',
    'note': 'PrismML 白皮书 Table 7-10，同套件同 harness，含 FP16 基线。',
    'series': [
        S('bonsai8-musr', 'Ternary-Bonsai-8B', 'Bonsai 8B (三值派生)', '#7048e8',
          [P('Q2_0 1.75GB', 1.75, 56.2, SRC['bonsai8'])], 'PrismML 白皮书', group='derived'),
        S('bonsai4-musr', 'Ternary-Bonsai-4B', 'Bonsai 4B (三值派生)', '#9775fa',
          [P('Q2_0 0.8GB', 0.8, 45.1, SRC['bonsai8'])], 'PrismML 白皮书', group='derived'),
        S('bonsai17-musr', 'Ternary-Bonsai-1.7B', 'Bonsai 1.7B (三值派生)', '#b197fc',
          [P('Q2_0 0.7GB', 0.7, 50.8, SRC['bonsai8'])], 'PrismML 白皮书', group='derived'),
    ]
}

new_metrics = [tbench, sweb, deepswe, musr]
# 更新已有 + 追加新的
all_metrics = list(metrics.values()) + new_metrics

# 重新计算 coverage
for m in all_metrics:
    models = sorted({s['model'] for s in m['series']})
    protocols = sorted({s['protocol'] for s in m['series']})
    points = sum(len(s['points']) for s in m['series'])
    m['coverage'] = {'models': models, 'modelCount': len(models), 'seriesCount': len(m['series']),
                     'pointCount': points, 'protocols': protocols, 'protocolCount': len(protocols)}

out = {
    'meta': {
        'title': '四主模型 + 派生模型 + 量化版本 · 每测试一张图',
        'date': '2026-12-06',
        'note': '横轴 = 模型落盘体积(GB, 对数刻度)，纵轴 = 该测试绝对得分。每条线锁定一个发布方/协议；虚线 = 原权重基线。跨协议只比形状与相对位置，不比绝对高度。',
        'groups': {'main': '四主模型 / 官方量化', 'derived': '第三方派生模型'},
        'sources': SRC,
    },
    'metrics': sorted(all_metrics, key=lambda m: (-m['coverage']['modelCount'], -m['coverage']['pointCount']))
}
io.open(os.path.join(ROOT, 'assets', 'model_family', 'data.json'), 'w', encoding='utf-8').write(json.dumps(out, ensure_ascii=False, indent=2))
print('metrics:', len(out['metrics']), 'total points:', sum(m['coverage']['pointCount'] for m in out['metrics']))
for m in out['metrics'][:12]:
    print(f"  {m['key']:10s} {m['name']:22s} models={m['coverage']['modelCount']} pts={m['coverage']['pointCount']} series={m['coverage']['seriesCount']}")

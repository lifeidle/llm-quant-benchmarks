# -*- coding: utf-8 -*-
"""Unsloth 同源四模型量化质量对比数据：全部来自 Unsloth 官方文档逐档表。
只收录有文本表格的模型；27B 逐档表官方仅图片，标注为待补。"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'assets', 'unsloth_compare', 'data.json')

# 全部数字来自 unsloth.ai/docs/models/{qwen4, inkling-2-mini, qwen3.8-next} 逐档表
MODELS = [
    {
        'id': 'qwen4', 'name': 'Qwen4-35B-A3B', 'color': '#e8590c',
        'dynamic': 'UD v3.1', 'sizeNote': 'MoE 35B-A3B，engram 表可外置；此处为下载体积',
        'protocol': 'Mean KLD = 11 个评测集（Wikipedia/chat/code/math/agentic tool use/中/日/法/混合网页/多语chat/32K 长文）；Top-1 = 与 BF16 的 token 一致率；准确率 = GSM8K+MATH-500+CRUXEval-O+MMLU-Pro 汇总（300题×4采样，thinking on）。参照 BF16。',
        'source': 'https://unsloth.ai/docs/models/qwen4',
        'evalSets': 11, 'ref': 'BF16',
        'points': [
            {'q':'UD-IQ1_S','gb':9.8,'top1':80.10,'kld':0.3008,'acc':89.6},
            {'q':'UD-IQ1_M','gb':10.8,'top1':81.99,'kld':0.2458,'acc':93.4},
            {'q':'UD-IQ2_XXS','gb':11.9,'top1':84.00,'kld':0.1935,'acc':93.6},
            {'q':'UD-IQ2_XS','gb':13.0,'top1':85.42,'kld':0.1616,'acc':93.8},
            {'q':'UD-IQ2_S','gb':14.0,'top1':86.80,'kld':0.1312,'acc':94.7},
            {'q':'UD-IQ2_M','gb':15.1,'top1':88.00,'kld':0.1084,'acc':94.3},
            {'q':'UD-Q2_K_XL','gb':16.2,'top1':88.98,'kld':0.0928,'acc':94.8},
            {'q':'UD-IQ3_XXS','gb':17.2,'top1':89.96,'kld':0.0760,'acc':94.8},
            {'q':'UD-IQ3_S','gb':18.3,'top1':90.66,'kld':0.0664,'acc':94.7},
            {'q':'UD-Q3_K_XL','gb':19.4,'top1':91.39,'kld':0.0569,'acc':94.0},
            {'q':'UD-IQ4_XS','gb':20.5,'top1':91.83,'kld':0.0532,'acc':95.2},
            {'q':'UD-IQ4_NL','gb':21.6,'top1':92.34,'kld':0.0474,'acc':95.0},
            {'q':'UD-Q4_K_S','gb':22.7,'top1':92.72,'kld':0.0429,'acc':94.5},
            {'q':'UD-Q4_K_M','gb':23.7,'top1':93.20,'kld':0.0387,'acc':94.4},
            {'q':'UD-Q4_K_XL','gb':24.7,'top1':93.20,'kld':0.0375,'acc':95.0},
            {'q':'UD-Q5_K_S','gb':25.9,'top1':93.78,'kld':0.0319,'acc':95.3},
            {'q':'UD-Q5_K_M','gb':27.0,'top1':94.00,'kld':0.0292,'acc':95.2},
            {'q':'UD-Q5_K_XL','gb':27.8,'top1':94.20,'kld':0.0278,'acc':95.0},
            {'q':'UD-Q6_K','gb':29.2,'top1':94.35,'kld':0.0259,'acc':95.3},
            {'q':'UD-Q6_K_XL','gb':30.5,'top1':94.52,'kld':0.0247,'acc':94.9},
            {'q':'UD-Q8_K_XL','gb':40.5,'top1':95.49,'kld':0.0171,'acc':94.8},
        ],
        'sweet': 'UD-IQ4_XS (20.5GB)'
    },
    {
        'id': 'inkling', 'name': 'Inkling-2-Mini', 'color': '#2f9e44',
        'dynamic': 'UD（参照自家 UD-Q8_K_XL）', 'sizeNote': '26.4B MoE-A3.4B；UD-Q8_K_XL 把 MXFP8 上采样为 BF16 视作满分基准',
        'protocol': 'Mean KLD = 7 个 domain，跨全部量化档使用相同 llama.cpp 设置；Top-1 = same top token（与 UD-Q8_K_XL 一致率）。参照 UD-Q8_K_XL 而非 BF16。',
        'source': 'https://unsloth.ai/docs/models/inkling-2-mini',
        'evalSets': 7, 'ref': 'UD-Q8_K_XL',
        'points': [
            {'q':'UD-IQ1_S','gb':7.76,'top1':89.4,'kld':0.0911},
            {'q':'UD-IQ1_M','gb':8.02,'top1':90.2,'kld':0.0867},
            {'q':'UD-IQ2_XXS','gb':8.49,'top1':90.6,'kld':0.0726},
            {'q':'UD-Q2_K_XL','gb':9.14,'top1':91.6,'kld':0.0595},
            {'q':'UD-IQ3_XXS','gb':11.66,'top1':94.7,'kld':0.0269},
            {'q':'UD-Q3_K_XL','gb':13.63,'top1':96.3,'kld':0.0174},
            {'q':'UD-IQ4_XS','gb':15.73,'top1':97.7,'kld':0.0109},
            {'q':'UD-Q4_K_M','gb':16.61,'top1':97.9,'kld':0.0108},
            {'q':'UD-Q4_K_XL','gb':17.63,'top1':98.0,'kld':0.0107},
        ],
        'sweet': 'UD-Q4_K_XL (17.63GB)'
    },
    {
        'id': 'flash', 'name': 'Qwen3.8-Flash-Next', 'color': '#7048e8',
        'dynamic': 'UD v3.1', 'sizeNote': '125B MoE，PLE/N-gram 层量化下限 4bit（随机访问，重压会损坏），故最小档 72.5GB',
        'protocol': 'Mean KLD / 99.9% KLD / Top-1 恢复率，参照 Q8_0（188.2GB）近满血。V3.1 基准另跑 26.2B tokens（agentic 256K / 通用 128K）。',
        'source': 'https://unsloth.ai/docs/models/qwen3.8-next',
        'evalSets': None, 'ref': 'Q8_0',
        'points': [
            {'q':'UD-IQ1_S','gb':72.5,'top1':77.325,'kld':0.39607},
            {'q':'UD-IQ1_M','gb':74.5,'top1':79.691,'kld':0.31474},
            {'q':'UD-Q2_K_XL','gb':78.9,'top1':82.715,'kld':0.22461},
            {'q':'UD-IQ3_XXS','gb':82.0,'top1':85.414,'kld':0.16512},
            {'q':'UD-Q3_K_XL','gb':90.0,'top1':88.315,'kld':0.10650},
            {'q':'UD-IQ4_XS','gb':93.7,'top1':89.554,'kld':0.08363},
            {'q':'UD-Q4_K_XL','gb':111.3,'top1':92.255,'kld':0.04689},
            {'q':'UD-Q5_K_XL','gb':158.3,'top1':93.680,'kld':0.03042},
            {'q':'UD-Q6_K_XL','gb':169.2,'top1':94.089,'kld':0.02709},
            {'q':'Q8_0','gb':188.2,'top1':94.122,'kld':0.02657},
        ],
        'sweet': 'UD-IQ4_XS (93.7GB)'
    },
]

MISSING = {
    'id': 'q27', 'name': 'Qwen3.8-27B', 'color': '#1c7ed6',
    'reason': 'Unsloth 对 27B 用同款 Dynamic V3.1 与相同 benchmark 方法（官方明说与 Flash-Next / DeepSeek-V4.1-Flash 共用流程），但逐档 KLD/Top-1 表在官方页面是图片，没有可引用的文本数字。',
    'what_exists': '仅零散文本锚点：UD-IQ1_S 6.2GB 保留约 72% top-1；UD-Q2_K_XL 9.83GB top-1 比次优高约 8%；另有 Divergence-300@32 指标（300 留出提示×32 token 贪心）但逐档同为图片。',
    'source': 'https://unsloth.ai/docs/models/qwen3.8'
}

out = {
    'meta': {
        'collected': '2026-12-06',
        'title': 'Unsloth 同源四模型量化质量对比',
        'axis': '横轴 = 下载体积 GB，纵轴 = Top-1 一致率 / Mean KLD / 汇总准确率（可切换）',
        'principle': '全部数据来自 Unsloth 同一发布方的官方逐档表，消除跨发布方口径混算。但三方参照基线不同（BF16 / UD-Q8_K_XL / Q8_0），评测集数不同（11 / 7 / 未公开），故仍只比曲线形状与拐点，不比绝对高度。',
        'caveats': [
            '参照基线不同：Qwen4 参照 BF16；Inkling 参照自家 UD-Q8_K_XL（把 MXFP8 上采样 BF16 视作满分）；Flash-Next 参照 Q8_0（188GB 近满血）。所以 Top-1 与 KLD 绝对值不可跨模型直接比。',
            '评测集数不同：Qwen4 用 11 集、Inkling 用 7 域、Flash-Next 未公开集数。KLD 数值量纲相近但采样不同。',
            'Unsloth 官方自己指出 top-1 只看单 token argmax，不能很好反映推理；更严格的是 Divergence-300@32（300 留出提示×32 token），但该指标逐档数据官方仅图片。',
            '模型架构差异：Qwen4/Inkling 是 MoE 小激活、Flash-Next 是 125B MoE 且 PLE/N-gram 层量化下限 4bit，故体积横跨 8–188GB，建议用对数轴。',
            'Qwen3.8-27B 逐档表官方仅图片，未收录；仅保留零散文本锚点于 missing 字段。'
        ],
        'metrics': [
            {'key':'top1','name':'Top-1 一致率','unit':'%','better':'high','desc':'与各自参照基线的 token 一致率'},
            {'key':'kld','name':'Mean KLD','unit':'KLD','better':'low','desc':'越低越接近原模型（跨模型参照不同）'},
            {'key':'acc','name':'汇总准确率','unit':'%','better':'high','desc':'仅 Qwen4 发布逐档；其余模型无同款'}
        ]
    },
    'models': MODELS,
    'missing': MISSING,
    'sources': {
        'qwen4': 'https://unsloth.ai/docs/models/qwen4',
        'inkling': 'https://unsloth.ai/docs/models/inkling-2-mini',
        'flash': 'https://unsloth.ai/docs/models/qwen3.8-next',
        'v31': 'https://unsloth.ai/docs/basics/dynamic-3.0-ggufs/dynamic-3.1-ggufs',
        'q27': 'https://unsloth.ai/docs/models/qwen3.8'
    }
}

import os
os.makedirs('assets/unsloth_compare', exist_ok=True)
json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('models:', len(MODELS), 'total points:', sum(len(m['points']) for m in MODELS))
for m in MODELS:
    print(' ', m['id'], len(m['points']), 'pts', 'acc' if any('acc' in p for p in m['points']) else 'no-acc')

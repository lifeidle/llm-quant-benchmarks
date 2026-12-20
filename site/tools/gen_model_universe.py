#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成开放模型官方分全景视图（数据内嵌、离线可用、明暗主题）。

与严谨的『官方分 × 逐档保真度』估算图分开：本视图展示各模型官方公布的分数，
按证据等级与口径标注，只作情报参考；仅标注为同名同协议的 Muse 5 项 / Nano 3 项进入估算图。
"""
import json, io, os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
D = json.load(io.open(os.path.join(ROOT, 'assets', 'model_universe', 'data.json'), encoding='utf-8'))
REPO = 'github.com/lifeidle/llm-quant-benchmarks'

TPL = r'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>开放模型官方分全景 · __REPO__</title>
<style>
:root{--bg:#f6f7f9;--card:#fff;--text:#1b1f24;--muted:#606c7b;--border:#e2e7ee;
 --accent:#2563eb;--accent-soft:#eef4ff;--tag:#eef1f5;--grid:#e8ecf1;--shadow:0 1px 2px rgba(16,24,40,.05);
 --g:#2f9e44;--y:#e67700;--b:#adb5bd}
@media(prefers-color-scheme:dark){:root{--bg:#0e1116;--card:#181c23;--text:#e9ecf1;--muted:#98a3b2;
 --border:#2a303a;--accent:#82aaff;--accent-soft:#1b2535;--tag:#232a34;--grid:#2a303a;--shadow:0 1px 2px rgba(0,0,0,.3);
 --g:#51cf66;--y:#fcc419;--b:#6c757d}}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Microsoft YaHei",sans-serif;line-height:1.55;-webkit-font-smoothing:antialiased}
.wrap{max-width:1240px;margin:0 auto;padding:24px 20px 60px}
h1{font-size:24px;margin:0 0 4px;letter-spacing:-.3px}
.sub{color:var(--muted);font-size:13px;margin:0 0 14px}
.card{background:var(--card);border:1px solid var(--border);border-radius:10px;padding:16px 18px;box-shadow:var(--shadow);margin-bottom:14px}
.ctitle{font-size:15px;font-weight:650;margin:0 0 3px}
.csub{color:var(--muted);font-size:12.5px;margin:0 0 12px}
.warn{background:var(--tag);border-left:3px solid var(--accent);border-radius:6px;padding:9px 12px;font-size:12px;color:var(--muted);margin:8px 0 0;line-height:1.65}
.warn b{color:var(--text)}
.ctrl{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin-bottom:12px}
button.ctl{background:var(--card);border:1px solid var(--border);color:var(--text);border-radius:6px;padding:5px 11px;font-size:12px;cursor:pointer}
button.ctl.on{background:var(--accent-soft);border-color:var(--accent);color:var(--accent)}
.scale{display:inline-flex;align-items:center;gap:6px;font-size:11px;color:var(--muted)}
.ramp{width:120px;height:10px;border-radius:5px;background:linear-gradient(90deg,var(--grid),var(--accent));border:1px solid var(--border)}
.tblwrap{overflow:auto;border:1px solid var(--border);border-radius:8px}
table{border-collapse:collapse;font-size:12px;width:100%}
th,td{padding:7px 8px;text-align:center;border-bottom:1px solid var(--border);white-space:nowrap}
th:first-child,td:first-child{text-align:left;position:sticky;left:0;background:var(--card);z-index:2}
th{color:var(--muted);font-weight:600;position:sticky;top:0;background:var(--card);z-index:1}
th:first-child{z-index:3}
td.cell{border-radius:4px;font-variant-numeric:tabular-nums;font-weight:600;min-width:46px}
td.na{color:var(--b)}
.mname{font-weight:600}
.dot{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:6px;vertical-align:middle}
.tag{font-size:10px;padding:1px 6px;border-radius:9px;background:var(--tag);color:var(--muted);margin-left:5px}
.tag.in{background:var(--accent-soft);color:var(--accent)}
.grade-g{color:var(--g)}.grade-y{color:var(--y)}.grade-b{color:var(--b)}
.cards{display:grid;grid-template-columns:repeat(2,1fr);gap:12px}
@media(max-width:820px){.cards{grid-template-columns:1fr}}
.mcard{border:1px solid var(--border);border-radius:9px;padding:13px 15px;background:var(--card)}
.mcard h3{margin:0 0 6px;font-size:14px;display:flex;align-items:center;gap:6px;flex-wrap:wrap}
.mcard .kv{font-size:12px;color:var(--muted);margin:3px 0}
.mcard .kv b{color:var(--text)}
.mcard a{color:var(--accent);text-decoration:none;font-size:11.5px}
.mcard .note{font-size:11.5px;color:var(--muted);margin-top:7px;padding-top:7px;border-top:1px dashed var(--border)}
.scores{display:flex;gap:5px;flex-wrap:wrap;margin-top:8px}
.sc{font-size:11px;background:var(--tag);border-radius:5px;padding:2px 7px;color:var(--text)}
.sc i{font-style:normal;color:var(--muted)}
footer{margin-top:22px;color:var(--muted);font-size:11.5px;border-top:1px solid var(--border);padding-top:11px;display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px}
.hidden{display:none!important}
</style>
</head>
<body>
<div class="wrap">
  <h1>开放模型官方分全景</h1>
  <p class="sub">__COLLECTED__ · 把主要开放模型官方公布的分数放在一张图上，快速看清谁在哪些基准有分、谁高谁低</p>

  <div class="card">
    <p class="ctitle">模型 × 基准 热力矩阵</p>
    <p class="csub">颜色越深 = 该项分数相对同列最强越接近；空白 = 发布方未公布（不编造）。Elo 行不参与着色比较。</p>
    <div class="ctrl">
      <button class="ctl on" id="bNorm">归一化达成率</button>
      <button class="ctl" id="bRaw">原始分</button>
      <button class="ctl" id="bInRepo">只看本仓已有模型</button>
      <span class="scale">低 <span class="ramp"></span> 高</span>
    </div>
    <div class="tblwrap"><table id="matrix"></table></div>
    <p class="warn"><b>⚠ 诚实边界：</b>不同模型分数来自不同发布方、推理档（xhigh/max/high）与 harness，<b>不是同一把尺子</b>。本视图只作情报参考、不引用绝对分横向拍板。例外：Muse 的 tb/ds/fc/brief/auto（5 项）与 Nano 的 tb/fc/auto（3 项）为同名同协议，已以虚线进入「按基准看估算性能」图（保真度取 Unsloth Top-1）。严谨的同口径估算仍以首页 overview 与各单一基准图为准。</p>
  </div>

  <div class="card">
    <p class="ctitle">逐模型详情与来源</p>
    <p class="csub">证据等级：<span class="grade-g">● 一手</span>（官方模型卡/发布方文本表） · <span class="grade-y">● 线索</span>（权威媒体转述） · 空白项=null</p>
    <div class="cards" id="cards"></div>
  </div>

  <footer>
    <span>数据内嵌 · 离线可用 · 明暗主题跟随系统 · 口径与来源见 <code>assets/model_universe/data.json</code></span>
    <span>__REPO__</span>
  </footer>
</div>
<script>
const D = __DATA__;
const $ = id => document.getElementById(id);
const BM = D.meta.benchmarks, MODELS = D.models;
let mode = 'norm', inRepoOnly = false;
const scaleOf = k => (BM.find(b=>b.key===k)||{}).scale || 'pct';

function bgTone(t){
  if(t<=0) return 'transparent';
  const a = 0.10 + 0.55*Math.min(1,t);
  return 'color-mix(in srgb, var(--accent) '+(a*100)+'%, transparent)';
}
function cellText(m,b){
  const v = m.scores[b.key];
  if(v===null||v===undefined) return {t:'—',na:true,raw:null};
  if(b.scale==='elo' && mode==='norm') return {t:String(v),na:false,raw:v,elo:true};
  return {t:String(v),na:false,raw:v};
}
function colMax(b){
  const vals = MODELS.map(m=>m.scores[b.key]).filter(v=>typeof v==='number');
  return vals.length?Math.max(...vals):null;
}
function gradeCls(g){return g==='green'?'grade-g':g==='yellow'?'grade-y':'grade-b';}
function gradeTxt(g){return g==='green'?'一手':g==='yellow'?'线索':'空白';}

function renderMatrix(){
  const list = inRepoOnly ? MODELS.filter(m=>m.inRepo) : MODELS;
  let h='<thead><tr><th>模型</th>';
  BM.forEach(b=>{h+='<th title="'+(b.note||b.name)+'">'+b.name+(b.scale==='elo'?' <span style="font-size:9px">Elo</span>':'')+'</th>';});
  h+='</tr></thead><tbody>';
  list.forEach(m=>{
    h+='<tr><td class="mname"><span class="dot" style="background:'+m.color+'"></span>'+m.name+
       (m.inRepo?'<span class="tag in">本仓</span>':'')+'<span class="tag '+gradeCls(m.grade)+'">'+gradeTxt(m.grade)+'</span></td>';
    BM.forEach(b=>{
      const c=cellText(m,b), mx=colMax(b);
      let style='',cls='cell';
      if(c.na){cls+=' na';}
      else if(!c.elo && mx && mode==='norm'){
        const t = b.scale==='pct' ? c.raw/mx : c.raw/mx;
        style='background:'+bgTone(Math.max(0,Math.min(1,t)));
      } else if(!c.elo && mode==='raw'){
        style='background:'+bgTone(Math.max(0,Math.min(1,c.raw/100)));
      }
      h+='<td class="'+cls+'" style="'+style+'" title="'+b.name+' · '+m.name+'">'+(c.na?'':c.t)+'</td>';
    });
    h+='</tr>';
  });
  h+='</tbody>';
  $('matrix').innerHTML=h;
}
function renderCards(){
  $('cards').innerHTML=MODELS.map(m=>{
    const sc=BM.filter(b=>m.scores[b.key]!=null).map(b=>'<span class="sc"><i>'+b.name.split(' ')[0]+'</i> '+m.scores[b.key]+'</span>').join('');
    return '<div class="mcard"><h3><span class="dot" style="background:'+m.color+'"></span>'+m.name+
      (m.inRepo?'<span class="tag in">本仓已有</span>':'')+'<span class="tag '+gradeCls(m.grade)+'">'+gradeTxt(m.grade)+'</span></h3>'+
      '<div class="kv">推理档：<b>'+m.effort+'</b> · 有逐档保真度：<b>'+(m.hasFidelity?'是':'否')+'</b></div>'+
      '<div class="kv">来源：<a href="'+m.source+'" target="_blank">'+m.source.replace('https://','')+'</a></div>'+
      '<div class="kv" style="margin-top:5px">'+m.sourceNote+'</div>'+
      '<div class="scores">'+sc+'</div>'+
      (m.note?'<div class="note">'+m.note+'</div>':'')+
      '</div>';
  }).join('');
}
$('bNorm').onclick=()=>{mode='norm';$('bNorm').classList.add('on');$('bRaw').classList.remove('on');renderMatrix();};
$('bRaw').onclick=()=>{mode='raw';$('bRaw').classList.add('on');$('bNorm').classList.remove('on');renderMatrix();};
$('bInRepo').onclick=e=>{inRepoOnly=!inRepoOnly;e.target.classList.toggle('on',inRepoOnly);renderMatrix();};
renderMatrix();renderCards();
</script>
</body>
</html>
'''

html = (TPL.replace('__DATA__', json.dumps(D, ensure_ascii=False))
           .replace('__REPO__', REPO)
           .replace('__COLLECTED__', D['meta']['collected']))
out = os.path.join(ROOT, 'open-models.html')
io.open(out, 'w', encoding='utf-8').write(html)
print('written', out, os.path.getsize(out), 'bytes |', len(D['models']), 'models |', len(D['meta']['benchmarks']), 'benchmarks')


# ---- 静态热力矩阵 SVG（中英 × 明暗），供 GitHub 首页直接展示 ----
BM = D['meta']['benchmarks']
MODELS = D['models']
# 只取信息量最大的一组基准做静态图（避免 19 列过宽）
STATIC_KEYS = ['aa_index', 'gpqa', 'ds', 'tb', 'fc', 'auto', 'gdp', 'hle', 'brief']
static_bm = [b for b in BM if b['key'] in STATIC_KEYS]

def col_max(b):
    vals = [m['scores'].get(b['key']) for m in MODELS]
    vals = [v for v in vals if isinstance(v, (int, float))]
    return max(vals) if vals else None

def esc(s):
    return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def matrix_svg(lang, dark):
    bg = '#0d1117' if dark else '#ffffff'
    fg = '#e6edf3' if dark else '#1f2328'
    muted = '#8b949e' if dark else '#656d76'
    grid = '#30363d' if dark else '#e6e8eb'
    accent = '#82aaff' if dark else '#2563eb'
    na = '#484f58' if dark else '#adb5bd'
    W = 1240
    row_h = 34
    head_h = 118
    label_w = 232
    cell_w = (W - label_w - 30) / len(static_bm)
    H = head_h + len(MODELS) * row_h + 58
    title = '开放模型官方分全景 · 模型 × 基准热力矩阵' if lang == 'zh' else 'Open-model official scores · model x benchmark heatmap'
    sub = ('颜色越深=相对同列最强越接近；空白=未公布；跨评测集仅情报参考（仅同名同协议项进入估算图）' if lang == 'zh'
           else 'Darker = closer to column best; blank = not published; cross-protocol except aligned items in estimates')
    h = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{esc(title)}">',
         f'<rect width="{W}" height="{H}" fill="{bg}"/>',
         f'<text x="28" y="38" font-family="system-ui,-apple-system,Segoe UI,sans-serif" font-size="21" font-weight="700" fill="{fg}">{esc(title)}</text>',
         f'<text x="28" y="63" font-family="system-ui,sans-serif" font-size="12.5" fill="{muted}">{esc(sub)}</text>']
    # 图例色带
    h.append(f'<text x="28" y="88" font-family="system-ui,sans-serif" font-size="11" fill="{muted}">{"低" if lang=="zh" else "Low"}</text>')
    for i in range(10):
        a = 0.10 + 0.55 * i / 9
        h.append(f'<rect x="{56+i*13}" y="79" width="13" height="11" fill="{accent}" fill-opacity="{a:.2f}"/>')
    h.append(f'<text x="190" y="88" font-family="system-ui,sans-serif" font-size="11" fill="{muted}">{"高" if lang=="zh" else "High"}</text>')
    # 表头
    hx0 = label_w
    for j, b in enumerate(static_bm):
        cx = hx0 + j * cell_w + cell_w / 2
        nm = b['name'].replace('AA 智能指数 v5.x', 'AA index').replace('Terminal-Bench 4.1', 'TB 4.1')
        h.append(f'<text x="{cx:.1f}" y="{head_h-30}" font-family="system-ui,sans-serif" font-size="11" fill="{muted}" text-anchor="middle">{esc(nm)}</text>')
    h.append(f'<line x1="28" y1="{head_h-18}" x2="{W-28}" y2="{head_h-18}" stroke="{grid}"/>')
    # 行
    for i, m in enumerate(MODELS):
        y = head_h + i * row_h
        h.append(f'<circle cx="40" cy="{y+row_h/2-5:.1f}" r="5" fill="{m["color"]}"/>')
        nm = m['name'] + ('  ★' if m['inRepo'] else '')
        h.append(f'<text x="52" y="{y+row_h/2:.1f}" font-family="system-ui,sans-serif" font-size="12" fill="{fg}">{esc(nm)}</text>')
        for j, b in enumerate(static_bm):
            v = m['scores'].get(b['key'])
            cx = hx0 + j * cell_w
            x = cx + 4
            w = cell_w - 8
            yy = y + 3
            hh = row_h - 8
            if v is None:
                h.append(f'<text x="{cx+cell_w/2:.1f}" y="{y+row_h/2+4:.1f}" font-size="11" fill="{na}" text-anchor="middle">—</text>')
            else:
                mx = col_max(b) or 1
                if b['scale'] == 'elo':
                    a = 0.35
                else:
                    a = 0.10 + 0.55 * min(1, max(0, v / mx))
                h.append(f'<rect x="{x:.1f}" y="{yy:.1f}" width="{w:.1f}" height="{hh}" rx="4" fill="{accent}" fill-opacity="{a:.2f}"/>')
                h.append(f'<text x="{cx+cell_w/2:.1f}" y="{y+row_h/2+4:.1f}" font-size="11" fill="{fg}" text-anchor="middle">{v:g}</text>')
    h.append(f'<text x="28" y="{H-24}" font-family="system-ui,sans-serif" font-size="10.5" fill="{muted}">{"★ = 本仓已有模型；本图跨评测集，仅情报参考" if lang=="zh" else "* = already in repo; cross-protocol, reference only"}</text>')
    h.append(f'<text x="{W-28}" y="{H-10}" font-family="system-ui,sans-serif" font-size="10" fill="{muted}" text-anchor="end">{REPO}</text>')
    h.append('</svg>')
    return '\n'.join(h)

OUtdir = os.path.join(ROOT, 'assets', 'model_universe')
os.makedirs(OUtdir, exist_ok=True)
for lang, suffix in [('zh', ''), ('en', '-en')]:
    for dark, ds in [(False, ''), (True, '-dark')]:
        svg = matrix_svg(lang, dark)
        p = os.path.join(OUtdir, f'matrix{suffix}{ds}.svg')
        io.open(p, 'w', encoding='utf-8').write(svg)
        print('written', p)

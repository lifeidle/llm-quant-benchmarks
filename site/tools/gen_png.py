#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Convert every SVG to a transparent PNG with a repo-address footer.

The SVG's full-canvas background rect is removed before headless Chrome renders
it with --default-background-color=00000000, so the chart itself has a real
alpha channel. A themed translucent footer band carries the repository URL.

Each chart ships a light and a dark variant; README pairs them with
<picture><source media="(prefers-color-scheme: dark)"> so GitHub shows the
right one automatically. The light variant also works standalone on WeChat.

Requirements: Chrome/Edge at a known path, Pillow.
"""
import glob, io, os, re, subprocess, sys, tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
CHROME = None
for p in [
    r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
    r'C:\Program Files\Google\Chrome\Application\chrome.exe',
    r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
    r'C:\Program Files\Microsoft\Edge\Application\msedge.exe',
]:
    if os.path.exists(p):
        CHROME = p
        break
if not CHROME:
    raise SystemExit('Chrome/Edge not found')

try:
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    raise SystemExit('Pillow required')

REPO = 'github.com/lifeidle/llm-quant-benchmarks'
FOOTER_H = 34
FONT_CANDIDATES = [
    r'C:\Windows\Fonts\msyh.ttc',
    r'C:\Windows\Fonts\simhei.ttf',
    r'C:\Windows\Fonts\segoeui.ttf',
    r'C:\Windows\Fonts\arial.ttf',
]
THEMES = {
    'light': {'band': (255, 255, 255, 220), 'line': (216, 222, 228, 220), 'text': (84, 91, 103, 255)},
    'dark': {'band': (13, 17, 23, 220), 'line': (48, 54, 61, 220), 'text': (139, 148, 158, 255)},
}


def font(size):
    for p in FONT_CANDIDATES:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()


def svg_size(path):
    s = io.open(path, encoding='utf-8').read(400)
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s)
    if m:
        return int(float(m.group(1))), int(float(m.group(2)))
    m = re.search(r'width="(\d+)"\s+height="(\d+)"', s)
    if m:
        return int(m.group(1)), int(m.group(2))
    return 1000, 560


BG_RECT = re.compile(
    r'<rect[^>]*\bwidth="\d+"[^>]*\bheight="\d+"[^>]*\bfill="#[0-9a-fA-F]{6}"[^>]*/>'
)
# SVG source charts carry an in-figure repo credit so the SVG itself is traceable.
# Strip it for the PNG render because the themed footer already carries the URL.
SVG_REPO_CREDIT = re.compile(r'<text[^>]*>\s*github\.com/lifeidle/llm-quant-benchmarks[^<]*</text>')


def convert(src, dst):
    w, h = svg_size(src)
    is_dark = '-dark' in os.path.basename(src)
    theme = THEMES['dark' if is_dark else 'light']
    with tempfile.TemporaryDirectory() as td:
        transparent_svg = os.path.join(td, 'chart.svg')
        raw = os.path.join(td, 'raw.png')
        content = io.open(src, encoding='utf-8').read()
        content, n = BG_RECT.subn('', content, count=1)
        if n == 0:
            print('  WARN no background rect stripped:', os.path.basename(src), file=sys.stderr)
        content, k = SVG_REPO_CREDIT.subn('', content)
        if k == 0:
            print('  WARN no in-figure repo credit stripped:', os.path.basename(src), file=sys.stderr)
        io.open(transparent_svg, 'w', encoding='utf-8').write(content)
        url = 'file:///' + transparent_svg.replace(os.sep, '/')
        cmd = [CHROME, '--headless', '--disable-gpu', '--no-sandbox',
               '--hide-scrollbars', '--default-background-color=00000000',
               '--force-device-scale-factor=1',
               f'--screenshot={raw}', f'--window-size={w},{h}', url]
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        im = Image.open(raw).convert('RGBA')
        if im.size != (w, h):
            im = im.resize((w, h), Image.LANCZOS)
        out = Image.new('RGBA', (w, h + FOOTER_H), (0, 0, 0, 0))
        out.alpha_composite(im, (0, 0))
        d = ImageDraw.Draw(out)
        d.rectangle([0, h, w, h + FOOTER_H], fill=theme['band'])
        d.line([(0, h), (w, h)], fill=theme['line'], width=1)
        text = f'{REPO}  ·  Data: SOURCES  ·  Method: METHODS'
        d.text((16, h + 8), text, fill=theme['text'], font=font(13))
        out.save(dst, 'PNG', optimize=True)
    return out.size


files = []
for pat in ['assets/overview/*.svg', 'assets/bench_matrix/*.svg', 'assets/quality/*.svg', 'assets/benchmark_est/*.svg', 'assets/matrix4d/*.svg', 'assets/model_universe/*.svg']:
    files += glob.glob(os.path.join(ROOT, pat))

print('SVG to transparent PNG:', len(files))
for src in sorted(files):
    dst = src[:-4] + '.png'
    try:
        size = convert(src, dst)
        print(' ', os.path.relpath(dst, ROOT), size)
    except Exception as e:
        print(' FAILED', os.path.relpath(src, ROOT), e, file=sys.stderr)
        raise
print('done')

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Convert every SVG to PNG and stamp a repo-address footer.

Uses headless Chrome for faithful rendering (including CJK fonts), then PIL to
append a white footer band containing the repository URL. Output PNGs sit next
to their SVG sources, so README can reference PNG for universal sharing
(WeChat, etc.) while SVG remains available for the site.

Requirements: Chrome at a known path, Pillow.
"""
import glob, io, os, subprocess, sys, tempfile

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
    import re
    m = re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s)
    if m:
        return int(float(m.group(1))), int(float(m.group(2)))
    m = re.search(r'width="(\d+)"\s+height="(\d+)"', s)
    if m:
        return int(m.group(1)), int(m.group(2))
    return 1000, 560


def convert(src, dst):
    w, h = svg_size(src)
    with tempfile.TemporaryDirectory() as td:
        raw = os.path.join(td, 'raw.png')
        url = 'file:///' + src.replace(os.sep, '/')
        cmd = [CHROME, '--headless', '--disable-gpu', '--no-sandbox',
               '--hide-scrollbars', '--force-device-scale-factor=1',
               f'--screenshot={raw}', f'--window-size={w},{h}', url]
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        im = Image.open(raw).convert('RGB')
        if im.size != (w, h):
            im = im.resize((w, h), Image.LANCZOS)
        out = Image.new('RGB', (w, h + FOOTER_H), '#ffffff')
        out.paste(im, (0, 0))
        d = ImageDraw.Draw(out)
        d.line([(0, h), (w, h)], fill='#d8dee4', width=1)
        f = font(13)
        text = f'{REPO}  ·  Data: SOURCES  ·  Method: METHODS'
        d.text((16, h + 8), text, fill='#656d76', font=f)
        out.save(dst, 'PNG', optimize=True)
    return out.size


files = []
for pat in ['assets/bench_matrix/*.svg', 'assets/quality/*.svg', 'assets/benchmark_est/*.svg']:
    files += glob.glob(os.path.join(ROOT, pat))

print('SVG to PNG:', len(files))
for src in sorted(files):
    dst = src[:-4] + '.png'
    try:
        size = convert(src, dst)
        print(' ', os.path.relpath(dst, ROOT), size)
    except Exception as e:
        print(' FAILED', os.path.relpath(src, ROOT), e, file=sys.stderr)
        raise
print('done')

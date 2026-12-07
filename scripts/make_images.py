"""Redraw text-bearing images (part pages, title page, charts) in Chinese.

Usage: python3 -I make_images.py --config config/book1.json --src <unpacked-epub> --out <work>/images_zh

Each job in config "images.jobs" opens one image from the EPUB, paints
rectangles over the English text with the background colour, then draws
Chinese lines. Coordinates are pixels of the original image; a negative x
counts from the right edge. "boxes" finds the text inside a framed box
(rows r0..r1, cols c0..c1), erases just the text and centres new text there.
Find coordinates by looking at the image, or print dark-pixel rows with numpy.
Fonts: Noto Serif CJK (fonts-noto-cjk); TTC face index 2 = Simplified Chinese.
"""
import argparse
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import find_opf, load_json, read_opf  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('--config', required=True)
ap.add_argument('--src', required=True)
ap.add_argument('--out', required=True)
args = ap.parse_args()
cfg = load_json(args.config)['images']
fcfg = cfg.get('font', {})
FDIR = fcfg.get('dir', '/usr/share/fonts/opentype/noto/')
FPAT = fcfg.get('pattern', 'NotoSerifCJK-{weight}.ttc')
FIDX = fcfg.get('index', 2)
opf = find_opf(args.src)
_, items, _ = read_opf(opf)
by_base = {os.path.basename(it['href']): os.path.join(os.path.dirname(opf), it['href']) for it in items.values()}
os.makedirs(args.out, exist_ok=True)


def font(weight, size):
    return ImageFont.truetype(os.path.join(FDIR, FPAT.format(weight=weight)), size, index=FIDX)


def draw_spaced(d, cx, y, text, fnt, spacing, fill):
    widths = [d.textlength(ch, font=fnt) for ch in text]
    x = cx - (sum(widths) + spacing * (len(text) - 1)) / 2
    for ch, w in zip(text, widths):
        d.text((x, y), ch, font=fnt, fill=fill)
        x += w + spacing


def dominant(im):
    a = np.array(im)
    h, w, _ = a.shape
    patch = a[h // 2 - 200:h // 2 + 200, w // 2 - 300:w // 2 + 300].reshape(-1, 3)
    vals, counts = np.unique(patch, axis=0, return_counts=True)
    return tuple(int(v) for v in vals[counts.argmax()])


for job in cfg['jobs']:
    im = Image.open(by_base[job['file']]).convert('RGB')
    W = im.width
    bg = dominant(im) if job.get('fill', 'auto') == 'auto' else tuple(job['fill'])
    d = ImageDraw.Draw(im)
    for x0, y0, x1, y1 in job.get('erase', []):
        d.rectangle([W + x0 if x0 < 0 else x0, y0, W + x1 if x1 < 0 else x1, y1], fill=bg)
    for t in job.get('texts', []):
        draw_spaced(d, W / 2, t['y'], t['text'], font(t.get('weight', 'Regular'), t['size']),
                    t.get('spacing', 0), tuple(t.get('color', [17, 17, 17])))
    gray = np.array(im.convert('L'))
    for b in job.get('boxes', []):
        r0, r1 = b['rows']
        c0, c1 = b.get('cols', [260, W - 260])
        sub = gray[r0:r1 + 1, c0:c1] < 150
        cnt = sub.sum(axis=1)
        rows = np.where((cnt > 0) & (cnt < b.get('max_fill', 0.92) * sub.shape[1]))[0]
        runs = []
        for r in rows:
            if runs and r - runs[-1][-1] <= 2:
                runs[-1].append(r)
            else:
                runs.append([r])
        run = max(runs, key=len)
        t0, t1 = r0 + run[0], r0 + run[-1]
        cols = np.where(sub[run[0]:run[-1] + 1].any(axis=0))[0]
        d.rectangle([c0 + cols.min() - 4, t0 - 2, c0 + cols.max() + 4, t1 + 2], fill=bg)
        f = font(b.get('weight', 'Bold'), b['size'])
        asc, desc = f.getmetrics()
        draw_spaced(d, W / 2, (t0 + t1) / 2 - (asc + desc) / 2 - 2, b['text'], f,
                    b.get('spacing', 26), tuple(b.get('color', [10, 10, 10])))
    im.save(os.path.join(args.out, job['file']), quality=92)
    print('wrote', job['file'])

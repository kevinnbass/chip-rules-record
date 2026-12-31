#!/usr/bin/env python3
"""Draws CARD__v3.png again from tables/the_report_words.tsv and compares it with the one in this folder, point by point.

    python3 -IB build/draw_card__v3.py OUT.png

build/card_settings__v3.json has the words of the card; every number of a bar comes from the table."""
import csv, json, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
if len(sys.argv) != 2 or sys.argv[1].startswith('-'): sys.exit(__doc__)
O = Path(__file__).resolve().parent.parent; C = json.loads((O / 'build/card_settings__v3.json').read_text(encoding='utf-8'))
T = {r['word']: int(r['times']) for r in csv.DictReader(open(O / 'tables' / C['table'], encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820
def font(name, size, *axes): f = ImageFont.truetype(str(O / 'build/fonts' / name), size); f.set_variation_by_axes(list(axes)); return f
def inter(size, weight=400): return font('inter.woff2', size, min(32, max(14, size)), weight)
def serif(size, weight=650): return font('newsreader.woff2', size, weight, 72)
def wrap(text, f, width):
    out, cur = [], ''
    for w in text.split():
        t = (cur + ' ' + w).strip()
        if f.getlength(t) <= width: cur = t
        else: out.append(cur); cur = w
    out.append(cur); return out if max(f.getlength(l) for l in out) <= width else None
def lines(text, f, width):
    """as few lines as fit, and those as even as they get"""
    L = wrap(text, f, width); lo, hi = width * .5, width
    if len(L) > 1:
        for _ in range(10):
            mid = (lo + hi) / 2; q = wrap(text, f, mid)
            if q and len(q) <= len(L): hi = mid; L = q
            else: lo = mid
    return L
im = Image.new('RGB', (W, 9000), PAPER); d = ImageDraw.Draw(im); y = 78
def text(t, f, fill, lh):
    global y
    for l in lines(t, f, CW): d.text((M, y), l, font=f, fill=fill); y += round(f.size * lh)
def rule():
    global y
    d.rectangle([M, y, W - M, y + 3], fill=LINE); y += 4
text(C['top'], serif(104), INK, 1.08); y += 16; text(C['below'], inter(50), INK2, 1.3); y += 24; rule(); y += 28
fv = inter(58, 700); V = [T[r['word']] for r in C['rows']]; shown = [f'{v} times' for v in V]; room = max(fv.getlength(s) for s in shown) + 30
for r, v, s in zip(C['rows'], V, shown):
    text(r['label'], inter(54, 600 if r['red'] else 500), ACCT if r['red'] else INK, 1.25); w = max(4, (CW - room) * v / max(V)); y += 4
    d.rectangle([M, y, M + w, y + 74], fill=ACC if r['red'] else INK2); d.text((M + w + 22, y + 37), s, font=fv, fill=INK, anchor='lm'); y += 108
rule(); y += 22; text(C['foot'], inter(48), MUTED, 1.32)
im = im.crop((0, 0, W, y + 66)); im.save(sys.argv[1]); old = Image.open(O / 'CARD__v3.png').convert('RGB')
same = im.size == old.size and ImageChops.difference(im, old).getbbox() is None
print('card: PASS' if same else 'card: DIFFERENT'); sys.exit(0 if same else 1)

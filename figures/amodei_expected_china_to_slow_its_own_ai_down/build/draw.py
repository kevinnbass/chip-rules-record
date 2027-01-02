#!/usr/bin/env python3
"""Draws CARD.png from sources/quotations.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a'
W, L, R = 3000, 150, 2850
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h=4600): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40, ('runs out', txt, b)
    def title(s, y, lines, z):
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.03)
        return y
    def quote(s, y, text, mark, size, x0, x1):
        a = text.index(mark) if mark else 0; b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.25)
        return y
    def rule(s, y): s.d.rectangle([L, y, R, y + 3], fill=LINE)
    def foot(s, y, lines, name):
        s.rule(y); y += 32
        for l in lines: s.t(L, y, l, 62, MUTE); y += 80
        i = s.i.crop((0, 0, W, y + 30)); print(name, i.size); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True)

if __name__ == '__main__':
    c = Card()
    y = c.title(120, ["Anthropic's CEO expected China", "to slow itself down"], 190)
    y += 70
    top = y; x0, x1 = L + 90, R - 90
    y += 80
    c.t(x0, y, 'Dario Amodei', 84, INK, 700); n = c.d.textlength('Dario Amodei', font=font('i', 84, 700))
    c.t(x0 + n + 36, y + 10, '@DarioAmodei', 72, MUTE)
    y += 112
    c.t(x0, y, 'X, December 6, 2026', 64, MUTE)
    y += 150
    y = c.quote(y, words(2), '', 92, x0, x1)
    y += 40
    y = c.quote(y, words(1), words(1), 158, x0, x1)
    y += 60
    c.d.rounded_rectangle([L, top, R, y], 50, outline=LINE, width=6)
    y += 60
    for l in ['Two sentences out of a longer post, set in our type. The yellow is ours.', 'CCP: the Chinese Communist Party. Source: x.com/DarioAmodei/status/2129780817027379486']:
        c.t(L, y, l, 56, MUTE); y += 82
    c.i.crop((0, 0, W, y + 70)).save(os.path.join(ROOT, 'CARD.png'))

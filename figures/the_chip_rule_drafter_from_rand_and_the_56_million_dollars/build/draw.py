#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, YEARS, RAND, CSET, IFP, pick, total, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a'
W, L, R, M = 3000, 135, 2865, 1560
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
def card1():
    c = Card(); y = c.title(75, ['A think tank lent Biden a', 'man to draft chip limits'], 250) + 70; top = y; e = []
    for x, x1, who, job, n, text, mark in (
        (L, M - 90, 'The man from RAND', 'Commerce Department, 2024 to 2025', 1, 'designing export controls on advanced AI chips', 'designing export controls on advanced AI chips'),
        (M, R, 'Saif Khan', "Biden's White House, 2021 to 2023", 3, 'designed the technical and regulatory architecture of export controls on advanced AI chips', 'designed')):
        assert text in words(n)
        c.t(x + 60, y, who, 104, INK, 700); c.t(x + 60, y + 132, job, 68, INK2)
        e.append(c.quote(y + 250, '"' + text + '"', ('"' + text + '"') if n == 1 else '"designed the technical and regulatory architecture', 104, x + 60, x1))
    y = max(e) - 10
    for x in (L, M): c.d.rectangle([x, top + 10, x + 16, y], fill=ACC)
    y += 55; c.t(L, y, 'Both are founders of the same center in Washington.', 96, INK, 650); y += 165
    c.rule(y); y += 50
    c.t(L, y, "Dustin Moskovitz's group awarded the think tank, RAND:", 94, INK, 650); y += 130
    y1, y0, step = y + 110, y + 900, 462; most = max(total(RAND, v) for v in YEARS); H = lambda v: v * (y0 - y1) / most
    for i, v in enumerate(YEARS):
        x, n = L + 30 + i * step, total(RAND, v)
        c.d.rectangle([x, y0 - H(n), x + 340, y0], fill=ACC)
        c.t(x + 170, y0 - H(n) - 24, f'{n / 1e6:.1f}' if n >= 1e6 else f'{n / 1e6:.2f}' if n else '0', 88, INK, 650, 'ms'); c.t(x + 170, y0 + 32, v, 86, INK2, 500, 'ma')
    c.d.rectangle([L, y0, R, y0 + 4], fill=INK2)
    c.t(L, y1 + 180, f'${total() / 1e6:.0f} million', 226, ACCT, 750, 'ls')
    c.t(L, y1 + 300, 'for work on advanced AI', 88, INK2)
    c.t(L, y1 + 455, 'Moskovitz was an early', 88, INK, 600); c.t(L, y1 + 560, 'investor in Anthropic', 88, INK, 600)
    c.foot(y0 + 170, ["Most of RAND's money is the government's. Columns: millions of dollars as awarded, by year.", "Sources: the center's own page (Center for Technology & Statecraft); The New York Times,", 'December 17, 2026; Coefficient Giving (once Open Philanthropy), grants, December 23, 2026.'], 'CARD.png')
def card2():
    c = Card(); y = c.title(75, ["One billionaire's group funded", "three think tanks around", "Biden's chip limits"], 236) + 45
    c.t(L, y, "Dustin Moskovitz was also an early investor in Anthropic.", 84, INK2); y += 190
    for g, a, b in ((CSET, 'CSET at Georgetown', "Saif Khan, who designed Biden's AI chip limits, was a fellow here"), (RAND, 'RAND', 'The man hired to draft more of them was on its staff'), (IFP, 'Institute for Progress', 'Sponsors the center that both men helped to start')):
        n = total(g, ai=False); c.t(L, y, a, 112, INK, 700); c.t(L, y + 142, b, 78, INK2); y += 265
        w = 1750 * n / total(CSET, ai=False); c.d.rectangle([L, y, L + w, y + 260], fill=ACC); c.t(L + w + 45, y + 130, f'${n / 1e6:.0f} million', 156, ACCT, 750, 'lm'); y += 400
    c.foot(y - 30, ['All awards on the list, for all purposes, 2019 to 2026, as awarded, not adjusted for prices.', "Most of RAND's money is the government's.", "Sources: Coefficient Giving (once Open Philanthropy), list of grants, December 23, 2026;", "the center's own page (Center for Technology & Statecraft); The New York Times, Dec. 17, 2026."], 'CARD_2.png')
if __name__ == '__main__': card1(); card2()

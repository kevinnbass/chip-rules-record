#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from tables/ (Python 3 and Pillow). Every dot is one comment, every number comes out of build/count.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, table, count, OPEN, RULE
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, RUST, MARK, SOFT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b9532f', '#f6d9a8', '#c9c3b5'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h; s.b = []
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b)
        assert not any(b[2] > o[0] and b[0] < o[2] and b[3] > o[1] and b[1] < o[3] for o in s.b), ('two words on one spot', txt); s.b.append(b); s.d.text((x, y), txt, font=f, fill=col, anchor=a); return b
    def dot(s, x, y, r, col):
        q = 4; n = int(2 * r * q); m = Image.new('L', (n, n), 0); ImageDraw.Draw(m).ellipse([0, 0, n - 1, n - 1], fill=255); m = m.resize((n // q, n // q), Image.Resampling.LANCZOS); s.i.paste(Image.new('RGB', m.size, col), (round(x - r), round(y - r)), m)
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.1)
        y += 30
        for l in sub: s.t(L, y, l, 90, INK2); y += 115
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
N = count(table('one_row_a_comment.tsv'))
def card1():
    allp, free, rule, _, _ = N['people: all, open, rule, wait, no clear side']; rest = N['people on neither side']; assert free + rest + rule == allp
    c = Card(3750); y = c.head('Comments to the Commerce Department, 2024', [f'{free} of {allp} comments told Washington:', 'Leave AI models open'], ['One dot is one comment from a person, on powerful AI models', 'that anybody can download.'])
    rows = 11; gap = 95; cols = [-(-n // rows) for n in (free, rest, rule)]; p = (R - L - 2 * gap) / sum(cols); r = p * .41
    y += 55; top = y + 330; x = L; edge = []
    for n, k, col in ((free, cols[0], RUST), (rest, cols[1], SOFT), (rule, cols[2], INK)):
        for i in range(n): c.dot(x + (i // rows + .5) * p, top + (i % rows + .5) * p, r, col)
        edge.append((x, x + k * p)); x += k * p + gap
    c.t(L, top - 45, str(free), 300, INK, 700, 'ls'); c.t(L + 610, top - 50, 'leave them open', 130, INK, 600, 'ls'); c.t(R, top - 45, str(rule), 300, INK, 700, 'rs'); c.t(edge[2][0] - 180, top - 50, 'a binding rule', 104, INK, 600, 'rs')
    y = top + rows * p + 40; c.t(edge[1][0], y, f'{rest} on neither side', 104, INK2, 600); y += 250
    q = ['“AI needs to be free and open source,', 'not some prisoner in a corporate jail.”']; f = font('n', 142, 500)
    for l in q:
        w = c.d.textlength(l, font=f); c.d.rectangle([L - 14, y + 22, L + w + 14, y + 158], fill=MARK); c.t(L, y, l, 142, INK, 500, k='n'); y += 178
    assert any(r['number'] == 'N0299' and r['answer'] == OPEN and r['sender'] == 'person' for r in table('one_row_a_comment.tsv')); c.t(L, y + 22, 'One of the 165, comment 0299', 84, INK2); c.foot(y + 180, ['People who chose to write in, not a poll. Second copies left out.', 'Source: docket NTIA-2023-0009 on regulations.gov; our count.']); c.save('CARD.png')
def card2():
    G = table('the_40_groups.tsv'); rule = [g for g in G if g['answer'] == RULE]; rest = [g for g in G if g['answer'] != RULE]; paid = [g for g in rest if g['donor_had_funded'] == 'yes']
    words = {3: 'three', 8: 'Eight'}; k = sum(g['donor_had_funded'] == 'yes' for g in rule); assert (len(G), len(rule), k, len(paid)) == (40, 8, 3, 6) and sum(g['answer'] == 'leave them open' for g in paid) == 2
    c = Card(3750); y = c.head('Comments to the Commerce Department, 2024', [f'{words[len(rule)]} groups asked for a rule.', f'One donor had funded {words[k]}.'], ['One dot is one of 40 groups and research centers that wrote in', 'on powerful AI models that anybody can download.'])
    col = lambda g: RUST if g['donor_had_funded'] == 'yes' else SOFT; y += 40
    c.dot(L + 45, y + 55, 45, RUST); c.t(L + 125, y + 55, 'Open Philanthropy had funded it', 96, INK, 700, 'lm'); c.dot(1900, y + 55, 45, SOFT); c.t(1980, y + 55, 'It had not', 96, INK2, 600, 'lm'); y += 190
    c.t(L, y, '8 asked for a binding rule on release, or to consider one', 96, INK, 700); y += 160
    for g in rule: p = g['donor_had_funded'] == 'yes'; c.dot(L + 55, y + 62, 55, col(g)); c.t(L + 160, y + 62, g['group'], 104, INK if p else INK2, 700 if p else 400, 'lm'); y += 138
    y += 65; c.t(L, y, '32 did not', 96, INK, 700); y += 155; s = (R - L) / 16
    for i, g in enumerate(rest_sorted(rest)): c.dot(L + 55 + (i % 16) * s, y + 55 + (i // 16) * 140, 55, col(g))
    y += 2 * 140 + 50; c.foot(y, ['Of the other six it had funded, two said to leave the models open.', 'Sources: docket NTIA-2023-0009; the donor’s lists of awards; our count.']); c.save('CARD_2.png')
def rest_sorted(r): return sorted(r, key=lambda g: g['donor_had_funded'] != 'yes')
card1(); card2()

"""Draws CARD.png and three previews: twelve words counted in the debate, and the deal of 2025."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 5200, 100, 3500
PAPER, INK, SEC, MUTE, RULE, RUST, GREEN, SAND, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#b23a14', '#2f6b4a', '#e9b79f', '#ffe27a'

def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def need(ok, what):
    if not ok:
        raise ValueError(what)


@lru_cache(None)
def font(s, w=550, serif=False):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2')), s)
    f.set_variation_by_axes([w, 48] if serif else [26, w])
    return f


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)

    def t(x, y, s, size=54, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        need(size >= 40, 'too small: '+s)
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    def para(x, y, s, size, width, w=450, c=INK, lh=1.28, serif=True, mark=''):
        """words in lines no wider than width; the words of mark stand on yellow"""
        words, f, line, lines = s.split(), font(size, w, serif), [], []
        a = b = -1
        if mark:
            m = mark.split()
            hits = [i for i in range(len(words)) if words[i:i+len(m)] == m]
            need(len(hits) == 1, 'mark: '+mark)
            a, b = hits[0], hits[0]+len(m)
        for i, z in enumerate(words):
            if line and d.textlength(' '.join(words[line[0]:i+1]), font=f) > width:
                lines.append(line)
                line = []
            line.append(i)
        for line in lines+[line]:
            on = [i for i in line if a <= i < b]
            if on:
                x1 = x+d.textlength(' '.join(words[line[0]:on[0]])+(' ' if on[0] > line[0] else ''), font=f)
                x2 = x+d.textlength(' '.join(words[line[0]:on[-1]+1]), font=f)
                d.rectangle((x1-8, y-size*.86, x2+8, y+size*.28), fill=MARK)
            d.text((x, y), ' '.join(words[i] for i in line), fill=c, font=f, anchor='ls')
            y += size*lh
        return y

    WO, S, VO = [table(n) for n in ('words_in_the_debate', 'the_sentences', 'the_vote')]
    R = [(r['what'], int(r['times'])) for r in WO if r['on the card'] == 'yes']
    q = {r['key']: r['its words'] for r in S}
    yes, no, gone = [sum(int(r[c]) for r in VO) for c in ('yes', 'no', 'did not vote')]
    need(len(R) == 12 and [n for _, n in R] == sorted((n for _, n in R), reverse=True) and [n for n, v in R if v == 0] == ['rural', 'farmers', 'soybeans'], 'the twelve')
    need((yes, no, gone) == (331, 0, 101), 'the vote')

    need('hurts the Farmers' in q['trump'], 'the first line')
    t(L, 226, 'Trump: the chip bill hurts farmers.', 188, 600, serif=True, width=RR-L)
    t(L, 432, 'The House debate hadn’t mentioned them', 188, 600, RUST, serif=True, width=RR-L)
    t(L, 552, 'Words in the printed House debate of December 21, 2026, six days before he wrote it.', 80, 540, SEC, width=RR-L)
    t(L, 656, f'The bill passed {yes} to {no}.', 80, 540, SEC)
    y = 716
    d.line((L, y, RR, y), fill=INK, width=4)

    # 1: the words
    x0 = 1180
    k = (RR-x0-190)/R[0][1]
    y += 128
    t(L, y, '1', 104, 780)
    t(L+110, y, 'China 72 times. Farmers zero', 104, 780)
    y += 160
    for n, v in R:
        zero = v == 0
        if n == 'rural':
            d.line((L, y-84, RR, y-84), fill=RULE, width=4)
            y += 78
        t(L, y, n[0].upper()+n[1:], 128 if zero else 104, 780 if zero else 600, RUST if zero else INK, width=x0-L-40)
        if zero:
            t(x0, y+30, '0', 226, 640, RUST, serif=True)
        else:
            d.rectangle((x0, y-80, x0+round(v*k), y+16), fill=INK if n == 'China' else SAND)
            t(x0+round(v*k)+30, y+4, str(v), 104, 720)
        y += 206 if zero else 152
    y -= 96
    d.line((L, y, RR, y), fill=INK, width=4)

    # 2: the deal
    need('at least 25 MMT of U.S. soybeans in each of 2026, 2027, and 2028' in q['soydeal'] and q['ruledeal'].startswith('The United States will suspend for one year'), 'the deal')
    y += 128
    t(L, y, '2', 104, 780)
    t(L+110, y, 'Why soybeans? They were in a deal with an export rule', 104, 780, width=RR-L-110)
    y += 88
    t(L, y, 'The deal with China, White House, November 1, 2025', 66, 500, SEC, width=RR-L)
    for who, s, m in (('China', 'buys at least 25 million tons of American soybeans a year, 2026 to 2028.', '25 million tons of American soybeans'),
                      ('America', 'puts an export rule on hold for a year. That rule isn’t part of the chip bill.', 'an export rule on hold')):
        y += 146
        t(L, y, who, 92, 780)
        y = para(L+470, y, s, 84, RR-L-470, 540, lh=1.0, serif=False, mark=m)-84
    y += 84
    d.line((L, y, RR, y), fill=INK, width=4)
    y += 22
    need('376–43 victory in the House on Dec. 11' in q['farmbill'] and '700,000 metric tons' in q['bought'], 'the foot')
    for s, col, n in ((f'The same House passed a farm bill 376 to 43 on December 11. China bought more than 700,000 tons of American soybeans after the vote on the chip bill, traders said on December 29. China also threatened countermeasures and named no farm goods. This counts words in one debate. {gone} members didn’t vote.', INK, 70),
                      ('Sources, all linked on the page: Congressional Record; House roll call 382; Fox Business; White House; 1010 WCSI; Reuters; Xinhua.', SEC, 54)):
        y = para(L, y+n*1.14, s, n, RR-L, 540 if col == INK else 480, col, lh=1.28, serif=False)-n*1.28+30
    return im.crop((0, 0, W, int(y+50)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)

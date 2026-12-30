"""Draws CARD.png and two previews: a blind woman's words, what the judge wrote, and the paragraph that refuses the exception."""
import csv
import datetime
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

    Y, J, Q, F, A, S = [table(n) for n in ('yvon_boerman', 'what_the_judge_wrote', 'paragraph_4_47', 'five_dates', 'what_speaks_against', 'said_about_the_ruling')]
    need((len(Y), len(J), len(Q), len(F), len(A), len(S)) == (10, 10, 2, 5, 12, 5), 'rows')
    en = 'translated from Dutch'

    t(L, 232, 'Her glasses tell her what’s there.', 236, 600, serif=True, width=RR-L)
    t(L, 462, 'The sales ban made no exception.', 236, 600, RUST, serif=True, width=RR-L)
    t(L, 592, 'On Dec. 24, 2026 a Dutch court ordered Meta to stop selling its camera glasses with an AI voice.', 76, 520, SEC, width=RR-L)
    d.line((L, 650, RR, 650), fill=INK, width=4)

    # left: Boerman
    lw, X2 = 1480, 1740
    y = para(L, 850, '“'+Y[0][en]+'.”', 176, lw, 600, RUST, lh=1.06)
    y -= 30
    t(L, y, 'Yvon Boerman', 112, 780)
    y = para(L, y+128, 'blind since 2020. The ruling lets owners keep their glasses.', 104, 1560, 640, INK, lh=1.17, serif=False)
    y = para(L, y+96, '“'+Y[2][en]+'.”', 128, lw, 600, GREEN, lh=1.1)
    t(L, y-36, 'Both said in a newspaper of Dec. 28, 2026', 62, 520, SEC, width=lw)
    left = y+10

    # right: the judge
    t(X2, 790, 'What the judge wrote', 112, 780, width=RR-X2)
    say = [(J[1], 'On the women who were filmed', 'hundreds of women were secretly filmed', 'Shared in a group of more than 30,000', INK),
           (J[5], 'Why Meta got the ban', 'to a significant degree the result of its own choices', 'A camera hard to see, a light not shown to warn', INK),
           (J[6], 'On blind people', 'a weighty legitimate interest', 'It can justify filming others', GREEN),
           (J[8], 'On an exception for them', 'too great a risk of disputes over enforcement', 'So no exception, for now', RUST)]
    z = 838
    for r, head, words, line, col in say:
        need(words in r[en], words)
        d.line((X2, z, RR, z), fill=RULE, width=4)
        t(X2, z+92, head, 74, 780, col)
        z2 = para(X2, z+186, '“'+words+'”', 92, RR-X2, 560, INK, lh=1.07)
        t(X2, z2-14, line, 72, 480, SEC, width=RR-X2)
        z = z2+32
    y = int(max(left, z)+16)

    # the paragraph itself
    d.line((L, y, RR, y), fill=INK, width=4)
    t(L, y+112, 'The paragraph that refuses the exception', 104, 780, width=RR-L)
    y += 152
    with Image.open(ROOT/'build/crops/paragraph_4_47.png') as c:
        im.paste(c.convert('RGB'), (L, y))
        d.rectangle((L, y, L+c.width, y+c.height), outline=RULE, width=3)
        y += c.height
    s = Q[0][en]
    s = s[s.index('But a ban on'):]
    t(L, y+92, 'Excerpt in English, my translation', 66, 620, SEC)
    y = para(L, y+190, '“'+s+'”', 94, RR-L, 520, lh=1.14, mark='for now not considered workable.')
    y = int(y-30)
    d.line((L, y, RR, y), fill=INK, width=4)
    for s, col, n in (('The ruling is provisional, and Meta says that it will appeal. The ban covers Meta’s glasses, also under the names Ray-Ban and Oakley. Other makers aren’t covered.', INK, 74),
                      ('Meta didn’t show that it aims at blind people. The exception in the claim was for glasses on medical advice that can’t record.', SEC, 59),
                      ('Sources: ruling ECLI:NL:RBAMS:2026:12601 and the court’s statement; de Gelderlander, opening lines; 1Achterhoek. My translations.', MUTE, 48)):
        y = para(L, y+n*1.3, s, n, RR-L, 620 if col == INK else 470, col, lh=1.2, serif=False)-n*1.2+16
    return im.crop((0, 0, W, int(y+50)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)

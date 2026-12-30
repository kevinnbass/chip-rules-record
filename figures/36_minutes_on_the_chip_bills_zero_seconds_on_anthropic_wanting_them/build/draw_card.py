"""Draws CARD.png and three previews: six shows, their minutes on the chip bills, and six zeros."""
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

    S = table('the_six_shows')
    Q = {r['key']: r['the words'] for r in table('the_sentences')}
    total = sum(int(r['seconds on the bill']) for r in S)
    need(round(total/60) == 36 and all(r['seconds on Anthropic or OpenAI wanting it'] == '0' for r in S), 'the count')
    t(L, 210, '36 minutes on the chip bills.', 212, 600, serif=True, width=RR-L)
    t(L, 424, 'Zero seconds on Anthropic wanting them.', 212, 600, RUST, serif=True, width=RR-L)
    t(L, 566, '39 broadcasts of six evening news shows, weeknights, December 21 to 29, 2026', 82, 560, SEC, width=RR-L)
    t(L, 676, 'The chip bills are new limits on selling America’s AI chips abroad. Congress passed them on December 21.', 72, 480, SEC, width=RR-L)
    d.line((L, 730, RR, 730), fill=INK, width=4)

    X0, X1, XZ = 810, 1990, 3060
    y = 838
    t(X0, y, 'Minutes on the chip bills', 80, 700, INK)
    t(XZ, y, 'Told viewers that Anthropic', 76, 700, RUST, a='m', width=880)
    t(XZ, y+88, 'or OpenAI wanted them', 76, 700, RUST, a='m', width=880)
    y += 130
    top = max(int(r['seconds on the bill']) for r in S)
    step = 266
    for r in S:
        net, show = r['show'].split(': ')
        v = int(r['seconds on the bill'])
        d.line((L, y, RR, y), fill=RULE, width=4)
        t(L, y+126, net.replace(' News', ''), 118, 780, INK)
        t(L, y+212, show, 68, 480, SEC, width=X0-L-30)
        w = round((X1-X0)*v/top)
        d.rectangle((X0, y+60, X0+w, y+206), fill=INK)
        t(X0+w+30, y+168, f'{v/60:.1f}', 100, 740, INK)
        t(XZ-150, y+212, '0', 230, 760, RUST, a='m')
        t(XZ-50, y+212, 'seconds', 84, 620, RUST)
        y += step
    d.line((L, y, RR, y), fill=INK, width=4)

    y += 116
    XR = 1880
    t(L, y, 'No show quoted this', 92, 780, RUST)
    t(XR, y, 'CNN did say this', 92, 780, INK)
    w1, w2 = 1640, RR-XR
    need('MATCH , AI OVERWATCH , and Chip Security acts' in Q['amodei'] and Q['cnn_1'] == 'nvidia had also lobbied heavily against such legislation.', 'the two sentences')
    cnn = next(r for r in S if r['show'].startswith('CNN'))
    need(cnn['times Anthropic is named, on anything'] == '0' and cnn['nights with a show'] == '5', 'CNN')
    a = para(L, y+124, '“I urge Congress to pass the bipartisan MATCH, AI OVERWATCH, and Chip Security acts …”', 94, w1, 480, lh=1.22, mark='“I urge Congress to pass')
    a = para(L, a+14, 'Dario Amodei, CEO of Anthropic, on a public website, Nov. 30, 2026. All three were in the package that passed, in a changed form.', 80, w1, 500, SEC, 1.26, serif=False)
    b = para(XR, y+124, 'Nvidia “had also lobbied heavily against such legislation.”', 94, w2, 480, lh=1.22, mark='lobbied heavily against')
    b = para(XR, b+14, 'CNN, Dec. 21, 2026. Nvidia makes the chips. CNN also said that Nvidia’s CEO now supports “appropriate limits”. In these five broadcasts CNN never said the name Anthropic.', 80, w2, 500, SEC, 1.26, serif=False)
    y = max(a, b)-14
    d.line((L, y, RR, y), fill=INK, width=4)
    y = para(L, y+108, 'The ABC, CBS, NBC and Fox shows named no company’s lobbying on the bills, for or against. At least eight other groups wanted the bills, too, and no show named them.', 84, RR-L, 580, INK, 1.26, serif=False)
    y = para(L, y+14, 'One evening show of each network was searched, not its whole day. Time is measured by words spoken. Sources: Internet Archive; Dario Amodei; OpenAI; Axios; Congressional Record.', 74, RR-L, 470, SEC, 1.26, serif=False)
    return im.crop((0, 0, W, int(y+20)))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 430, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)

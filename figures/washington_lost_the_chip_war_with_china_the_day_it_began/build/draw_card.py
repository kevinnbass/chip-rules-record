"""Draws CARD.png and two previews: AMEC's sales by year with the rule, the six core people, and the founder's line in two reports."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, H, L, RR = 3600, 4320, 110, 3490
PAPER, INK, SEC, RULE, RUST, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#d9d3c5', '#b23a14', '#b9b2a4', '#ffe27a'


def table(n):
    with (ROOT/'tables'/(n+'.tsv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


@lru_cache(None)
def font(s, w=550, serif=False):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/('newsreader.woff2' if serif else 'inter.woff2')), s)
    f.set_variation_by_axes([w, 48] if serif else [26, w])
    return f


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(im)

    def t(x, y, s, size=60, w=550, c=INK, a='l', serif=False, width=None):
        while width and d.textlength(s, font=font(size, w, serif)) > width:
            size -= 1
        assert size >= 44, 'too small: '+s
        d.text((x, y), s, fill=c, font=font(size, w, serif), anchor=a+'s')
        return d.textlength(s, font=font(size, w, serif))

    sales = table('sales_2019_to_2025')
    value = {r['year']: float(r['sales in yuan (营业收入)'].replace(',', ''))/1e9 for r in sales}
    team = {r['end of']: int(r['of the six, still on the core team']) for r in table('still_on_the_core_team_by_year')}
    before, after = value['2022']/value['2019'], value['2025']/value['2022']

    t(L, 240, 'Joe Biden lost the chip war with China', 214, 600, serif=True, width=RR-L)
    t(L, 450, 'the day it began', 214, 600, RUST, serif=True)
    t(L, 580, 'Sales of AMEC, a Shanghai company that builds machines for making chips, in billion yuan', 82, 560, SEC, width=RR-L)
    d.line((L, 640, RR, 640), fill=INK, width=5)

    # sales, one bar a year
    top, base, slot, bw = 1030, 2500, (RR-L)/7, 356
    k = (base-top)/value['2025']
    mid = {}
    for i, r in enumerate(sales):
        y, x = r['year'], L+i*slot+(slot-bw)/2
        mid[y] = x+bw/2
        yy = base-round(value[y]*k)
        d.rectangle((x, yy, x+bw, base), fill=RUST if int(y) > 2022 else GREY)
        t(mid[y], yy-36, r['billion yuan'], 128, 640, RUST if int(y) > 2022 else INK, 'm', True)
        t(mid[y], base+84, y, 72, 720, a='m')
    d.line((L, base, RR, base), fill=INK, width=5)
    xr = L+4*slot
    for z in range(850, base, 44):
        d.line((xr, z, xr, min(z+26, base)), fill=INK, width=7)
    t(xr-40, 930, 'October 2022:', 76, 760, a='r')
    t(xr-40, 1026, 'Washington’s chip rule', 76, 760, a='r')
    t(L, 960, f'{before:.1f} times', 190, 640, INK, serif=True)
    t(L, 1054, 'from 2019 to 2022', 72, 600, SEC)
    t(xr+50, 960, f'{after:.1f} times', 190, 640, RUST, serif=True)
    t(xr+50, 1054, 'from 2022 to 2025', 72, 600, SEC)

    # the six
    y0 = 2780
    d.line((L, y0-110, RR, y0-110), fill=RULE, width=4)
    t(L, y0+40, 'Its core technical team', 78, 760, width=940)
    t(L, y0+138, 'of 2022: six Americans.', 78, 760, width=940)
    t(L, y0+246, 'Still on the team at the', 70, 600, SEC, width=940)
    t(L, y0+334, 'end of each year:', 70, 600, SEC, width=940)
    for y, n in team.items():
        t(mid[y], y0+40, str(n), 150, 660, RUST if n < 6 else INK, 'm', True)
        for j in range(6):
            cx, cy = mid[y]+(j % 3-1)*104, y0+138+(j//3)*108
            box = (cx-40, cy-40, cx+40, cy+40)
            if j < n:
                d.ellipse(box, fill=INK)
            else:
                d.ellipse(box, outline=GREY, width=7)
        if n == 1:
            t(mid[y], y0+366, 'Gerald Yin', 60, 700, a='m', width=slot-20)
    # the founder in two reports
    yb = 3270
    d.line((L, yb-50, RR, yb-50), fill=INK, width=5)
    t(L, yb+66, 'The founder, Gerald Yin, in AMEC’s yearly reports', 84, 760, width=RR-L)
    for i, (name, when, a, b, says) in enumerate((('yin_2022', 'for 2022', 1466, 1994, 'American'), ('yin_2024', 'for 2024', 1510, 2030, 'Chinese'))):
        y = yb+120+i*262
        src = Image.open(ROOT/'build/crops'/(name+'.png')).convert('L')
        sc = 1.0
        d.rectangle((L+420, y, L+420+2160, y+226), fill='#ffffff', outline=GREY, width=4)
        px, py = L+420+28, y+36
        d.rectangle((px+a*sc, py-16, px+b*sc, py+src.height*sc+14), fill=MARK)
        im.paste(Image.new('RGB', src.size, INK), (px, py), src.point(lambda v: 255-v))
        t(L, y+140, when, 84, 720)
        t(L+420+2160+50, y+148, says, 150, 640, RUST if i else INK, serif=True)
    yf = yb+120+2*262+56
    t(L, yf, 'AMEC’s notices don’t name Washington’s rule as a reason. It said the five who left the team stayed with the company.', 56, 540, SEC, width=RR-L)
    t(L, yf+76, 'An American who joined in 2023 is a deputy general manager. In 2025 none of the core team’s eight was listed as American.', 56, 540, SEC, width=RR-L)
    t(L, yf+152, 'Source: AMEC’s yearly reports and notices, in Chinese. Yellow and translation added.', 56, 540, SEC, width=RR-L)
    return im.crop((0, 0, W, yf+220))


def pictures():
    p = draw()
    yield 'CARD.png', p
    for w in (390, 1000):
        yield f'preview{w}.png', p.resize((w, round(p.height*w/W)), Image.Resampling.LANCZOS)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, p in pictures():
        p.save(ROOT/n)
        print(n, p.size)

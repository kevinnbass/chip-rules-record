"""Draws CARD.png: what Amazon's share of Anthropic gains as AI companies get fewer, and what Amazon's CEO says of that end.
Needs Pillow (12.1.1). python3 -IB build/draw_card.py [NEW_FILE.png]   Reads tables/quotations.tsv of this folder and build/fonts/."""
import csv
import sys
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W, H, L, R, S = 3000, 3040, 130, 2870, 4          # S: drawn four times as large, then made smaller, for smooth lines
paper, ink, sec, muted, rust = '#faf9f5', '#141413', '#4a4843', '#77736a', '#9a3e20'
DANGER, COUPLE, SHARE = 'dangerous in every imaginable way', 'just a couple of companies', '14.6'
# Our curve, no data: an equal share among n companies, from MANY down to FEW, on a scale without numbers
MANY, FEW = 10, 2


@lru_cache(None)
def font(n, w, serif=False):
    f = ImageFont.truetype(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n*S)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def check():
    with (HERE.parent/'tables/quotations.tsv').open(encoding='utf-8', newline='') as f:
        q = {r['id']: r['words'] for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)}
    if DANGER not in q['Q2'] or COUPLE not in q['Q1'] or f'and {SHARE}% and 13.4% of our outstanding capital stock' not in q['Q18']:
        raise SystemExit('a quotation or the number is not in tables/quotations.tsv')


def draw():
    check()
    im = Image.new('RGB', (W*S, H*S), paper)
    g = ImageDraw.Draw(im)

    def text(x, y, s, n, w=450, c=ink, serif=False, a='ls'):
        f = font(n, w, serif)
        b = [v/S for v in g.textbbox((x*S, y*S), s, font=f, anchor=a)]
        if b[0] < L-12 or b[2] > R+12 or b[3] > H-60:
            raise SystemExit('out of the card: '+s+str(b))
        g.text((x*S, y*S), s, font=f, fill=c, anchor=a)
        return b

    def line(p, c, w):
        g.line([(x*S, y*S) for x, y in p], fill=c, width=w*S, joint='curve')

    text(L, 280, 'Fewer AI companies could enrich Amazon.', 141, 640, ink, True)
    text(L, 470, 'Its CEO warns against it.', 141, 640, rust, True)
    text(L, 610, f'If Anthropic is one of the two or three left, Amazon’s {SHARE} percent of it would be worth more.', 62, 420, sec)

    x0, x1, base, low, top = L, R-40, 2580, 2380, 926
    k = [1/(MANY-(MANY-FEW)*i/600) for i in range(601)]
    P = [(x0+(x1-x0)*i/600, low-(low-top)*(v-k[0])/(k[-1]-k[0])) for i, v in enumerate(k)]
    line([(x0, base), (R, base)], ink, 5)
    up, down = [], []                               # the curve as one even band
    for i, (x, y) in enumerate(P):
        (xa, ya), (xb, yb) = P[max(i-1, 0)], P[min(i+1, 600)]
        d = ((xb-xa)**2+(yb-ya)**2)**.5
        nx, ny = -(yb-ya)/d*9, (xb-xa)/d*9
        up.append(((x+nx)*S, (y+ny)*S))
        down.append(((x-nx)*S, (y-ny)*S))
    g.polygon(up+down[::-1], fill=ink)
    r = 40
    for y in range(top+r+40, base-20, 36):          # the end of the curve stands over his words on the axis
        line([(x1, y), (x1, y+14)], '#b9b2a4', 5)
    g.ellipse([(x1-r)*S, (top-r)*S, (x1+r)*S, (top+r)*S], fill=rust)

    # what he says of the upper end
    b = text(L, 1000, '“dangerous in every', 250, 560, rust, True)
    text(L, 1262, 'imaginable way”', 250, 560, rust, True)
    line([(b[2]+50, top), (x1-r-24, top)], rust, 6)
    text(L, 1420, 'Andy Jassy, Amazon’s CEO', 66, 600)

    text(L, 2020, 'What Amazon’s share of', 66, 600)
    text(L, 2104, 'Anthropic would be worth', 66, 600)
    text(L, 2186, 'Our drawing, not data', 56, 420, sec)
    text(x0, base+98, 'Many AI companies', 70, 520, ink, True)
    text(R, base+98, '“'+COUPLE+'”', 70, 520, rust, True, 'rs')

    text(L, 2856, 'The curve is our conclusion, not his, and has no numbers. Amazon also sells an open AI model of its own.', 46, 420, muted)
    text(L, 2924, 'Sources: All-In podcast, December 16, 2026, machine transcript; Anthropic’s prospectus, November 18, 2026.', 46, 420, muted)
    return im.resize((W, H), Image.LANCZOS)


if __name__ == '__main__':
    draw().save(Path(sys.argv[1]) if len(sys.argv) > 1 else 'redrawn.png')

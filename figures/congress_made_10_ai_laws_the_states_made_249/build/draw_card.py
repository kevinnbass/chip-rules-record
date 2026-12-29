"""Draws CARD.png out of the two tables of laws and the fonts in build. One square is one law.
python3 -IB build/draw_card.py          draws the card again and compares every pixel with CARD.png, the last line is "card: PASS"
python3 -IB build/draw_card.py --write  writes CARD.png"""
import sys
from pathlib import Path
O = Path(__file__).resolve().parent.parent
PAPER, INK, SEC, MUT = '#faf9f5', '#141413', '#4a4843', '#77736a'
GREEN, RED = '#2f6b4a', '#9a3e20'
W, H = 3000, 3700
mx = 110
HEAD = ('Congress made {} AI laws.', 'The states made {}.')
NAMES = ('Congress: {}', 'The states: {}')
KEY = 'One square is one law'
FOOT = ('Laws of 2025 and 2026 that say \u201cartificial intelligence\u201d, as of December 28, 2026. Puerto Rico is in. '
        'S. 6088, the chip export bill, was not yet law that day.')
SOURCES = 'Sources: govinfo.gov, the White House, state legislatures, Frontier Ledger.'
COLS, CELL, SQ = (10, 15), 104, 91


def table(name):
    lines = [x.split('\t') for x in (O / 'tables' / name).read_text(encoding='utf-8').rstrip('\n').split('\n')]
    return [dict(zip(lines[0], x)) for x in lines[1:]]


def numbers():
    return len(table('congress_10_laws.tsv')), len(table('states_249_laws.tsv'))


def draw():
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new('RGB', (W, H), PAPER)
    D = ImageDraw.Draw(im)

    def font(name, size, weight):
        f = ImageFont.truetype(str(O / 'build' / 'fonts' / name), size)
        v = []
        for q in f.get_variation_axes():
            n = q['name'].decode() if isinstance(q['name'], bytes) else q['name']
            v.append(weight if 'eight' in n else min(max(size, q['minimum']), q['maximum']))
        f.set_variation_by_axes(v)
        return f

    serif = lambda s, w=640: font('newsreader.woff2', s, w)
    sans = lambda s, w: font('inter.woff2', s, w)

    def para(x, y, t, f, width, fill, lh):
        cur = ''
        for z in t.split() + [None]:
            k = (cur + ' ' + z).strip() if z else None
            if k is None or D.textlength(k, font=f) > width:
                D.text((x, y), cur, font=f, fill=fill)
                y += lh
                cur = z
            else:
                cur = k
        return y

    n = numbers()
    head = [t.format(k) for t, k in zip(HEAD, n)]
    s = 270
    while max(D.textlength(t, font=serif(s)) for t in head) > W - 2 * mx:
        s -= 2
    y = 60
    for t, c in zip(head, (RED, GREEN)):
        D.text((mx, y), t, font=serif(s), fill=c)
        y += round(s * 1.1)
    top = y + 90
    rows = -(-n[1] // COLS[1])
    base = top + rows * CELL
    xs = (mx, W - mx - COLS[1] * CELL + CELL - SQ)
    for x, k, m, c in zip(xs, n, COLS, (RED, GREEN)):
        for i in range(k):
            a, b = x + (i % m) * CELL, base - (i // m + 1) * CELL
            D.rounded_rectangle((a, b, a + SQ, b + SQ), radius=12, fill=c)
    mid = xs[0] + COLS[0] * CELL // 2
    D.text((mid, top + 10), KEY, font=sans(84, 600), fill=MUT, anchor='mt')
    for x, t, k, m, c in zip(xs, NAMES, n, COLS, (RED, GREEN)):
        D.text((x + m * CELL // 2 - 7, base + 35), t.format(k), font=sans(140, 800), fill=c, anchor='mt')
    y = base + 235
    D.line((mx, y, W - mx, y), fill=INK, width=5)
    y = para(mx, y + 34, FOOT, sans(68, 550), W - 2 * mx, SEC, 90) + 10
    y = para(mx, y, SOURCES, sans(46, 600), W - 2 * mx, MUT, 60)
    if y + 45 > H:
        raise ValueError(f'the card is too long: {y}')
    return im.crop((0, 0, W, round(y) + 45))


def difference(im):
    """how many pixels of CARD.png are not as drawn"""
    from PIL import Image, ImageChops
    with Image.open(O / 'CARD.png') as f:
        old = f.convert('RGB')
    if old.size != im.size:
        return im.size[0] * im.size[1]
    d = ImageChops.difference(old, im)
    if not d.getbbox():
        return 0
    r, g, b = d.split()
    return im.size[0] * im.size[1] - ImageChops.lighter(ImageChops.lighter(r, g), b).histogram()[0]


if __name__ == '__main__':
    card = draw()
    if '--write' in sys.argv:
        card.save(O / 'CARD.png')
        print('card written', card.size)
    else:
        n = difference(card)
        print(n, 'pixels differ')
        print('card: FAIL' if n else 'card: PASS')
        sys.exit(1 if n else 0)

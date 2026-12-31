"""Draws CARD.png alone, from the words below and the fonts beside it.  python3 -I draw_card.py [folder for the picture]
Two equal bundles of lines, one line a computer. The recall cuts the upper bundle (AI you rent) and not the lower one (AI you downloaded)."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W, H, L, R = 3000, 3220, 130, 2870
PAPER, INK, SEC, MUTED, RUST = '#faf9f5', '#141413', '#4a4843', '#77736a', '#9a3e20'
CUT = 1560                    # where the recall stands
N, STEP, THICK = 31, 26, 10   # lines a bundle, distance and thickness in pixels
UP, LOW = 960, 2130           # first line of each bundle
TITLE = ('How do you recall a file', 'on a million computers?')
UNDER = 'A Senate bill would let Washington “restrict or recall” an AI in an emergency.'
ORDER = 'The recall'
LINE = 'Each line: one computer'
RENT = ('AI you rent', 'The company can switch it off.')
DOWN = ('AI you downloaded', 'The company can’t call it back.')
FOOT = 'A drawing, not a count. The bill doesn’t say how a recall of downloaded copies would work. S. 5856, Dec. 3, 2026; California, Nov. 2026.'


def font(n, w, serif=False):
    f = ImageFont.truetype(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2'), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def draw():
    im = Image.new('RGB', (W, H), PAPER)
    g = ImageDraw.Draw(im)
    boxes = []

    def text(x, y, s, n, w, c, serif=False, align='l'):
        f = font(n, w, serif)
        if align == 'l':
            t = Image.new('L', (3400, 500))                       # the ink, not the box, stands on the edge
            ImageDraw.Draw(t).text((100, 300), s, font=f, anchor='ls', fill=255)
            x -= t.point(lambda v: 255*(v > 100)).getbbox()[0]-100
        b = g.textbbox((x, y), s, font=f, anchor=align+'s')
        if n < 44 or b[0] < L-20 or b[2] > R or b[3] > H-60:
            raise ValueError(f'out of bounds {s} {b}')
        if any(b[2] > o[0] and b[0] < o[2] and b[3] > o[1] and b[1] < o[3] for o in boxes):
            raise ValueError('overlap '+s)
        boxes.append(b)
        g.text((x, y), s, font=f, anchor=align+'s', fill=c)

    text(L, 306, TITLE[0], 238, 650, INK, True)
    text(L, 552, TITLE[1], 238, 650, RUST, True)
    text(L, 704, UNDER, 72, 450, SEC)
    # the same starts in both bundles: one computer after the other joins, a plain curve with no data in it
    starts = [L+round(1130*(1-i/(N-1))**1.7) for i in range(N)]
    for i, x in enumerate(starts):
        g.rectangle((x, UP+i*STEP, CUT, UP+i*STEP+THICK-1), fill=INK)
        g.rectangle((x, LOW+i*STEP, W, LOW+i*STEP+THICK-1), fill=RUST)
    g.rectangle((CUT-6, UP-50, CUT+5, LOW+(N-1)*STEP+THICK+50), fill=INK)
    text(CUT, UP-78, ORDER, 84, 600, INK, True, 'm')
    text(L, UP-78, LINE, 58, 450, SEC)
    x = CUT+90
    for y, (a, b), c in ((UP+(N*STEP)//2, RENT, INK), (LOW-182, DOWN, RUST)):
        text(x, y, a, 132, 650, c, True)
        text(x, y+106, b, 72, 450, SEC)
    text(L, H-110, FOOT, 44, 450, MUTED)
    return im


def pictures():
    """the card and its two previews, as build/count.py of the page asks for them"""
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/im.width)), Image.Resampling.LANCZOS)


if __name__ == '__main__':
    to = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE
    draw().save(to/'CARD.png', optimize=True)

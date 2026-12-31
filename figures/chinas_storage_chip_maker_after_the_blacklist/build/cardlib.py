"""Letters, marked passages and bars for the card. Every quotation is checked against tables/words.tsv, every number against tables/numbers.tsv."""
import csv
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parent.parent
W, L, R = 3000, 130, 2870
PAPER, INK, SEC, LINE = '#faf9f5', '#141413', '#4a4843', '#a39c8e'
RUST, BLUE, GRAY, YELLOW = '#9a3e20', '#3b4a60', '#a39c8e', '#ffe27a'


def table(name):
    with (ROOT/'tables'/name).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def need(ok, what):
    if not ok:
        raise ValueError(what)


@lru_cache(None)
def font(n, w=500, kind='inter'):
    if kind == 'cjk':
        return ImageFont.truetype(ROOT/'build/fonts/noto-serif-cjk-sc-subset.otf', n)
    f = ImageFont.truetype(ROOT/'build/fonts'/(kind+'.woff2'), n)
    f.set_variation_by_axes([w, 48] if kind == 'newsreader' else [24, w])
    return f


class Card:
    def __init__(self, height):
        self.im = Image.new('RGB', (W, height), PAPER)
        self.g = ImageDraw.Draw(self.im)
        self.words = table('words.tsv')
        self.numbers = {r['name']: r['value'] for r in table('numbers.tsv')}

    def text(self, x, y, s, n, w=500, c=INK, kind='inter', align='l', limit=R-L):
        need(n >= 44, 'too small: '+s)
        f = font(n, w, kind)
        b = self.g.textbbox((x, y), s, font=f, anchor=align+'s')
        need(b[2]-b[0] <= limit and b[0] >= 0 and b[2] <= W, f'too wide by {b[2]-b[0]-limit:.0f}: {s}')
        self.g.text((x, y), s, font=f, anchor=align+'s', fill=c)
        return b[2]

    def number(self, name):
        return self.numbers[name]

    def passage(self, y, key, n, mark, kind='newsreader', gap=1.36, wide=None, quote=True, x=None, c=INK, w=470, dry=False):
        """A passage out of tables/words.tsv, set word by word on white, the marked words on yellow."""
        s = next(r['words'] for r in self.words if r['key'] == key)
        x = L+60 if x is None else x
        wide = wide or R-60-x
        f = font(n, w, kind)
        for m in mark:
            need(m in s, 'mark not in the passage: '+m)
        off = 1 if quote else 0
        t = '“'+s+'”' if quote else s
        hot = [(s.index(m)+off, s.index(m)+off+len(m)) for m in mark]
        units, at = [], 0
        parts = list(t) if kind == 'cjk' else t.split(' ')
        for u in parts:
            i = t.index(u, at)
            at = i+len(u)
            units.append((u, i))
        lines, cur = [[]], 0
        space = 0 if kind == 'cjk' else self.g.textlength(' ', font=f)
        for u, i in units:
            z = self.g.textlength(u, font=f)
            if cur and cur+z > wide:
                lines.append([])
                cur = 0
            lines[-1].append((u, i, cur, z))
            cur += z+space
        step = round(n*gap)
        if dry:
            return y+(len(lines)-1)*step
        for k, l in enumerate(lines):
            yy = y+k*step
            for a, b in hot:
                on = [(xx+(self.g.textlength(u[:a-i], font=f) if i < a else 0),
                       xx+(self.g.textlength(u[:b-i], font=f) if b < i+len(u) else z))
                      for u, i, xx, z in l if i < b and i+len(u) > a]
                if on:
                    self.g.rectangle((x+on[0][0]-8, yy-round(n*(.86 if kind == 'cjk' else .78)), x+on[-1][1]+8, yy+round(n*(.17 if kind == 'cjk' else .27))), fill=YELLOW)
            for u, i, xx, z in l:
                self.g.text((x+xx, yy), u, font=f, anchor='ls', fill=c)
        return y+(len(lines)-1)*step

    def box(self, y0, y1):
        self.g.rectangle((L, y0, R, y1), fill='white', outline=LINE, width=4)

    def crop(self, name, y, wide, mark=()):
        """A cut-out of the printed page, pixels as rendered, the marked rectangles (in shares of the cut-out) turned yellow."""
        c = Image.open(ROOT/'build/crops'/name).convert('L')
        h = round(c.height*wide/c.width)
        c = c.resize((wide, h), Image.Resampling.LANCZOS)
        base = Image.new('RGB', c.size, 'white')
        d = ImageDraw.Draw(base)
        for a, b, e, z in mark:
            d.rectangle((a*wide, b*h, e*wide, z*h), fill=YELLOW)
        px = Image.merge('RGB', (c, c, c))
        base = ImageChops.multiply(base, px)
        self.im.paste(base, (L+(R-L-wide)//2, y))
        return y+h

    def done(self, end):
        need(end <= self.im.height, 'too high')
        need(end <= 1.2*W, 'higher than 1.2 times the width')
        return self.im.crop((0, 0, W, end))


def pictures(draw):
    im = draw()
    yield 'CARD.png', im
    for w in (390, 1000):
        yield f'preview{w}.png', im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS)

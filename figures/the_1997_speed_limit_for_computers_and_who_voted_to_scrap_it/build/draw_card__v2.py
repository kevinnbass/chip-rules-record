#!/usr/bin/env python3
"""Draws CARD__v2.png again from tables/limit_and_chips.tsv and compares the two, pixel for pixel.

    python3 -IB build/draw_card__v2.py OUT.png

The words of the title, the line under it and the foot are in build/card_settings__v2.json."""
import csv, json, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
PAPER, INK, INK2, MUTED, LINE, RED, REDTEXT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
WIDE, EDGE, COLUMN = 2000, 90, 1820


def font(name, size, *axes):
    f = ImageFont.truetype(str(ROOT / 'build/fonts' / name), size)
    f.set_variation_by_axes(list(axes))
    return f


def inter(size, weight=400):
    return font('inter.woff2', size, min(32, max(14, size)), weight)


def wrap(text, f, width):
    out, line = [], ''
    for word in text.split():
        longer = (line + ' ' + word).strip()
        if f.getlength(longer) <= width:
            line = longer
        else:
            out.append(line)
            line = word
    return out + [line]


def even(text, f):
    """As few lines as fit, and those as even as they get."""
    best, low, high = wrap(text, f, COLUMN), COLUMN * .5, COLUMN
    if len(best) > 1:
        for _ in range(10):
            middle = (low + high) / 2
            lines = wrap(text, f, middle)
            if len(lines) <= len(best) and max(map(f.getlength, lines)) <= middle:
                best, high = lines, middle
            else:
                low = middle
    return best


def draw():
    words = json.loads((ROOT / 'build/card_settings__v2.json').read_text(encoding='utf-8'))
    with open(ROOT / words['table'], encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
    values = [int(r['mtops'].replace(',', '')) for r in rows]
    im = Image.new('RGB', (WIDE, 4000), PAPER)
    pen, y = ImageDraw.Draw(im), 78

    def text(t, f, fill, height):
        nonlocal y
        for line in even(t, f):
            pen.text((EDGE, y), line, font=f, fill=fill)
            y += round(f.size * height)

    def rule():
        nonlocal y
        pen.rectangle([EDGE, y, WIDE - EDGE, y + 3], fill=LINE)
        y += 4

    text(words['top'], font('newsreader.woff2', 104, 650, 72), INK, 1.08)
    y += 16
    text(words['below'], inter(50), INK2, 1.3)
    y += 24
    rule()
    y += 28
    bold = inter(58, 700)
    room = max(bold.getlength(r['mtops']) for r in rows) + 30
    for r, v in zip(rows, values):                      # all bars on one scale that begins at zero
        red = r['on_the_card'] == words['red']
        text(r['on_the_card'], inter(54, 600 if red else 500), REDTEXT if red else INK, 1.25)
        y += 4
        long = (COLUMN - room) * v / max(values)
        pen.rectangle([EDGE, y, EDGE + long, y + 74], fill=RED if red else INK2)
        pen.text((EDGE + long + 22, y + 37), r['mtops'], font=bold, fill=INK, anchor='lm')
        y += 74 + 34
    rule()
    y += 22
    text(words['foot'], inter(48), MUTED, 1.32)
    return im.crop((0, 0, WIDE, y + 66))


if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1].startswith('-'):
        sys.exit(__doc__)
    new, old = draw(), Image.open(ROOT / 'CARD__v2.png').convert('RGB')
    new.save(sys.argv[1])
    same = new.size == old.size and ImageChops.difference(new, old).getbbox() is None
    print('card v2: PASS' if same else 'card v2: DIFFERENT')
    sys.exit(0 if same else 1)

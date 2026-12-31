"""Draws CARD.png and two previews: Honda's own words on the chip, and its American output in three months of two years."""
import sys
from cardlib import *


def draw():
    c = Card(3600)
    c.text(L, 230, 'A fight over a Dutch chip company', 168, 640, INK, 'newsreader')
    c.text(L, 415, 'slowed down Honda in Ohio.', 168, 640, RUST, 'newsreader')
    c.text(L, 570, 'Honda’s executive vice president, November 7, 2025', 62, 680)
    y0 = 615
    pad = 46
    # the crop is measured first, so that the frame fits it
    with Image.open(ROOT/'build/crops/honda_page_1.png') as i:
        wide = R-L-2*pad
        h = round(i.height*wide/i.width)
    c.box(y0, y0+h+2*pad)
    c.crop('honda_page_1.png', y0+pad, wide, MARK)
    y = y0+h+2*pad+135
    c.text(L, y, 'Vehicles that Honda built in the United States', 62, 680)
    y += 85
    c.g.rectangle((L, y-42, L+48, y+6), fill=GRAY)
    e = c.text(L+70, y, '2024', 56, 600)
    c.g.rectangle((e+70, y-42, e+118, y+6), fill=BLUE)
    c.text(e+140, y, '2025', 56, 600)
    y += 50
    full = 1830
    top = float(c.number('October 2024').replace(',', ''))
    for month in ('October', 'November', 'December'):
        c.text(L, y+145, month, 78, 640)
        for k, (year, col) in enumerate((('2024', GRAY), ('2025', RUST if month == 'November' else BLUE))):
            s = c.number(f'{month} {year}')
            z = round(full*float(s.replace(',', ''))/top)
            x = L+460
            yy = y+14+k*106
            c.g.rectangle((x, yy, x+z, yy+94), fill=col)
            c.text(x+z+30, yy+78, s, 92, 640, INK if k else SEC, 'newsreader')
        y += 262
    y += 65
    for s in ('The Dutch stepped in at Nexperia on September 30, 2025. China stopped its exports on October 4 and blamed',
              'the Dutch order. Not every missing car is due to the chip: Honda gives no number for the United States alone.',
              'Sources: Honda, questions and answers of November 7, 2025, page 1; Honda, monthly production results.'):
        c.text(L, y, s, 48, 480, SEC)
        y += 72
    return c.done(y+30)


MARK = [(.5665, .035, .971, .30), (.003, .362, .5235, .635)]
if __name__ == '__main__' and '--write' in sys.argv:
    for n, i in pictures(draw):
        i.save(ROOT/n)

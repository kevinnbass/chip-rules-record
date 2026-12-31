"""Draws CARD.png and two previews: what analysts expected of a blacklisted chipmaker, and its sales since."""
import sys
from cardlib import *


def draw():
    c = Card(3600)
    c.text(L, 230, 'Blacklisted in 2022.', 176, 640, INK, 'newsreader')
    c.text(L, 420, 'Sales tripled from 2023 to 2025.', 176, 640, RUST, 'newsreader')
    c.text(L, 548, 'YMTC is China’s biggest maker of storage chips.', 66, 500, SEC)
    c.text(L, 705, 'What analysts at TrendForce wrote, December 16, 2022', 62, 680)
    y0 = 750
    mark = ['at risk of exiting the market for 3D NAND Flash products by 2024']
    e = c.passage(y0+165, 'trendforce', 118, mark, wide=2500, dry=True)+80
    c.box(y0, e)
    c.passage(y0+165, 'trendforce', 118, mark, wide=2500)
    y = e+140
    c.text(L, y, 'What YMTC sold, in billion yuan', 62, 680)
    y += 50
    full = 2070
    top = float(c.number('sales 2025').replace(',', ''))
    for year, col in (('2023', GRAY), ('2024', GRAY), ('2025', BLUE)):
        v = float(c.number('sales '+year).replace(',', ''))
        c.text(L, y+122, year, 84, 640)
        x = L+250
        z = round(full*v/top)
        c.g.rectangle((x, y+20, x+z, y+170), fill=col)
        c.text(x+z+36, y+130, f'{v/100000:.1f}', 124, 640, INK, 'newsreader')
        y += 205
    y += 95
    for s in ('2023 was a weak year: prices were low, and YMTC lost money. But Gartner has its flash sales up from $2.1 billion',
              'in 2022 to $5.6 billion in 2024, too. YMTC credits a better market, more output and better yields.',
              'Sources: YMTC draft prospectus, page 1-1-23; TrendForce (set in our type); Gartner, printed by KIET.'):
        c.text(L, y, s, 48, 480, SEC)
        y += 72
    return c.done(y+30)


if __name__ == '__main__' and '--write' in sys.argv:
    for n, i in pictures(draw):
        i.save(ROOT/n)

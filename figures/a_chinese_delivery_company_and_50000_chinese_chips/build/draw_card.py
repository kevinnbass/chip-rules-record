"""Draws CARD.png and two previews: two Chinese companies on the chips that they trained an AI on, in their own words."""
import sys
from cardlib import *


def draw():
    c = Card(3600)
    c.text(L, 230, 'A Chinese delivery company says it', 168, 640, INK, 'newsreader')
    c.text(L, 415, 'trained its AI on Chinese chips.', 168, 640, RUST, 'newsreader')
    c.text(L, 580, 'Meituan, on its own blog, June 30, 2026', 62, 680)
    y0 = 625
    e = y0+130
    h = c.passage(e+290, 'meituan in English', 126, MADE, gap=1.3, wide=2430, dry=True)+90-y0
    c.box(y0, y0+h)
    e = c.passage(e, 'meituan', 76, ['五万卡国产算力集群'], kind='cjk', gap=1.45, quote=False)
    c.g.line((L+60, e+62, R-60, e+62), fill=LINE, width=3)
    c.text(L+60, e+142, 'In English', 52, 600, SEC)
    c.passage(e+290, 'meituan in English', 126, MADE, gap=1.3, wide=2430)
    y = y0+h+135
    c.text(L, y, 'China Telecom, one of China’s big phone companies, November 2026', 62, 680)
    y += 45
    pad = 40
    with Image.open(ROOT/'build/crops/china_telecom_page_1.png') as i:
        wide = R-L-2*pad
        hh = round(i.height*wide/i.width)
    c.box(y, y+hh+2*pad)
    c.crop('china_telecom_page_1.png', y+pad, wide, MARK)
    y += hh+2*pad+110
    for s in ('Both accounts are the companies’ own. Meituan’s post doesn’t name the maker of its chips. Ascend 910C is Huawei’s',
              'chip; by a House committee’s letter, key parts of it came from Taiwan and South Korea. Our type, our translation.',
              'Sources: Meituan’s technology blog; “TeleChat to Xing4”, arXiv 2611.22115, page 1.'):
        c.text(L, y, s, 48, 480, SEC)
        y += 72
    return c.done(y+30)


MADE = ['on a cluster of 50,000 Chinese-made chips']
MARK = [(.003, .355, .682, .64)]
if __name__ == '__main__' and '--write' in sys.argv:
    for n, i in pictures(draw):
        i.save(ROOT/n)

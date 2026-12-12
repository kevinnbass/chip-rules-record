"""Draw the card: the prospectus's table of holders, one row a holder, ranked by the table's own voting power after
the offering, the table's own share count beside it.

    python3 -I -B build/draw.py --out DIR --fonts FONTDIR

Reads record/strings.tsv (every string printed; the rows in the order the record gives them, h01 first). Writes
DIR/figure.png (3000 x 3000) and DIR/elements.tsv (every string and every bar: id, kind, text, what it rests on, box,
lines, type size in pixels). A bar is drawn only for a cell that prints a number with a percent sign; its length is
that number times BAR_PX_PER_POINT. A cell printed "*" or "-" gets no bar. Stops if a string does not fit, two strings
overlap, or a string of the record is not drawn. Nothing printed is typed here.
"""
import argparse
import hashlib
import os
import re
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common  # noqa: E402

FONTS = {
    'Inter-SemiBold.otf': '0a4d30778fa2dc239368d90fd854b88b27e7ede737450da72686a90eca66f02c',
    'Inter-Regular.otf': 'd4f2b9e148059a15f014cb0f0b8fea8cd11bfa447dd483bedf1b0adc0e2ba799',
    'Inter-Bold.otf': '9fc6261e817d0b1b2bf1953d8799bb1c837d11aeebbf83ae352e7b4d6de6425d',
    'Inter-ExtraBold.otf': 'db2643a54b9c2492e99cd70f73702906d1677aedde969f63bffd4cbc3789ad6d',
}
W = H = 3000
M = 110
PAPER, INK, MUTED, RED, PALE, RULE = '#f7f4ee', '#1b211e', '#5a625e', '#c8321f', '#f1d9d2', '#c9c4ba'
X_OFF_RIGHT = 1170
X_SHARES_RIGHT = 1710
X_BAR = 1770
BAR_PX_PER_POINT = 22.0   # 50.1 points -> 1102 px
ROW_H = 85
GLUE = [r'(?:Nov|Dec|Sept)\. \d{1,2}, \d{4}', r'(?:November|September) \d{1,2}, \d{4}', r'Page \d+', r'Form \S+',
        r'Class [A-Z]\b', r'\d[\d,.]*%?', r'less than 1%', r'pages \d+ to \d+', r'\(7 persons\)']


class Card:
    def __init__(self, fontdir):
        self.fontdir, self.fonts = fontdir, {}
        for name, sha in FONTS.items():
            got = hashlib.sha256(open(os.path.join(fontdir, name), 'rb').read()).hexdigest()
            if got != sha:
                raise SystemExit(f'draw: {name} has sha256 {got}, not {sha}')
        self.img = Image.new('RGB', (W, H), PAPER)
        self.d = ImageDraw.Draw(self.img)
        self.strings = {k: v for k, v in common.load()['strings'].items() if v['view'] in ('both', 'main')}
        self.elements, self.boxes, self.used = [], [], set()

    def font(self, weight, size):
        if (weight, size) not in self.fonts:
            self.fonts[(weight, size)] = ImageFont.truetype(os.path.join(self.fontdir, f'Inter-{weight}.otf'), size)
        return self.fonts[(weight, size)]

    def wrap(self, text, f, maxw):
        for rx in GLUE:
            text = re.sub(rx, lambda m: m.group(0).replace(' ', ' '), text)
        lines, cur = [], ''
        for w in text.split(' '):
            t = (cur + ' ' + w).strip()
            if cur and self.d.textlength(t, font=f) > maxw:
                lines.append(cur)
                cur = w
            else:
                cur = t
        return [ln.replace(' ', ' ') for ln in lines + [cur]]

    def width(self, sid, weight, size):
        return self.d.textlength(self.strings[sid]['text'], font=self.font(weight, size))

    def put(self, sid, x, y, weight, size, fill, maxw, lead=1.2, max_lines=1, align='left'):
        """One string of the record at (x, y); align 'right' puts its right edge at x. Returns the bottom of its box."""
        r = self.strings[sid]
        self.used.add(sid)
        f = self.font(weight, size)
        lines = self.wrap(r['text'], f, maxw)
        widest = max(self.d.textlength(ln, font=f) for ln in lines)
        if len(lines) > max_lines or widest > maxw:
            raise SystemExit(f'draw: {sid} needs {len(lines)} lines of {widest:.0f}, {max_lines} of {maxw} allowed')
        if align == 'right':
            x = x - widest
        for i, ln in enumerate(lines):
            self.d.text((x, y + i * size * lead), ln, font=f, fill=fill)
        bottom = y + (len(lines) - 1) * size * lead + size * 1.2
        self.record(sid, r['kind'], r['text'], r['rests_on'], (x, y, x + widest, bottom), ' / '.join(lines), str(size))
        return bottom

    def record(self, eid, kind, text, rests, box, lines, size):
        box = [int(round(v)) for v in box]
        if box[0] < 0 or box[2] > W or box[3] > H:
            raise SystemExit(f'draw: {eid} leaves the card')
        for bx, bid in self.boxes:
            if {eid, bid} == {eid[:3] + '-votes', eid[:3] + '-bar'}:
                continue  # the large number is set inside its own bar
            if box[0] < bx[2] and bx[0] < box[2] and box[1] < bx[3] and bx[1] < box[3]:
                raise SystemExit(f'draw: {eid} overlaps {bid}')
        self.boxes.append((box, eid))
        self.elements.append((eid, kind, text, rests, ','.join(map(str, box)), lines, size))

    def bar(self, sid, y, h, fill):
        """The bar of a votes cell, when the cell prints a percent; returns its right edge or None."""
        r = self.strings[sid]
        m = re.fullmatch(r'(\d+(?:\.\d+)?)%', r['text'])
        if not m:
            return None
        x1 = X_BAR + float(m.group(1)) * BAR_PX_PER_POINT
        self.d.rectangle((X_BAR, y, x1, y + h), fill=fill)
        self.record(sid.replace('-votes', '-bar'), 'bar', r['text'], r['rests_on'], (X_BAR, y, x1, y + h), '', '')
        return x1


def build(out, fontdir):
    k = Card(fontdir)
    d = k.d
    S = k.strings
    d.rectangle((0, 0, W, 34), fill=RED)
    y = k.put('headline', M, 84, 'ExtraBold', 128, INK, W - 2 * M, lead=1.08, max_lines=2)
    y = k.put('sub', M, y + 24, 'Regular', 64, MUTED, W - 2 * M, max_lines=3) + 40
    b1 = k.put('head-name', M, y, 'Bold', 64, INK, 600)
    k.put('head-offered', X_OFF_RIGHT, y, 'Bold', 64, INK, 400, align='right')
    b2 = k.put('head-shares', X_SHARES_RIGHT, y, 'Bold', 64, INK, 440, align='right')
    b3 = k.put('head-votes', X_BAR, y, 'Regular', 64, INK, W - M - X_BAR, max_lines=2, lead=1.05)
    y = max(b1, b2, b3) + 14
    d.rectangle((M, y, W - M, y + 6), fill=INK)
    y += 30
    row_h, top, ts, gap = ROW_H, 4, 68, 12
    holders = sorted(i[:3] for i in S if re.fullmatch(r'h\d\d-name', i))
    for h in holders:
        name = S[h + '-name']['text']
        if name == 'Founder LLC':
            bh = 150
            k.put(h + '-name', M, y + 30, 'ExtraBold', 80, INK, 1000)
            k.put(h + '-offered', X_OFF_RIGHT, y + 38, 'Regular', 68, INK, 200, align='right')
            k.put(h + '-shares', X_SHARES_RIGHT, y + 38, 'SemiBold', 68, INK, 520, align='right')
            x1 = k.bar(h + '-votes', y, bh, RED)
            pw = k.width(h + '-votes', 'ExtraBold', 132)
            k.put(h + '-votes', x1 - pw - 30, y + 2, 'ExtraBold', 132, '#ffffff', pw + 1)
            y += bh + 16
            y = k.put('fl-quote', M, y, 'SemiBold', 64, INK, W - 2 * M - 300, max_lines=2)
            pw = k.width('fl-page', 'Bold', 64)
            k.put('fl-page', W - M - pw - 1, y - 77, 'Bold', 64, RED, pw + 1)
            y += 26
            d.rectangle((M, y, W - M, y + 3), fill=RULE)
            y += 26
            cy = k.put('cof-head', M, y, 'Regular', 64, MUTED, W - 2 * M - 300, max_lines=2)
            pw = k.width('cof-page', 'Bold', 64)
            k.put('cof-page', W - M - pw - 1, cy - 77, 'Bold', 64, RED, pw + 1)
            y = cy + 4
            continue
        if name == 'Krishna Rao' or name == 'Long-Term Benefit Trust':
            d.rectangle((M, y + 4, W - M, y + 7), fill=RULE)
            y += gap
        k.put(h + '-name', M, y + top, 'SemiBold', ts, INK, 830)
        k.put(h + '-offered', X_OFF_RIGHT, y + top, 'Regular', ts, MUTED, 320, align='right')
        k.put(h + '-shares', X_SHARES_RIGHT, y + top, 'Regular', ts, INK, 520, align='right')
        x1 = k.bar(h + '-votes', y + top + 4, row_h - 24, RED)
        if x1 is None:
            k.put(h + '-votes', X_BAR, y + top, 'SemiBold', ts, MUTED, 1200)
        else:
            k.put(h + '-votes', x1 + 24, y + top, 'Bold', ts, INK, 600)
        y += row_h
        if name == 'Long-Term Benefit Trust':
            y = k.put('lt-quote', M + 60, y + 4, 'Regular', 64, MUTED, W - 2 * M - 360, max_lines=3)
            pw = k.width('lt-page', 'Bold', 64)
            k.put('lt-page', W - M - pw - 1, y - 77, 'Bold', 64, RED, pw + 1)
            y += 18
    foot = 'foot'
    if y > 2774:
        raise SystemExit(f'draw: the rows run to {y:.0f}, past 2774')
    d.rectangle((M, 2780, W - M, 2783), fill=RULE)
    k.put(foot, M, 2794, 'Regular', 34, MUTED, W - 2 * M, max_lines=5, lead=1.15)
    missing = set(S) - k.used
    if missing:
        raise SystemExit(f'draw: strings not drawn: {sorted(missing)}')
    os.makedirs(out, exist_ok=True)
    k.img.save(os.path.join(out, 'figure.png'), format='PNG', optimize=False)
    with open(os.path.join(out, 'elements.tsv'), 'w', encoding='utf-8') as fh:
        fh.write('element_id\tkind\ttext\trests_on\tbox\tlines\tsize_px\n')
        for e in k.elements:
            fh.write('\t'.join(e) + '\n')
    print(f'draw: {len(k.elements)} elements, figure.png {W} x {H}, rows end at {y:.0f}')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--fonts', required=True)
    a = ap.parse_args()
    if os.path.exists(os.path.join(a.out, 'figure.png')):
        sys.exit(f'draw: {a.out}/figure.png exists; give a new folder')
    build(a.out, a.fonts)

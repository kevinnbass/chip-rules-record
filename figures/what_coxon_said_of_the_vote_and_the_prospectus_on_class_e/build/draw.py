"""Draw the card: what Jacob Coxon said on the left, what Anthropic's prospectus says of Class E stock on the right.

    python3 -I -B build/draw.py --out DIR --fonts FONTDIR

Reads record/strings.tsv (every string printed). Writes DIR/figure.png (3000 x 3000) and DIR/elements.tsv (every
string and mark: its id, kind, text, what it rests on, its box, its lines, its type size in pixels). Stops if a
string does not fit, two strings overlap, or a string is not drawn. Nothing printed is typed here; the words that
get a highlight are those of the record's column "highlighted" and must stand once in their string.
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
PAPER, INK, MUTED, RED, WHITE, MARKER = '#f7f4ee', '#1b211e', '#5a625e', '#c8321f', '#ffffff', '#ffe08a'
COL_TOP, COL_BOTTOM, GAP, PAD = 600, 2830, 50, 56
LEFT_W = 1010
LOWER_H = 340
GLUE = [r'(?:Nov|Dec|Sept)\. \d{1,2}, \d{4}', r'Page \d+', r'Form \S+', r'\d+:\d\d(?::\d\d)?', r'Class [A-Z]\b', r'item \(i+\)', r'Item \(i+\)', r'Page \d+:']


class Card:
    def __init__(self, fontdir):
        self.fontdir, self.fonts = fontdir, {}
        for name, sha in FONTS.items():
            got = hashlib.sha256(open(os.path.join(fontdir, name), 'rb').read()).hexdigest()
            if got != sha:
                raise SystemExit(f'draw: {name} has sha256 {got}, not {sha}')
        self.img = Image.new('RGB', (W, H), PAPER)
        self.d = ImageDraw.Draw(self.img)
        self.strings = common.load()['strings']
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

    def put(self, sid, x, y, weight, size, fill, maxw, lead=1.2, max_lines=1):
        """One string of the record. Returns the bottom of its box."""
        r = self.strings[sid]
        self.used.add(sid)
        f = self.font(weight, size)
        lines = self.wrap(r['text'], f, maxw)
        widest = max(self.d.textlength(ln, font=f) for ln in lines)
        if len(lines) > max_lines or widest > maxw:
            raise SystemExit(f'draw: {sid} needs {len(lines)} lines of {widest:.0f}, {max_lines} of {maxw} allowed')
        if r['highlighted']:
            self.highlight(sid, lines, f, x, y, size, lead)
        for i, ln in enumerate(lines):
            self.d.text((x, y + i * size * lead), ln, font=f, fill=fill)
        bottom = y + (len(lines) - 1) * size * lead + size * 1.2
        box = [int(round(v)) for v in (x, y, x + widest, bottom)]
        if box[0] < 0 or box[2] > W or box[3] > H:
            raise SystemExit(f'draw: {sid} leaves the card')
        for bx, bid in self.boxes:
            if box[0] < bx[2] and bx[0] < box[2] and box[1] < bx[3] and bx[1] < box[3]:
                raise SystemExit(f'draw: {sid} overlaps {bid}')
        self.boxes.append((box, sid))
        self.elements.append((sid, r['kind'], r['text'], r['rests_on'], ','.join(map(str, box)), ' / '.join(lines), str(size)))
        return bottom

    def highlight(self, sid, lines, f, x, y, size, lead):
        for n, want in enumerate(self.strings[sid]['highlighted'].split(' | '), 1):
            self.one_highlight(f'{sid}-highlight-{n}', sid, want, lines, f, x, y, size, lead)

    def one_highlight(self, eid, sid, want, lines, f, x, y, size, lead):
        joined = ' '.join(lines)
        a = joined.find(want)
        if a < 0 or joined.count(want) != 1:
            raise SystemExit(f'draw: the highlighted words do not stand once in {sid}: {want}')
        z, pos = a + len(want), 0
        for i, ln in enumerate(lines):
            s, e = max(a - pos, 0), min(z - pos, len(ln))
            if s < e:
                x0 = x + self.d.textlength(ln[:s], font=f)
                x1 = x + self.d.textlength(ln[:e], font=f)
                yy = y + i * size * lead
                self.d.rectangle((x0 - 8, yy + size * 0.12, x1 + 8, yy + size * 1.16), fill=MARKER)
            pos += len(ln) + 1
        self.elements.append((eid, 'highlight', want, self.strings[sid]['rests_on'], '', '', ''))


def build(out, fontdir):
    k = Card(fontdir)
    d = k.d
    lower = 'lower-line' in k.strings
    col_bottom = COL_BOTTOM - (LOWER_H if lower else 0)
    d.rectangle((0, 0, W, 34), fill=RED)
    y = k.put('headline', M, 100, 'ExtraBold', 132, INK, W - 2 * M, lead=1.1, max_lines=3)
    if y > COL_TOP - 30:
        raise SystemExit(f'draw: the headline runs to {y:.0f}')
    # left: what the speaker said
    x0, x1 = M, M + LEFT_W
    d.rectangle((x0, COL_TOP, x1, col_bottom), fill=WHITE, outline=INK, width=6)
    w = LEFT_W - 2 * PAD
    y = k.put('left-head', x0 + PAD, COL_TOP + 50, 'ExtraBold', 84, RED, w)
    y = k.put('left-sub', x0 + PAD, y + 6, 'Regular', 64, MUTED, w, max_lines=2)
    y = k.put('left-who', x0 + PAD, y + 30, 'Regular', 64, MUTED, w, max_lines=4)
    d.line((x0 + PAD, y + 30, x1 - PAD, y + 30), fill=INK, width=4)
    y = k.put('left-lead', x0 + PAD, y + 56, 'Regular', 64, MUTED, w, max_lines=3)
    qsize = 80 if lower else 92
    y = k.put('left-quote', x0 + PAD, y + 30, 'SemiBold', qsize, INK, w, lead=1.22, max_lines=16)
    if y > col_bottom - 10:
        raise SystemExit(f'draw: the left column runs to {y:.0f}, past {col_bottom - 10}')
    # right: the prospectus
    x0, x1 = x1 + GAP, W - M
    d.rectangle((x0, COL_TOP, x1, col_bottom), fill=WHITE, outline=INK, width=6)
    w = x1 - x0 - 2 * PAD
    y = k.put('right-head', x0 + PAD, COL_TOP + 50, 'ExtraBold', 84, RED, w)
    y = k.put('right-sub', x0 + PAD, y + 6, 'Regular', 64, MUTED, w, max_lines=2) + 34
    rsize = 64 if lower else 68
    for r in ('r1', 'r2'):
        d.line((x0 + PAD, y, x1 - PAD, y), fill=INK, width=4)
        y += 26
        pw = k.d.textlength(k.strings[r + '-page']['text'], font=k.font('Bold', 64))
        k.put(r + '-page', x1 - PAD - pw - 1, y, 'Bold', 64, RED, pw + 1)
        y = k.put(r + '-lead', x0 + PAD, y, 'Regular', 64, MUTED, w - pw - 60)
        y = k.put(r + '-quote', x0 + PAD, y + 6, 'SemiBold', rsize, INK, w, lead=1.2, max_lines=14) + 20
        if r == 'r1':
            y = k.put('r1-other', x0 + PAD, y, 'Regular', 64, MUTED, w, max_lines=3) + 30
    if y > col_bottom - 10:
        raise SystemExit(f'draw: the right column runs to {y:.0f}, past {col_bottom - 10}')
    print(f'draw: right column ends at {y:.0f} of {col_bottom}')
    if lower:
        k.put('lower-line', M, col_bottom + 34, 'SemiBold', 64, INK, W - 2 * M, lead=1.2, max_lines=4)
    k.put('foot', M, 2862, 'Regular', 34, MUTED, W - 2 * M, max_lines=3)
    missing = set(k.strings) - k.used
    if missing:
        raise SystemExit(f'draw: strings not drawn: {sorted(missing)}')
    os.makedirs(out, exist_ok=True)
    k.img.save(os.path.join(out, 'figure.png'), format='PNG', optimize=False)
    with open(os.path.join(out, 'elements.tsv'), 'w', encoding='utf-8') as fh:
        fh.write('element_id\tkind\ttext\trests_on\tbox\tlines\tsize_px\n')
        for e in k.elements:
            fh.write('\t'.join(e) + '\n')
    print(f'draw: {len(k.elements)} elements, figure.png {W} x {H}')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--fonts', required=True)
    a = ap.parse_args()
    if os.path.exists(os.path.join(a.out, 'figure.png')):
        sys.exit(f'draw: {a.out}/figure.png exists; give a new folder')
    build(a.out, a.fonts)

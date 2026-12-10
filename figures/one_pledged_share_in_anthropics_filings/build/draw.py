"""Draw the card: one pledged share followed down six numbered stations, then a strip of three numbers.

    python3 -I -B build/draw.py --out DIR --fonts FONTDIR

Reads record/strings.tsv (every string printed) and record/cells.tsv (every station's mark, quotation, section and
number). Writes DIR/figure.png (3000 x 3000) and DIR/elements.tsv (every string and mark drawn: its id, kind, text,
what it rests on, its box, the lines it was set in and its type size in pixels). Stops if a string does not fit its
box, two boxes overlap, or the card runs past its foot. Nothing printed is typed here.
"""
import argparse
import csv
import hashlib
import os
import re
import sys

from PIL import Image, ImageDraw, ImageFont

ENTRY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = {
    'Inter-Regular.otf': 'd4f2b9e148059a15f014cb0f0b8fea8cd11bfa447dd483bedf1b0adc0e2ba799',
    'Inter-SemiBold.otf': '0a4d30778fa2dc239368d90fd854b88b27e7ede737450da72686a90eca66f02c',
    'Inter-Bold.otf': '9fc6261e817d0b1b2bf1953d8799bb1c837d11aeebbf83ae352e7b4d6de6425d',
    'Inter-ExtraBold.otf': 'db2643a54b9c2492e99cd70f73702906d1677aedde969f63bffd4cbc3789ad6d',
}
W = H = 3000
M = 110
PAPER, INK, MUTED, RED, RULE = '#f7f4ee', '#1b211e', '#5a625e', '#c8321f', '#d8d2c4'
MARK_W = 300                    # the column of marks
TX = M + MARK_W                 # where a station's words begin
TW = W - M - TX                 # their width
HALF_GAP = 60
STATIONS = ['1', '2', '3', '4', '5', '6']
# no break inside a date, a dollar amount, a section number or a share class
GLUE = [r'(?:Jan|Feb|March|April|May|June|July|Aug|Sept|Oct|Nov|Dec)\.? \d{1,2}, \d{4}', r'\$[\d.,]+ billion',
        r'sec\. \d+\([a-z]+\)', r'Class [A-Z]\b', r'Form [\w()-]+', r'Exhibits? 10\.\d+', r'S-1 on']


def read_tsv(path):
    with open(path, encoding='utf-8', newline='') as fh:
        return list(csv.DictReader(fh, delimiter='\t', quoting=csv.QUOTE_NONE))


class Card:
    def __init__(self, fontdir):
        self.fontdir, self.fonts = fontdir, {}
        for name, sha in FONTS.items():
            got = hashlib.sha256(open(os.path.join(fontdir, name), 'rb').read()).hexdigest()
            if got != sha:
                raise SystemExit(f'draw: {name} has sha256 {got}, not {sha}')
        self.img = Image.new('RGB', (W, H), PAPER)
        self.d = ImageDraw.Draw(self.img)
        self.strings = {r['string_id']: r for r in read_tsv(os.path.join(ENTRY, 'record/strings.tsv'))}
        self.cells = {r['cell_id']: r for r in read_tsv(os.path.join(ENTRY, 'record/cells.tsv'))}
        self.elements, self.boxes, self.used = [], [], set()

    def font(self, weight, size):
        if (weight, size) not in self.fonts:
            self.fonts[(weight, size)] = ImageFont.truetype(os.path.join(self.fontdir, f'Inter-{weight}.otf'), size)
        return self.fonts[(weight, size)]

    def wrap(self, text, f, maxw):
        glued = text
        for rx in GLUE:
            glued = re.sub(rx, lambda m: m.group(0).replace(' ', ' '), glued)
        lines, cur = [], ''
        for w in glued.split(' '):
            t = (cur + ' ' + w).strip()
            if cur and self.d.textlength(t, font=f) > maxw:
                lines.append(cur)
                cur = w
            else:
                cur = t
        lines.append(cur)
        return [ln.replace(' ', ' ') for ln in lines]

    def add(self, eid, kind, text, rests, box, lines='', size=''):
        x0, y0, x1, y1 = [int(round(v)) for v in box]
        if x0 < 0 or y0 < 0 or x1 > W or y1 > H:
            raise SystemExit(f'draw: {eid} leaves the card: {box}')
        for (bx0, by0, bx1, by1, bid) in self.boxes:
            if x0 < bx1 and bx0 < x1 and y0 < by1 and by0 < y1:
                raise SystemExit(f'draw: {eid} overlaps {bid}')
        self.boxes.append((x0, y0, x1, y1, eid))
        self.elements.append((eid, kind, text, rests, f'{x0},{y0},{x1},{y1}', lines, str(size)))

    def height(self, text, weight, size, maxw, lead=1.2):
        n = len(self.wrap(text, self.font(weight, size), maxw))
        return (n - 1) * size * lead + size * 1.2

    def put(self, eid, kind, text, rests, x, y, weight, size, fill, maxw, lead=1.2, max_lines=3, draw=True):
        f = self.font(weight, size)
        lines = self.wrap(text, f, maxw)
        if len(lines) > max_lines:
            raise SystemExit(f'draw: {eid} needs {len(lines)} lines, {max_lines} allowed')
        widest = 0
        for i, ln in enumerate(lines):
            w = self.d.textlength(ln, font=f)
            if w > maxw:
                raise SystemExit(f'draw: a line of {eid} is {w:.0f} wide, {maxw} allowed')
            widest = max(widest, w)
            self.d.text((x, y + i * size * lead), ln, font=f, fill=fill)
        h = (len(lines) - 1) * size * lead + size * 1.2
        self.add(eid, kind, text, rests, (x, y, x + widest, y + h), ' / '.join(lines), size)
        return y + h

    def s(self, sid, *a, **k):
        r = self.strings[sid]
        self.used.add(sid)
        return self.put(sid, r['kind'], r['text'], (sid + ' ' + r['rests_on']).strip(), *a, **k)

    # ---- marks: drawn shapes, one per station half; filled for what a filing says, hollow for what is not public
    def mark(self, cid, kind, cx, cy, r=78):
        d = self.d
        filled = self.cells[cid]['mark'] == 'filled'
        if kind == 'hollow' or not filled:
            if self.cells[cid]['mark'] != 'hollow':
                raise SystemExit(f'draw: {cid} drawn hollow, record says {self.cells[cid]["mark"]}')
            d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=INK, width=12)
            d.line((cx - r * 0.45, cy + r * 0.45, cx + r * 0.45, cy - r * 0.45), fill=INK, width=12)
        elif kind == 'share':          # a share and its vote: a coin beside a ballot slip with a tick
            d.ellipse((cx - r, cy - r * 0.8, cx + r * 0.6, cy + r * 0.8), fill=INK)
            d.rectangle((cx + r * 0.05, cy - r * 0.35, cx + r * 1.05, cy + r * 0.75), fill=PAPER, outline=INK, width=8)
            d.line([(cx + r * 0.25, cy + r * 0.2), (cx + r * 0.5, cy + r * 0.5), (cx + r * 0.9, cy - r * 0.1)], fill=RED, width=12, joint='curve')
        elif kind == 'stamp':          # an approval stamp
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=INK)
            k = r / 56
            d.line([(cx - 24 * k, cy + 2 * k), (cx - 6 * k, cy + 20 * k), (cx + 26 * k, cy - 18 * k)], fill=PAPER, width=int(12 * k), joint='curve')
        elif kind == 'fork-a':         # the arrow that goes on with the employee
            d.line((cx - r, cy, cx + r * 0.6, cy), fill=INK, width=16)
            d.polygon([(cx + r * 0.5, cy - r * 0.4), (cx + r * 1.1, cy), (cx + r * 0.5, cy + r * 0.4)], fill=INK)
        elif kind == 'fork-b':         # the arrow that goes on with the match
            d.line((cx - r, cy, cx + r * 0.6, cy), fill=INK, width=16)
            d.polygon([(cx + r * 0.5, cy - r * 0.4), (cx + r * 1.1, cy), (cx + r * 0.5, cy + r * 0.4)], fill=INK)
            for i in range(3):
                d.ellipse((cx - r + i * r * 0.55, cy - r * 0.95, cx - r + i * r * 0.55 + r * 0.45, cy - r * 0.5), fill=MUTED)
        elif kind == 'ballot':         # an unmarked ballot held above a closed box: the right to vote, no vote cast
            d.rectangle((cx - r, cy + r * 0.15, cx + r, cy + r), fill=INK)
            d.rectangle((cx - r * 1.08, cy + r * 0.05, cx + r * 1.08, cy + r * 0.22), fill=INK)
            d.rectangle((cx - r * 0.42, cy - r * 1.04, cx + r * 0.42, cy - r * 0.24), fill=PAPER, outline=INK, width=8)
            for i in range(3):         # the empty lines of the slip; no tick on it
                yy = cy - r * 0.84 + i * r * 0.18
                d.line((cx - r * 0.24, yy, cx + r * 0.24, yy), fill=MUTED, width=5)
            d.rectangle((cx - r * 0.22, cy - r * 0.46, cx - r * 0.04, cy - r * 0.32), outline=INK, width=5)
        elif kind == 'doors':          # two kinds of body: two plain buildings in one ink, each with its label under it
            f = self.font('Bold', SIZE['label'])
            lw = max(d.textlength(self.strings[cid + '-mark-' + k]['text'], font=f) for k in ('c3', 'c4'))
            centres = (M + lw / 2 + 4, TX - 16 - lw / 2)
            bw = min(lw - 16, 118)
            for mid in centres:
                x0 = mid - bw / 2
                d.polygon([(x0 - 8, cy - r * 0.42), (mid, cy - r * 0.98), (x0 + bw + 8, cy - r * 0.42)], fill=INK)
                d.rectangle((x0, cy - r * 0.42, x0 + bw, cy + r * 0.55), fill=INK)
                for j in range(3):     # columns of the front, in the paper's colour
                    xx = x0 + bw * (0.22 + 0.28 * j)
                    d.rectangle((xx - 5, cy - r * 0.25, xx + 5, cy + r * 0.42), fill=PAPER)
        elif kind == 'envelope':       # a notice to the company
            d.rectangle((cx - r, cy - r * 0.6, cx + r, cy + r * 0.6), fill=INK)
            d.line([(cx - r, cy - r * 0.6), (cx, cy + r * 0.1), (cx + r, cy - r * 0.6)], fill=PAPER, width=10)
        else:
            raise SystemExit(f'draw: no mark {kind}')
        if kind == 'doors':
            self.add(cid + '-mark', 'mark', self.cells[cid]['mark'] + ' ' + kind, cid, (M, cy - r * 1.0, TX - 8, cy + r * 0.58))
            for mid, k in zip(centres, ('c3', 'c4')):
                sid = cid + '-mark-' + k
                tw = d.textlength(self.strings[sid]['text'], font=f)
                self.s(sid, mid - tw / 2, cy + r * 0.66, 'Bold', SIZE['label'], INK, tw + 1, max_lines=1)
        else:
            self.add(cid + '-mark', 'mark', self.cells[cid]['mark'] + ' ' + kind, cid, (cx - r * 1.1, cy - r * 1.05, cx + r * 1.12, cy + r * 1.02))

    def badge(self, st, x, y, rests):
        f = self.font('ExtraBold', 58)
        self.d.ellipse((x, y, x + 84, y + 84), fill=RED)
        w = self.d.textlength(st, font=f)
        self.d.text((x + 42 - w / 2, y + 6), st, font=f, fill=PAPER)
        self.add('station-' + st, 'station number', st, rests, (x, y, x + 84, y + 84), '', 58)


MARKS = {'S1': 'share', 'S2': 'stamp', 'S3A': 'fork-a', 'S3B': 'fork-b', 'S4': 'ballot', 'S5': 'doors', 'S6A': 'envelope', 'S6B': 'hollow'}
# Type: every line meant to be read is set at 39 px or more (a line of 46.8 px at 3000 wide, 8.7 px at 560 wide);
# the sections and the source line are the fine print, set at 26 px or more (a line of 31.2 px).
READ, FINE = 39, 26
SIZE = dict(who=70, what=50, detail=READ, quote=READ, section=FINE, label=READ)
HSIZE = dict(who=62, what=44, detail=READ, quote=READ, section=FINE)


def station_block(k, cid, x, y, width, sz, draw=True):
    """A station or a half: who, what, detail (if any), the quotation, its section. Returns the bottom."""
    c = k.cells[cid]
    y = k.s(cid + '-who', x, y, 'ExtraBold', sz['who'], INK, width, max_lines=1) + 4
    y = k.s(cid + '-what', x, y, 'SemiBold', sz['what'], INK, width, max_lines=2) + 6
    if cid + '-detail' in k.strings:
        y = k.s(cid + '-detail', x, y, 'Regular', sz['detail'], MUTED, width, max_lines=2) + 6
    if c['words']:
        y = k.put(cid + '-quote', 'quote', '"' + c['words'] + '"', cid, x, y, 'Regular', sz['quote'], INK, width, max_lines=3) + 4
    return k.put(cid + '-section', 'section', c['section'], cid, x, y, 'Regular', sz['section'], MUTED, width, max_lines=2)


HEAD = 84          # the headline: three lines at most
NUM = 104          # the three numbers of the strip, one size
GAP = (8, 10)      # under a station, then under its rule


def build(out, fontdir):
    k = Card(fontdir)
    d = k.d
    y = M - 20
    kw = k.d.textlength(k.strings['key']['text'], font=k.font('Regular', READ))
    k.s('key', W - M - kw, y + 6, 'Regular', READ, MUTED, kw + 1, max_lines=1)
    y = k.s('kicker', M, y, 'Bold', 46, RED, W - 2 * M - kw - 60, max_lines=1) + 12
    y = k.s('headline', M, y, 'ExtraBold', HEAD, INK, W - 2 * M, lead=1.07, max_lines=3) + 14
    y = k.s('subline', M, y, 'Regular', 40, MUTED, W - 2 * M, max_lines=1) + 16
    d.line((M, y, W - M, y), fill=INK, width=5)
    rows_top = y
    y += 16
    for st in STATIONS:
        halves = [c for c in ('S' + st, 'S' + st + 'A', 'S' + st + 'B') if c in k.cells]
        top = y
        k.badge(st, M, top + 4, ' '.join(halves))
        if len(halves) == 1:
            cid = halves[0]
            bottom = station_block(k, cid, TX, top, TW, SIZE)
            k.mark(cid, MARKS[cid], M + 190, (top + bottom) / 2 + (0 if MARKS[cid] == 'doors' else 20))
        else:
            hw = (W - M - (M + 120) - HALF_GAP) // 2
            bottoms = []
            for i, cid in enumerate(halves):
                x0 = M + 120 + i * (hw + HALF_GAP)
                mx = x0 + 70
                k.mark(cid, MARKS[cid], mx - 10, top + 52, r=48)
                bottoms.append(station_block(k, cid, x0 + 145, top, hw - 145, HSIZE))
            bottom = max(bottoms)
        y = bottom + GAP[0]
        if st != STATIONS[-1]:
            d.line((M, y, W - M, y), fill=RULE, width=3)
            y += GAP[1]
    d.line((M, y, W - M, y), fill=INK, width=5)
    rows_bottom = y
    # the strip of three numbers
    y += 14
    colw = (W - 2 * M) // 3
    strip_bottom = y
    for i, (cid, fill) in enumerate((('N1', RED), ('N2', INK), ('N3', INK))):
        x = M + i * colw
        yy = k.put(cid + '-value', 'number', k.cells[cid]['value'], cid, x, y, 'ExtraBold', NUM, fill, colw - 40, max_lines=1)
        yy = k.s(cid + '-label', x, yy + 2, 'SemiBold', READ, INK, colw - 50, max_lines=3)
        yy = k.put(cid + '-section', 'section', k.cells[cid]['section'], cid, x, yy + 4, 'Regular', FINE, MUTED, colw - 50, max_lines=1)
        strip_bottom = max(strip_bottom, yy)
    y = strip_bottom + 10
    d.line((M, y, W - M, y), fill=RULE, width=3)
    y += 10
    y = k.s('foot-1', M, y, 'Regular', FINE + 2, MUTED, W - 2 * M, max_lines=1) + 4
    y = k.s('foot-2', M, y, 'Regular', READ, INK, W - 2 * M, max_lines=2) + 4
    y = k.s('foot-3', M, y, 'SemiBold', READ, INK, W - 2 * M, max_lines=1)
    if y > H - 30:
        raise SystemExit(f'draw: the foot runs to {y:.0f}, past {H - 30}')
    share = (strip_bottom - rows_top) / H
    missing = set(k.strings) - k.used
    if missing:
        raise SystemExit(f'draw: strings not drawn: {sorted(missing)}')
    os.makedirs(out, exist_ok=True)
    k.img.save(os.path.join(out, 'figure.png'), format='PNG', optimize=False)
    with open(os.path.join(out, 'elements.tsv'), 'w', encoding='utf-8') as fh:
        fh.write('element_id\tkind\ttext\trests_on\tbox\tlines\tsize_px\n')
        for e in k.elements:
            fh.write('\t'.join(e) + '\n')
    print(f'draw: {len(k.elements)} elements, figure.png {W} x {H}; stations and numbers {100 * share:.0f}% of the height; foot ends at {y:.0f}')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--fonts', required=True)
    a = ap.parse_args()
    if os.path.exists(os.path.join(a.out, 'figure.png')):
        sys.exit(f'draw: {a.out}/figure.png exists; give a new folder')
    build(a.out, a.fonts)

"""Draw the card: four texts as columns, seven provisions as rows, one mark per cell, and one small note under the
two hollow marks of row 1 (what those two texts require in that place).

    python3 -I -B build/draw.py --out DIR --fonts FONTDIR

Reads record/strings.tsv (every string printed) and record/cells.tsv (every mark; a number is the cell's own
value, read from its words). Writes DIR/figure.png (3000 x 3000) and DIR/elements.tsv (every string and mark
drawn, with the strings and cells it rests on and its box). Stops if a string does not fit its box or two boxes
overlap. Nothing printed is typed here: every string comes from strings.tsv, every mark and number from cells.tsv.
"""
import argparse
import csv
import hashlib
import os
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
PAPER, INK, MUTED, HOLLOW, RED, TINT, RULE = '#f7f4ee', '#1b211e', '#5a625e', '#9ea39f', '#c8321f', '#f6dfd5', '#d8d2c4'
LABEL_W = 860
COL_W = (W - 2 * M - LABEL_W) // 4
GRID_TOP = 760          # top of the column heads
HEAD_H = 290            # height of the column heads
ROW_H = 226
LAB_SIZE, LAB_LEAD = 52, 1.08     # row labels
SUB_SIZE, SUB_LEAD = 34, 1.12     # their sub-labels
SUB_GAP = 5
ROWS = ['R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'R7']
COLS = ['A', 'B', 'C', 'D']
LABEL_OF = {'R1': ('T30', 'T31'), 'R2': ('T32', 'T33'), 'R3': ('T34', 'T35'), 'R4': ('T36', 'T37'),
            'R5': ('T38', 'T39'), 'R6': ('T40', 'T41'), 'R7': ('T42', 'T43')}
HEADS = {'A': ('T10', 'T14', 'T18'), 'B': ('T11', 'T15', 'T19'), 'C': ('T12', 'T16', 'T20'), 'D': ('T13', 'T17', 'T21')}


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
        key = (weight, size)
        if key not in self.fonts:
            self.fonts[key] = ImageFont.truetype(os.path.join(self.fontdir, f'Inter-{weight}.otf'), size)
        return self.fonts[key]

    def width(self, text, f):
        return self.d.textlength(text, font=f)

    def wrap(self, text, f, maxw, balance=False):
        lines = self._greedy(text, f, maxw)
        if balance and len(lines) == 2:
            words = text.split(' ')
            best = None
            for i in range(1, len(words)):
                a, b = ' '.join(words[:i]), ' '.join(words[i:])
                w = max(self.width(a, f), self.width(b, f))
                if w <= maxw and (best is None or w < best[0]):
                    best = (w, [a, b])
            lines = best[1]
        return lines

    def _greedy(self, text, f, maxw):
        lines, cur = [], ''
        for w in text.split(' '):
            t = (cur + ' ' + w).strip()
            if cur and self.width(t, f) > maxw:
                lines.append(cur)
                cur = w
            else:
                cur = t
        lines.append(cur)
        return lines

    def add(self, kind, text, rests, box):
        x0, y0, x1, y1 = [int(round(v)) for v in box]
        if x0 < 0 or y0 < 0 or x1 > W or y1 > H:
            raise SystemExit(f'draw: {kind} "{text}" leaves the card: {box}')
        for (bx0, by0, bx1, by1, bt) in self.boxes:
            if x0 < bx1 and bx0 < x1 and y0 < by1 and by0 < y1:
                raise SystemExit(f'draw: "{text}" overlaps "{bt}"')
        self.boxes.append((x0, y0, x1, y1, text))
        self.elements.append((kind, text, rests, f'{x0},{y0},{x1},{y1}'))

    def height(self, sid, weight, size, maxw, lead, balance=False):
        n = len(self.wrap(self.strings[sid]['text'], self.font(weight, size), maxw, balance))
        return (n - 1) * size * lead + size * 1.2

    def text(self, sid, x, y, weight, size, fill, maxw, align='left', lead=1.22, max_lines=9, balance=False):
        s = self.strings[sid]
        self.used.add(sid)
        f = self.font(weight, size)
        lines = self.wrap(s['text'], f, maxw, balance)
        if len(lines) > max_lines:
            raise SystemExit(f'draw: {sid} needs {len(lines)} lines, {max_lines} allowed')
        widest = 0
        for i, ln in enumerate(lines):
            w = self.width(ln, f)
            if w > maxw:
                raise SystemExit(f'draw: {sid} line "{ln}" is {w:.0f} wide, {maxw} allowed')
            widest = max(widest, w)
            lx = x if align == 'left' else x + (maxw - w) / 2
            self.d.text((lx, y + i * size * lead), ln, font=f, fill=fill)
        x0 = x if align == 'left' else x + (maxw - widest) / 2
        h = (len(lines) - 1) * size * lead + size * 1.2
        self.add('string', s['text'], sid + (' ' + s['rests_on'] if s['rests_on'] else ''), (x0, y, x0 + widest, y + h))
        return y + h

    def mark(self, cid, cx, cy, r=56):
        c = self.cells[cid]
        if c['mark'] == 'filled':
            self.d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=INK)
            k = r / 56
            self.d.line([(cx - 24 * k, cy + 2 * k), (cx - 6 * k, cy + 20 * k), (cx + 26 * k, cy - 18 * k)],
                        fill=PAPER, width=int(12 * k), joint='curve')
        elif c['mark'] == 'hollow':
            self.d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=HOLLOW, width=8)
        else:
            raise SystemExit(f'draw: {cid} is not a mark cell')
        self.add('mark', c['mark'], cid, (cx - r, cy - r, cx + r, cy + r))


def build(out, fontdir):
    k = Card(fontdir)
    d = k.d
    x_grid = M + LABEL_W
    colx = {c: x_grid + i * COL_W for i, c in enumerate(COLS)}
    grid_bottom = GRID_TOP + HEAD_H + ROW_H * len(ROWS)
    # the column of the House text, tinted
    d.rectangle((colx['D'], GRID_TOP - 70, colx['D'] + COL_W, grid_bottom), fill=TINT)

    y = M
    y = k.text('T01', M, y, 'Bold', 50, RED, W - 2 * M) + 16
    for sid in ('T02', 'T02b', 'T02c'):   # the headline: a sentence to a line
        y = k.text(sid, M, y, 'ExtraBold', 92, INK, W - 2 * M, lead=1.12, max_lines=1) + 2
    y += 20
    y = k.text('T03', M, y, 'Regular', 50, MUTED, W - 2 * M, lead=1.3, max_lines=3)
    if y > GRID_TOP - 90:
        raise SystemExit(f'draw: the top runs to {y:.0f}, into the grid')

    # group heads over the columns
    k.text('T04', colx['A'], GRID_TOP - 60, 'Bold', 40, MUTED, COL_W, align='center')
    d.line((colx['A'] + 30, GRID_TOP - 6, colx['A'] + COL_W - 30, GRID_TOP - 6), fill=MUTED, width=4)
    k.text('T04b', colx['B'], GRID_TOP - 60, 'Bold', 40, MUTED, 2 * COL_W, align='center')
    d.line((colx['B'] + 30, GRID_TOP - 6, colx['C'] + COL_W - 30, GRID_TOP - 6), fill=MUTED, width=4)
    k.text('T05', colx['D'], GRID_TOP - 60, 'Bold', 40, RED, COL_W, align='center')
    for c in COLS:
        a, b, w = HEADS[c]
        fill = RED if c == 'D' else INK
        k.text(a, colx[c] + 10, GRID_TOP + 22, 'ExtraBold', 66, fill, COL_W - 20, align='center', max_lines=1)
        k.text(b, colx[c] + 10, GRID_TOP + 112, 'Bold', 48, INK, COL_W - 20, align='center', max_lines=1)
        k.text(w, colx[c] + 10, GRID_TOP + 180, 'Regular', 38, MUTED, COL_W - 20, align='center', max_lines=2, balance=True)

    top = GRID_TOP + HEAD_H
    d.line((M, top, W - M, top), fill=INK, width=5)
    for i, r in enumerate(ROWS):
        ry = top + i * ROW_H
        if i:
            d.line((M, ry, W - M, ry), fill=RULE, width=3)
        lab, sub = LABEL_OF[r]
        # the label and its sub-label, as one block centred in the row (two lines each at most)
        block = (k.height(lab, 'Bold', LAB_SIZE, LABEL_W - 40, LAB_LEAD, True) + SUB_GAP
                 + k.height(sub, 'Regular', SUB_SIZE, LABEL_W - 40, SUB_LEAD, True))
        y0 = max(ry + 12, ry + (ROW_H - block) / 2)
        yy = k.text(lab, M, y0, 'Bold', LAB_SIZE, INK, LABEL_W - 40, lead=LAB_LEAD, max_lines=2, balance=True)
        yb = k.text(sub, M, yy + SUB_GAP, 'Regular', SUB_SIZE, MUTED, LABEL_W - 40, lead=SUB_LEAD, max_lines=2, balance=True)
        if yb > ry + ROW_H - 6:
            raise SystemExit(f'draw: the label of {r} runs to {yb:.0f}, past its row ({ry + ROW_H})')
        cy = ry + ROW_H / 2
        for c in COLS:
            cx = colx[c] + COL_W / 2
            cid = f'{r}-{c}'
            cell = k.cells[cid]
            if cell['mark'] == 'number':
                # a value: its number large with its unit beside it, or its word
                parts = cell['value'].split(' ')
                f = k.font('ExtraBold', 104 if len(parts) == 2 else 84)
                fu = k.font('Bold', 44)
                w = k.width(parts[0], f)
                u = 14 + k.width(parts[1], fu) if len(parts) == 2 else 0
                x0 = cx - (w + u) / 2
                fill = RED if c == 'D' else INK
                base = cy + 38 if len(parts) == 2 else cy + 26
                d.text((x0, base), parts[0], font=f, fill=fill, anchor='ls')
                if u:
                    d.text((x0 + w + 14, base), parts[1], font=fu, fill=fill, anchor='ls')
                k.add('number', cell['value'], cid, (x0, base - 88, x0 + w + u, base + 24))
            else:
                k.mark(cid, cx, cy)
        if r == 'R1':
            # what the two later texts require in the place of location verification: one small note under their
            # two hollow marks, centred on the line between their columns
            nb = k.text('T44', colx['C'] + 10, cy + 56 + 6, 'Regular', 34, MUTED, 2 * COL_W - 20, align='center', max_lines=1)
            if nb > ry + ROW_H - 6:
                raise SystemExit(f'draw: the note of {r} runs to {nb:.0f}, past its row ({ry + ROW_H})')
    d.line((M, grid_bottom, W - M, grid_bottom), fill=INK, width=5)

    # legend and foot
    fy = grid_bottom + 44
    lx = M
    d.ellipse((lx, fy + 2, lx + 44, fy + 46), fill=INK)
    d.line([(lx + 13, fy + 25), (lx + 20, fy + 32), (lx + 33, fy + 17)], fill=PAPER, width=5)
    k.add('mark', 'filled', 'legend', (lx, fy + 2, lx + 44, fy + 46))
    k.text('T50', lx + 60, fy, 'Bold', 40, INK, 500, max_lines=1)
    lx2 = lx + 60 + k.width(k.strings['T50']['text'], k.font('Bold', 40)) + 70
    d.ellipse((lx2, fy + 2, lx2 + 44, fy + 46), outline=HOLLOW, width=6)
    k.add('mark', 'hollow', 'legend', (lx2, fy + 2, lx2 + 44, fy + 46))
    k.text('T51', lx2 + 60, fy, 'Bold', 40, INK, 600, max_lines=1)
    yy = k.text('T52', M, fy + 74, 'Regular', 36, INK, W - 2 * M, max_lines=1)
    yy = k.text('T53', M, yy + 6, 'Regular', 32, MUTED, W - 2 * M, max_lines=2, lead=1.25)
    k.text('T54', M, yy + 6, 'Regular', 32, MUTED, W - 2 * M, max_lines=1)

    missing = set(k.strings) - k.used
    if missing:
        raise SystemExit(f'draw: strings not drawn: {sorted(missing)}')
    os.makedirs(out, exist_ok=True)
    k.img.save(os.path.join(out, 'figure.png'), format='PNG', optimize=False)
    with open(os.path.join(out, 'elements.tsv'), 'w', encoding='utf-8') as fh:
        fh.write('element_id\tkind\ttext\trests_on\tbox\n')
        for i, (kind, text, rests, box) in enumerate(k.elements, 1):
            fh.write(f'E{i:02d}\t{kind}\t{text}\t{rests}\t{box}\n')
    print(f'draw: {len(k.elements)} elements, figure.png {W} x {H}')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--fonts', required=True)
    a = ap.parse_args()
    if os.path.exists(os.path.join(a.out, 'figure.png')):
        sys.exit(f'draw: {a.out}/figure.png exists; give a new folder')
    build(a.out, a.fonts)

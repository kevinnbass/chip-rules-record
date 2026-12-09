"""Draw the card: four texts as columns, eight provisions as rows, one mark per cell.

    python3 -I -B build/draw.py --out DIR --fonts FONTDIR

Reads record/strings.tsv (every string printed) and record/cells.tsv (every mark; a number is the cell's own
value, read from its words; a word cell prints its own value, with a small line from strings.tsv under it). Writes DIR/figure.png (3000 x 3000) and DIR/elements.tsv (every string and mark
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
LABEL_W = 940
COL_W = (W - 2 * M - LABEL_W) // 4
GRID_TOP = 800          # top of the column heads
HEAD_H = 270            # height of the column heads
ROW_H = 198
ROWS = ['R1', 'R2', 'R3', 'R4', 'R5', 'R6', 'R7', 'R8']
COLS = ['A', 'B', 'C', 'D']
LABEL_OF = {'R1': ('T30', 'T31'), 'R2': ('T32', 'T33'), 'R3': ('T34', 'T35'), 'R4': ('T36', 'T37'),
            'R5': ('T38', 'T39'), 'R6': ('T40', 'T41'), 'R7': ('T42', 'T43'), 'R8': ('T44', 'T45')}
HEADS = {'A': ('T10', 'T14', 'T18'), 'B': ('T11', 'T15', 'T19'), 'C': ('T12', 'T16', 'T20'), 'D': ('T13', 'T17', 'T21')}
UNIT_OF = {'R2': 'T47', 'R6': 'T48'}          # the unit printed beside the numbers of a row
NOTE_OF = {'R2-B': 'T49', 'R2-D': 'T56'}      # a note printed under one number
TAG_OF = {'R4-D': 'T46', 'R5-D': 'T57'}       # a tag printed beside one mark
CELLNOTE_OF = {'R1-C': 'T58'}                # the small line under a word cell
# element ids are fixed ids of the element table: an element keeps its id whenever the card is drawn again, an id
# that went stays unused, and a new element takes the next free id after the last fixed id (E82), in the order below
LAST_FIXED_ID = 82
RETIRED = {22}                                # E22: the hollow mark of R1-C, drawn in an earlier version of this card; now the word cell
LATER = [('word', 'R1-C'), ('string', 'T58')]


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

    def wrap(self, text, f, maxw):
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

    def text(self, sid, x, y, weight, size, fill, maxw, align='left', lead=1.22, max_lines=9):
        s = self.strings[sid]
        self.used.add(sid)
        f = self.font(weight, size)
        lines = self.wrap(s['text'], f, maxw)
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

    def mark(self, cid, cx, cy, r=52):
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
    y = k.text('T02', M, y, 'ExtraBold', 90, INK, W - 2 * M, lead=1.1, max_lines=3) + 24
    y = k.text('T03', M, y, 'Regular', 46, MUTED, W - 2 * M, lead=1.28, max_lines=3)
    if y > GRID_TOP - 84:
        raise SystemExit(f'draw: the top runs to {y:.0f}, into the grid')

    # group heads over the columns
    k.text('T04', colx['A'], GRID_TOP - 60, 'Bold', 40, MUTED, 3 * COL_W, align='center')
    d.line((colx['A'] + 30, GRID_TOP - 6, colx['C'] + COL_W - 30, GRID_TOP - 6), fill=MUTED, width=4)
    k.text('T05', colx['D'], GRID_TOP - 60, 'Bold', 40, RED, COL_W, align='center')
    for c in COLS:
        a, b, w = HEADS[c]
        fill = RED if c == 'D' else INK
        k.text(a, colx[c] + 10, GRID_TOP + 18, 'ExtraBold', 62, fill, COL_W - 20, align='center', max_lines=1)
        k.text(b, colx[c] + 10, GRID_TOP + 102, 'Bold', 44, INK, COL_W - 20, align='center', max_lines=1)
        k.text(w, colx[c] + 10, GRID_TOP + 166, 'Regular', 36, MUTED, COL_W - 20, align='center', max_lines=2)

    top = GRID_TOP + HEAD_H
    d.line((M, top, W - M, top), fill=INK, width=5)
    for i, r in enumerate(ROWS):
        ry = top + i * ROW_H
        if i:
            d.line((M, ry, W - M, ry), fill=RULE, width=3)
        lab, sub = LABEL_OF[r]
        yy = k.text(lab, M, ry + 24, 'Bold', 50, INK, LABEL_W - 40, lead=1.1, max_lines=2)
        yb = k.text(sub, M, yy + 4, 'Regular', 35, MUTED, LABEL_W - 40, lead=1.15, max_lines=2)
        if yb > ry + ROW_H - 6:
            raise SystemExit(f'draw: the label of {r} runs to {yb:.0f}, past its row ({ry + ROW_H})')
        cy = ry + ROW_H / 2
        for c in COLS:
            cx = colx[c] + COL_W / 2
            cid = f'{r}-{c}'
            cell = k.cells[cid]
            if cell['mark'] == 'number':
                f = k.font('ExtraBold', 92)
                fu = k.font('Bold', 38)
                unit = UNIT_OF[r]
                txt = cell['value']
                w = k.width(txt, f)
                u = k.width(k.strings[unit]['text'], fu)
                x0 = cx - (w + 12 + u) / 2
                note = NOTE_OF.get(cid)
                ny = ry + (6 if note else (ROW_H - 112) / 2 - 10)
                d.text((x0, ny), txt, font=f, fill=RED if c == 'D' else INK)
                k.add('number', txt, cid, (x0, ny + 8, x0 + w, ny + 112))
                k.text(unit, x0 + w + 12, ny + 56, 'Bold', 38, INK, u + 2, max_lines=1)
                if note:
                    nb = k.text(note, colx[c] + 14, ny + 114, 'Regular', 30, MUTED, COL_W - 28, align='center', lead=1.1, max_lines=2)
                    if nb > ry + ROW_H - 4:
                        raise SystemExit(f'draw: the note of {cid} runs to {nb:.0f}, past its row ({ry + ROW_H})')
            elif cell['mark'] == 'word':
                # a word cell: the cell's own value in large type, its small line from strings.tsv under it
                fw = k.font('ExtraBold', 58)
                txt = cell['value']
                w = k.width(txt, fw)
                if w > COL_W - 24:
                    raise SystemExit(f'draw: the word of {cid} is {w:.0f} wide, {COL_W - 24} allowed')
                wy = cy - 62
                d.text((cx - w / 2, wy), txt, font=fw, fill=RED if c == 'D' else INK)
                k.add('word', txt, cid, (cx - w / 2, wy + 6, cx + w / 2, wy + 72))
                nb = k.text(CELLNOTE_OF[cid], colx[c] + 12, wy + 84, 'Regular', 32, MUTED, COL_W - 24, align='center', max_lines=1)
                if nb > ry + ROW_H - 4:
                    raise SystemExit(f'draw: the small line of {cid} runs to {nb:.0f}, past its row ({ry + ROW_H})')
            else:
                k.mark(cid, cx, cy)
                if cid in TAG_OF:
                    tx = cx + 70
                    k.text(TAG_OF[cid], tx, cy - 20, 'Bold', 34, RED, colx[c] + COL_W - tx - 6, max_lines=1)
    d.line((M, grid_bottom, W - M, grid_bottom), fill=INK, width=5)

    # legend and foot
    fy = grid_bottom + 40
    lx = M
    d.ellipse((lx, fy + 2, lx + 44, fy + 46), fill=INK)
    d.line([(lx + 13, fy + 25), (lx + 20, fy + 32), (lx + 33, fy + 17)], fill=PAPER, width=5)
    k.add('mark', 'filled', 'legend', (lx, fy + 2, lx + 44, fy + 46))
    k.text('T50', lx + 60, fy, 'Bold', 40, INK, 500, max_lines=1)
    lx2 = lx + 60 + k.width(k.strings['T50']['text'], k.font('Bold', 40)) + 70
    d.ellipse((lx2, fy + 2, lx2 + 44, fy + 46), outline=HOLLOW, width=6)
    k.add('mark', 'hollow', 'legend', (lx2, fy + 2, lx2 + 44, fy + 46))
    k.text('T51', lx2 + 60, fy, 'Bold', 40, INK, 600, max_lines=1)
    yy = k.text('T52', M, fy + 70, 'Regular', 35, INK, W - 2 * M, max_lines=1)
    yy = k.text('T53', M, yy + 4, 'Regular', 31, MUTED, W - 2 * M, max_lines=2, lead=1.25)
    yy = k.text('T54', M, yy + 4, 'Regular', 31, MUTED, W - 2 * M, max_lines=1)
    if yy > H - 40:
        raise SystemExit(f'draw: the foot runs to {yy:.0f}')

    missing = set(k.strings) - k.used
    if missing:
        raise SystemExit(f'draw: strings not drawn: {sorted(missing)}')
    os.makedirs(out, exist_ok=True)
    k.img.save(os.path.join(out, 'figure.png'), format='PNG', optimize=False)
    with open(os.path.join(out, 'elements.tsv'), 'w', encoding='utf-8') as fh:
        fh.write('element_id\tkind\ttext\trests_on\tbox\n')
        ids, n = [], 0
        for kind, text, rests, box in k.elements:
            later = (kind, rests.split()[0]) in LATER
            if later:
                ids.append(LAST_FIXED_ID + 1 + LATER.index((kind, rests.split()[0])))
                continue
            n += 1
            while n in RETIRED:
                n += 1
            ids.append(n)
        if len(set(ids)) != len(ids) or n != LAST_FIXED_ID:
            raise SystemExit(f'draw: element ids are not the fixed ids ({n} kept of {LAST_FIXED_ID})')
        for i, (kind, text, rests, box) in sorted(zip(ids, k.elements), key=lambda t: t[0]):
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

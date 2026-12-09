"""Draw the card: three chip bills as columns, six rows, one mark, bill number, section number or quotation per cell.

    python3 -I -B build/draw.py --out DIR --fonts FONTDIR

Reads record/strings.tsv (every string printed) and record/cells.tsv (every mark; a section number and a quotation are
the cell's own value). Writes DIR/figure.png (3000 x 3000) and DIR/elements.tsv (every string and mark drawn, with the
strings and cells it rests on and its box; an element's id is the id of its string or cell). Stops if a string does not fit its box or two boxes overlap. Nothing
printed is typed here: every string comes from strings.tsv, every mark, number and quotation from cells.tsv.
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
PAPER, INK, MUTED, RED, TINT, RULE = '#f7f4ee', '#1b211e', '#5a625e', '#c8321f', '#f6dfd5', '#d8d2c4'
LABEL_W = 860
COL_W = (W - 2 * M - LABEL_W) // 3
GRID_TOP = 850          # top of the column heads
HEAD_H = 250            # height of the column heads
ROW_H = {'R1': 290, 'R2': 225, 'R3': 240, 'R4': 240, 'R5': 270, 'R6': 320}
ROWS = ['R1', 'R2', 'R3', 'R4', 'R5', 'R6']
COLS = ['A', 'B', 'C']
TINTED = 'R5'           # the row of the posted text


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
        glued = text.replace('H.R. ', 'H.R.\u00a0').replace('S. ', 'S.\u00a0')      # a bill's number stays on one line
        for w in glued.split(' '):
            t = (cur + ' ' + w).strip()
            if cur and self.width(t, f) > maxw:
                lines.append(cur)
                cur = w
            else:
                cur = t
        lines.append(cur)
        return [ln.replace('\u00a0', ' ') for ln in lines]

    def add(self, kind, text, rests, box):
        x0, y0, x1, y1 = [int(round(v)) for v in box]
        if x0 < 0 or y0 < 0 or x1 > W or y1 > H:
            raise SystemExit(f'draw: {kind} "{text}" leaves the card: {box}')
        for (bx0, by0, bx1, by1, bt) in self.boxes:
            if x0 < bx1 and bx0 < x1 and y0 < by1 and by0 < y1:
                raise SystemExit(f'draw: "{text}" overlaps "{bt}"')
        self.boxes.append((x0, y0, x1, y1, text))
        self.elements.append((kind, text, rests, f'{x0},{y0},{x1},{y1}'))

    def put(self, kind, words, rests, x, y, weight, size, fill, maxw, align='left', lead=1.22, max_lines=9, lines=None):
        f = self.font(weight, size)
        lines = lines or self.wrap(words, f, maxw)
        if len(lines) > max_lines:
            raise SystemExit(f'draw: "{words}" needs {len(lines)} lines, {max_lines} allowed')
        widest = 0
        for i, ln in enumerate(lines):
            w = self.width(ln, f)
            if w > maxw:
                raise SystemExit(f'draw: line "{ln}" is {w:.0f} wide, {maxw} allowed')
            widest = max(widest, w)
            lx = x if align == 'left' else x + (maxw - w) / 2
            self.d.text((lx, y + i * size * lead), ln, font=f, fill=fill)
        x0 = x if align == 'left' else x + (maxw - widest) / 2
        h = (len(lines) - 1) * size * lead + size * 1.2
        self.add(kind, words, rests, (x0, y, x0 + widest, y + h))
        return y + h

    def text(self, sid, *a, **k):
        s = self.strings[sid]
        self.used.add(sid)
        return self.put('string', s['text'], sid + (' ' + s['rests_on'] if s['rests_on'] else ''), *a, **k)

    def mark(self, cid, cx, cy, r=70):
        if self.cells[cid]['mark'] != 'filled':
            raise SystemExit(f'draw: {cid} is not a filled cell')
        self.d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=INK)
        k = r / 56
        self.d.line([(cx - 24 * k, cy + 2 * k), (cx - 6 * k, cy + 20 * k), (cx + 26 * k, cy - 18 * k)],
                    fill=PAPER, width=int(12 * k), joint='curve')
        self.add('mark', 'filled', cid, (cx - r, cy - r, cx + r, cy + r))


def build(out, fontdir):
    k = Card(fontdir)
    d = k.d
    x_grid = M + LABEL_W
    colx = {c: x_grid + i * COL_W for i, c in enumerate(COLS)}
    top = GRID_TOP + HEAD_H
    row_y, y = {}, top
    for r in ROWS:
        row_y[r] = y
        y += ROW_H[r]
    grid_bottom = y
    # the row of the posted text, tinted
    d.rectangle((M, row_y[TINTED], W - M, row_y[TINTED] + ROW_H[TINTED]), fill=TINT)

    y = M - 20
    y = k.text('kicker', M, y, 'Bold', 52, RED, W - 2 * M) + 14
    y = k.text('headline', M, y, 'ExtraBold', 122, INK, W - 2 * M, lead=1.1, max_lines=3) + 30
    y = k.text('subline', M, y, 'Regular', 50, MUTED, W - 2 * M, lead=1.26, max_lines=3)
    if y > GRID_TOP - 30:
        raise SystemExit(f'draw: the top runs to {y:.0f}, into the grid')

    for c in COLS:
        a, b, w = f'head-{c}', f'bill-{c}', f'other-{c}'
        k.text(a, colx[c] + 4, GRID_TOP + 10, 'ExtraBold', 64, INK, COL_W - 8, align='center', max_lines=1)
        k.text(b, colx[c] + 8, GRID_TOP + 104, 'Bold', 39, INK, COL_W - 16, align='center', max_lines=1)
        k.text(w, colx[c] + 8, GRID_TOP + 164, 'Regular', 39, MUTED, COL_W - 16, align='center', max_lines=1)

    d.line((M, top, W - M, top), fill=INK, width=5)
    for i, r in enumerate(ROWS):
        ry, rh = row_y[r], ROW_H[r]
        if i:
            d.line((M, ry, W - M, ry), fill=RULE, width=3)
        lab, sub = r, f'{r}-sub'
        red = r == TINTED
        f = k.font('Bold', 56)
        fs = k.font('Regular', 38)
        nl = len(k.wrap(k.strings[lab]['text'], f, LABEL_W - 50))
        ns = len(k.wrap(k.strings[sub]['text'], fs, LABEL_W - 50))
        block = (nl - 1) * 56 * 1.1 + 56 * 1.2 + 8 + (ns - 1) * 38 * 1.18 + 38 * 1.2
        links = f'{r}-links' if f'{r}-links' in k.strings else None       # a second small line under the label
        if links:
            nk = len(k.wrap(k.strings[links]['text'], k.font('Regular', 34), LABEL_W - 50))
            block += 4 + (nk - 1) * 34 * 1.18 + 34 * 1.2
        yy = ry + (rh - block) / 2
        lx = M + (24 if red else 0)
        yy = k.text(lab, lx, yy, 'Bold', 56, RED if red else INK, LABEL_W - 50, lead=1.1, max_lines=2) + 8
        yb = k.text(sub, lx, yy, 'Regular', 38, MUTED, LABEL_W - 50, lead=1.18, max_lines=3)
        if links:
            last = (links, lx, yb + 4)
            yb = yb + 4 + (nk - 1) * 34 * 1.18 + 34 * 1.2
        if yb > ry + rh - 4 or ry + (rh - block) / 2 < ry + 4:
            raise SystemExit(f'draw: the label of {r} does not fit its row')
        for c in COLS:
            cid = f'{r}-{c}'
            cell = k.cells[cid]
            if cell['mark'] == 'filled':
                k.mark(cid, colx[c] + COL_W / 2, ry + rh / 2)
                continue
            sec = cell['mark'] == 'section'
            size = {'section': 66, 'numbers': 54, 'quote': 50}[cell['mark']]
            weight = 'ExtraBold' if sec else 'Bold'
            by_number = cell['mark'] == 'numbers' and '; ' in cell['value']
            if by_number:       # each bill number on a line of its own, with its own quarters
                size = 50
                q = [p + ';' for p in cell['value'].split('; ')]
                q[-1] = q[-1][:-1]
            else:
                q = k.wrap(cell['value'], k.font(weight, size), COL_W - 40)
            h = (len(q) - 1) * size * 1.14 + size * 1.2 + 14 + 40 * 1.2
            yq = ry + (rh - h) / 2
            yq = k.put(cell['mark'], cell['value'], cid, colx[c] + 20, yq, weight, size, RED if sec else INK,
                       COL_W - 40, align='center', lead=1.14, max_lines=2 if sec else 4, lines=q) + 14
            yq = k.text(cid + '-note', colx[c] + 20, yq, 'Regular', 40, MUTED, COL_W - 40, align='center', max_lines=1)
            if yq > ry + rh - 4:
                raise SystemExit(f'draw: {cid} runs past its row')
    d.line((M, grid_bottom, W - M, grid_bottom), fill=INK, width=5)

    yy = k.text('foot-1', M, grid_bottom + 26, 'Bold', 42, INK, W - 2 * M, max_lines=1) + 6
    yy = k.text('foot-2', M, yy, 'Regular', 32, MUTED, W - 2 * M, max_lines=3, lead=1.25) + 4
    yy = k.text('foot-3', M, yy, 'Regular', 32, MUTED, W - 2 * M, max_lines=1)
    if yy > H - 30:
        raise SystemExit(f'draw: the foot runs to {yy:.0f}')

    sid, lx, yy = last          # drawn last: its line of elements.tsv comes after those of the other strings
    k.text(sid, lx, yy, 'Regular', 34, MUTED, LABEL_W - 50, lead=1.18, max_lines=2)

    missing = set(k.strings) - k.used
    if missing:
        raise SystemExit(f'draw: strings not drawn: {sorted(missing)}')
    os.makedirs(out, exist_ok=True)
    k.img.save(os.path.join(out, 'figure.png'), format='PNG', optimize=False)
    with open(os.path.join(out, 'elements.tsv'), 'w', encoding='utf-8') as fh:
        fh.write('element_id\tkind\ttext\trests_on\tbox\n')
        for kind, text, rests, box in k.elements:
            fh.write(f'{rests.split()[0]}\t{kind}\t{text}\t{rests}\t{box}\n')
    print(f'draw: {len(k.elements)} elements, figure.png {W} x {H}')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--fonts', required=True)
    a = ap.parse_args()
    if os.path.exists(os.path.join(a.out, 'figure.png')):
        sys.exit(f'draw: {a.out}/figure.png exists; give a new folder')
    build(a.out, a.fonts)

"""Draw the seven claim cards from one strings table.

    python3 -I -B draw_cards.py --out DIR --fonts FONTDIR

Reads card_strings.tsv (beside this script): one row per string printed, with the page it belongs to, its block,
the source and date it rests on and where its words were found. Writes DIR/<page>/card.png (3000 x 3000) and
DIR/<page>/card_elements.tsv (every string and highlight drawn, with what it rests on and its box) for each page.
Stops if a string does not fit its box, two strings overlap or a string of the table is not drawn. Nothing printed
is typed here: every string comes from card_strings.tsv.

The card: his words in the upper block on the paper, the record's words in the lower block on a grey ground, each
under a small head and over the line naming who wrote them and when; at most one plain line under the blocks; the
sources in the foot. The quotations of one card share one type size, the largest at which both fit.
"""
import argparse
import hashlib
import os
import re
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = {
    'Inter-Regular.otf': 'd4f2b9e148059a15f014cb0f0b8fea8cd11bfa447dd483bedf1b0adc0e2ba799',
    'Inter-SemiBold.otf': '0a4d30778fa2dc239368d90fd854b88b27e7ede737450da72686a90eca66f02c',
    'Inter-Bold.otf': '9fc6261e817d0b1b2bf1953d8799bb1c837d11aeebbf83ae352e7b4d6de6425d',
    'Inter-ExtraBold.otf': 'db2643a54b9c2492e99cd70f73702906d1677aedde969f63bffd4cbc3789ad6d',
}
W = H = 3000
M = 150                 # outer margin
PAD = 100               # inner margin of each block
TEXT_W = W - 2 * M - 2 * PAD
GAP = 70                # between the two blocks
PAPER, INK, MUTED, RED, GROUND, MARK = '#f7f4ee', '#1b211e', '#4f5753', '#c8321f', '#e1e6ea', '#f2cf5b'
HEAD_SIZE, ATTR_SIZE, PLAIN_SIZE, FOOT_SIZE = 54, 62, 86, 38
Q_LEAD, ATTR_LEAD, PLAIN_LEAD, FOOT_LEAD = 1.24, 1.26, 1.22, 1.32
Q_MAX, Q_MIN = 164, 84
DATE = r'(?:January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, \d{4}'
BLOCKS = ['head_his', 'his_quote', 'his_attr', 'head_rec', 'rec_quote', 'rec_attr', 'plain', 'foot']


def read_tsv(path):
    lines = open(path, encoding='utf-8').read().rstrip('\n').split('\n')
    h = lines[0].split('\t')
    return [dict(zip(h, ln.split('\t'))) for ln in lines[1:]]


def drawn(row):
    """The text as printed: a quotation inside straight quotation marks."""
    return f'"{row["text"]}"' if row['block'].endswith('_quote') else row['text']


class Card:
    def __init__(self, fontdir, rows):
        self.fontdir, self.fonts = fontdir, {}
        self.rows = {r['block']: r for r in rows}
        self.img = Image.new('RGB', (W, H), PAPER)
        self.d = ImageDraw.Draw(self.img)
        self.elements, self.boxes, self.used = [], [], set()

    def font(self, weight, size):
        key = (weight, size)
        if key not in self.fonts:
            self.fonts[key] = ImageFont.truetype(os.path.join(self.fontdir, f'Inter-{weight}.otf'), size)
        return self.fonts[key]

    def lines(self, text, f, maxw):
        """Greedy lines; a date ("June 19, 2025") is never broken."""
        out, cur, start, pos = [], '', 0, 0
        for w in re.findall(DATE + r'\S*|\S+', text):
            t = (cur + ' ' + w) if cur else w
            if cur and self.d.textlength(t, font=f) > maxw:
                out.append((cur, start))
                start = pos
                cur = w
            else:
                cur = t
            pos += len(w) + 1
        out.append((cur, start))
        return out

    def height(self, block, weight, size, lead, maxw):
        r = self.rows.get(block)
        if not r:
            return 0
        n = len(self.lines(drawn(r), self.font(weight, size), maxw))
        return (n - 1) * size * lead + size * 1.2

    def add(self, kind, block, text, rests, where, box):
        x0, y0, x1, y1 = [int(round(v)) for v in box]
        if x0 < M - 1 or y0 < 0 or x1 > W - M + 1 or y1 > H:
            raise SystemExit(f'draw: {block} "{text[:40]}" leaves the card: {box}')
        if kind == 'string':
            for (bx0, by0, bx1, by1, bt) in self.boxes:
                if x0 < bx1 and bx0 < x1 and y0 < by1 and by0 < y1:
                    raise SystemExit(f'draw: "{text[:40]}" overlaps "{bt[:40]}"')
            self.boxes.append((x0, y0, x1, y1, text))
        self.elements.append((kind, block, text, rests, where, f'{x0},{y0},{x1},{y1}'))

    def text(self, block, x, y, weight, size, fill, maxw, lead, max_lines):
        r = self.rows[block]
        self.used.add(block)
        t = drawn(r)
        f = self.font(weight, size)
        ls = self.lines(t, f, maxw)
        if len(ls) > max_lines:
            raise SystemExit(f'draw: {r["page"]} {block} needs {len(ls)} lines, {max_lines} allowed')
        spans = []
        for m in [s for s in r.get('mark', '').split(' | ') if s]:
            hits = [k.start() for k in re.finditer(r'(?<![\w])' + re.escape(m) + r'(?![\w])', t)]
            if len(hits) != 1:
                raise SystemExit(f'draw: mark "{m}" is in {block} {len(hits)} times, not once')
            spans.append((hits[0], hits[0] + len(m), m))
        # highlights first, under the words
        for a, b, m in spans:
            for i, (ln, s0) in enumerate(ls):
                lo, hi = max(a, s0), min(b, s0 + len(ln))
                if lo >= hi:
                    continue
                xa = x + self.d.textlength(ln[:lo - s0], font=f)
                xb = x + self.d.textlength(ln[:hi - s0], font=f)
                ly = y + i * size * lead
                box = (xa - 0.07 * size, ly + 0.06 * size, xb + 0.09 * size, ly + 1.16 * size)
                self.d.rounded_rectangle(box, radius=int(0.12 * size), fill=MARK)
                self.add('highlight', block, ln[lo - s0:hi - s0], f'mark of {block}: {m}', '', box)
        widest = 0
        for i, (ln, _) in enumerate(ls):
            w = self.d.textlength(ln, font=f)
            if w > maxw:
                raise SystemExit(f'draw: {block} line "{ln}" is {w:.0f} wide, {maxw} allowed')
            widest = max(widest, w)
            self.d.text((x, y + i * size * lead), ln, font=f, fill=fill)
        h = (len(ls) - 1) * size * lead + size * 1.2
        self.add('string', block, t, r['rests_on'], r['where_found'], (x, y, x + widest, y + h))
        return y + h


def section(k, head, quote, attr, size):
    """Heights of a block's parts at a quotation size."""
    return (k.height(head, 'Bold', HEAD_SIZE, 1.2, TEXT_W), k.height(quote, 'SemiBold', size, Q_LEAD, TEXT_W),
            k.height(attr, 'Bold', ATTR_SIZE, ATTR_LEAD, TEXT_W))


def build_one(page, rows, out, fontdir):
    k = Card(fontdir, rows)
    blocks = [r['block'] for r in rows]
    for b in blocks:
        if b not in BLOCKS or blocks.count(b) > 1:
            raise SystemExit(f'draw: {page}: block {b} unknown or twice')
    # foot from the bottom, then the plain line, then the two blocks share what is left
    foot_h = k.height('foot', 'Regular', FOOT_SIZE, FOOT_LEAD, W - 2 * M)
    foot_top = H - M + 30 - foot_h
    plain_h = k.height('plain', 'Bold', PLAIN_SIZE, PLAIN_LEAD, TEXT_W)
    low = foot_top - 70 - (plain_h + 70 if plain_h else 0)
    pairs = (('head_his', 'his_quote', 'his_attr'), ('head_rec', 'rec_quote', 'rec_attr'))

    def need(s):
        """Height of each block at quotation size s: padding, head, quotation, name line."""
        out = []
        for head, quote, attr in pairs:
            hh, qh, ah = section(k, head, quote, attr, s)
            out.append(2 * PAD - 40 + hh + 60 + qh + 56 + ah)
        return out
    size = None
    for s in range(Q_MAX, Q_MIN - 1, -2):
        if sum(need(s)) + GAP <= low - M:
            size = s
            break
    if size is None:
        raise SystemExit(f'draw: {page}: the quotations do not fit at {Q_MIN}')
    # each block gets what it needs and half of what is left
    n1, n2 = need(size)
    extra = (low - M - GAP - n1 - n2) / 2
    secs = ((M, n1 + extra), (M + n1 + extra + GAP, n2 + extra))
    k.d.rectangle((M, secs[1][0], W - M, secs[1][0] + secs[1][1]), fill=GROUND)
    for (top, sec_h), (head, quote, attr) in zip(secs, pairs):
        x = M + PAD
        y = top + PAD - 20
        y = k.text(head, x, y, 'Bold', HEAD_SIZE, RED, TEXT_W, 1.2, 1) + 60
        hh, qh, ah = section(k, head, quote, attr, size)
        room = top + sec_h - PAD + 20 - y
        y += max(0, (room - (qh + 56 + ah)) / 2)
        y = k.text(quote, x, y, 'SemiBold', size, INK, TEXT_W, Q_LEAD, 9) + 56
        k.text(attr, x, y, 'Bold', ATTR_SIZE, MUTED, TEXT_W, ATTR_LEAD, 2)
    sec_h = secs[1][1]
    tops = (secs[0][0], secs[1][0])
    if plain_h:
        k.text('plain', M + PAD, tops[1] + sec_h + 70, 'Bold', PLAIN_SIZE, INK, TEXT_W, PLAIN_LEAD, 2)
    k.text('foot', M, foot_top, 'Regular', FOOT_SIZE, MUTED, W - 2 * M, FOOT_LEAD, 3)
    missing = set(blocks) - k.used
    if missing:
        raise SystemExit(f'draw: {page}: strings not drawn: {sorted(missing)}')
    d = os.path.join(out, page)
    os.makedirs(d, exist_ok=True)
    k.img.save(os.path.join(d, 'card.png'), format='PNG', optimize=False)
    with open(os.path.join(d, 'card_elements.tsv'), 'w', encoding='utf-8') as fh:
        fh.write('element_id\tblock\tkind\ttext\trests_on\twhere_found\tbox\n')
        for i, e in enumerate(k.elements, 1):
            fh.write(f'E{i:02d}\t' + '\t'.join(e[1:2] + e[0:1] + e[2:]) + '\n')
    print(f'draw: {page}: {len(k.elements)} elements, quotations at {size} px, card.png {W} x {H}')


def main(out, fontdir):
    for name, want in FONTS.items():
        got = hashlib.sha256(open(os.path.join(fontdir, name), 'rb').read()).hexdigest()
        if got != want:
            raise SystemExit(f'draw: {name} has sha256 {got}, not {want}')
    rows = read_tsv(os.path.join(HERE, 'card_strings.tsv'))
    pages = []
    for r in rows:
        if r['page'] not in pages:
            pages.append(r['page'])
    for p in pages:
        if os.path.exists(os.path.join(out, p, 'card.png')):
            raise SystemExit(f'draw: {out}/{p}/card.png exists; give a new folder')
    for p in pages:
        build_one(p, [r for r in rows if r['page'] == p], out, fontdir)
    print(f'draw: {len(pages)} cards')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--fonts', required=True)
    a = ap.parse_args()
    main(a.out, a.fonts)

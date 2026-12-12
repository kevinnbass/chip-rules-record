"""Draw the card: Anthropic's shares beside its votes, class by class, from its prospectus.

    python3 -I -B build/draw.py --out DIR --fonts FONTDIR

Reads record/strings.tsv (every string printed) and record/blocks.tsv (every block of the two bars, with the value the
prospectus prints). Draws two views, each with its own headline and the line under it: DIR/figure.png with DIR/elements.tsv (the
entry's figure) and DIR/figure_b.png with DIR/elements_b.tsv (the second view). Each picture is 3000 x 3000; each
elements file lists (every string, highlight and block: its
id, kind, text, what it rests on, its box, its lines, its type size in pixels, and for a block its value). A block's
height is its value over its bar's total, times the bar's height; the one-share class is drawn as a line. Stops if a
string does not fit, two strings overlap, or a string or block is not drawn. Nothing printed is typed here.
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
SLATE, GREY = '#3d5566', '#c9c6bf'
Y0, Y1 = 890, 2030                 # the two bars, top and bottom
STRIP = (2110, 2836, 40)          # the strip under the bars: top, bottom, gap
STRIP_W = (880, 780, 2780 - 880 - 780 - 80)
FOOT_Y = 2858
SX0, SX1, VX0, VX1 = 770, 1150, 1760, 2120   # shares bar, votes bar
TOTAL_SHARES = 13219642276          # the prospectus's total after the offering (record: P-count-all)
GLUE = [r'(?:Nov|Dec|Sept)\. \d{1,2}, \d{4}', r'Pages? \d+(?:(?:, | to )\d+)*', r'Form \S+', r'Class [A-Z]\b', r'\d[\d,.]*%?']


class Card:
    def __init__(self, fontdir):
        self.fontdir, self.fonts = fontdir, {}
        for name, sha in FONTS.items():
            got = hashlib.sha256(open(os.path.join(fontdir, name), 'rb').read()).hexdigest()
            if got != sha:
                raise SystemExit(f'draw: {name} has sha256 {got}, not {sha}')
        self.img = Image.new('RGB', (W, H), PAPER)
        self.d = ImageDraw.Draw(self.img, 'RGBA')
        rec = common.load()
        self.strings, self.blocks = rec['strings'], rec['blocks']
        self.elements, self.boxes, self.used, self.bused = [], [], set(), set()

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
            if cur and self.d.textlength(t.replace(' ', ' '), font=f) > maxw:
                lines.append(cur)
                cur = w
            else:
                cur = t
        return [ln.replace(' ', ' ') for ln in lines + [cur]]

    def put(self, sid, x, y, weight, size, fill, maxw, lead=1.18, max_lines=1, align='left'):
        """One string of the record. Returns the bottom of its box."""
        r = self.strings[sid]
        self.used.add(sid)
        f = self.font(weight, size)
        lines = self.wrap(r['text'], f, maxw)
        widest = max(self.d.textlength(ln, font=f) for ln in lines)
        if len(lines) > max_lines or widest > maxw:
            raise SystemExit(f'draw: {sid} needs {len(lines)} lines of {widest:.0f}, {max_lines} of {maxw} allowed')
        if align == 'center':
            x = x + (maxw - widest) / 2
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
        self.elements.append((sid, r['kind'], r['text'], r['rests_on'], ','.join(map(str, box)), ' / '.join(lines), str(size), ''))
        return bottom

    def highlight(self, sid, lines, f, x, y, size, lead):
        for n, want in enumerate(self.strings[sid]['highlighted'].split(' | '), 1):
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
            self.elements.append((f'{sid}-highlight-{n}', 'highlight', want, self.strings[sid]['rests_on'], '', '', '', ''))

    def block(self, bid, box, fill, outline=None):
        """One block of a bar; box is (x0, y0, x1, y1) as drawn."""
        b = self.blocks[bid]
        self.bused.add(bid)
        if fill:
            self.d.rectangle(box, fill=fill, outline=outline, width=4 if outline else 0)
        self.elements.append((bid, 'block', f'{b["bar"]} {b["class"]} {b["value"]} {b["unit"]}', b['rests_on'], ','.join(str(int(round(v))) for v in box), '', '', b['value']))


def build(out, fontdir, view):
    k = Card(fontdir)
    d = k.d
    d.rectangle((0, 0, W, 34), fill=RED)
    if view == 'a':
        y = k.put('headline', M, 90, 'ExtraBold', 172, INK, W - 2 * M, lead=1.05, max_lines=1)
        y = k.put('sub', M, y + 4, 'SemiBold', 56, INK, W - 2 * M, max_lines=2)
    else:
        y = k.put('headline-b', M, 90, 'ExtraBold', 104, INK, W - 2 * M, lead=1.08, max_lines=3)
        y = k.put('sub-b', M, y + 10, 'SemiBold', 50, INK, W - 2 * M, max_lines=2)
    y = k.put('whose', M, y + 8, 'Regular', 50, MUTED, W - 2 * M, max_lines=2)
    if y > 590:
        raise SystemExit(f'draw: the head runs to {y:.0f}')
    hb = 612
    # bar heads, centred over each bar
    for sid, x0, x1 in (('head-shares', SX0, SX1), ('head-votes', VX0, VX1)):
        k.put(sid, x0 - 120, hb, 'ExtraBold', 96, INK, x1 - x0 + 240, align='center')
    k.put('head-shares-sub', SX0 - 240, hb + 122, 'Regular', 48, MUTED, SX1 - SX0 + 480, align='center')
    k.put('head-votes-sub', VX0 - 260, hb + 122, 'Regular', 48, MUTED, VX1 - VX0 + 520, max_lines=2, align='center')
    hbar = Y1 - Y0
    # shares bar: Class A then Class N, to scale; Class F as a line above it
    ya = Y0 + hbar * int(k.blocks['b-sA']['value']) / TOTAL_SHARES
    yn = ya + hbar * int(k.blocks['b-sN']['value']) / TOTAL_SHARES
    yf = Y0 - 26
    # ribbons first, so the blocks sit on them
    vf = Y0 + hbar * float(k.blocks['b-vF']['value']) / 100
    va = vf + hbar * float(k.blocks['b-vA']['value']) / 100
    d.polygon([(SX1, yf - 6), (VX0, Y0), (VX0, vf), (SX1, yf + 6)], fill=(200, 50, 31, 110))
    d.polygon([(SX1, Y0), (VX0, vf), (VX0, va), (SX1, ya)], fill=(61, 85, 102, 105))
    k.block('b-sA', (SX0, Y0, SX1, ya), SLATE)
    k.block('b-sN', (SX0, ya, SX1, yn), GREY)
    k.block('b-sF', (SX0, yf - 6, SX1, yf + 6), RED)
    k.block('b-vF', (VX0, Y0, VX1, vf), RED)
    k.block('b-vA', (VX0, vf, VX1, va), SLATE)
    k.block('b-vN', (VX0, va, VX1, va), None)
    d.line((VX0 - 30, Y1, VX1 + 30, Y1), fill=INK, width=4)
    d.line((SX0 - 30, Y1, SX1 + 30, Y1), fill=INK, width=4)
    k.put('sN-inside', SX0, (ya + yn) / 2 - 43, 'ExtraBold', 72, WHITE, SX1 - SX0, align='center')
    # the co-founders' bracket on the votes bar
    yc = Y0 + hbar * float(k.blocks['b-vCo']['value']) / 100
    bx = VX1 + 28
    d.line((bx, Y0, bx, yc), fill=INK, width=6)
    d.line((bx - 18, Y0, bx, Y0), fill=INK, width=6)
    d.line((bx - 18, yc, bx, yc), fill=INK, width=6)
    k.block('b-vCo', (bx - 18, Y0, bx, yc), None)
    # left labels: shares
    LX, LW = M, SX0 - M - 40
    y = k.put('sF-name', LX, yf - 40, 'Bold', 60, RED, LW)
    y = k.put('sF-gloss', LX, y, 'Regular', 48, MUTED, LW, max_lines=3)
    y = k.put('sA-name', LX, y + 60, 'Bold', 64, SLATE, LW)
    y = k.put('sA-num', LX, y + 4, 'ExtraBold', 76, INK, LW)
    k.put('sA-gloss', LX, y + 6, 'Regular', 48, MUTED, LW, max_lines=2)
    y = k.put('sN-name', LX, ya + 50, 'Bold', 64, MUTED, LW)
    y = k.put('sN-num', LX, y + 4, 'ExtraBold', 76, INK, LW)
    k.put('sN-gloss', LX, y + 6, 'Regular', 48, MUTED, LW, max_lines=5)
    # right labels: votes
    RX, RW = bx + 44, W - M - (bx + 44)
    y = k.put('vF-num', RX, Y0 - 30, 'ExtraBold', 170, RED, RW)
    y = k.put('vF-name', RX, y + 2, 'Bold', 54, RED, RW, max_lines=2)
    y = k.put('vF-gloss', RX, y + 4, 'Regular', 46, MUTED, RW + 8, max_lines=3)
    y = k.put('vCo', RX, y + 18, 'SemiBold', 46, INK, RW + 8, max_lines=4)
    if y > yc + 30:
        raise SystemExit(f'draw: the co-founders line runs to {y:.0f}, past its bracket at {yc:.0f}')
    y = k.put('vA-num', RX, max(y + 10, vf + 40), 'ExtraBold', 130, SLATE, RW)
    y = k.put('vA-name', RX, y + 2, 'Bold', 50, SLATE, RW, max_lines=3)
    y = k.put('vN-name', RX, max(y + 10, Y1 - 150), 'Bold', 54, MUTED, RW)
    y = k.put('vN-gloss', RX, y, 'Regular', 48, MUTED, RW, max_lines=3)
    if y > STRIP[0] - 20:
        raise SystemExit(f'draw: the votes labels run to {y:.0f}')
    # the strip: Class E, Class T between, then the proxies as a call-out on the Class A block of the votes bar
    top, bot, gap = STRIP
    x = M
    for (p, col), w in zip((('E', SLATE), ('T', SLATE), ('D', SLATE)), STRIP_W):
        d.rectangle((x, top, x + w, bot), fill=WHITE, outline=SLATE if p == 'D' else INK, width=8 if p == 'D' else 5)
        if p == 'D':
            lx = (max(VX0, x) + VX1) // 2
            if not x + 40 < lx < x + w - 40:
                raise SystemExit('draw: the call-out does not sit under the Class A block')
            d.line((lx, top, lx, va - 60), fill=SLATE, width=8)
            d.ellipse((lx - 22, va - 82, lx + 22, va - 38), fill=WHITE, outline=SLATE, width=8)
        iw = w - 2 * 34
        yy = k.put(p + '-head', x + 34, top + 26, 'Bold', 56, INK, iw, max_lines=2)
        yy = k.put(p + '-sub', x + 34, yy, 'SemiBold', 48, col, iw, max_lines=2)
        yy = k.put(p + '-text', x + 34, yy + 10, 'Regular', 46, INK, iw, lead=1.16, max_lines=9)
        if yy > bot - 8:
            raise SystemExit(f'draw: box {p} runs to {yy:.0f}, past {bot - 8}')
        x += w + gap
    k.put('foot', M, FOOT_Y, 'Regular', 32, MUTED, W - 2 * M, max_lines=3)
    missing = ({s for s in k.strings if common.in_view(s, view)} - k.used) | (set(k.blocks) - k.bused)
    if missing:
        raise SystemExit(f'draw: not drawn: {sorted(missing)}')
    fig, els = common.VIEWS[view]
    k.img.save(os.path.join(out, fig), format='PNG', optimize=False)
    with open(os.path.join(out, els), 'w', encoding='utf-8') as fh:
        fh.write('element_id\tkind\ttext\trests_on\tbox\tlines\tsize_px\tvalue\n')
        for e in k.elements:
            fh.write('\t'.join(e) + '\n')
    print(f'draw: view {view}, {len(k.elements)} elements, {fig} {W} x {H}')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--fonts', required=True)
    a = ap.parse_args()
    if os.path.exists(os.path.join(a.out, 'figure.png')):
        sys.exit(f'draw: {a.out}/figure.png exists; give a new folder')
    os.makedirs(a.out, exist_ok=True)
    for v in common.VIEWS:
        build(a.out, a.fonts, v)

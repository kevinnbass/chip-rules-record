"""Draw the card: his words above, a crop of the indictment's own page below.

    python3 -I -B draw_card.py --pdf shao_indictment.pdf --fonts FONTDIR --out DIR

The PDF is the Department of Justice's public copy; its sha256 is checked. Its page 8 (printed page 7) is rendered
at 600 dpi with pdftoppm (poppler) and paragraph 12(a) is cut out whole. One sentence carries a yellow band, which
multiplies the page so that no ink changes. Every other string printed comes from card_strings.tsv beside this
script. Writes DIR/card.png (3000 x 3000), DIR/card_elements.tsv and DIR/page_7_paragraph_12a.png (the crop alone,
unmarked). Needs Python with Pillow and numpy, pdftoppm, and the Inter fonts (version 4, SIL Open Font License).
"""
import argparse
import hashlib
import os
import subprocess
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PDF_SHA = 'b37f1cbdc3ec58c767f6163ccfa9693b0eaceb7101d607b6392216b90dca8d5f'
DPI, PDF_PAGE = 600, 8
CROP = (500, 1056, 4520, 3108)          # paragraph 12(a) on the 600 dpi page: left, top, right, bottom
# the marked sentence, "As justification ... particular country.", line by line on the same page
BANDS = [(1124, 2502, 4462, 2624), (580, 2732, 4462, 2854), (582, 2962, 4140, 3084)]
W = H = 3000
M, IN = 130, 60
PAPER, INK, MUTED, RED, GROUND, MARK = '#f7f4ee', '#1b211e', '#4f5753', '#c8321f', '#e1e6ea', (255, 228, 110)
TOP_SIZES = range(130, 89, -2)


def main(pdf, fonts, out):
    got = hashlib.sha256(open(pdf, 'rb').read()).hexdigest()
    if got != PDF_SHA:
        raise SystemExit(f'draw: the PDF has sha256 {got}, not {PDF_SHA}')
    if os.path.exists(os.path.join(out, 'card.png')):
        raise SystemExit('draw: card.png exists there; give a new folder')
    os.makedirs(out, exist_ok=True)
    S = {}
    for ln in open(os.path.join(HERE, 'card_strings.tsv'), encoding='utf-8').read().rstrip('\n').split('\n')[1:]:
        b, t, r = ln.split('\t')
        S[b] = (t, r)
    tmp = tempfile.mkdtemp()
    subprocess.run(['pdftoppm', '-r', str(DPI), '-png', '-f', str(PDF_PAGE), '-l', str(PDF_PAGE), pdf,
                    os.path.join(tmp, 'p')], check=True)
    page = Image.open(os.path.join(tmp, os.listdir(tmp)[0])).convert('RGB')
    plain = page.crop(CROP)
    a = np.asarray(page).astype(np.uint16).copy()
    for x0, y0, x1, y1 in BANDS:
        a[y0:y1, x0:x1] = a[y0:y1, x0:x1] * np.array(MARK, dtype=np.uint16) // 255
    crop = Image.fromarray(a.astype(np.uint8)).crop(CROP)

    img = Image.new('RGB', (W, H), PAPER)
    d = ImageDraw.Draw(img)
    cache, elements, drawn = {}, [], set()

    def font(w, s):
        if (w, s) not in cache:
            cache[w, s] = ImageFont.truetype(os.path.join(fonts, f'Inter-{w}.otf'), s)
        return cache[w, s]

    def lines(t, f, width):
        o, cur = [], ''
        for w in t.split(' '):
            n = f'{cur} {w}' if cur else w
            if cur and d.textlength(n, font=f) > width:
                o.append(cur)
                cur = w
            else:
                cur = n
        return o + [cur]

    def put(block, x, y, w, s, fill, width, lead, most, quoted=False):
        t = f'"{S[block][0]}"' if quoted else S[block][0]
        f = font(w, s)
        ls = lines(t, f, width)
        if len(ls) > most:
            raise SystemExit(f'draw: {block} takes {len(ls)} lines, {most} allowed')
        wide = max(d.textlength(ln, font=f) for ln in ls)
        if wide > width:
            raise SystemExit(f'draw: {block} is too wide')
        for i, ln in enumerate(ls):
            d.text((x, y + i * s * lead), ln, font=f, fill=fill)
        end = y + (len(ls) - 1) * s * lead + s * 1.2
        elements.append(('string', block, t, S[block][1], (x, y, x + wide, end)))
        drawn.add(block)
        return end

    full = W - 2 * M
    # from the bottom up: the foot, the grey ground with the page, then his words in what is left
    foot_top = H - 90 - 2 * 36 * 1.35
    cw = full - 2 * IN
    ch = round(cw * crop.height / crop.width)
    ground_h = 50 + 65 + 34 + ch + 36 + 82 + 18 + 56 + 44
    gy = round(foot_top - 44 - ground_h)
    room = gy - 50 - (110 + 65 + 44) - (34 + 76)
    for s in TOP_SIZES:
        n = len(lines(f'"{S["his_quote"][0]}"', font('SemiBold', s), full))
        if (n - 1) * s * 1.24 + s * 1.2 <= room:
            break
    else:
        raise SystemExit('draw: his words do not fit')
    y = put('head_his', M, 110, 'Bold', 54, RED, full, 1.2, 1) + 44
    qh = (n - 1) * s * 1.24 + s * 1.2
    y += max(0, (room - qh) / 2)
    y = put('his_quote', M, y, 'SemiBold', s, INK, full, 1.24, 6, quoted=True) + 34
    put('his_attr', M, y, 'Bold', 60, MUTED, full, 1.2, 1)
    d.rectangle((M, gy, W - M, gy + ground_h), fill=GROUND)
    y = put('head_rec', M + IN, gy + 50, 'Bold', 54, RED, cw, 1.2, 1) + 34
    y = round(y)
    img.paste(crop.resize((cw, ch), Image.LANCZOS), (M + IN, y))
    d.rectangle((M + IN, y, M + IN + cw - 1, y + ch - 1), outline='#8b938f', width=3)
    elements.append(('image', 'page_crop', 'printed page 7 (PDF page 8), paragraph 12(a) whole', 'indictment', (M + IN, y, M + IN + cw, y + ch)))
    k = cw / crop.width
    for b in BANDS:
        elements.append(('highlight', 'page_crop', 'the sentence from "As justification" to "particular country."', 'indictment, page 7, paragraph 12(a)',
                         (M + IN + (b[0] - CROP[0]) * k, y + (b[1] - CROP[1]) * k, M + IN + (b[2] - CROP[0]) * k, y + (b[3] - CROP[1]) * k)))
    y = put('rec_attr', M + IN, y + ch + 36, 'Bold', 68, INK, cw, 1.2, 1) + 18
    put('rec_place', M + IN, y, 'Regular', 46, MUTED, cw, 1.2, 1)
    put('foot', M, foot_top, 'Regular', 36, MUTED, full, 1.35, 2)
    if drawn != set(S):
        raise SystemExit(f'draw: not drawn: {set(S) - drawn}')
    img.save(os.path.join(out, 'card.png'))
    plain.save(os.path.join(out, 'page_7_paragraph_12a.png'))
    with open(os.path.join(out, 'card_elements.tsv'), 'w', encoding='utf-8') as fh:
        fh.write('element_id\tblock\tkind\ttext\trests_on\tbox\n')
        for i, (kind, b, t, r, box) in enumerate(elements, 1):
            fh.write(f'E{i:02d}\t{b}\t{kind}\t{t}\t{r}\t' + ','.join(str(round(v)) for v in box) + '\n')
    print(f'draw: {len(elements)} elements, his words at {s} px in {n} lines, crop {cw} x {ch}')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    for o in ('--pdf', '--fonts', '--out'):
        p.add_argument(o, required=True)
    v = p.parse_args()
    main(v.pdf, v.fonts, v.out)

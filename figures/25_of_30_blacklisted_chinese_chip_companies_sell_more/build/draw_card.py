"""draw_card.py [OUT_FOLDER]: draws CARD.png, preview1000.png and preview390.png from tables/the_30_companies.tsv."""
import csv, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RULE, RUST, GRAY = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#8f8a7e'
FOOT = ['* YMTC: against 2023, the first year it printed, just after its listing. Biren had almost no sales before.',
        'The chart doesn\u2019t say that the listing caused the growth. AMEC, a toolmaker not on the list, grew 2.0x from 2023 to 2025.',
        'China\u2019s own chip plan dates from 2014. Sales in yuan, from company reports, prospectuses and a data service.']


def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def rows():
    with (ROOT/'tables'/'the_30_companies.tsv').open(encoding='utf-8', newline='') as f:
        return sorted(csv.DictReader(f, delimiter='\t'), key=lambda r: -float(r['times']))


def label(t):
    return f'{t:,.0f}x' if t >= 10 else f'{t:.1f}x'


def draw():
    rs = rows()
    up = sum(r['bigger'] == 'yes' for r in rs)
    h, top = 87, 690
    H = top+h*len(rs)+40+66*len(FOOT)+70
    im = Image.new('RGB', (W, H), PAPER)
    g = ImageDraw.Draw(im)
    tf = font(184, 650, True)
    a, b = f'{up} of {len(rs)}', ' blacklisted Chinese'
    g.text((L, 220), a, font=tf, fill=RUST, anchor='ls')
    g.text((L+tf.getlength(a), 220), b, font=tf, fill=INK, anchor='ls')
    g.text((L, 412), 'chip companies now sell more', font=tf, fill=INK, anchor='ls')
    g.text((L, 520), 'Sales in 2025 against the last full year before Washington listed them.', font=font(66, 520), fill=SEC, anchor='ls')
    one, unit = 1330, 330            # x of 1x, pixels for each further 1x
    cut = 4.1
    yf, nf, vf, sf = font(50, 500), font(68, 600), font(76, 650, True), font(54, 560)
    g.text((one+14, top-28), '1x = same as before', font=sf, fill=SEC, anchor='ls')
    g.text((L, top-28), 'Company, year listed', font=sf, fill=SEC, anchor='ls')
    for i, r in enumerate(rs):
        t, y = float(r['times']), top+h*i
        c = RUST if r['bigger'] == 'yes' else GRAY
        x = one+unit*(min(t, cut)-1)
        n = r['company']+('*' if r['base_is'].startswith('first') else '')
        g.text((L, y+h/2), n, font=nf, fill=INK, anchor='lm')
        g.text((L+nf.getlength(n)+24, y+h/2+4), r['listed'][:4], font=yf, fill=SEC, anchor='lm')
        g.rectangle((min(one, x), y+13, max(one, x), y+h-13), fill=c)
        if t > cut:                 # the cut is drawn open: two gaps in the bar
            for k in (0, 44):
                q = x-130+k
                g.polygon([(q, y+h-10), (q+18, y+h-10), (q+46, y+10), (q+28, y+10)], fill=PAPER)
        g.text((max(one, x)+26, y+h/2), label(t), font=vf, fill=INK, anchor='lm')
    g.line((one, top-14, one, top+h*len(rs)+6), fill=INK, width=6)
    y = top+h*len(rs)+40
    ff = font(48, 500)
    for s in FOOT:
        y += 64
        if ff.getlength(s) > R-L:
            raise SystemExit('foot too long: '+s)
        g.text((L, y), s, font=ff, fill=SEC, anchor='ls')
    return im


def pictures():
    im = draw()
    return [('CARD.png', im)]+[(f'preview{w}.png', im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS)) for w in (1000, 390)]


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT
    for n, im in pictures():
        im.save(out/n)
        print(n, im.size, round(im.height/im.width, 3))

#!/usr/bin/env python3
"""Draw the four-panel figure from the record, and compute its two tables of the company's books.

  python3 -I -B build/draw.py --out <folder> --browser <Google Chrome or Chromium executable>

1. record/prospectus_cells.tsv (the cells of the draft prospectus, in units of 10,000 yuan, as printed) ->
   <out>/record/books_bn_yuan.tsv and <out>/record/nand_sales_by_quarter_bn_yuan.tsv (billion yuan = cell / 100,000,
   rounded half up to two places). These must equal record/books_bn_yuan.tsv and record/nand_sales_by_quarter_bn_yuan.tsv.
2. Those tables and record/shares.tsv -> the page (HTML with one SVG for panels 1 to 3; panel 4 and the notes are
   HTML) -> <out>/figure.png (3000 x 3000) by Chrome through Playwright, 1500 x 1500 CSS pixels at device scale 2,
   with a layout check (no text box outside the page or overlapping another) -> <out>/elements.tsv: every string drawn
   in the page, each with the record rows it rests on (record/element_facts.tsv; the build stops if a string has none).
Fonts: Inter and Inter Display, installed so that fontconfig finds them by those names (package and sha256 of its files in REPRODUCE.md).
"""
import argparse
import csv
import os
import sys
import tempfile
from decimal import ROUND_HALF_UP, Decimal
from html.parser import HTMLParser
from pathlib import Path

ENTRY = Path(__file__).resolve().parent.parent
STEM = 'figure'
SIDE = 1500
BG = '#f7f4ee'; INK = '#191b1a'; SOFT = '#3f433f'; MUTED = '#666960'; GRID = '#e3dfd5'; AXIS = '#c3c2b7'
CN = '#d95a2b'; KR = '#2a78d6'; NEUTRAL = '#5d665f'


def tsv(path):
    with open(path, encoding='utf-8', newline='') as fh:
        return list(csv.DictReader(fh, delimiter='\t', quoting=csv.QUOTE_NONE))


def bn(cell):
    return (Decimal(cell.replace(',', '')) / 100000).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)


def compute(out):
    """The two computed tables: written under <out>/record/ and returned as the data the page draws."""
    cells = tsv(ENTRY / 'record/prospectus_cells.tsv')
    v = {(c['series'], c['period']): c for c in cells}
    periods = ['2023', '2024', '2025', 'Jan–Mar 2026']
    books_rows = ['period\trevenue_bn_yuan\tnet_result_bn_yuan\temployees\tfact_ids']
    books = []
    for p in periods:
        rev, net, staff = bn(v[('revenue', p)]['value_as_printed']), bn(v[('net_result', p)]['value_as_printed']), v[('employees', p)]['value_as_printed']
        books_rows.append(f'{p}\t{rev}\t{net}\t{staff}\tF22 F23 F24')
        t = 2026.125 if p.startswith('Jan') else int(p) + 0.5
        books.append((p, t, float(rev), float(net), staff))
    q_rows = ['year\tquarter\tnand_sales_bn_yuan\tfact_id']
    quarters = []
    for c in cells:
        if c['series'] == 'nand_sales':
            yr, q = c['period'].split(' Q')
            val = bn(c['value_as_printed'])
            q_rows.append(f'{yr}\t{q}\t{val}\t{c["fact_id"]}')
            quarters.append((int(yr), int(q), float(val)))
    (out / 'record').mkdir(parents=True, exist_ok=True)
    (out / 'record/books_bn_yuan.tsv').write_text('\n'.join(books_rows) + '\n', encoding='utf-8')
    (out / 'record/nand_sales_by_quarter_bn_yuan.tsv').write_text('\n'.join(q_rows) + '\n', encoding='utf-8')
    shares = tsv(ENTRY / 'record/shares.tsv')
    gartner = [(int(s['period']), float(s['share_percent']), s['label_drawn']) for s in shares if s['tracker'] == 'Gartner via KIET']
    cp = []
    for s in shares:
        if s['tracker'] == 'Counterpoint Research':
            q, yr = s['period'].split()
            cp.append((s['period'], int(yr) + (int(q[1]) - 0.5) / 4, int(s['share_percent'])))
    colour = {'Yangtze Memory': 'CN', 'Samsung': 'NEUTRAL', 'SK hynix': 'KR'}
    china = []
    for s in shares:
        if s['tracker'] == 'Omdia via Reuters':
            name = s['measure'].split(': ')[1]
            a, b = (float(x) for x in s['share_percent'].split(' to '))
            china.append((name, a, b, colour[name]))
    return {'books': books, 'quarters': quarters, 'china': china, 'gartner': gartner, 'cp': cp}


def esc(s):
    return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


# ---- geometry: one time axis for panels 1 to 3 (SVG user units = CSS px on the 1500 px canvas) ----
W, H = 1332, 900
X0, X1 = 64, 1016
T0, T1 = 2022.0, 2027.0
RC = 1040                         # right-hand column for row names and notes


def x(t):
    return X0 + (t - T0) * (X1 - X0) / (T1 - T0)


def day(year, doy):
    return year + (doy - 0.5) / 365


T_OCT7, T_DEC16 = day(2022, 280), day(2022, 350)
T_OCT17_23, T_DEC31_25, T_NOV3_26 = day(2023, 290), 2026.0, day(2026, 307)


def T(xx, yy, parts, anchor='start'):
    """One <text> of styled runs: parts = [(class, string), ...]."""
    runs = ''.join(f'<tspan class="{c}">{esc(s)}</tspan>' for c, s in parts)
    return f'<text class="t" x="{xx:.1f}" y="{yy:.1f}" text-anchor="{anchor}" xml:space="preserve">{runs}</text>'


def title(n, yy, s):
    return (f'<circle cx="{X0 - 50 + 13}" cy="{yy - 7}" r="13" fill="{INK}"/>'
            f'<text class="t num" x="{X0 - 50 + 13}" y="{yy - 0.5}" text-anchor="middle">{n}</text>' + T(X0 - 14, yy, [('ptitle', s)]))


def rule(xx, ya, yb):
    return (f'<line x1="{xx:.1f}" x2="{xx:.1f}" y1="{ya}" y2="{yb}" stroke="{BG}" stroke-width="11"/>'
            f'<line x1="{xx:.1f}" x2="{xx:.1f}" y1="{ya}" y2="{yb}" stroke="{INK}" stroke-width="2.5"/>')


def panels(d):
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
         'aria-label="Four linked panels: U.S. actions on Yangtze Memory and on SK hynix plants in China, 2022 to 2026; '
         'Yangtze Memory revenue and net result by year; its share of world NAND revenue; data in the table below">']
    xl = x(T_DEC16)

    # ---------- 1. what Washington did: one status band per company, the words inside the bands ----------
    o.append(title(1, 22, 'Washington tightened the rules for both'))
    x7, xe, xn, x26 = x(T_OCT7), x(T_DEC31_25), x(T_NOV3_26), x(2026.93)
    BH = 40                                   # band height

    def band(xa, xb, yy, colour, opacity=1.0):
        return (f'<rect x="{xa:.1f}" y="{yy}" width="{xb - xa:.1f}" height="{BH}" fill="{colour}" fill-opacity="{opacity}"/>')

    # the years, above the bands (the shared axis is labelled again under panel 3)
    for yr in range(2022, 2027):
        o.append(f'<text class="tick t" x="{(x(yr) + x(yr + 1)) / 2:.1f}" y="52" text-anchor="middle">{yr}</text>')

    def years(yy):
        return ''.join(f'<line x1="{x(yr):.1f}" x2="{x(yr):.1f}" y1="{yy - 7}" y2="{yy - 1}" stroke="{AXIS}" stroke-width="2"/>'
                       for yr in range(2022, 2028))

    # row 1: Yangtze Memory
    y1 = 88
    o.append(f'<rect x="{X0}" y="66" width="15" height="15" fill="{CN}"/>')
    o.append(T(X0 + 24, 80, [('labb', 'Yangtze Memory')]))
    o.append(band(X0, x7, y1, NEUTRAL, 0.10))
    o.append(band(x7, xl, y1, CN, 0.30))
    o.append(band(xl, X1, y1, CN))
    o.append(years(y1))
    o.append(T(xl + 14, y1 + 27, [('inband', 'U.S. blacklist (Entity List) · Dec. 16, 2022')]))
    o.append(T(X0, y1 + BH + 23, [('lab2', 'Covered items: license required, presumed denial. Diversion risk: Huawei and Hikvision.')]))
    o.append(T(X0, y1 + BH + 46, [('quote', 'TrendForce warned of a 3D NAND exit risk by 2024.')]))
    # row 2: SK hynix's plants in China
    y2 = 212
    o.append(f'<rect x="{X0}" y="190" width="15" height="15" fill="{KR}"/>')
    o.append(T(X0 + 24, 204, [('labb', 'SK hynix'), ('note', '   Dalian, China')]))
    o.append(band(X0, x7, y2, NEUTRAL, 0.10))
    o.append(band(x7, xe, y2, KR, 0.22))
    o.append(band(xe, x26, y2, KR))
    o.append(years(y2))
    o.append(T(x7 + 14, y2 + 27, [('inbandd', 'Tool permission ended Dec. 31, 2025')]))
    o.append(T((xe + x26) / 2, y2 + 27, [('inband', 'Tool cap')], 'middle'))
    o.append(f'<line x1="{xn:.1f}" x2="{xn:.1f}" y1="{y2 + BH}" y2="{y2 + BH + 12}" stroke="{INK}" stroke-width="2.5"/>')
    o.append(f'<circle cx="{xn:.1f}" cy="{y2 + BH}" r="5.5" fill="{INK}"/>')
    o.append(T(X1, y2 + BH + 30, [('kick', 'NOV. 3, 2026'), ('lab', '  Extra tools held up')], 'end'))
    # the shared start of both bands
    o.append(T(X0, 304, [('kick', 'OCT. 7, 2022'), ('lab2', '  License rule for advanced NAND plants in China.')]))

    # ---------- 2. Yangtze Memory's own books: NAND sales by quarter, and the year's revenue, result and staff ----------
    o.append(title(2, 340, 'Yangtze Memory recovered as capacity and prices rose'))
    o.append(f'<rect x="{X0}" y="350" width="26" height="14" fill="{CN}"/>')
    o.append(T(X0 + 36, 363, [('note', 'Quarterly NAND sales · billion yuan')]))
    top, zero, per = 384, 498, 2.5                      # 2.5 px per billion yuan

    def yb(v):
        return zero - v * per
    for v in (20, 40):
        o.append(f'<line x1="{X0}" x2="{X1}" y1="{yb(v):.1f}" y2="{yb(v):.1f}" stroke="{GRID}" stroke-width="1.5"/>')
        o.append(f'<text class="tick t" x="{X0 - 12}" y="{yb(v) + 6:.1f}" text-anchor="end">{v}</text>')
    o.append(f'<text class="tick t" x="{X0 - 12}" y="{zero + 6:.1f}" text-anchor="end">0</text>')
    o.append(rule(xl, top - 4, zero))
    o.append(T(xl + 12, top + 10, [('kick', 'BLACKLISTED DEC. 16, 2022')]))
    o.append(T(X0 + 8, zero - 10, [('note', '2022: not reported')]))
    o.append(f'<line x1="{X0}" x2="{X1}" y1="{zero:.1f}" y2="{zero:.1f}" stroke="{AXIS}" stroke-width="2"/>')
    BW = 36
    for yr, q, v in d['quarters']:
        xc = x(yr + (q - 0.5) / 4)
        o.append(f'<rect x="{xc - BW / 2:.1f}" y="{yb(v):.1f}" width="{BW}" height="{zero - yb(v):.1f}" rx="3" fill="{CN}">'
                 f'<title>NAND sales, Q{q} {yr}: {v:.2f} billion yuan</title></rect>')
        o.append(f'<text class="qval t" x="{xc:.1f}" y="{yb(v) - 7:.1f}" text-anchor="middle">{v:.1f}</text>')
        # the time point of each bar, directly under it: the quarter, and the year under each group of four
        o.append(f'<text class="qlab t" x="{xc:.1f}" y="{zero + 19}" text-anchor="middle">Q{q}</text>')
    for yr in (2023, 2024, 2025, 2026):
        o.append(f'<text class="yearlab t" x="{x(yr + 0.5):.1f}" y="{zero + 42}" text-anchor="middle">{yr}</text>')
        o.append(f'<line x1="{x(yr):.1f}" x2="{x(yr):.1f}" y1="{zero}" y2="{zero + 46}" stroke="{AXIS}" stroke-width="2"/>')
    o.append(f'<line x1="{x(2027):.1f}" x2="{x(2027):.1f}" y1="{zero}" y2="{zero + 46}" stroke="{AXIS}" stroke-width="2"/>')
    # the year strip: three rows under the year labels, one column per year
    rows_y = (zero + 62, zero + 81, zero + 100)
    xr0 = x(2023) - 14
    o.append(T(xr0, zero + 19, [('note', 'Quarter')], 'end'))
    o.append(T(xr0, zero + 42, [('note', 'Year')], 'end'))
    o.append(T(xr0, rows_y[0], [('note', 'Total sales, bn yuan')], 'end'))
    o.append(T(xr0, rows_y[1], [('note', 'Net result, bn yuan')], 'end'))
    o.append(T(xr0, rows_y[2], [('note', 'Employees')], 'end'))
    for lab, t, rev, net, staff in d['books']:
        xc = x(int(t) + 0.5) if 'Jan' not in lab else x(2026.5)
        o.append(f'<text class="sval t" x="{xc:.1f}" y="{rows_y[0]}" text-anchor="middle">{rev:.1f}' + (' (Jan–Mar)' if 'Jan' in lab else '') + '</text>')
        o.append(f'<text class="sval t" x="{xc:.1f}" y="{rows_y[1]}" text-anchor="middle">' + (f'loss of {abs(net):.1f}' if net < 0 else f'profit {net:.1f}') + '</text>')
        o.append(f'<text class="sval t" x="{xc:.1f}" y="{rows_y[2]}" text-anchor="middle">{staff}</text>')
    o.append(T(RC, 390, [('kick', 'FEB. 2023')]))
    o.append(T(RC, 413, [('lab2', 'State shareholders add')]))
    o.append(T(RC, 436, [('lab2', 'equity and cash. Capital:')]))
    o.append(T(RC, 459, [('lab2', '56.3 to 105 billion yuan.')]))
    o.append(T(RC, 492, [('kick', '2025 VS. 2024')]))
    o.append(T(RC, 512, [('lab2', 'Volume +65%; price per')]))
    o.append(T(RC, 532, [('lab2', 'unit of storage −14%.')]))
    o.append(T(RC, 555, [('lab2', 'Second line at full output.')]))
    o.append(T(RC, 159, [('kick', 'SUPPLIER RESPONSE')]))
    o.append(T(RC, 182, [('lab2', 'Filing: faster diversification.')]))
    o.append(T(RC, 206, [('lab2', 'Reuters: Wuhan plant plan')]))
    o.append(T(RC, 229, [('lab2', 'up to 70% Chinese tools.')]))
    o.append(T(RC, 252, [('lab2', 'Early talks; imports continue.')]))
    o.append(T(RC, 576, [('kick', 'NAND SALES, BILLION YUAN')]))
    o.append(T(RC, 597, [('lab2', '2023: 14.1   2025: 56.7')]))
    o.append(T(RC, 628, [('kick', 'NAND SALES OFF MAINLAND')]))
    o.append(T(RC, 649, [('lab2', '2025: 57.28%   Q1 ’26: 63.28%')]))
    o.append(T(RC, 671, [('note', 'Customer registration; mostly')]))
    o.append(T(RC, 692, [('note', 'Hong Kong, Macao and Taiwan.')]))

    # ---------- 3. its share of world NAND revenue ----------
    o.append(title(3, 628, 'Yangtze Memory gained global NAND revenue share'))
    o.append(f'<rect x="{X0}" y="644" width="26" height="14" fill="{NEUTRAL}" fill-opacity="0.16"/>'
             f'<line x1="{X0 + 2}" x2="{X0 + 24}" y1="644" y2="644" stroke="{NEUTRAL}" stroke-width="4" stroke-linecap="round"/>')
    o.append(T(X0 + 36, 657, [('note', 'Gartner via KIET, full year')]))
    o.append(f'<line x1="{X0 + 300}" x2="{X0 + 340}" y1="651" y2="651" stroke="{CN}" stroke-width="5" stroke-linecap="round"/>'
             f'<circle cx="{X0 + 320}" cy="651" r="6.5" fill="{CN}" stroke="{BG}" stroke-width="2.5"/>')
    o.append(T(X0 + 350, 657, [('note', 'Counterpoint Research, by quarter')]))
    Y1s, Y0s, VMAX = 676, 852, 16.0

    def ys(v):
        return Y0s - v * (Y0s - Y1s) / VMAX
    for v in (5, 10, 15):
        o.append(f'<line x1="{X0}" x2="{X1}" y1="{ys(v):.1f}" y2="{ys(v):.1f}" stroke="{GRID}" stroke-width="1.5"/>')
        o.append(f'<text class="tick t" x="{X0 - 12}" y="{ys(v) + 6:.1f}" text-anchor="end">{v}%</text>')
    for yr, v, lab in d['gartner']:
        xa2, xb2 = x(yr) + 5, x(yr + 1) - 5
        xm = (xa2 + xb2) / 2
        o.append(f'<rect x="{xa2:.1f}" y="{ys(v):.1f}" width="{xb2 - xa2:.1f}" height="{Y0s - ys(v):.1f}" fill="{NEUTRAL}" '
                 f'fill-opacity="0.12"><title>Gartner via KIET, full-year {yr}: {lab}</title></rect>')
        o.append(f'<line x1="{xa2 + 3:.1f}" x2="{xb2 - 3:.1f}" y1="{ys(v):.1f}" y2="{ys(v):.1f}" stroke="{NEUTRAL}" '
                 'stroke-width="5" stroke-linecap="round"/>')
        o.append(f'<text class="val t" x="{xm:.1f}" y="{ys(v) - 13:.1f}" text-anchor="middle">{lab}</text>')
    o.append(rule(xl, Y1s - 8, Y0s))
    o.append(T(xl + 12, Y1s + 2, [('kick', 'BLACKLISTED')]))
    o.append(f'<line x1="{X0}" x2="{X1}" y1="{Y0s}" y2="{Y0s}" stroke="{AXIS}" stroke-width="2"/>')
    pts = [(x(t), ys(v)) for _, t, v in d['cp']]
    area = 'M' + ' L'.join(f'{px:.1f},{py:.1f}' for px, py in pts) + f' L{pts[-1][0]:.1f},{Y0s} L{pts[0][0]:.1f},{Y0s} Z'
    o.append(f'<path d="{area}" fill="{CN}" fill-opacity="0.10"/>')
    o.append('<path d="M' + ' L'.join(f'{px:.1f},{py:.1f}' for px, py in pts) + f'" fill="none" stroke="{CN}" '
             'stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>')
    for i, ((px, py), (q, _, v)) in enumerate(zip(pts, d['cp'])):
        r = 10 if i == len(pts) - 1 else 7
        o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r}" fill="{CN}" stroke="{BG}" stroke-width="3">'
                 f'<title>Counterpoint, {q}: {v}%</title></circle>')
    ex, ey = pts[-1]
    o.append(f'<text class="hero t" x="{ex + 10:.1f}" y="{ey - 24:.1f}" text-anchor="end">{d["cp"][-1][2]}%</text>')
    o.append(T(ex - 109, ey - 28, [('note', '16% of bits shipped in Q3 2026')], 'end'))
    for (px, _), (q, _, _) in zip(pts, d['cp']):
        o.append(T(px, Y0s + 18, [('qlab', q.split()[0])], 'middle'))
    # share of China's own NAND market, 2025 to the second quarter of 2026 (Omdia, as Reuters reports it)
    o.append(T(RC, 728, [('kick', 'SHARE OF CHINA’S MARKET')]))
    o.append(T(RC, 749, [('note', '2025 → Apr–Jun 2026 · Omdia')]))
    sxa, sxb = RC + 44, RC + 86
    colours = {'CN': CN, 'KR': KR, 'NEUTRAL': NEUTRAL}

    def ysl(v):
        return 868 - (v - 15) * 4.4
    for name, a, b, c in d['china']:
        col = colours[c]
        o.append(f'<line x1="{sxa}" x2="{sxb}" y1="{ysl(a):.1f}" y2="{ysl(b):.1f}" stroke="{col}" stroke-width="4.5" stroke-linecap="round">'
                 f'<title>{name}, share of China’s NAND market: {a:g}% in 2025, {b:g}% in the second quarter of 2026</title></line>')
        o.append(f'<circle cx="{sxa}" cy="{ysl(a):.1f}" r="6" fill="{col}" stroke="{BG}" stroke-width="2.5"/>')
        o.append(f'<circle cx="{sxb}" cy="{ysl(b):.1f}" r="6" fill="{col}" stroke="{BG}" stroke-width="2.5"/>')
        o.append(f'<text class="sval t" x="{sxa - 12}" y="{ysl(a) + 6:.1f}" text-anchor="end">{a:g}%</text>')
        o.append(T(sxb + 10, ysl(b) + 6, [('svalb', f'{b:g}%'), ('slab', f' {name}')]))
    for yr in range(2022, 2027):
        o.append(f'<text class="tick t" x="{(x(yr) + x(yr + 1)) / 2:.1f}" y="{Y0s + 40}" text-anchor="middle">{yr}</text>')
        if yr > 2022:
            o.append(f'<line x1="{x(yr):.1f}" x2="{x(yr):.1f}" y1="{Y0s}" y2="{Y0s + 8}" stroke="{AXIS}" stroke-width="2"/>')
    o.append('</svg>')
    return '\n'.join(o)


CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1500px;background:@BG}
body{font-family:'Inter',Arial,Helvetica,sans-serif;color:@INK;-webkit-font-smoothing:antialiased}
.page{width:1500px;height:1500px;padding:50px 84px 0;position:relative;overflow:hidden}
.kicker{font-size:18px;font-weight:700;letter-spacing:.17em;text-transform:uppercase;color:@MUTED}
h1{font-family:'Inter Display','Inter',Arial,sans-serif;font-size:47px;line-height:1.07;font-weight:800;letter-spacing:-.026em;margin-top:12px}
.plot{margin-top:22px}
svg text{font-family:'Inter',Arial,Helvetica,sans-serif;fill:@INK}
.tick{font-size:17px;fill:@MUTED;font-variant-numeric:tabular-nums}
.num{font-size:16px;font-weight:800;fill:@BG}
.ptitle{font-size:22px;font-weight:800;letter-spacing:-.01em}
.kick{font-size:14.5px;font-weight:700;letter-spacing:.13em;fill:@MUTED}
.lab{font-size:18.5px;font-weight:500}
.labb{font-size:18.5px;font-weight:800}
.lab2{font-size:18px;font-weight:500;fill:@SOFT}
.quote{font-size:17.5px;font-style:italic;fill:@SOFT}
.inband{font-size:18.5px;font-weight:800;fill:#ffffff}
.inbandd{font-size:18px;font-weight:800;fill:@INK}
.inbandl{font-size:17px;font-weight:500;fill:@SOFT}
.note{font-size:17px;fill:@MUTED}
.bval{font-size:19px;font-weight:700}
.qval{font-size:16.5px;font-weight:700;font-variant-numeric:tabular-nums}
.qlab{font-size:16px;font-weight:500;fill:@MUTED}
.yearlab{font-size:18.5px;font-weight:800}
.sval{font-size:17px;font-weight:700;font-variant-numeric:tabular-nums}
.svalb{font-size:17px;font-weight:800}
.slab{font-size:16.5px;font-weight:500;fill:@SOFT}
.val{font-size:25px;font-weight:800;letter-spacing:-.01em}
.hero{font-family:'Inter Display','Inter',Arial,sans-serif;font-size:54px;font-weight:800;letter-spacing:-.03em}
.p4{margin-top:22px}
.p4 .pt{display:flex;align-items:center;gap:10px;font-size:22px;font-weight:800;letter-spacing:-.01em}
.p4 .pt i{display:inline-flex;width:26px;height:26px;border-radius:50%;background:@INK;color:@BG;font-style:normal;font-size:16px;align-items:center;justify-content:center}
.chain{display:grid;grid-template-columns:1fr 34px 0.72fr 34px 1fr;gap:10px;margin-top:12px;align-items:start}
.card{border-top:5px solid @KR;padding-top:9px}
.card .when{font-size:14.5px;font-weight:700;letter-spacing:.13em;text-transform:uppercase;color:@MUTED}
.card p{font-size:22.5px;line-height:1.28;font-weight:500;margin-top:5px;letter-spacing:-.005em}
.card b{font-weight:800}
.arrow{font-size:30px;color:@KR;font-weight:700;padding-top:22px;text-align:center}
.foot{position:absolute;left:84px;right:84px;bottom:30px;border-top:2px solid @GRID;padding-top:11px;font-size:15.5px;line-height:1.42;color:@MUTED}
.foot b{color:@INK;font-weight:700}
.table{padding:40px 84px;font-size:16px}
.table table{border-collapse:collapse;margin-bottom:24px}.table td,.table th{padding:4px 14px;border-bottom:1px solid @GRID;text-align:left}
"""
for k, v in (('@BG', BG), ('@INK', INK), ('@SOFT', SOFT), ('@MUTED', MUTED), ('@GRID', GRID), ('@KR', KR)):
    CSS = CSS.replace(k, v)


def page(d):
    t1 = ''.join(f'<tr><td>{lab}</td><td>{rev:.2f}</td><td>{net:+.2f}</td><td>{staff}</td></tr>' for lab, _, rev, net, staff in d['books'])
    t3 = ''.join(f'<tr><td>Q{q} {yr}</td><td>{v:.2f}</td></tr>' for yr, q, v in d['quarters'])
    t4 = ''.join(f'<tr><td>{name}</td><td>{a:g}%</td><td>{b:g}%</td></tr>' for name, a, b, _ in d['china'])
    t2 = ''.join(f'<tr><td>Gartner via KIET</td><td>Full-year {yr}</td><td>{lab}</td></tr>' for yr, _, lab in d['gartner'])
    t2 += ''.join(f'<tr><td>Counterpoint Research</td><td>{q}</td><td>{v}%</td></tr>' for q, _, v in d['cp'])
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Yangtze Memory, SK hynix and the U.S. export rules, 2022 to 2026</title>
<style>{CSS}</style></head><body><div class="page" id="page">
<div class="kicker">NAND flash memory · U.S. export rules, 2022–2026</div>
<h1>U.S. chip controls pushed China to find new suppliers.<br>They held up tools a planned New York plant needed.</h1>
<div class="plot">{panels(d)}</div>
<div class="p4"><div class="pt"><i>4</i>Dalian tools were a condition for Marcy</div>
<div class="chain">
<div class="card"><div class="when">Oct. 14, 2026</div><p>Reuters: More Dalian output to help pay for Marcy.</p></div>
<div class="arrow">→</div>
<div class="card"><div class="when">Nov. 3, 2026</div><p>U.S. holds up approval.</p></div>
<div class="arrow">→</div>
<div class="card"><div class="when">Dec. 4, 2026</div><p>Solidigm drops proposed <b>$45&nbsp;billion</b> Marcy, New&nbsp;York complex. Approval outstanding.</p></div>
</div></div>
<div class="foot">2023 loss: weak demand, construction, research. Staff includes Wuhan Xinxin. Nov. 27 filing: no decision. Marcy: thousands of jobs projected. NAND slowdown and tax deadline also mattered. Policy’s effect on sales is unmeasured.
<b>Sources</b> Federal Register, SK hynix filings, TrendForce, Yangtze Memory prospectus, Gartner via KIET, Counterpoint, Reuters (including Omdia).</div>
</div>
<div class="table"><table><tr><th>Yangtze Memory, billion yuan</th><th>Revenue</th><th>Net result</th><th>Staff at period end</th></tr>{t1}</table>
<table><tr><th>Yangtze Memory, NAND sales by quarter</th><th>Billion yuan</th></tr>{t3}</table>
<table><tr><th>Share of China’s NAND market (Omdia, via Reuters)</th><th>2025</th><th>Second quarter of 2026</th></tr>{t4}</table>
<table><tr><th>Tracker</th><th>Period</th><th>Share of worldwide NAND revenue</th></tr>{t2}</table></div>
</body></html>
"""


CHECK_JS = r"""() => {
  const els = [...document.querySelectorAll('#page svg text.t, #page h1, #page .kicker, #page .p4 .pt, #page .card p, #page .card .when, #page .arrow, #page .foot')];
  const boxes = els.map(e => ({ r: e.getBoundingClientRect(), s: (e.textContent || '').trim().slice(0, 44) }));
  const bad = [];
  const svg = document.querySelector('#page svg').getBoundingClientRect();
  for (const e of document.querySelectorAll('#page svg text.t')) {
    const r = e.getBoundingClientRect();
    if (r.left < svg.left - 0.5 || r.right > svg.right + 0.5 || r.top < svg.top - 0.5 || r.bottom > svg.bottom + 0.5) bad.push(['clipped by the plot box', (e.textContent || '').trim().slice(0, 44)]);
  }
  for (const b of boxes) if (b.r.left < 0 || b.r.top < 0 || b.r.right > 1500 || b.r.bottom > 1500) bad.push(['outside', b.s]);
  for (let i = 0; i < boxes.length; i++) for (let j = 0; j < i; j++) {
    const a = boxes[i].r, c = boxes[j].r;
    if (a.left < c.right - 1 && c.left < a.right - 1 && a.top < c.bottom - 1 && c.top < a.bottom - 1) bad.push(['overlap', boxes[i].s, boxes[j].s]);
  }
  const page = document.querySelector('#page');
    const prose = els.filter(e => !e.matches('.tick, .num, .qval, .qlab, .yearlab, .sval, .val, .hero, .arrow, .card .when'));
  const words = (prose.map(e => e.textContent).join(' ').match(/\b(?:[A-Za-z]+[.’'-]?)+\b/g) || []).length;
  const marks = [page.querySelectorAll('svg rect[fill-opacity]').length,
                 page.querySelectorAll('svg rect > title').length,
                 page.querySelectorAll('svg circle > title, svg line > title').length,
                 page.querySelectorAll('.chain .card').length];
  const foot = document.querySelector('#page .foot').getBoundingClientRect();
  const chain = document.querySelector('#page .chain').getBoundingClientRect();
  if (chain.bottom > foot.top - 6) bad.push(['panel 4 runs into the footnote', Math.round(chain.bottom), Math.round(foot.top)]);
  return { bad, words, marks, n: boxes.length, inter: document.fonts.check("700 20px 'Inter'"), display: document.fonts.check("800 60px 'Inter Display'"),
           gap: Math.round(foot.top - chain.bottom) };
}"""


class Texts(HTMLParser):
    """Collects every visible string of the page (#page): each SVG <text>, and each HTML block that holds text."""
    BLOCKS = {'kicker', 'pt', 'when', 'arrow', 'foot'}

    def __init__(self):
        super().__init__()
        self.stack, self.out, self.buf, self.in_page, self.depth = [], [], None, False, 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = (a.get('class') or '').split()
        if a.get('id') == 'page':
            self.in_page = True
        if not self.in_page:
            return
        if tag in ('style', 'title'):
            self.stack.append(('skip', tag)); return
        if self.buf is None and (tag == 'text' or tag == 'h1' or (tag == 'p' and self.stack and self.stack[-1][0] == 'card')
                                 or (tag == 'div' and set(cls) & self.BLOCKS)):
            kind = tag if tag in ('text', 'h1') else ('card' if tag == 'p' else (set(cls) & self.BLOCKS).pop())
            if tag == 'text':
                kind = 'text ' + ' '.join(c for c in cls if c != 't')
            self.buf = [kind, '', tag, 0]
        if self.buf is not None and tag == self.buf[2]:
            self.buf[3] += 1
        if self.buf is not None and tag in ('br', 'i'):
            self.buf[1] += ' '
        self.stack.append(('card' if 'card' in cls else 'x', tag))

    def handle_startendtag(self, tag, attrs):
        if self.buf is not None and tag == 'br':
            self.buf[1] += ' '

    def handle_endtag(self, tag):
        if not self.in_page:
            return
        if self.stack:
            self.stack.pop()
        if self.buf is not None and tag == 'i':
            self.buf[1] += ' '
        if self.buf is not None and tag == self.buf[2]:
            self.buf[3] -= 1
            if self.buf[3] == 0:
                text = ' '.join(self.buf[1].replace('\xa0', ' ').split())
                if text:
                    self.out.append((self.buf[0], text))
                self.buf = None

    def handle_data(self, data):
        if self.buf is not None and not (self.stack and self.stack[-1][0] == 'skip'):
            self.buf[1] += data


def elements(html):
    page = html.split('<div class="table">')[0]          # the data table under the page is not drawn
    p = Texts()
    p.feed(page)
    rules = [(r['match'], r['fact_ids']) for r in tsv(ENTRY / 'record/element_facts.tsv')]
    lines = ['element_id\tkind\ttext\tfact_ids']
    missing = []
    for i, (kind, text) in enumerate(p.out, 1):
        facts = next((f for m, f in rules if m == f'{kind}|{text}'), None)
        if facts is None:
            facts = next((f for m, f in rules if m == text), None)
        if facts is None:
            missing.append(text)
            continue
        lines.append(f'E{i}\t{kind}\t{text}\t{facts}')
    if missing:
        raise SystemExit('draw: FAIL (strings with no row in record/element_facts.tsv: ' + ' | '.join(missing) + ')')
    return '\n'.join(lines) + '\n'


def render(out, browser_path):
    from playwright.sync_api import sync_playwright
    from PIL import Image
    profile_root = tempfile.mkdtemp(prefix='browser_', dir=out)   # left in place: this build removes nothing
    if True:
        old_cwd = Path.cwd()
        os.chdir(profile_root)
        try:
            os.environ['TMPDIR'] = '.'
            os.environ['XDG_CONFIG_HOME'] = profile_root
            os.environ['XDG_CACHE_HOME'] = profile_root
            with sync_playwright() as p:
                b = p.chromium.launch(executable_path=browser_path)
                pg = b.new_page(viewport={'width': SIDE, 'height': SIDE}, device_scale_factor=2)
                pg.goto((out / f'{STEM}.html').as_uri())
                pg.wait_for_timeout(300)
                rep = pg.evaluate(CHECK_JS)
                pg.screenshot(path=str(out / f'{STEM}.png'), clip={'x': 0, 'y': 0, 'width': SIDE, 'height': SIDE})
                b.close()
        finally:
            os.chdir(old_cwd)
    if not all(rep['marks']) or rep['bad'] or not (rep['inter'] and rep['display']):
        raise SystemExit(f"draw: FAIL (layout or fonts: {rep['bad']} inter={rep['inter']} display={rep['display']})")
    with Image.open(out / f'{STEM}.png') as im:
        if im.size != (3000, 3000):
            raise SystemExit(f'draw: FAIL (size {im.size})')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--browser', required=True)
    a = ap.parse_args()
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    d = compute(out)
    html = page(d)
    (out / f'{STEM}.html').write_text(html)
    (out / 'elements.tsv').write_text(elements(html), encoding='utf-8')
    render(out, a.browser)
    print(f'draw: wrote figure.png, figure.html, elements.tsv and two computed tables to {out.name}/')


if __name__ == '__main__':
    sys.dont_write_bytecode = True
    main()

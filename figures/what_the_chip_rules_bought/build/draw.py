"""Draw the figure: ROWS below -> HTML -> <out>/figure.png and <out>/figure.html (3000 x 3000).

Every number, date and name rests on a row of record/rows.tsv (build/element_rows.tsv names it; build/check.py
checks it). The Inter font is embedded from INTER_DIR (default: the system folder of the Debian/Ubuntu package
fonts-inter). Run from the entry's folder: python3 -I -B build/draw.py --out <folder>
"""
import argparse
import base64
from dataclasses import dataclass
from html import escape
import os
from pathlib import Path
import sys

INTER = Path(os.environ.get('INTER_DIR', '/usr/share/fonts/opentype/inter'))
INK, PAPER, RED, TINT = '#1b211e', '#f7f4ee', '#c8321f', '#f8e1d8'
DAMAGE = 'booked a $4.5 billion charge'
HEADLINE = ("Nvidia booked a $4.5 billion charge from the China chip rules, and I haven't found a measurement of "
            'the lead in AI models those rules bought.')
SOURCE_LINE = 'Sources · Nvidia and AMD SEC filings · Kazunobu Hayakawa · Epoch AI'
SEARCH = ("I still haven't found a study that uses the performance of models China actually released "
          'to estimate how much the chip rules since October 2022 held them back.')
FOOT_CAUTION = "I'd need an estimate of how those models would have performed without the rules"


@dataclass(frozen=True)
class Row:
    date: str
    action: str
    subject: str
    place: str
    speaker: str
    quote: str
    value: str
    label: str
    detail: str
    period: str = ''
    style: str = ''


ROWS = (
    Row('April 2025', 'H20 exports to China need a US license', 'Nvidia',
        'Santa Clara, California', 'NVIDIA FILING', 'excess inventory and purchase obligations',
        '$4.5B', 'Charge booked', 'First quarter of fiscal 2026', style='nvidia'),
    Row('April 2025', 'MI308 exports to China need a US license', 'AMD', '', 'AMD FILING',
        'inventory and related charges', '$800M', 'Initial charges, approx.',
        'About $360M reversed', 'Fiscal 2025', 'amd'),
    Row('October 2022', 'Commerce tightens chip rules', 'US processor exports', 'China and Hong Kong',
        'KAZUNOBU HAYAKAWA', 'quantities of processors', '56%', 'Estimated shipment drop',
        'Against a no-rule estimate', 'Data through September 2023', 'trade'),
    Row('January 2026', 'Epoch AI compares releases', 'Leading AI models', 'US and China',
        'EPOCH AI', 'Chinese models have trailed US capabilities', '7-month gap', 'Average gap measured',
        'I found no estimate of the rules’ share', 'Models released since 2023', 'gap'),
    Row('October 2022', 'Chip rules since this date', 'Models China actually released', '', 'WHAT I FOUND',
        SEARCH, 'No estimate', 'Months the rules bought', 'I found no study measuring it', style='ghost'),
)


CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1500px;height:1500px;background:var(--paper);color:var(--ink)}
body{font-family:Inter,sans-serif;font-variant-numeric:tabular-nums}
main{width:1500px;height:1500px;padding:42px 50px 26px;display:flex;flex-direction:column}
h1{font-size:58px;line-height:1.10;letter-spacing:-2.5px;font-weight:800}
h1 strong{color:var(--red)}
.columns,.row{display:grid;grid-template-columns:292px 72px minmax(0,1fr) 407px}
.columns{margin-top:22px;align-items:stretch;font-size:21px;letter-spacing:1.7px;font-weight:800;
  border-bottom:4px solid var(--ink)}
.columns div{padding:10px 0}
.columns .right{background:var(--red);color:white;text-align:right;padding-right:20px}
.rows{display:grid;grid-template-rows:minmax(0,1fr) minmax(0,1fr) minmax(0,.98fr) minmax(0,1.04fr) minmax(0,1.24fr);
  flex:1;min-height:0}
.row{min-height:0;grid-template-rows:minmax(0,1fr);border-bottom:2px solid #d8d2c4}
.row.ghost{border-top:4px solid var(--ink)}
.when{margin:9px 0;border-radius:5px;background:var(--ink);color:var(--paper);padding:14px 19px;
  display:flex;flex-direction:column;justify-content:center;min-height:0}
.date{display:flex;align-items:baseline;gap:10px;white-space:nowrap}
.month{font-size:19px;text-transform:uppercase;font-weight:800;color:var(--tint);letter-spacing:1px}
.year{font-size:54px;font-weight:800;line-height:1.13;letter-spacing:-2px}
.action{font-size:28px;font-weight:800;line-height:1.12;margin-top:8px}
.arrow{align-self:center;justify-self:center;width:57px;height:30px}
.record{align-self:center;padding:10px 15px 10px 0;min-width:0}
.who{font-size:40px;font-weight:800;line-height:1.14;letter-spacing:-1.05px}
.place{margin-top:9px;display:inline-flex;align-items:center;gap:8px;font-size:23px;font-weight:600;
  padding:3px 12px 4px;border:2px solid var(--ink);border-radius:30px;white-space:nowrap}
.pin{width:18px;height:18px}
.said{margin-top:10px;font-weight:800;font-size:24px;line-height:1.22}
.speaker{display:block;font-weight:800;font-size:18px;letter-spacing:.8px;margin-bottom:3px;white-space:nowrap}
.outcome{background:var(--tint);text-align:right;padding:9px 20px;display:flex;flex-direction:column;
  justify-content:center;min-width:0;min-height:0}
.value{font-size:85px;font-weight:800;line-height:1.08;letter-spacing:-4px;white-space:nowrap;color:var(--red)}
.nvidia .value{font-size:104px}
.gap .value{font-size:55px;letter-spacing:-1.6px}
.ghost .value{font-size:59px;font-weight:600;color:transparent;-webkit-text-stroke:2.4px var(--red);letter-spacing:.8px}
.label{font-weight:800;font-size:27px;line-height:1.1;margin-top:5px;letter-spacing:-.35px}
.detail,.period{font-size:20px;line-height:1.12;margin-top:4px}
.amd .detail,.gap .detail{font-size:24px;font-weight:800}
.ghost .said{font-weight:600;font-size:24px}
.ghost .speaker{display:inline;margin-right:7px}
.ghost .label{font-size:28px}
footer{padding-top:11px;font-size:25px;line-height:1.22}
.sources{font-size:22px;font-weight:600;margin-top:2px}
"""

ARROW = ('<svg class="arrow" viewBox="0 0 60 34" aria-hidden="true">'
         '<path d="M3 17h51M40 3l15 14-15 14" fill="none" stroke="currentColor" '
         'stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
PIN = ('<svg class="pin" viewBox="0 0 22 22" aria-hidden="true">'
       '<path d="M11 1a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7z" fill="currentColor"/>'
       '<circle cx="11" cy="8" r="3" fill="var(--paper)"/></svg>')


def row_html(row):
    month, year = row.date.split()
    place = f'<div class="place">{PIN}{escape(row.place)}</div>' if row.place else ''
    quoted = escape(row.quote)
    if row.style != 'ghost':
        quoted = '“' + quoted + '”'
    period = f'<div class="period">{escape(row.period)}</div>' if row.period else ''
    return f'''<section class="row {row.style}">
      <div class="when"><div class="date"><span class="month">{month}</span><span class="year">{year}</span></div>
        <div class="action">{escape(row.action)}</div></div>{ARROW}
      <div class="record"><div class="who">{escape(row.subject)}</div>{place}
        <div class="said"><span class="speaker">{escape(row.speaker)}</span>{quoted}</div></div>
      <div class="outcome"><div class="value">{escape(row.value)}</div><div class="label">{escape(row.label)}</div>
        <div class="detail">{escape(row.detail)}</div>{period}</div>
    </section>'''


def document(rows, caution):
    fonts = []
    for weight, filename in ((400, 'Regular'), (600, 'SemiBold'), (800, 'ExtraBold')):
        encoded = base64.b64encode((INTER / f'Inter-{filename}.otf').read_bytes()).decode('ascii')
        fonts.append(f'@font-face{{font-family:Inter;font-weight:{weight};'
                     f'src:url(data:font/otf;base64,{encoded}) format("opentype")}}')
    before, after = HEADLINE.split(DAMAGE)
    sections = ''.join(row_html(row) for row in rows)
    return f'''<!doctype html><html lang="en"><meta charset="utf-8"><title>What the chip rules bought</title>
    <style>:root{{--ink:{INK};--paper:{PAPER};--red:{RED};--tint:{TINT}}}{''.join(fonts)}{CSS}</style>
    <main><h1>{escape(before)}<strong>{escape(DAMAGE)}</strong>{escape(after)}</h1>
      <div class="columns"><div>WHAT HAPPENED</div><div></div><div>WHO OR WHAT</div>
        <div class="right">WHAT THE RECORD SHOWS</div></div>
      <div class="rows">{sections}</div>
      <footer><div class="caution">{escape(caution)}.</div><div class="sources">{escape(SOURCE_LINE)}</div></footer>
    </main></html>'''


LAYOUT = '''() => {
    const bad = [];
    const main = document.querySelector('main');
    const canvas = main.getBoundingClientRect();
    const outside = (inner, outer) => inner.left < outer.left - 1 || inner.right > outer.right + 1 ||
        inner.top < outer.top - 1 || inner.bottom > outer.bottom + 1;
    for (const el of [main, ...main.querySelectorAll('*')]) {
        const box = el.getBoundingClientRect();
        const name = el.getAttribute('class') || el.tagName;
        if (outside(box, canvas) || (el.clientWidth && el.scrollWidth > el.clientWidth + 1) ||
            (el.matches('main, .row, .when, .record, .outcome') && el.scrollHeight > el.clientHeight + 1)) bad.push(name);
        const cell = el.closest('.when, .record, .outcome');
        if (cell && outside(box, cell.getBoundingClientRect())) bad.push('cell: ' + name);
        const row = el.closest('.row');
        if (row && outside(box, row.getBoundingClientRect())) bad.push('row: ' + name);
    }
    for (const el of main.querySelectorAll('.said, .label, .detail, .value, .caution')) {
        const range = document.createRange();
        range.selectNodeContents(el);
        if ([...range.getClientRects()].some(r => outside(r, el.closest('.record, .outcome, footer').getBoundingClientRect())))
            bad.push('text: ' + el.className);
    }
    const caution = document.querySelector('.caution');
    if (caution.clientHeight > 1.5 * parseFloat(getComputedStyle(caution).lineHeight)) bad.push('footnote wraps');
    return {width: main.scrollWidth, height: main.scrollHeight, bad};
}'''


def render(rows, caution, out):
    from PIL import Image
    from playwright.sync_api import sync_playwright

    markup = document(rows, caution)
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(args=['--disable-breakpad', '--disable-background-networking'])
        page = browser.new_page(viewport={'width': 1500, 'height': 1500}, device_scale_factor=2)
        page.route('**/*', lambda route: route.abort())
        page.set_content(markup)
        loaded = page.evaluate('''async () => {
            const weights = [400, 600, 800];
            const faces = await Promise.all(weights.map(w => document.fonts.load(w + ' 30px Inter')));
            return weights.every((w, i) => faces[i].some(f => f.status === 'loaded') &&
                document.fonts.check(w + ' 30px Inter'));
        }''')
        if not loaded:
            raise ValueError('embedded Inter failed to load')
        layout = page.evaluate(LAYOUT)
        if layout['bad'] or (layout['width'], layout['height']) != (1500, 1500):
            raise ValueError(f'layout overflow: {layout}')
        page.screenshot(path=out / 'figure.png')
        browser.close()

    with Image.open(out / 'figure.png') as chart:
        if chart.size != (3000, 3000):
            raise ValueError(f'unexpected raster dimensions: {chart.size}')
    (out / 'figure.html').write_text(markup, encoding='utf-8')
    print('draw: figure.png 3000 x 3000 and figure.html written; all embedded Inter weights loaded, no overflow')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--out', required=True, help='folder for figure.png and figure.html')
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    try:
        render(ROWS, FOOT_CAUTION, out)
    except ValueError as exc:
        print(f'FAIL: {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())

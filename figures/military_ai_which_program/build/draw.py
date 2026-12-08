"""Draw the figure: ROWS below -> HTML -> <out>/figure.png and <out>/figure.html (3000 x 3000).

Every number, date and name rests on a row of record/rows.tsv (build/element_rows.tsv names it; build/check.py
checks it). Inter is embedded from INTER_DIR (default: the system folder of the package fonts-inter); the Chinese
quotation is drawn in a subset of Noto Sans CJK Bold from CJK_FONT (default: the system file of the package
fonts-noto-cjk), subset by fontTools. The last field of each Row names the evidence row it was checked against
when the figure was made; the record rows are the ones to use. Run from the entry's folder:
python3 -I -B build/draw.py --out <folder>
"""
from argparse import ArgumentParser
from base64 import b64encode
from dataclasses import dataclass
from html import escape
from io import BytesIO
from pathlib import Path
import os
import sys

sys.dont_write_bytecode = True

TITLE = (
    "I haven't found a documented delay",
    "in a Chinese military AI program",
    "caused by U.S. chip rules.",
)
CAUTION = "A request tells you what someone wanted. I want the date it went into service."
SOURCES = "Pentagon · U.S. Commerce Department · Georgetown CSET · Chinese Hospital Association · Financial Times"
POST_QUESTION = 'Which Chinese military AI program did the rules slow down?'
QUESTION = POST_QUESTION.replace('Chinese ', '', 1)
LOOKED_IN = ('the Pentagon report,', "Commerce's rules and", "Georgetown's procurement studies")
FINDING = 'Not found'
FINDING_LABEL = 'A documented military delay'
FINDING_SCOPE = 'in the public records I checked'


@dataclass(frozen=True)
class Row:
    date: str
    action: str
    subject: str
    by: str
    quote: str
    result: str
    metric: str
    source: str
    period: str = ''
    place: str = ''
    translation: str = ''
    detail: str = ''

    @property
    def subject_label(self):
        return f'{self.place}’s {self.subject}' if self.place else self.subject


ROWS = (
    Row('2025', 'Pentagon reports on chip access', 'AI sector',
        'PENTAGON', 'limited access to high-performance AI accelerators',
        'Chip scarcity', 'Reported for AI sector', 'sector_constraint', period='2024', place='China'),
    Row('May 2025', 'Lab asks for restricted chips', 'PLA research lab',
        'GEORGETOWN', 'which are export controlled',
        '16', 'Nvidia H100s requested', 'restricted_h100'),
    Row('March 2025', 'Hospital reports model in use', 'PLA General Hospital',
        'HOSPITAL ACCOUNT', '完成DeepSeek-R1模型的本地部署',
        'R1 ran', 'Reported on Huawei Ascend', 'hospital_quote',
        translation='Completed local deployment of the DeepSeek R1 model'),
    Row('August 2025', 'Financial Times reports a delay', 'DeepSeek',
        'FINANCIAL TIMES', 'after failing to train it using Huawei’s chips',
        'R2 delay', 'Civilian model\nUnnamed sources', 'ft_quote',
        detail='Another source cited delays in labeling data.'),
    Row('September 2025', 'Georgetown reviews awards', 'PLA award records',
        'GEORGETOWN', 'AI-related award notices',
        '2,857', 'Award notices studied', 'awards_sample', period='January 2023 to December 2024'),
)


STYLE = """
* {box-sizing:border-box;margin:0;padding:0}
:root {--ink:#1b211e;--paper:#f7f4ee;--red:#c8321f;--tint:#f8e1d8;--rule:#d8d2c4;--dim:#535c56}
html,body {width:1500px;height:1500px;background:var(--paper);color:var(--ink)}
body {font-family:"Chart Inter";font-variant-numeric:tabular-nums}
main {padding:34px 48px 28px;height:1500px;display:flex;flex-direction:column}
h1 {padding:5px 0;font-size:68px;line-height:1.035;font-weight:800;letter-spacing:-2.4px}
h1 strong {color:var(--red)}
h1 span,h1 strong {display:block}
.columns,.row {display:grid;grid-template-columns:315px minmax(0,1fr) 410px}
.columns {align-items:end;font-weight:800;letter-spacing:1.7px;font-size:23px;margin-top:16px;
    border-bottom:5px solid var(--ink)}
.columns div {padding:10px 16px}
.columns div:nth-child(2) {padding-left:28px}
.columns div:last-child {background:var(--red);color:var(--paper);text-align:right;padding-right:22px}
.rows {display:flex;flex-direction:column;flex:1;min-height:0}
.row {flex:1;min-height:0;grid-template-rows:minmax(0,1fr);border-bottom:2px solid var(--rule)}
.move,.subject,.finding {display:flex;flex-direction:column;justify-content:center;min-width:0}
.move {background:var(--ink);color:var(--paper);border-radius:6px;padding:10px 18px;margin:8px 0}
.date {display:flex;align-items:baseline;gap:10px}
.month:empty {display:none}
.month {font-size:22px;letter-spacing:.65px;font-weight:800;color:var(--tint)}
.year {font-size:44px;line-height:1;font-weight:800;letter-spacing:-1.9px}
.action {font-size:29px;line-height:1.1;font-weight:700;margin-top:7px;text-wrap:balance}
.subject {padding:8px 12px 8px 28px;align-items:flex-start}
h2 {font-size:41px;font-weight:800;line-height:1.06;letter-spacing:-1.2px}
.source {margin-top:6px;font-size:21px;letter-spacing:1px;font-weight:800;color:var(--dim)}
.quote {font-size:28px;font-weight:800;line-height:1.14;margin-top:3px}
.cjk {font-family:"Chart CJK","Chart Inter";font-size:31px}
.translation {font-size:23px;font-weight:600;margin-top:4px;line-height:1.12}
.finding {text-align:right;background:color-mix(in srgb,var(--tint) 65%,var(--paper));padding:8px 22px 8px 12px}
.result {color:var(--red);font-size:51px;line-height:1.04;font-weight:800;letter-spacing:-1.9px}
.result.numeric {font-size:64px;letter-spacing:-2.6px}
.metric {font-size:26px;font-weight:800;margin-top:5px;line-height:1.12;white-space:pre-line}
.period {font-size:23px;color:var(--dim);margin-top:4px;font-weight:600;line-height:1.12;white-space:pre-line}
.conclusion {flex:1.26;background:var(--tint);border-top:7px solid var(--ink);border-bottom:0}
.conclusion .move {margin:10px 0}
.question {font-size:32px;font-weight:800;line-height:1.13;letter-spacing:-.6px;text-wrap:balance}
.conclusion .source {margin:0 0 6px;color:var(--ink)}
.records-checked {font-size:35px;font-weight:800;line-height:1.13;letter-spacing:-.5px;white-space:pre-line}
.conclusion .finding {background:transparent}
.result.ghost {color:transparent;-webkit-text-stroke:3.6px var(--red);font-size:76px;line-height:1.05;
    letter-spacing:-.5px;white-space:nowrap}
.conclusion .metric {font-size:25px}
.conclusion .period {font-size:24px;color:var(--ink)}
footer {font-size:24px;line-height:1.3;font-weight:600;color:var(--dim);padding-top:12px}
footer strong {color:var(--ink)}
"""


def font_data(path):
    return b64encode(path.read_bytes()).decode()


def embedded_fonts(rows):
    base = Path(os.environ.get('INTER_DIR', '/usr/share/fonts/opentype/inter'))
    faces = []
    for weight, name in ((600, 'SemiBold'), (700, 'Bold'), (800, 'ExtraBold')):
        data = font_data(base / f'Inter-{name}.otf')
        faces.append(f'@font-face{{font-family:"Chart Inter";font-weight:{weight};'
                     f'src:url(data:font/otf;base64,{data}) format("opentype")}}')
    from fontTools import subset
    from fontTools.ttLib import TTFont
    cjk = TTFont(os.environ.get('CJK_FONT', '/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'), fontNumber=2)
    selection = subset.Subsetter()
    selection.populate(text=''.join(row.quote for row in rows if row.translation))
    selection.subset(cjk)
    payload = BytesIO()
    cjk.save(payload)
    data = b64encode(payload.getvalue()).decode()
    faces.append(f'@font-face{{font-family:"Chart CJK";font-weight:800;'
                 f'src:url(data:font/otf;base64,{data}) format("opentype")}}')
    return ''.join(faces)


def row_markup(row):
    month, _, year = row.date.rpartition(' ')
    translation = f'<p class="translation">{escape(row.translation)}</p>' if row.translation else ''
    detail = f'<p class="translation">{escape(row.detail)}</p>' if row.detail else ''
    cjk = ' cjk' if row.translation else ''
    numeric = ' numeric' if row.result[0].isdigit() else ''
    period_text = escape(row.period.replace(' to ', ' to\n'))
    period = f'<p class="period">{period_text}</p>' if row.period else ''
    return f"""<section class="row">
      <div class="move"><div class="date"><span class="month">{escape(month.upper())}</span>
        <span class="year">{escape(year)}</span></div><p class="action">{escape(row.action)}</p></div>
      <div class="subject"><h2>{escape(row.subject_label)}</h2>
        <p class="source">{escape(row.by)}</p><p class="quote{cjk}">“{escape(row.quote)}”</p>{translation}{detail}</div>
      <div class="finding"><div class="result{numeric}">{escape(row.result)}</div>
        <p class="metric">{escape(row.metric)}</p>{period}</div>
    </section>"""


def conclusion_markup():
    records = escape('\n'.join(LOOKED_IN))
    return f"""<section class="row conclusion">
      <div class="move"><h2 class="question">{escape(QUESTION)}</h2></div>
      <div class="subject"><p class="source">I LOOKED IN</p><p class="records-checked">{records}</p></div>
      <div class="finding"><div class="result ghost">{escape(FINDING)}</div>
        <p class="metric">{escape(FINDING_LABEL)}</p><p class="period">{escape(FINDING_SCOPE)}</p></div>
    </section>"""


def markup(rows, overflow):
    lines = f'<strong>{escape(TITLE[0])}</strong><span>{escape(TITLE[1])}</span><span>{escape(TITLE[2])}</span>'
    extra = '.row:first-child h2 {white-space:nowrap;font-size:200px}' if overflow else ''
    return f"""<!doctype html><html lang="en"><meta charset="utf-8">
    <title>{escape(' '.join(TITLE))}</title><style>{embedded_fonts(rows)}{STYLE}{extra}</style>
    <main><h1>{lines}</h1>
      <div class="columns"><div>THE RECORD</div><div>WHO OR WHAT</div><div>WHAT IT SHOWS</div></div>
      <div class="rows">{''.join(row_markup(row) for row in rows)}{conclusion_markup()}</div>
      <footer><div>{escape(CAUTION)}</div><div><strong>Sources</strong> · {escape(SOURCES)}</div></footer>
    </main></html>"""


LAYOUT_CHECK = r"""
async () => {
    const latin = ['600 22px "Chart Inter"', '700 28px "Chart Inter"', '800 44px "Chart Inter"'];
    const fonts = latin.map(font => [font, 'A documented delay']);
    fonts.push(['800 28px "Chart CJK"', document.querySelector('.cjk').textContent]);
    await Promise.all(fonts.map(([font, sample]) => document.fonts.load(font, sample)));
    await document.fonts.ready;
    for (const [font, sample] of fonts) {
        if (!document.fonts.check(font, sample)) throw Error('font failed to load: ' + font);
    }
    for (const face of document.fonts) {
        if (face.status !== 'loaded') throw Error('embedded face not loaded: ' + face.family);
    }
    const root = document.querySelector('main').getBoundingClientRect();
    if (root.width !== 1500 || root.height !== 1500 || devicePixelRatio !== 2)
        throw Error('expected a 1500 × 1500 CSS pixel canvas at device scale 2');
    const errors = [];
    const within = (child, parent) => child.left >= parent.left - 1 && child.right <= parent.right + 1
        && child.top >= parent.top - 1 && child.bottom <= parent.bottom + 1;
    for (const el of document.querySelectorAll('main, main *')) {
        const box = el.getBoundingClientRect();
        if (!within(box, root)) errors.push('outside overall layout: ' + el.className);
        for (const node of el.childNodes) {
            if (node.nodeType !== Node.TEXT_NODE || !node.textContent.trim()) continue;
            const range = document.createRange();
            range.selectNodeContents(node);
            const parent = el.closest('.move,.subject,.finding,h1,footer,.columns') || el;
            const bounds = parent.getBoundingClientRect();
            const horizontalFits = rect => rect.left >= bounds.left - 1 && rect.right <= bounds.right + 1;
            if ([...range.getClientRects()].some(rect => !horizontalFits(rect)
                || rect.top < bounds.top - 4 || rect.bottom > bounds.bottom + 4))
                errors.push('text outside its cell: ' + node.textContent.trim().slice(0, 75)
                    + ' range ' + JSON.stringify([...range.getClientRects()].map(r=>[r.x,r.y,r.width,r.height]))
                    + ' bound ' + [bounds.x,bounds.y,bounds.width,bounds.height]);
        }
        if (el.matches('.move,.subject,.finding') && !within(box, el.closest('.row').getBoundingClientRect()))
            errors.push('cell outside row: ' + el.className);
        if (el.matches('.move,.date,.subject,.finding,h1,footer')) {
            for (const child of el.children) {
                if (child.getClientRects().length && !within(child.getBoundingClientRect(), box))
                    errors.push('content outside cell: ' + child.className + ' ' + child.textContent
                        + ' child ' + JSON.stringify(child.getBoundingClientRect().toJSON())
                        + ' parent ' + JSON.stringify(box.toJSON()));
            }
        }
    }
    if (document.documentElement.scrollWidth > 1500 || document.documentElement.scrollHeight > 1500)
        errors.push('page scroll dimensions exceed the canvas');
    if (errors.length) throw Error(errors.join('\n'));
    return [...new Set(Array.from(document.fonts, face => face.family))].join(', ');
}
"""


def render(rows, out):
    from PIL import Image
    from playwright.sync_api import sync_playwright

    html = markup(rows, False)
    if True:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            page = browser.new_page(viewport={'width':1500,'height':1500}, device_scale_factor=2, offline=True)
            page.set_content(html, wait_until='load')
            families = page.evaluate(LAYOUT_CHECK)
            cdp = page.context.new_cdp_session(page)
            cdp.send('DOM.enable')
            cdp.send('CSS.enable')
            root = cdp.send('DOM.getDocument')['root']['nodeId']
            nodes = cdp.send('DOM.querySelectorAll', {'nodeId': root, 'selector': 'main *'})['nodeIds']
            drawn = {(font['familyName'], font['isCustomFont'])
                     for node in nodes
                     for font in cdp.send('CSS.getPlatformFontsForNode', {'nodeId': node})['fonts']
                     if font['glyphCount']}
            if (any(not embedded or not family.startswith(('Inter', 'Noto Sans CJK'))
                    for family, embedded in drawn)
                or not all(any(family.startswith(expected) for family, _ in drawn)
                           for expected in ('Inter', 'Noto Sans CJK'))):
                raise ValueError(f'unexpected drawn fonts: {drawn}')
            png = page.screenshot(animations='disabled')
            browser.close()
    with Image.open(BytesIO(png)) as rendered:
        if rendered.size != (3000, 3000):
            raise ValueError(f'render size is {rendered.size}')
    (out / 'figure.png').write_bytes(png)
    (out / 'figure.html').write_text(html, encoding='utf-8')
    print(f'draw: figure.png 3000 x 3000 and figure.html written; embedded and loaded {families}; no overflow')


def main():
    parser = ArgumentParser()
    parser.add_argument('--out', required=True, help='folder for figure.png and figure.html')
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    try:
        render(list(ROWS), out)
    except Exception as exc:
        parser.exit(1, f'draw failed: {exc}\n')


if __name__ == '__main__':
    main()

"""Row-form chart renderer: spec and groups of cases -> HTML -> 3000 x 3000 PNG.

The Inter font is embedded in the HTML from INTER_DIR (default: the system folder of the Debian/Ubuntu package
fonts-inter). Rendered by Playwright's Chromium at device scale 2. Fails on any overflowing box, a line count over
its limit, or glyphs drawn from another font.
"""
from argparse import ArgumentParser
from base64 import b64encode
from dataclasses import dataclass
from html import escape
from io import BytesIO
import os
from pathlib import Path
import re
import sys

INTER = Path(os.environ.get("INTER_DIR", "/usr/share/fonts/opentype/inter"))
MONTHS = "January February March April May June July August September October November December".split()
QUOTATION = re.compile(r'“([^”]+)”|"([^"]+)"')
ARROW = ('<svg class="arrow" viewBox="0 0 58 40" aria-hidden="true">'
         '<path d="M4 20h46M34 5l16 15-16 15" fill="none" stroke="currentColor" '
         'stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
PIN = ('<svg class="pin" viewBox="0 0 24 24" aria-hidden="true">'
       '<path d="M12 2a8 8 0 0 0-8 8c0 5.8 8 12 8 12s8-6.2 8-12a8 8 0 0 0-8-8z" '
       'fill="currentColor"/><circle cx="12" cy="10" r="2.9" fill="#f7f4ee"/></svg>')


@dataclass(frozen=True)
class Case:
    who: str
    amount: str
    unit: str
    period: str
    refs: tuple[int, ...]
    place: str = ""
    by: str = ""
    note: str = ""
    prefix: str = ""
    amount_size: str = ""
    ghost: bool = False
    difference: tuple[str, str] = ()
    source_thousands: bool = False
    extra_places: tuple[str, ...] = ()
    context: str = ""


@dataclass(frozen=True)
class Group:
    year: str
    month: str
    action: str
    cases: tuple[Case, ...]
    tag: str = ""
    divider: str = ""


def copy_html(value, quote=False):
    if quote:
        parts = QUOTATION.split(value)
        formatted = []
        for i in range(0, len(parts), 3):
            formatted.append(escape(parts[i]))
            if i + 1 < len(parts):
                formatted.append(f"<b>“{escape(parts[i + 1] or parts[i + 2])}”</b>")
        return "".join(formatted).replace("\n", "<br>")
    return escape(value).replace("\n", "<br>")


def case_html(case):
    place = f'<span class="place">{PIN}<span data-lines="1">{escape(case.place)}</span></span>' if case.place else ""
    context = f'<div class="context" data-lines="1">{escape(case.context)}</div>' if case.context else ""
    by = f'<span class="by">{escape(case.by)}</span> ' if case.by else ""
    note = f'<div class="note" data-lines="2">{by}{copy_html(case.note, quote=True)}</div>' if case.note else ""
    prefix = f'<div class="prefix" data-lines="1">{escape(case.prefix)}</div>' if case.prefix else ""
    amount_classes = " ".join(("amount", case.amount_size, "ghost" if case.ghost else "")).strip()
    return f"""<div class="case-row">
      <div class="arrow-zone">{ARROW}</div>
      <div class="subject">
        <div class="who" data-lines="1">{escape(case.who)}</div>
        {place}{context}{note}
      </div>
      <div class="measure">
        {prefix}<div class="{amount_classes}" data-lines="1">{escape(case.amount)}</div>
        <div class="unit" data-lines="2">{copy_html(case.unit)}</div>
        <div class="period" data-lines="2">{copy_html(case.period)}</div>
      </div>
    </div>"""


def group_html(group):
    divider = f'<div class="divider" data-lines="1">{escape(group.divider)}</div>' if group.divider else ""
    year = f'<span class="year">{escape(group.year)}</span>' if group.year else ""
    month = f'<span class="month">{escape(group.month)}</span>' if group.month else ""
    when = f'<div class="when" data-lines="1">{month}{year}</div>' if month or year else ""
    tag = f'<div class="tag" data-lines="1">{escape(group.tag)}</div>' if group.tag else ""
    return f"""{divider}<section class="group" style="--span:{len(group.cases)}">
      <div class="event">{tag}{when}<div class="action" data-lines="2">{copy_html(group.action)}</div></div>
      <div class="cases">{''.join(case_html(case) for case in group.cases)}</div>
    </section>"""


CSS = """
* { box-sizing: border-box; margin: 0; padding: 0 }
html, body { width: 1500px; height: 1500px }
body { font-family: "Chart Inter"; font-synthesis: none; font-variant-numeric: tabular-nums;
       background: #f7f4ee; color: #1b211e }
.sheet { --event: 318px; --arrow: 68px; --measure: 408px; --red: #c8321f; --muted: #505751;
         --paper: #f7f4ee; --ink: #1b211e; --tint: #f8e1d8; --rule: #d5cec2;
         width: 1500px; height: 1500px; padding: 42px 52px 25px; display: flex; flex-direction: column }
header { padding-top: 8px }
h1 { font-size: var(--title-size); line-height: 1.055; font-weight: 800; letter-spacing: -.042em; margin-bottom: 19px }
h1 span { display: block; white-space: nowrap }
h1 em { color: var(--red); font-style: normal }
.head { display: grid; grid-template-columns: calc(var(--event) + var(--arrow)) 1fr var(--measure);
        border-bottom: 5px solid var(--ink); align-items: stretch }
.head > div { font-size: 23px; font-weight: 800; letter-spacing: 1.45px; padding: 11px 0;
              text-transform: uppercase; white-space: nowrap; display:flex; align-items:center }
.head .right { justify-content: flex-end; padding-right: 20px; color: var(--paper); background: var(--red) }
.rows { flex: 1; min-height: 0; display: flex; flex-direction: column }
.group { flex: var(--span) 1 0; min-height: 0; display: grid; grid-template-columns: var(--event) minmax(0,1fr);
         border-bottom: 2px solid var(--rule) }
.divider { font-size: 20px; line-height: 1; font-weight:800; color:var(--ink);
           letter-spacing: 1.45px; text-transform: uppercase; padding: 11px 0 9px }
.event { min-width: 0; min-height: 0; display: flex; flex-direction: column; justify-content: center;
         padding: 10px 12px 11px 15px; margin: 8px 0; border-radius: 5px; color: var(--paper); background: var(--ink) }
.when { display: flex; align-items: baseline; gap: 6px; white-space: nowrap }
.year { font-size: 54px; font-weight: 800; line-height: 1; letter-spacing: -2px }
.month, .tag { text-transform: uppercase; font-size: 19px; font-weight: 800; line-height: 1.08;
               color: var(--tint); letter-spacing: 1.05px }
.tag:not(:last-child) { margin-bottom: 6px }
.action { font-size: 27px; line-height: 1.12; font-weight: 800; margin-top: 7px }
.cases { min-height: 0; display: flex; flex-direction: column }
.case-row { display: grid; grid-template-columns: var(--arrow) minmax(0,1fr) var(--measure);
            min-height: 0; flex: 1 1 0 }
.case-row + .case-row { border-top: 2px dashed var(--rule) }
.arrow-zone { display: grid; place-items: center }
.arrow { width: 51px; height: 36px }
.subject, .measure { min-width: 0; min-height: 0; display: flex; flex-direction: column; justify-content: center }
.subject { align-items: flex-start; padding: 6px 17px 6px 0 }
.who { font-weight: 800; font-size: 46px; line-height: 1.04; letter-spacing: -1.65px; white-space: nowrap }
.place { display: inline-flex; align-items: center; gap: 6px; border: 2px solid var(--ink); border-radius: 24px;
         padding: 3px 11px 4px 8px; font-size: 25px; font-weight: 700; line-height: 1.1; margin-top: 7px;
         white-space: nowrap }
.pin { width: 21px; height: 21px; flex: 0 0 auto }
.context { font-size: 25px; font-weight: 700; line-height: 1.15; margin-top: 7px; color: var(--muted) }
.note { margin-top: 8px; font-size: 24px; line-height: 1.19; max-width: 100% }
.note b { font-weight: 800 }
.by { font-size: 19px; font-weight: 800; letter-spacing: .75px; text-transform: uppercase; color: var(--muted) }
.measure { text-align: right; padding: 8px 20px 2px 12px; background: var(--tint) }
.prefix { color: var(--ink); font-size: 20px; font-weight: 800; text-transform: uppercase;
          letter-spacing: 1.05px; line-height: 1.05 }
.amount { color: var(--red); font-size: 90px; line-height: 1; font-weight: 800;
          letter-spacing: -.065em; white-space: nowrap }
.amount.compact { font-size: 78px }
.amount.words { font-size: 66px; line-height: 1.04; letter-spacing: -.055em }
.amount.ghost { color: transparent; -webkit-text-stroke: 3px var(--red) }
.unit { font-size: 26px; line-height: 1.08; font-weight: 800; letter-spacing: -.42px; margin-top: 6px }
.period { font-size: 21px; line-height: 1.16; color: var(--muted); margin-top: 4px }
footer { padding-top: 12px; font-size: 24px; line-height: 1.28; color: var(--muted) }
.credit { font-weight: 700; font-size: 23px; margin-top: 3px }
"""


LAYOUT = """() => {
    const sheet = document.querySelector('.sheet');
    const canvas = sheet.getBoundingClientRect();
    const errors = [];
    const inside = (box, parent) => box.left >= parent.left - 1 && box.right <= parent.right + 1
        && box.top >= parent.top - 1 && box.bottom <= parent.bottom + 1;
    if (canvas.width !== 1500 || canvas.height !== 1500 ||
        sheet.scrollWidth !== sheet.clientWidth || sheet.scrollHeight !== sheet.clientHeight) {
        errors.push('canvas dimensions or overflow');
    }
    const blocks = '.head > div,.event,.subject,.measure,.arrow-zone,.place,.divider,footer';
    for (const node of document.querySelectorAll(blocks)) {
        const box = node.getBoundingClientRect();
        if (!inside(box, canvas) || !inside(box, node.parentElement.getBoundingClientRect()) ||
            node.scrollWidth > node.clientWidth + 1 || node.scrollHeight > node.clientHeight + 1) {
            errors.push('overflow in ' + node.className + ': ' + node.textContent.trim().slice(0, 130));
        }
    }
    for (const node of document.querySelectorAll('[data-lines]')) {
        const range = document.createRange();
        range.selectNodeContents(node);
        const zone = node.closest('.event,.subject,.measure,.head,header,footer') || sheet;
        const linePositions = [];
        for (const rect of range.getClientRects()) {
            if (!rect.width) continue;
            if (!inside(rect, zone.getBoundingClientRect())) {
                const bounds = zone.getBoundingClientRect();
                const coordinates = box => [box.left, box.top, box.right, box.bottom].map(Math.round).join(',');
                errors.push('text outside its box: ' + node.textContent.trim() +
                    ' [text ' + coordinates(rect) + ' within ' + coordinates(bounds) + ']');
            }
            const middle = (rect.top + rect.bottom) / 2;
            if (!linePositions.some(line => Math.abs(line - middle) < rect.height * .52)) linePositions.push(middle);
        }
        if (linePositions.length > Number(node.dataset.lines)) {
            errors.push('too many lines (' + linePositions.length + '): ' + node.textContent.trim());
        }
    }
    return [...new Set(errors)];
}"""


def markup(spec, groups):
    fonts = []
    for weight, name in [(400, "Regular"), (700, "Bold"), (800, "ExtraBold")]:
        encoded = b64encode((INTER / f"Inter-{name}.otf").read_bytes()).decode("ascii")
        fonts.append(f'@font-face{{font-family:"Chart Inter";font-weight:{weight};'
                     f'src:url(data:font/otf;base64,{encoded}) format("opentype");font-display:block}}')
    title = "".join(f'<span data-lines="1">{part}</span>' for part in spec["title"])
    left, middle, right = (escape(part) for part in spec["columns"])
    return f"""<!doctype html><html lang="en"><meta charset="utf-8"><style>{''.join(fonts)}{CSS}</style>
    <body><main class="sheet" style="--title-size:{spec['title_size']}px">
    <header><h1>{title}</h1></header>
    <div class="head"><div data-lines="1">{left}</div><div data-lines="1">{middle}</div><div class="right" data-lines="1">{right}</div></div>
    <div class="rows">{''.join(group_html(group) for group in groups)}</div>
    <footer><div data-lines="2">{escape(spec['foot'])}</div><div class="credit" data-lines="2">Sources · {escape(spec['credit'])}</div></footer>
    </main></body></html>"""


def render(out, spec, groups):
    from PIL import Image
    from playwright.sync_api import sync_playwright

    html = markup(spec, groups)
    if True:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            page = browser.new_page(viewport={"width": 1500, "height": 1500},
                                    device_scale_factor=2, offline=True)
            page.set_content(html)
            fonts = page.evaluate("""async () => {
                const weights = [400, 700, 800];
                const probe = weight => weight + ' 30px "Chart Inter"';
                for (const weight of weights) await document.fonts.load(probe(weight));
                await document.fonts.ready;
                return getComputedStyle(document.body).fontFamily === '"Chart Inter"' &&
                    weights.every(weight => document.fonts.check(probe(weight)) &&
                        [...document.fonts].some(face => face.weight === String(weight) && face.status === 'loaded'));
            }""")
            if not fonts:
                raise ValueError("Embedded Inter failed document.fonts.check or was not applied")
            errors = page.evaluate(LAYOUT)
            if errors:
                raise ValueError("Layout failed:\n  " + "\n  ".join(errors))
            cdp = page.context.new_cdp_session(page)
            cdp.send("DOM.enable")
            cdp.send("CSS.enable")
            root_node = cdp.send("DOM.getDocument")["root"]["nodeId"]
            font_names = set()
            for node in cdp.send("DOM.querySelectorAll", {"nodeId": root_node, "selector": "[data-lines] * , [data-lines]"})["nodeIds"]:
                for font in cdp.send("CSS.getPlatformFontsForNode", {"nodeId": node})["fonts"]:
                    if font["glyphCount"]:
                        font_names.add((font["familyName"], font["isCustomFont"]))
            expected_names = {("Inter", True), ("Inter Bold", True), ("Inter ExtraBold", True)}
            if not font_names or font_names - expected_names:
                raise ValueError(f"Unexpected glyph fonts: {sorted(font_names)}")
            png = page.screenshot(animations="disabled")
            browser.close()
    with Image.open(BytesIO(png)) as full:
        if full.size != (3000, 3000):
            raise ValueError(f"Unexpected screenshot size: {full.size}")
    (out / "figure.png").write_bytes(png)
    (out / "figure.html").write_text(html, encoding="utf-8")
    print("draw: figure.png 3000 x 3000 and figure.html written; embedded Inter 400/700/800 checked; no overflow")


def run(spec, groups):
    parser = ArgumentParser()
    parser.add_argument("--out", required=True, help="folder for figure.png and figure.html")
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    try:
        render(out, spec, groups)
    except (ValueError, OSError) as error:
        sys.exit(f"FAILED · {error}")

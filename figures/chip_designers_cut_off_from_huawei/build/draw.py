#!/usr/bin/env python3
"""Draw the figure from the record: record/figure_rows.tsv -> HTML -> PNG (3000 x 3000), and write elements.tsv.

  python3 -I -B build/draw.py --out <folder> --fonts <folder holding Inter-Regular.otf, Inter-Bold.otf, Inter-ExtraBold.otf>
                             [--browser <chromium or chrome executable>]

Every string drawn comes from record/figure_rows.tsv (a literal "\\n" in a cell is a line break; in the title, the words
between two "|" are drawn in red). The three Inter files are embedded in the page, so no system font is used; their
sha256 must equal those in REPRODUCE.md (checked here). The page is drawn at 1500 x 1500 CSS pixels at device scale 2 by
Chromium through Playwright, with a layout check (no box overflows, no text outside its column, no line count over its
limit) and a font check (every glyph from the embedded Inter). Writes <out>/figure.png, <out>/figure.html and
<out>/elements.tsv; reads nothing outside this folder but the fonts and the browser.
"""
import argparse
import base64
import csv
import hashlib
import os
import re
import sys
import tempfile
from html import escape
from pathlib import Path

ENTRY = Path(__file__).resolve().parent.parent
FONT_SHA = {
    "Inter-Regular.otf": "d4f2b9e148059a15f014cb0f0b8fea8cd11bfa447dd483bedf1b0adc0e2ba799",
    "Inter-Bold.otf": "9fc6261e817d0b1b2bf1953d8799bb1c837d11aeebbf83ae352e7b4d6de6425d",
    "Inter-ExtraBold.otf": "db2643a54b9c2492e99cd70f73702906d1677aedde969f63bffd4cbc3789ad6d",
}
STYLE = "designers"


def read_rows():
    with (ENTRY / "record/figure_rows.tsv").open(encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE))
    for r in rows:
        r["text"] = r["text"].replace("\\n", "\n")
    return rows


def model(rows):
    one = {(r["part"], r["field"]): r["text"] for r in rows if r["row"] == "0"}
    title = one[("title", "title")]
    columns = tuple(one[("column", f"column{i}")] for i in (1, 2, 3))
    foot = [r["text"] for r in rows if r["part"] == "foot"]
    credit = one[("credit", "credit")]
    cases = {}
    for r in rows:
        if r["part"] == "row":
            cases.setdefault(int(r["row"]), {})[r["field"]] = r["text"]
    for c in cases.values():
        c["places"] = [c[k] for k in sorted(c) if k.startswith("place")]
    return title, columns, [cases[k] for k in sorted(cases)], foot, credit


def rich(value):
    return re.sub(r"“([^”]+)”", r"<strong>“\1”</strong>", escape(value, quote=False)).replace("\n", "<br>")


def line(css, text, limit=2):
    return f'<div class="{css}" data-copy="{limit}">{rich(text)}</div>'


def move_html(row):
    month, _, year = row["date"].rpartition(" ")
    label = line("date-label", row["date_label"], 1) if row.get("date_label") else ""
    attribution = line("action-label", row["action_label"], 1) if row.get("action_label") else ""
    followup = line("report-date", row["report_date"]) if row.get("report_date") else ""
    return f"""<div class="move">
        {label}<div class="date">{line("month", month.rstrip(","), 1) if month else ""}{line("year", year, 1)}</div>
        {attribution}{line("action", row["action"])}{followup}
      </div>"""


def row_html(row):
    places = "".join(f'<span class="place" data-copy="1"><i></i>{escape(p)}</span>' for p in row["places"])
    detail = line("detail", row["detail"]) if row.get("detail") else ""
    statement = ""
    if row.get("said"):
        statement = line("by", row.get("by", ""), 1) + line("said", row["said"])
    divider = line("divider", row["divider"], 1) if row.get("divider") else ""
    prefix = line("amount-prefix", row["amount_prefix"], 1) if row.get("amount_prefix") else ""
    period = row["period"]
    amount_parts = re.split(r"( to | → )", row["amount"])
    amount = "".join(
        f'<span class="join">{escape(part.strip())}</span>' if index % 2 else escape(part)
        for index, part in enumerate(amount_parts)
    )
    return f"""{divider}<section class="row">
      {move_html(row)}
      <span class="arrow" aria-hidden="true"></span>
      <div class="case">
        {line("who", row["who"], 1)}
        {f'<div class="places">{places}</div>' if places else ""}
        {detail}{statement}
      </div>
      <div class="measure">
        {prefix}<div class="amount {row.get("amount_style", "")}" data-copy="1">{amount}</div>
        {line("metric", row["metric"])}{line("period", period)}
      </div>
    </section>"""


def make_html(font_css, title, column_names, rows, foot, credit):
    title_html = "<br>".join(
        "".join(f"<em>{escape(chunk)}</em>" if index % 2 else escape(chunk)
                for index, chunk in enumerate(part.split("|")))
        for part in title.splitlines()
    )
    cases = "".join(row_html(row) for row in rows)
    return f"""<!doctype html><html lang="en"><meta charset="utf-8">
<style>{font_css}{CSS}</style>
<main class="sheet {STYLE}">
  <h1 data-copy="3">{title_html}</h1>
  <header class="columns">
    {line("left", column_names[0], 1)}<div></div>
    {line("center", column_names[1], 1)}{line("right", column_names[2], 1)}
  </header>
  <div class="rows">{cases}</div>
  <footer>{"".join(line("caution", note) for note in foot)}{line("credit", credit, 1)}</footer>
</main></html>"""


CSS = """
:root {
  --ink:#1b211e; --paper:#f7f4ee; --red:#c8321f; --tint:#f8e1d8;
  --hairline:rgba(27,33,30,.22);
}
* { box-sizing:border-box; margin:0; padding:0 }
html,body { width:1500px; height:1500px; color:var(--ink); background:var(--paper) }
body { font-family:"Chart Inter"; font-synthesis:none }
.sheet {
  --left:294px; --arrow:62px; --right:425px; --h1:62px;
  width:1500px; height:1500px; padding:40px 50px 24px;
  display:flex; flex-direction:column;
}
h1 { font-size:var(--h1); font-weight:800; letter-spacing:-.035em; line-height:1.055 }
h1 em { font-style:normal; color:var(--red) }
.columns,.row { display:grid; grid-template-columns:var(--left) var(--arrow) minmax(0,1fr) var(--right) }
.columns {
  align-items:stretch; margin-top:24px; border-bottom:4px solid var(--ink);
  font-size:22px; line-height:1.1; font-weight:800; letter-spacing:.06em; text-transform:uppercase;
}
.columns > div { padding:12px 0 }
.columns .right { text-align:right; padding-right:20px; color:var(--paper); background:var(--red) }
.rows { flex:1; min-height:0; display:grid; grid-auto-rows:minmax(0,1fr) }
.row { min-height:0; border-bottom:2px solid var(--hairline); align-items:stretch }
.move {
  align-self:stretch; min-width:0; margin:9px 0; padding:11px 17px;
  display:flex; flex-direction:column; justify-content:center;
  background:var(--ink); color:var(--paper); border-radius:5px;
}
.date { display:flex; align-items:baseline; gap:10px; margin-bottom:6px }
.month { color:var(--tint); font-size:21px; line-height:1.1; font-weight:800; letter-spacing:.055em; text-transform:uppercase }
.year { font-size:48px; line-height:1.03; font-weight:800; letter-spacing:-.035em }
.action { font-size:26px; line-height:1.1; font-weight:800 }
.report-date { color:var(--tint); margin-top:7px; font-size:21px; line-height:1.13; font-weight:700 }
.arrow { align-self:center; justify-self:center; width:44px; height:32px; position:relative }
.arrow::before {
  content:""; position:absolute; width:40px; height:5px; background:var(--ink);
  border-radius:3px; left:0; top:13px;
}
.arrow::after {
  content:""; position:absolute; box-sizing:border-box; width:21px; height:21px; right:5px; top:5px;
  border-top:5px solid var(--ink); border-right:5px solid var(--ink); transform:rotate(45deg);
  border-radius:2px;
}
.case { align-self:center; min-width:0; padding:7px 16px 7px 0 }
.who { font-size:43px; font-weight:800; line-height:1.08; letter-spacing:-.035em }
.places { display:flex; flex-wrap:wrap; align-items:center; gap:6px; margin-top:6px }
.place {
  display:inline-flex; align-items:center; gap:7px; padding:4px 11px;
  font-size:21.5px; font-weight:700; line-height:1.1; white-space:nowrap;
  border:2px solid var(--ink); border-radius:22px;
}
.place i { position:relative; width:13px; height:13px; background:var(--ink); border-radius:50% 50% 50% 0; transform:rotate(-45deg) }
.place i::after { content:""; position:absolute; width:5px; height:5px; left:4px; top:4px; background:var(--paper); border-radius:50% }
.detail { margin-top:5px; font-size:21.5px; line-height:1.17; font-weight:700 }
.by { display:inline; font-size:16.5px; font-weight:800; letter-spacing:.065em; text-transform:uppercase }
.by::after { content:" "; white-space:pre }
.said { display:inline; font-size:22px; line-height:1.15 }
.detail + .by,.places + .by,.who + .by { margin-top:5px }
.by::before { content:""; display:block; height:5px }
strong { font-weight:800 }
.measure {
  align-self:stretch; min-width:0; padding:8px 20px 8px 12px; display:flex; flex-direction:column;
  justify-content:center; text-align:right; background:var(--tint);
}
.amount-prefix { font-size:20px; font-weight:800; letter-spacing:.09em; line-height:1.06; text-transform:uppercase }
.amount {
  color:var(--red); font-size:92px; font-weight:800; line-height:1.04;
  letter-spacing:-.055em; white-space:nowrap;
}
.amount .join { font-size:.56em; margin:0 .25em; letter-spacing:0 }
.amount.range { font-size:51px; letter-spacing:-.055em }
.amount.outline { color:transparent; -webkit-text-stroke:2.5px var(--red); font-size:69px }
.amount.words { font-size:67px }
.metric { font-size:25.5px; font-weight:800; line-height:1.12; margin-top:4px }
.period { font-size:21.5px; line-height:1.17; margin-top:3px }
footer { padding-top:11px; line-height:1.2; font-size:20px }
footer .credit { margin-top:4px; font-weight:700 }
.toolmakers { --left:250px; --right:483px }
.toolmakers .rows { grid-template-columns:var(--left) minmax(0,1fr) }
.toolmakers .shared-move { grid-column:1; grid-row:span 6 }
.toolmakers .row { grid-column:2; grid-template-columns:var(--arrow) minmax(0,1fr) var(--right) }
.toolmakers .left { font-size:20px }
.toolmakers .move .month { font-size:18px }
.toolmakers .move .year { font-size:41px }
.toolmakers .action { font-size:23.5px }
.toolmakers .case { padding-block:5px }
.toolmakers .who { font-size:50px; line-height:1.04 }
.toolmakers .measure { padding-block:5px }
.toolmakers .amount { font-size:100px; line-height:1 }
.toolmakers .amount.range { font-size:58px }
.toolmakers .period { color:#5a625e; line-height:1.12 }
.designers { --h1:68px; --left:320px; --right:389px }
.designers .rows { grid-template-rows:repeat(4,minmax(0,1fr)) auto minmax(0,1fr) }
.designers .divider {
  border-top:2px solid var(--hairline); padding-top:6px;
  font-size:19px; line-height:1.12; font-weight:800; letter-spacing:.065em; text-transform:uppercase;
}
.designers .row:has(+ .divider) { border-bottom:0 }
.designers .by { font-size:17px }
.designers .said { font-size:24px }
.designers .place { font-size:23px }
.designers .action { font-size:23px }
.designers .metric { font-size:23.5px }
.designers .amount.range { font-size:54px }
.cloud { --h1:91px; --left:293px; --right:395px; --arrow:76px; padding-top:62px; padding-bottom:40px }
.cloud .columns { margin-top:34px; font-size:22px }
.cloud .columns > div { padding-top:15px; padding-bottom:15px }
.cloud .move { margin:15px 0; padding:20px; }
.cloud .date { flex-direction:column; gap:0; margin-bottom:16px }
.cloud .month { font-size:28px }
.cloud .year { font-size:108px }
.cloud .action { font-size:32px }
.cloud .date-label { font-size:26px; font-weight:800; letter-spacing:.06em; text-transform:uppercase; margin-bottom:8px }
.cloud .action-label { color:var(--tint); font-size:21px; font-weight:700; margin-bottom:5px }
.cloud .action-label + .action { font-size:24px }
.cloud .report-date { font-size:22px; margin-top:14px }
.cloud .arrow { transform:scale(1.2) }
.cloud .who { font-size:64px }
.cloud .places { margin-top:14px }
.cloud .place { font-size:27px; padding:6px 13px }
.cloud .detail { font-size:29px; margin-top:12px }
.cloud .by { display:block; font-size:21px; margin-top:18px }
.cloud .by::before { display:none }
.cloud .said { display:block; font-size:29px; line-height:1.15; margin-top:5px }
.cloud .amount { font-size:100px }
.cloud .metric { font-size:32px }
.cloud .period { font-size:26px; margin-top:9px }
.cloud footer { padding-top:20px; font-size:24px }
"""

LAYOUT = """() => {
    const errors = [];
    const sheet = document.querySelector('.sheet');
    const canvas = sheet.getBoundingClientRect();
    const inside = (box, parent) => box.left >= parent.left - 1 && box.right <= parent.right + 1
        && box.top >= parent.top - 1 && box.bottom <= parent.bottom + 1;
    if (canvas.width !== 1500 || canvas.height !== 1500 ||
        sheet.scrollHeight !== sheet.clientHeight || sheet.scrollWidth !== sheet.clientWidth)
        errors.push('canvas dimensions or overflow');
    for (const node of document.querySelectorAll('.columns > div, .row > *, .shared-move, .divider, footer')) {
        const box = node.getBoundingClientRect();
        if (!inside(box, canvas) || !inside(box, node.parentElement.getBoundingClientRect())
            || node.scrollWidth > node.clientWidth + 1 || node.scrollHeight > node.clientHeight + 1)
            errors.push('overflow in ' + node.className + ': ' + node.textContent.trim().slice(0, 100));
    }
    for (const node of document.querySelectorAll('[data-copy]')) {
        const range = document.createRange();
        range.selectNodeContents(node);
        const rects = [...range.getClientRects()].filter(rect => rect.width > 0);
        const linePositions = [];
        const zone = node.closest('.move,.case,.measure,header,footer') || sheet;
        for (const rect of rects) {
            if (!inside(rect, zone.getBoundingClientRect()))
                errors.push('text outside its column: ' + node.textContent);
            const center = (rect.top + rect.bottom) / 2;
            if (!linePositions.some(line => Math.abs(center - line) < rect.height * .54))
                linePositions.push(center);
        }
        if (linePositions.length > Number(node.dataset.copy))
            errors.push('too many lines (' + linePositions.length + '): ' + node.textContent);
    }
    return errors;
}"""


def elements(rows):
    out = ["element_id\tkind\ttext\tfact_ids\trecord_row"]
    n = 0
    for i, r in enumerate(rows, 2):
        if r["field"] in ("amount_style",):
            continue
        text = " ".join(r["text"].replace("|", "").split())
        if r["field"] == "date" and r["part"] == "row":
            month, _, year = r["text"].rpartition(" ")
            parts = [("month", month.rstrip(","))] if month else []
            parts.append(("year", year))
        else:
            parts = [(r["field"] if r["part"] == "row" else r["part"], text)]
        for kind, t in parts:
            n += 1
            out.append(f"E{n}\t{kind}\t{t}\t{r['fact_ids']}\tfigure_rows.tsv line {i}")
    return "\n".join(out) + "\n"


def render(markup, out, browser_path):
    from PIL import Image
    from playwright.sync_api import sync_playwright
    temp = tempfile.mkdtemp(prefix="r")  # the browser's temporary folder, left in place: this build removes nothing
    if True:
        os.environ["TMPDIR"] = temp
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path=browser_path)
            page = browser.new_page(viewport={"width": 1500, "height": 1500}, device_scale_factor=2, offline=True)
            page.set_content(markup)
            fonts_ok = page.evaluate("""async () => {
                const weights = [400, 700, 800];
                await Promise.all(weights.map(w => document.fonts.load(w + ' 30px "Chart Inter"')));
                await document.fonts.ready;
                const faces = [...document.fonts];
                return getComputedStyle(document.body).fontFamily === '"Chart Inter"' &&
                    weights.every(w => document.fonts.check(w + ' 30px "Chart Inter"') &&
                       faces.some(f => f.weight === String(w) && f.status === 'loaded'));
            }""")
            if not fonts_ok:
                raise SystemExit("draw: FAIL (embedded Inter not loaded)")
            errors = page.evaluate(LAYOUT)
            if errors:
                raise SystemExit("draw: FAIL (layout: " + "; ".join(errors) + ")")
            cdp = page.context.new_cdp_session(page)
            cdp.send("DOM.enable")
            cdp.send("CSS.enable")
            document = cdp.send("DOM.getDocument")["root"]["nodeId"]
            rendered = set()
            for node_id in cdp.send("DOM.querySelectorAll", {"nodeId": document, "selector": "[data-copy]"})["nodeIds"]:
                for font in cdp.send("CSS.getPlatformFontsForNode", {"nodeId": node_id})["fonts"]:
                    if font["glyphCount"]:
                        rendered.add((font["familyName"], font["isCustomFont"]))
            if not rendered or rendered - {("Inter", True), ("Inter ExtraBold", True), ("Inter Bold", True)}:
                raise SystemExit(f"draw: FAIL (glyphs from other fonts: {sorted(rendered)})")
            png = page.screenshot(animations="disabled", timeout=90000)
            browser.close()
    from io import BytesIO
    with Image.open(BytesIO(png)) as full:
        if full.size != (3000, 3000):
            raise SystemExit(f"draw: FAIL (size {full.size})")
    (out / "figure.png").write_bytes(png)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--fonts", required=True)
    ap.add_argument("--browser")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    fonts = Path(a.fonts)
    font_css = ""
    for weight, name in [(400, "Regular"), (700, "Bold"), (800, "ExtraBold")]:
        data = (fonts / f"Inter-{name}.otf").read_bytes()
        if hashlib.sha256(data).hexdigest() != FONT_SHA[f"Inter-{name}.otf"]:
            raise SystemExit(f"draw: FAIL (Inter-{name}.otf is not the file named in REPRODUCE.md)")
        font = base64.b64encode(data).decode("ascii")
        font_css += (f'@font-face{{font-family:"Chart Inter";font-weight:{weight};'
                     f'src:url(data:font/otf;base64,{font}) format("opentype");font-display:block}}')
    rows = read_rows()
    markup = make_html(font_css, *model(rows))
    (out / "figure.html").write_text(markup, encoding="utf-8")
    (out / "elements.tsv").write_text(elements(rows), encoding="utf-8")
    render(markup, out, a.browser)
    print(f"draw: wrote figure.png, figure.html, elements.tsv to {out.name}/")


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    main()

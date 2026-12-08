"""Draw the figure: the constants and ORIGINS below -> HTML -> <out>/figure.png and <out>/figure.html (3000 x 3000).

Every number, date and name rests on a row of record/rows.tsv (build/element_rows.tsv names it; build/check.py
checks it). Inter is embedded from INTER_DIR (default: the system folder of the package fonts-inter).
Run from the entry's folder: python3 -I -B build/draw.py --out <folder>
"""
import argparse
from base64 import b64encode
from dataclasses import dataclass
from html import escape
import os
from pathlib import Path
import sys

FONT_DIR = Path(os.environ.get("INTER_DIR", "/usr/share/fonts/opentype/inter"))
FONT_FILES = {500: "Medium", 700: "Bold", 800: "ExtraBold"}
TITLE_FIRST = "Chipmaking equipment exports from"
TITLE_REST = "the United States to China"
SHIPMENT_CHANGE = "62.2%"
TITLE_DAMAGE = f"fell {SHIPMENT_CHANGE} by value."
CENSUS_LABEL = "What left the United States for mainland China"
CENSUS_SOURCE = "Census Bureau"
CENSUS_PERIOD = "January to September 2026"
CENSUS_AMOUNT = "$734 million"
CENSUS_PREVIOUS = "$1.944 billion"
CENSUS_PREVIOUS_YEAR = "2025"
ORIGIN_MONTHS = "January to October"
ORIGIN_YEAR = "2026"
ORIGIN_LABEL = "Where China's imports were declared to come from"
ORIGIN_LIMIT = "Declared origin leaves the seller's nationality open"
HEADING = "Machines for semiconductor manufacture"
FOOT = "The heading pools controlled and uncontrolled equipment."
SOURCES = "China Customs via ChinaData • Census Bureau • SEMI and SEAJ"
BILLINGS_LABEL = "Billed to buyers in China"
BILLINGS_KIND = "New chipmaking equipment"
BILLINGS_AMOUNT, BILLINGS_YEAR = "$49.31 billion", "2025"
BILLINGS_PREVIOUS, BILLINGS_PREVIOUS_YEAR = "$28.27 billion", "2022"


@dataclass(frozen=True)
class Origin:
    place: str
    amount: str
    change: str


ORIGINS = (
    Origin("Japan", "$10.51 billion", "down 9.6%"),
    Origin("Singapore", "$7.45 billion", "up 19.7%"),
    Origin("The Netherlands", "$6.22 billion", "down 13.7%"),
    Origin("South Korea", "$3.90 billion", "down 2.2%"),
    Origin("United States", "$1.93 billion", "down 27.7%"),
)


def compact(amount):
    return amount.replace(" billion", "B").replace(" million", "M")


def font_css():
    rules = []
    for weight, face in FONT_FILES.items():
        font = FONT_DIR / f"Inter-{face}.otf"
        data = b64encode(font.read_bytes()).decode("ascii")
        rules.append(
            f"@font-face{{font-family:Inter;src:url(data:font/otf;base64,{data}) format('opentype');"
            f"font-weight:{weight}}}"
        )
    return "\n".join(rules)


def origin_html(row):
    growing = row.change.startswith("up ")
    limit = f'<div class="aside" data-text>{escape(ORIGIN_LIMIT)}</div>' if row.place == "United States" else ""
    change = f'<strong class="up">{escape(row.change)}</strong>' if growing else escape(row.change)
    return f"""<div class="origin-row" data-box>
      <div class="arrow" aria-hidden="true"></div>
      <div class="location" data-box><div class="country" data-text>{escape(row.place)}</div>{limit}</div>
      <div class="value" data-box>
        <div class="amount" data-text>{escape(compact(row.amount))}</div>
        <div class="comparison" data-text>{change} on the year</div>
      </div>
    </div>"""


def html(origins, heading, overflow):
    census_lead, census_destination = CENSUS_LABEL.split(" for ", 1)
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>{escape(TITLE_FIRST + ' ' + TITLE_REST + ' ' + TITLE_DAMAGE)}</title>
<style>
{font_css()}
* {{box-sizing:border-box;margin:0}}
:root {{--ink:#1b211e;--paper:#f7f4ee;--red:#c8321f;--tint:#f8e1d8;--rule:#cfc9bd;--muted:#535951}}
html,body {{width:1500px;height:1500px;background:var(--paper);color:var(--ink)}}
body {{font:500 28px/1.2 Inter;font-variant-numeric:tabular-nums}}
main {{width:1500px;height:1500px;padding:46px 54px 34px;display:grid;
  grid-template-rows:auto 178px minmax(0,1fr) 147px auto;gap:14px}}
h1 {{font-weight:800;font-size:65px;line-height:1.08;letter-spacing:-2.6px;padding-bottom:7px}}
h1 span {{color:var(--red)}}
.census,.billings {{display:grid;grid-template-columns:minmax(0,1fr) 430px;align-items:stretch}}
.census {{border-top:4px solid var(--ink);border-bottom:2px solid var(--rule)}}
.census-copy,.billings-copy {{display:flex;flex-direction:column;justify-content:center;gap:7px;padding:0 25px 0 0}}
.census-title,.billings-title {{font-weight:800;font-size:51px;line-height:1.16;letter-spacing:-1.5px}}
.census-title {{font-size:50px}}
.source-period,.billings-kind {{font-size:30px;color:var(--muted);line-height:1.12}}
.census-result,.billings-result {{display:flex;flex-direction:column;justify-content:center;align-items:flex-end;
  gap:3px;padding:0 21px;background:var(--tint)}}
.hero-number {{font-size:66px;line-height:1.16;font-weight:800;letter-spacing:-3px;color:var(--red);white-space:nowrap}}
.census-result .comparison {{font-size:26px;white-space:nowrap}}
.origins {{display:grid;grid-template-columns:331px minmax(0,1fr);min-height:0}}
.tall {{background:var(--ink);color:white;border-radius:5px;padding:27px 26px;display:flex;
  flex-direction:column;justify-content:center;align-items:flex-start;gap:16px}}
.period {{color:#f3b19f;font-weight:800;font-size:27px;line-height:1.13;text-transform:uppercase}}
.year {{font-size:87px;line-height:1.22;font-weight:800;letter-spacing:-3px;margin-top:6px}}
.origin-label {{font-size:37px;font-weight:800;line-height:1.08;letter-spacing:-.8px}}
.heading {{color:#f4d7cc;font-size:26px;line-height:1.2;padding-top:12px;border-top:1px solid #8a8b7f}}
.origin-list {{display:grid;grid-template-rows:repeat({len(origins)},minmax(0,1fr));min-height:0}}
.origin-row {{display:grid;grid-template-columns:90px minmax(0,1fr) 430px;align-items:stretch;
  min-height:0;border-bottom:2px solid var(--rule)}}
.origin-row:last-child {{border-bottom:0}}
.arrow {{align-self:center;justify-self:center;position:relative;width:47px;height:4px;background:var(--ink)}}
.arrow::after {{content:"";width:15px;height:15px;position:absolute;right:0;top:-7px;
  border-right:4px solid var(--ink);border-top:4px solid var(--ink);transform:rotate(45deg)}}
.location {{min-width:0;display:flex;flex-direction:column;justify-content:center;gap:4px;padding-right:10px}}
.country {{font-size:60px;font-weight:800;line-height:1.16;letter-spacing:-1.7px}}
.aside {{font-size:29px;line-height:1.16;color:var(--muted)}}
.value {{background:var(--tint);padding:0 21px;display:flex;flex-direction:column;
  justify-content:center;align-items:flex-end;gap:5px}}
.amount {{font-size:82px;line-height:1.22;letter-spacing:-3.1px;font-weight:800;color:var(--red);white-space:nowrap}}
.comparison {{color:var(--muted);font-size:29px;line-height:1.13}}
.up {{font-weight:800;color:var(--ink)}}
.billings {{border-top:2px solid var(--muted);border-bottom:1px solid var(--rule)}}
.billings-title {{font-size:51px}}
.billings-result {{background:#f1dfd6}}
footer {{color:var(--muted);font-size:26px;line-height:1.21;display:flex;flex-direction:column;gap:5px}}
footer strong {{color:var(--ink);font-weight:700}}
{'.location { padding-top: 450px; }' if overflow else ''}
</style></head><body><main data-box>
<h1 data-text>{escape(TITLE_FIRST)}<br>{escape(TITLE_REST)} <span>{escape(TITLE_DAMAGE)}</span></h1>
<section class="census" data-box>
  <div class="census-copy" data-box><div class="census-title" data-text>{escape(census_lead)}<br>for {escape(census_destination)}</div>
  <div class="source-period" data-text>{escape(CENSUS_PERIOD)} · {escape(CENSUS_SOURCE)}</div></div>
  <div class="census-result" data-box><div class="hero-number" data-text>{SHIPMENT_CHANGE} down</div>
  <div class="comparison" data-text>{escape(compact(CENSUS_AMOUNT))} · Was {escape(compact(CENSUS_PREVIOUS))} in {CENSUS_PREVIOUS_YEAR}</div></div>
</section>
<section class="origins" data-box>
  <div class="tall" data-box>
    <div data-box><div class="period" data-text>{escape(ORIGIN_MONTHS)}</div><div class="year" data-text>{ORIGIN_YEAR}</div></div>
    <div class="origin-label" data-text>{escape(ORIGIN_LABEL)}</div>
    <div class="heading" data-text>“{escape(heading)}”</div>
  </div>
  <div class="origin-list" data-box>{''.join(origin_html(row) for row in origins)}</div>
</section>
<section class="billings" data-box>
  <div class="billings-copy" data-box><div class="billings-title" data-text>{BILLINGS_LABEL}</div>
  <div class="billings-kind" data-text>{BILLINGS_KIND} · SEMI and SEAJ</div></div>
  <div class="billings-result" data-box><div class="amount" data-text>{escape(compact(BILLINGS_AMOUNT))}</div>
  <div class="comparison" data-text>In {BILLINGS_YEAR} · {escape(compact(BILLINGS_PREVIOUS))} in {BILLINGS_PREVIOUS_YEAR}</div></div>
</section>
<footer data-box><div data-text>{escape(FOOT)}</div><div data-text><strong>Sources</strong> · {escape(SOURCES)}</div></footer>
</main></body></html>"""


LAYOUT = """() => {
  const outside = (a,b) => a.left < b.left - 2 || a.top < b.top - 2 ||
                          a.right > b.right + 2 || a.bottom > b.bottom + 2;
  const name = el => el.className || el.tagName;
  const overflow = [];
  for (const el of document.querySelectorAll('[data-box], [data-text]')) {
    const parent = el.parentElement.getBoundingClientRect();
    const rect = el.getBoundingClientRect();
    if (outside(rect, parent) || el.scrollWidth > el.clientWidth + 2 || el.scrollHeight > el.clientHeight + 2)
      overflow.push([name(el), el.scrollWidth, el.clientWidth, el.scrollHeight, el.clientHeight]);
  }
  const text = [...document.querySelectorAll('[data-text]')].map(el => {
    const range = document.createRange();
    range.selectNodeContents(el);
    const ink = [...range.getClientRects()].filter(r => r.width > 0 && r.height > 0);
    const zone = el.parentElement.getBoundingClientRect();
    if (ink.some(r => outside(r,zone))) overflow.push([name(el), 'ink outside cell']);
    return {el, ink};
  });
  for (let i=0; i<text.length; i++) {
    for (let j=i+1; j<text.length; j++) {
      const a = text[i], b = text[j];
      if (a.ink.some(u => b.ink.some(v =>
          Math.min(u.right,v.right) - Math.max(u.left,v.left) > 2 &&
          Math.min(u.bottom,v.bottom) - Math.max(u.top,v.top) > 2)))
        overflow.push([name(a.el), name(b.el), 'text overlap']);
    }
  }
  const faces = [...document.fonts].map(f => [f.family, f.weight, f.status]);
  const fontChecks = [500,700,800].map(w => document.fonts.check(w + ' 32px Inter', 'China $49.31B'));
  return {overflow, faces, fontChecks, viewport:[innerWidth,innerHeight,devicePixelRatio],
          body:[document.body.scrollWidth,document.body.scrollHeight], textFields:text.length};
}"""


def render(origins, heading, out, overflow=False, measure_only=False):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as api, api.chromium.launch() as browser:
        page = browser.new_page(viewport={"width": 1500, "height": 1500}, device_scale_factor=2, offline=True)
        page.set_content(html(origins, heading, overflow))
        page.evaluate("document.fonts.ready")
        detail = page.evaluate(LAYOUT)
        if detail["overflow"] or detail["body"] != [1500, 1500]:
            raise ValueError(f"Overflow: {detail['overflow']}; body {detail['body']}")
        if overflow:
            raise RuntimeError("Overflow control did not trip")
        faces = sorted(detail["faces"], key=lambda face: int(face[1]))
        if faces != [["Inter", str(weight), "loaded"] for weight in FONT_FILES] or not all(detail["fontChecks"]):
            raise ValueError(f"Embedded Inter faces failed to load: {detail}")
        if detail["viewport"] != [1500, 1500, 2]:
            raise ValueError(f"Unexpected viewport and device scale: {detail['viewport']}")
        if not measure_only:
            page.screenshot(path=str(out / "figure.png"))

    if not measure_only:
        from PIL import Image
        with Image.open(out / "figure.png") as chart:
            if chart.size != (3000, 3000):
                raise ValueError(f"Unexpected chart dimensions: {chart.size}")
        (out / "figure.html").write_text(html(origins, heading, overflow), encoding="utf-8")
    action = "Measured" if measure_only else "Rendered 3000 × 3000;"
    print(f"{action} CSS viewport and scale {detail['viewport']}; body {detail['body']}; "
          f"overflow {detail['overflow']}; {detail['textFields']} text fields; embedded faces {faces}.")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True, help="folder for figure.png and figure.html")
    args = parser.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    try:
        render(ORIGINS, HEADING, out)
    except (ValueError, RuntimeError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

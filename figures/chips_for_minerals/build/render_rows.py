"""Row-form chart renderer: chart spec (a dict of strings) -> HTML -> 3000 x 3000 PNG.

One repeated row per case: a black block for the act, who or what with quoted words, one large red number
on a tinted column; the closing outlined row. The Inter font is embedded in the HTML from INTER_DIR
(default: the system folder of the Debian/Ubuntu package fonts-inter). Rendered by Playwright's Chromium
at device scale 2. Fails on any overflowing or clipped box, or on glyphs drawn from another font.
"""
import argparse
import os
import re
from base64 import b64encode
from decimal import Decimal
from html import escape
from io import BytesIO
from pathlib import Path

INTER = Path(os.environ.get("INTER_DIR", "/usr/share/fonts/opentype/inter"))
INK, MUTED, RULE, RED, TINT, PAPER, SOFT = "#1b211e", "#4f5752", "#d8d2c4", "#c8321f", "#f8e1d8", "#f7f4ee", "#f3b6a6"

MONTHS = "January February March April May June July August September October November December".split()
ABBR = {"Jan.": "January", "Feb.": "February", "Aug.": "August", "Sept.": "September", "Oct.": "October",
        "Nov.": "November", "Dec.": "December"}
# Ordinary words that may be capitalised on a chart (label starts) without being names.
COMMON = {"the", "a", "an", "about", "up", "to", "of", "in", "on", "for", "and", "after", "before", "from", "more",
          "than", "its", "it", "his", "one", "two", "no", "not", "down", "over", "forecast", "filed", "estimate",
          "sources", "said", "wrote", "reported", "later", "hired", "employed", "less", "per", "fewer", "what",
          "where", "who", "when", "which", "where"}
NUMBER = re.compile(r"(?<![\w.])(\$?)(\d+(?:,\d{3})*(?:\.\d+)?)(?:\s*(million\b|billion\b|[BM]\b|%))?")


def norm(s):
    s = s.translate(str.maketrans("‘’“”–—", "''\"\"--"))
    return " ".join(re.sub(r"<[^>]+>", " ", s).casefold().split())


def numbers(s):
    scale = {"million": 10**6, "m": 10**6, "billion": 10**9, "b": 10**9}
    return {(bool(d), Decimal(n.replace(",", "")) * scale.get((u or "").lower(), 1), u == "%")
            for d, n, u in NUMBER.findall(re.sub(r"<[^>]+>", " ", s))}


PIN = ('<svg class="pin" viewBox="0 0 24 24"><path d="M12 1.5C7.3 1.5 3.5 5.2 3.5 9.9c0 6.3 8.5 12.6 8.5 12.6s8.5-6.3 '
       '8.5-12.6c0-4.7-3.8-8.4-8.5-8.4z" fill="%s"/><circle cx="12" cy="9.8" r="3.3" fill="#fff"/></svg>') % INK
ARROW = ('<svg class="arrow" viewBox="0 0 84 44"><path d="M3 22 H64" stroke="%s" stroke-width="8" stroke-linecap="round" '
         'fill="none"/><path d="M48 5 L74 22 L48 39" stroke="%s" stroke-width="8" stroke-linecap="round" '
         'stroke-linejoin="round" fill="none"/></svg>') % (INK, INK)


def rich(s):
    return re.sub(r"“([^”]+)”", r"<b>“\1”</b>", escape(s, quote=False))


def join(num):
    return re.sub(r" (to|→) ", r'<span class="join"> \1 </span>', escape(num, quote=False))


def block_html(g, row, span, ghost=False):
    return (f'<div class="block{" gblock" if ghost else ""}" style="grid-row:{row} / span {span}">'
            f'<div class="date"><span class="mon" data-copy>{escape(g["mon"])}</span>'
            f'<span class="yr" data-copy>{escape(g["yr"])}</span></div>'
            f'<div class="did" data-copy>{escape(g["did"])}</div></div>')


def case_html(c, row, ghost=False):
    pills = "".join(f'<span class="pill" data-copy>{PIN}<span>{escape(p)}</span></span>' for p in c.get("places", []))
    places = f'<div class="places">{pills}</div>' if pills else ""
    detail = f'<div class="detail" data-copy>{rich(c["detail"])}</div>' if c.get("detail") else ""
    said = (f'<div class="said" data-copy><span class="by">{escape(c["by"])}</span> {rich(c["said"])}</div>'
            if c.get("said") else "")
    pre = f'<div class="pre" data-copy>{escape(c["pre"])}</div>' if c.get("pre") else ""
    sub = f'<div class="sub" data-copy>{escape(c["sub"])}</div>' if c.get("sub") else ""
    cls = "num " + c.get("size", "") + (" ghost" if c.get("ghost") else "")
    g = " grow" if ghost else ""
    return (f'<div class="arrowcell{g}" style="grid-row:{row}">{ARROW}</div>'
            f'<div class="case{g}" style="grid-row:{row}"><div class="who" data-copy>{rich(c["who"])}</div>'
            f'{places}{detail}{said}</div>'
            f'<div class="res{g}" style="grid-row:{row}">{pre}<div class="{cls}" data-copy>{escape(c["num"])}</div>'
            f'<div class="unit" data-copy>{escape(c["unit"])}</div>{sub}</div>')


def html_doc(chart, extra_css=""):
    faces = ""
    for weight, name in ((400, "Regular"), (700, "Bold"), (800, "ExtraBold")):
        data = b64encode((INTER / f"Inter-{name}.otf").read_bytes()).decode("ascii")
        faces += (f'@font-face{{font-family:"Chart Inter";font-weight:{weight};'
                  f'src:url(data:font/otf;base64,{data}) format("opentype");font-display:block}}')
    cells, row = [], 1
    for g in chart["groups"]:
        cells.append(block_html(g, row, len(g["cases"])))
        for c in g["cases"]:
            cells.append(case_html(c, row))
            row += 1
    cl = chart["close"]
    cells.append(block_html(cl, row, 1, ghost=True))
    cells.append(case_html(cl, row, ghost=True))
    n = row
    lay = chart.get("layout", {})
    h1 = lay.get("h1", 60)
    rows_css = " ".join(["minmax(0,1fr)"] * (n - 1) + [f"minmax(0,{lay.get('close_fr', 1)}fr)"])
    style = f"""
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1500px;height:1500px;background:{PAPER};color:{INK};font-family:"Chart Inter";font-variant-numeric:tabular-nums}}
.wrap{{width:1500px;height:1500px;padding:40px 54px 22px;display:flex;flex-direction:column}}
h1{{font-size:{h1}px;line-height:1.1;padding-bottom:4px;font-weight:800;letter-spacing:-.033em}}
h1 em{{font-style:normal;color:{RED}}}
.head,.grid{{display:grid;grid-template-columns:{lay.get('left', 300)}px 74px minmax(0,1fr) {lay.get('right', 440)}px}}
.head{{margin-top:16px;font-size:21px;font-weight:800;letter-spacing:2.2px;align-items:end}}
.head div{{padding:11px 0;border-bottom:5px solid {INK}}}
.head .r{{text-align:right;color:#fff;background:{RED};border-bottom-color:{RED};padding-right:22px}}
.grid{{flex:1;min-height:0;grid-template-rows:{rows_css}}}
.block{{grid-column:1;background:{INK};color:#fff;border-radius:6px;margin:10px 0;padding:14px 20px;display:flex;flex-direction:column;justify-content:center;min-height:0}}
.block.gblock{{background:transparent;color:{INK};border:4px solid {INK}}}
.date{{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap}}
.mon{{font-size:21px;font-weight:800;letter-spacing:1.6px;color:{SOFT};text-transform:uppercase}}
.gblock .mon{{color:{RED}}}
.yr{{font-size:{lay.get('yr', 50)}px;font-weight:800;letter-spacing:-.03em;line-height:1}}
.did{{font-size:{lay.get('did', 26)}px;font-weight:700;line-height:1.16;margin-top:8px}}
.arrowcell{{grid-column:2;display:flex;align-items:center;justify-content:center;border-bottom:2px solid {RULE}}}
.arrow{{width:58px;height:32px}}
.case{{grid-column:3;align-self:stretch;display:flex;flex-direction:column;justify-content:center;padding:6px 16px 6px 0;border-bottom:2px solid {RULE};min-width:0;min-height:0}}
.res{{grid-column:4;align-self:stretch;display:flex;flex-direction:column;justify-content:center;align-items:flex-end;text-align:right;background:{TINT};padding:6px 22px 6px 12px;border-bottom:2px solid {RULE};min-height:0}}
.grow{{border-bottom:none}}
.case.grow{{border-top:4px solid {INK}}}.res.grow{{border-top:4px solid {INK};background:#fff3ee}}.arrowcell.grow{{border-top:4px solid {INK}}}
.who{{font-size:{lay.get('who', 40)}px;font-weight:800;letter-spacing:-.03em;line-height:1.12}}
.places{{display:flex;flex-wrap:wrap;gap:8px;margin-top:7px}}
.pill{{display:inline-flex;align-items:center;gap:6px;height:36px;padding:0 13px 0 8px;border:2.5px solid {INK};border-radius:18px;background:#fff;font-size:21px;font-weight:700;white-space:nowrap}}
.pin{{width:20px;height:20px}}
.detail{{font-size:{lay.get('detail', 23)}px;font-weight:700;line-height:1.2;margin-top:6px}}
.said{{font-size:{lay.get('said', 22)}px;line-height:1.24;margin-top:6px}}
.said b,.who b,.detail b{{font-weight:800}}
.by{{font-size:16.5px;font-weight:800;letter-spacing:1.4px;color:{MUTED};margin-right:3px}}
.pre{{font-size:21px;font-weight:800;letter-spacing:2px}}
.num{{font-size:{lay.get('num', 96)}px;font-weight:800;letter-spacing:-.045em;line-height:.98;color:{RED};white-space:nowrap}}
.num .join{{font-size:.5em;letter-spacing:0}}
.case.grow .who{{font-size:{lay.get('close_who', 31)}px;line-height:1.14;letter-spacing:-.02em}}
.num.range{{font-size:{lay.get('range', 60)}px}}
.num.words{{font-size:{lay.get('words', 66)}px;letter-spacing:-.035em}}
.num.ghost{{color:transparent;-webkit-text-stroke:3.5px {RED}}}
.unit{{font-size:{lay.get('unit', 24)}px;font-weight:800;line-height:1.14;margin-top:9px}}
.sub{{font-size:{lay.get('sub', 20.5)}px;color:{MUTED};line-height:1.2;margin-top:2px}}
footer{{padding-top:10px;font-size:19.5px;line-height:1.32;color:{MUTED}}}
footer .c{{color:{INK};font-weight:700}}
{extra_css}"""
    head_cols = chart["cols"]
    foot = "".join(f'<div class="c" data-copy>{escape(f)}</div>' for f in chart["foot"])
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><style>{faces}{style}</style></head>
<body><div class="wrap">
<h1 data-copy>{escape(chart['head_black'])} <em>{escape(chart['head_red'])}</em></h1>
<div class="head"><div>{escape(head_cols[0])}</div><div></div><div>{escape(head_cols[1])}</div><div class="r">{escape(head_cols[2])}</div></div>
<div class="grid">{''.join(cells)}</div>
<footer>{foot}<div data-copy>{escape(chart['credit'])}</div></footer>
</div></body></html>"""


LAYOUT = """() => {
  const bad = [];
  const wrap = document.querySelector('.wrap');
  if (wrap.scrollHeight > wrap.clientHeight + 1 || wrap.scrollWidth > wrap.clientWidth + 1) bad.push('page overflows');
  for (const e of document.querySelectorAll('.block, .case, .res, .head div, h1, footer')) {
    if (e.scrollWidth > e.clientWidth + 1) bad.push('overflow across: ' + e.className + ' ' + e.textContent.slice(0, 50));
    if (e.scrollHeight > e.clientHeight + 1) bad.push('overflow down: ' + e.className + ' ' + e.textContent.slice(0, 50));
  }
  for (const e of document.querySelectorAll('[data-copy]')) {
    const zone = e.closest('.block, .case, .res, footer, h1').getBoundingClientRect();
    const range = document.createRange(); range.selectNodeContents(e);
    for (const r of range.getClientRects()) {
      if (r.width === 0) continue;
      if (r.left < zone.left - 1 || r.right > zone.right + 1 || r.top < zone.top - 6 || r.bottom > zone.bottom + 6)
        { bad.push('text outside its box: ' + e.textContent.slice(0, 50)); break; }
      if (r.right > 1500 || r.bottom > 1500) { bad.push('outside page: ' + e.textContent.slice(0, 50)); break; }
    }
  }
  return bad;
}"""


def render(chart, out):
    from PIL import Image
    from playwright.sync_api import sync_playwright
    doc = html_doc(chart)
    if True:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1500, "height": 1500}, device_scale_factor=2, offline=True)
            page.set_content(doc)
            font_ok = page.evaluate("""async () => {
              const ws = [400,700,800];
              await Promise.all(ws.map(w=>document.fonts.load(w+' 24px "Chart Inter"')));
              await document.fonts.ready;
              return getComputedStyle(document.body).fontFamily === '"Chart Inter"' &&
                ws.every(w=>document.fonts.check(w+' 24px "Chart Inter"'));
            }""")
            if not font_ok:
                raise ValueError("embedded Inter failed document.fonts.check or was not applied")
            cdp = page.context.new_cdp_session(page)
            cdp.send("DOM.enable")
            cdp.send("CSS.enable")
            root = cdp.send("DOM.getDocument")["root"]["nodeId"]
            fonts = set()
            for node in cdp.send("DOM.querySelectorAll", {"nodeId": root, "selector": ".head div,[data-copy]"})["nodeIds"]:
                for f in cdp.send("CSS.getPlatformFontsForNode", {"nodeId": node})["fonts"]:
                    if f["glyphCount"]:
                        fonts.add((f["familyName"], f["isCustomFont"]))
            if not fonts or any(not custom or not fam.startswith("Inter") for fam, custom in fonts):
                raise ValueError(f"glyphs from fonts other than the embedded Inter: {sorted(fonts)}")
            errors = page.evaluate(LAYOUT)
            if errors:
                raise ValueError("layout failed: " + "; ".join(errors))
            png = page.screenshot(animations="disabled", timeout=90000)
            browser.close()
    with Image.open(BytesIO(png)) as full:
        if full.size != (3000, 3000):
            raise ValueError(f"unexpected PNG size {full.size}")
    (out / "figure.png").write_bytes(png)
    (out / "figure.html").write_text(doc, encoding="utf-8")
    print(f"draw: figure.png 3000 x 3000 and figure.html written; no overflow; fonts {sorted(fonts)}")


def main(chart):
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True, help="folder for figure.png and figure.html")
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    render(chart, out)

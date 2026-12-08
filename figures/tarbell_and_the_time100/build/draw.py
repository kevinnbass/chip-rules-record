#!/usr/bin/env python3
"""Draw the figure from the record: record/*.tsv -> HTML -> PNG (3000 x 3000), and write elements.tsv.

  python3 -I -B build/draw.py --out <folder> --browser <Google Chrome or Chromium executable>

Counts are computed here from the record: the profiles of the TIME100 AI 2026 list (record/time100_ai_2026_profiles.tsv),
the bylines of Harry Booth and Tharin Pillay among them, the visible Tarbell mentions and funder matches of those
profiles (record/two_reporter_profiles.tsv); the amounts come from record/grants.tsv; the other words are in the page
below, each registered as an element with the facts it rests on (record/facts.tsv). Fonts: Inter, installed so that
fontconfig finds it under the name Inter (see REPRODUCE.md for the package and the sha256 of its files). The page is 1500 x 1500 CSS
pixels at device scale 2. Writes <out>/figure.png, <out>/figure.html and <out>/elements.tsv.
"""
import argparse
import csv
import os
import sys
import tempfile
from collections import Counter
from datetime import date
from pathlib import Path

ENTRY = Path(__file__).resolve().parent.parent
SIDE = 1500
BG = "#f7f4ee"
INK = "#191b1a"
GRID = "#e3dfd5"
AXIS = "#c3c2b7"
CARD = "#efece4"
WARM = "#d95a2b"
PURPLE = "#7b5cd6"
BOOTH = "Harry Booth"
PILLAY = "Tharin Pillay"
LIST_DATE = date(2026, 8, 27)
CAPTURE_DATE = date(2026, 12, 5)
MAY_DATE = date(2026, 5, 14)
ELEMENTS = []


def tsv(name):
    with (ENTRY / "record" / name).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE))


def date_text(day):
    month = day.strftime("%b")
    return f"{month}{'' if month == 'May' else '.'} {day.day}, {day.year}"


def t(kind, text, facts=""):
    """Register one drawn string as an element and return it unchanged."""
    ELEMENTS.append((kind, " ".join(str(text).replace("&nbsp;", " ").split()), facts))
    return text


def chart_html():
    profiles = tsv("time100_ai_2026_profiles.tsv")
    census = tsv("two_reporter_profiles.tsv")
    grants = {g["grant_id"]: int(g["amount_usd"]) for g in tsv("grants.tsv")}
    credits = Counter(name for p in profiles for name in p["byline"].split("; ") if name)
    overlap = credits[BOOTH] + credits[PILLAY]
    if overlap != len(census) or {p["profile_url"] for p in census} != {
            p["profile_url"] for p in profiles if {BOOTH, PILLAY} & set(p["byline"].split("; "))}:
        raise SystemExit("draw: FAIL (the two reporters' profiles in the record disagree with the list)")
    mentions = sum(p["visible_tarbell_mention"] == "Yes" for p in census)
    matches = [p for p in census if p["funder_match"] in ("grant list", "recipient disclosure")]
    if len(matches) != 6:
        raise SystemExit(f"draw: FAIL (the funder panel shows six profiles; the record has {len(matches)})")
    amount_sff = grants["sff-2024-tarbell"]
    amount_coefficient = grants["cg-16424-training-for-good"]
    metr, encode = grants["sff-2024-metr"], grants["sff-2025-encode"]
    P, C = "time100_ai_2026_profiles.tsv", "two_reporter_profiles.tsv"
    css = f"""
* {{ box-sizing: border-box; }}
html, body {{ margin: 0; width: {SIDE}px; height: {SIDE}px; background: {BG}; }}
body {{ padding: 47px 72px 38px; font-family: Inter, Arial, sans-serif; color: {INK}; }}
h1, h2, p {{ margin: 0; }}
.kicker {{ font-size: 24px; font-weight: 700; letter-spacing: 2.2px; text-transform: uppercase; }}
h1 {{ font-size: 66px; letter-spacing: -3.1px; line-height: 1.04; margin: 13px 0 10px; }}
.deck {{ font-size: 31px; font-weight: 530; line-height: 1.16; margin: 0 0 16px; }}
.panel {{ border-top: 2px solid {AXIS}; padding: 25px 0 29px; }}
h2 {{ font-size: 30px; letter-spacing: -.55px; line-height: 1.12; margin-bottom: 17px; }}
.num {{ display: inline-grid; place-items: center; background: {INK}; color: {BG}; border-radius: 50%;
        width: 37px; height: 37px; font-size: 23px; margin-right: 8px; vertical-align: 2px; }}
.series {{ display: grid; grid-template-columns: .9fr 1fr 1fr; gap: 24px; align-items: center; }}
.raise {{ font-size: 31px; font-weight: 750; }}
.date {{ display: block; font-size: 22px; font-weight: 530; line-height: 1.16; margin-top: 3px; }}
.person {{ border-left: 10px solid var(--data); background: {CARD}; padding: 14px 16px; }}
.person b {{ font-size: 30px; }}
.person p {{ font-size: 22px; line-height: 1.2; margin-top: 3px; }}
.funders {{ display: grid; grid-template-columns: 1fr 1fr; gap: 22px; }}
.sff {{ --data: {WARM}; }}
.coefficient {{ --data: {PURPLE}; }}
.funder {{ background: {CARD}; padding: 17px 21px; border-radius: 7px; }}
.funder h3 {{ font-size: 30px; margin: 0; line-height: 1.14; letter-spacing: -.7px; }}
.rel {{ font-size: 22px; line-height: 1.18; min-height: 54px; margin-top: 4px; }}
.track {{ height: 52px; background: {GRID}; margin: 2px 0 4px; position: relative; border-radius: 3px; }}
.bar {{ height: 100%; width: var(--value); background: color-mix(in srgb, var(--data) 54%, white); border-radius: 3px; }}
.track b {{ position: absolute; left: 10px; top: 12px; font-size: 24px; }}
.scope {{ min-height: 52px; font-size: 22px; line-height: 1.17; padding-top: 2px; }}
.subject {{ border-top: 1px solid {AXIS}; font-size: 22px; line-height: 1.2; padding: 11px 0 10px; }}
.subject b {{ font-weight: 750; }}
.subject::before {{ content: ""; width: 11px; height: 11px; margin-right: 8px;
                    display: inline-block; background: var(--data); border-radius: 50%; vertical-align: 2px; }}
.subject.self::before {{ background: transparent; border: 3px solid var(--data); width: 7px; height: 7px; }}
.set {{ font-size: 22px; margin-top: 14px; line-height: 1.2; }}
.compare {{ display: grid; grid-template-columns: .85fr 1.2fr 1fr; gap: 20px; }}
.case {{ border-left: 5px solid {AXIS}; padding: 13px 14px; background: {CARD}; }}
.case b {{ font-size: 26px; line-height: 1.13; display: block; }}
.case p {{ font-size: 22px; line-height: 1.19; margin-top: 5px; }}
.cells {{ display: grid; grid-template-columns: repeat(25, 1fr); gap: 2px; margin-top: 8px; }}
.cells i {{ height: 18px; border-radius: 2px; border: 1.5px solid #79776d; }}
.cells .filled {{ background: {INK}; }}
footer {{ position: absolute; left: 72px; right: 72px; bottom: 42px; border-top: 1.5px solid {AXIS};
          padding-top: 9px; font-size: 20px; line-height: 1.24; }}
"""
    cells = "".join('<i class="mark filled"></i>' if i < mentions else '<i class="mark"></i>'
                    for i in range(overlap))
    t("mark", f"{overlap} cells, {mentions} filled: one per profile, filled where the page names Tarbell", C)
    t("bar", f"Survival and Flourishing Fund bar at {amount_sff/10_000:.1f}% of the track (amount / $1,000,000)", "grants.tsv:sff-2024-tarbell")
    t("bar", f"Coefficient Giving bar at {amount_coefficient/10_000:.1f}% of the track (amount / $1,000,000)", "grants.tsv:cg-16424-training-for-good")
    return f"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<title>TIME100 AI and the Tarbell disclosure gap</title>
<style>{css}</style>
<body>
<header>
  <p class="kicker">{t("kicker", f"TIME100 AI · {date_text(LIST_DATE)}", P)}</p>
  <h1>{t("headline", "TIME left Tarbell out of profiles with ties to Tarbell funders", C + " grants.tsv")}</h1>
  <p class="deck">{t("deck (computed)", f"{len(matches)} of {overlap} profiles had a funding overlap. {mentions} of {overlap} pages named Tarbell.", P + " " + C)}</p>
</header>
<main>
  <section class="panel">
    <h2><span class="num">1</span> {t("panel title", "Two investors in Anthropic’s Series A had ties to Tarbell’s funders", "series-a-3 series-a-4 sff-home-7 good-ventures-founders")}</h2>
    <div class="series">
      <div><p class="raise">{t("amount", "$124 million", "series-a-2")}</p><span class="date">{t("date", date_text(date(2021, 5, 28)), "series-a-1")}</span></div>
      <div class="person sff mark"><b>{t("name", "Jaan Tallinn", "series-a-3")}</b><p>{t("label", "Led the round", "series-a-3")}</p></div>
      <div class="person coefficient mark"><b>{t("name", "Dustin Moskovitz", "series-a-4")}</b><p>{t("label", "Took part", "series-a-4")}</p></div>
    </div>
  </section>
  <section class="panel">
    <h2><span class="num">2</span> {t("panel title", "Fellowship funders also backed honorees’ work or their institutions", "grants.tsv " + C)}</h2>
    <div class="funders">
      <section class="funder sff">
        <h3>{t("funder", "Survival and Flourishing Fund", "sff-home-5")}</h3>
        <p class="rel">{t("relation", "Tallinn’s donations seeded the fund through the Berkeley Existential Risk Initiative.", "sff-home-5 sff-home-6 sff-home-7")}</p>
        <div class="track"><div class="bar mark" style="--value:{amount_sff/10_000:.1f}%"></div><b>{t("amount", f"${amount_sff:,} recommended", "grants.tsv:sff-2024-tarbell")}</b></div>
        <p class="scope"><b>{t("year", "2024", "grants.tsv:sff-2024-tarbell")}</b> · {t("scope", "Tarbell Fellowship via Players Philanthropy Fund", "grants.tsv:sff-2024-tarbell")}</p>
        <p class="subject mark"><b>{t("honoree", "Beth Barnes", C)}</b> · {t("grant", f"METR, ${metr:,} recommended (2024)", "grants.tsv:sff-2024-metr")}</p>
        <p class="subject mark"><b>{t("honoree", "Sunny Gandhi", C)}</b> · {t("grant", f"Encode, ${encode:,} recommended (2025)", "grants.tsv:sff-2025-encode")}</p>
      </section>
      <section class="funder coefficient">
        <h3>{t("funder", "Coefficient Giving", "coefficient-partner")}</h3>
        <p class="rel">{t("relation", "Moskovitz and Cari Tuna’s Good Ventures is Coefficient’s most significant partner.", "good-ventures-founders coefficient-partner")}</p>
        <div class="track"><div class="bar mark" style="--value:{amount_coefficient/10_000:.1f}%"></div><b>{t("amount", f"${amount_coefficient:,} listed", "grants.tsv:cg-16424-training-for-good")}</b></div>
        <p class="scope"><b>{t("date", "Sept. 26, 2023", "grants.tsv:cg-16424-training-for-good")}</b> · {t("scope", "Tarbell Fellowship and operating costs via Training for Good", "grants.tsv:cg-16424-training-for-good")}</p>
        <p class="subject mark"><b>{t("honoree", "Owain Evans", C)}</b> · {t("grant", "Research and Truthful AI", "grants.tsv:cg-17062-evans grants.tsv:cg-37054-truthful-ai")}</p>
        <p class="subject mark"><b>{t("honoree", "Fei-Fei Li", C)}</b> · {t("grant", "AI Index at Stanford HAI", "grants.tsv:cg-12198-ai-index ai-index-hai")}</p>
        <p class="subject mark"><b>{t("honoree", "Daniela Rus", C)}</b> · {t("grant", "Neil Thompson’s research at MIT", "grants.tsv:cg-24626-thompson thompson-mit")}</p>
        <p class="subject self mark"><b>{t("honoree", "Andy Masley", C)}</b> · {t("grant", "Writing grant he disclosed himself", "masley-grant")}</p>
      </section>
    </div>
    <p class="set note"><b>{t("count (computed)", f"{overlap} of {len(profiles)} profiles", P)}</b> {t("note", "carried a byline from Harry Booth or Tharin Pillay, who held Tarbell fellowships.", P + " tarbell-booth tarbell-pillay")}</p>
  </section>
  <section class="panel">
    <h2><span class="num">3</span> {t("panel title", "TIME named the fellowship in May on Tallinn’s profile", "time-may-disclosure")}</h2>
    <div class="compare">
      <div class="case"><b>{t("date", date_text(MAY_DATE), "time-may-disclosure")}</b><p>{t("case", "Tallinn profile named Tarbell and its funder.", "time-may-disclosure")}</p></div>
      <div class="case"><b>{t("date", date_text(LIST_DATE), P)}</b><p>{t("case (computed)", f"Tarbell named on {mentions} of {overlap} pages checked {date_text(CAPTURE_DATE)}.", C)}</p><div class="cells">{cells}</div></div>
      <div class="case"><b>{t("case", "Linked TIME bio", "pillay-bio")}</b><p>{t("case", "Pillay’s undated bio mentions the fellowship.", "pillay-bio")}</p></div>
    </div>
  </section>
</main>
<footer>
  <p>{t("foot", "The grant records leave payment for individual TIME profiles open.", "grants.tsv")}</p>
  <p><b>Sources</b> {t("credit", "TIME, Tarbell, Anthropic, both funders’ grant lists, Good Ventures, Stanford HAI, MIT CSAIL and Masley’s disclosure.")}</p>
</footer>
</body>
</html>
"""


LAYOUT_JS = """side => {
    const rect = node => node.getBoundingClientRect();
    const outOfBounds = [...document.body.querySelectorAll('*')].filter(node => {
        const r = rect(node);
        return r.left < 0 || r.top < 0 || r.right > side || r.bottom > side;
    }).map(node => node.className || node.tagName);
    return {
        mainBottom: rect(document.querySelector('main')).bottom,
        footerTop: rect(document.querySelector('footer')).top,
        footerBottom: rect(document.querySelector('footer')).bottom,
        width: document.documentElement.scrollWidth,
        height: document.documentElement.scrollHeight,
        outOfBounds,
    };
}"""


def render(html, out, browser_path):
    from PIL import Image
    from playwright.sync_api import sync_playwright
    temporary = tempfile.mkdtemp(prefix="r")  # the browser's temporary folder, left in place: this build removes nothing
    if True:
        env = dict(os.environ, TMPDIR=temporary, XDG_CACHE_HOME=temporary, XDG_CONFIG_HOME=temporary)
        os.environ["TMPDIR"] = temporary
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path=browser_path, env=env,
                                                 ignore_default_args=["--disable-dev-shm-usage"])
            try:
                page = browser.new_page(viewport={"width": SIDE, "height": SIDE}, device_scale_factor=2, offline=True)
                page.set_content(html)
                page.evaluate("document.fonts.ready")
                layout = page.evaluate(LAYOUT_JS, SIDE)
                if not (layout["mainBottom"] + 18 <= layout["footerTop"] and layout["footerBottom"] <= SIDE - 40
                        and layout["width"] == layout["height"] == SIDE and not layout["outOfBounds"]):
                    raise SystemExit(f"draw: FAIL (content overlaps or clips: {layout})")
                if not page.evaluate("document.fonts.check(\"700 30px Inter\")"):
                    raise SystemExit("draw: FAIL (Inter is not available to the browser)")
                png = page.screenshot()
            finally:
                browser.close()
    (out / "figure.png").write_bytes(png)
    with Image.open(out / "figure.png") as image:
        if image.size != (2 * SIDE, 2 * SIDE):
            raise SystemExit(f"draw: FAIL (size {image.size})")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--browser", required=True)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    html = chart_html()
    (out / "figure.html").write_text(html, encoding="utf-8")
    lines = ["element_id\tkind\ttext\tfact_ids"] + [f"E{i}\t{k}\t{x}\t{f}" for i, (k, x, f) in enumerate(ELEMENTS, 1)]
    (out / "elements.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")
    render(html, out, a.browser)
    print(f"draw: wrote figure.png, figure.html, elements.tsv ({len(ELEMENTS)} elements) to {out.name}/")


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    main()

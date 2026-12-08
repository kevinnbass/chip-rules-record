#!/usr/bin/env python3
"""Draw the figure from the record with Pillow: record/rates.tsv and record/figure_values.tsv -> PNG (3000 x 3000), and
write elements.tsv.

  python3 -I -B build/draw.py --out <folder> --fonts <folder holding NotoSans-Regular.ttf and NotoSans-Bold.ttf>

The two rates are drawn from record/rates.tsv (the bars are scaled to the larger rate; the ratio printed is computed
here); every other string comes from record/figure_values.tsv; positions and sizes are below. Each text box is checked
to stay inside the margins and not to overlap another. The two Noto Sans files must be those named in REPRODUCE.md
(sha256 checked here). Writes <out>/figure.png and <out>/elements.tsv; reads nothing outside this folder but the fonts.
"""
import argparse
import csv
import hashlib
import sys
from datetime import date as Date
from decimal import Decimal
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ENTRY = Path(__file__).resolve().parent.parent
FONT_SHA = {
    "NotoSans-Regular.ttf": "89c3c497f618fdaa0b2d1e98fef93582f28c71debd2c4a8cdf41f190ced2909d",
    "NotoSans-Bold.ttf": "e83493c945848ecd4a9ad0f6d19164541a0d3e23a9c952304a00a46e00272ac5",
}
SIZE = 3000
MARGIN = 176
BACKGROUND = "#f7f4ee"
INK = "#191b1a"
MUTED = "#575c54"
DIVIDER = "#d3cfc3"
TRACK = "#e8e3d8"
HUAWEI = "#b34526"
NVIDIA = "#2564ac"


def tsv(name):
    with (ENTRY / "record" / name).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--fonts", required=True)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    fonts = Path(a.fonts)
    for name, digest in FONT_SHA.items():
        if hashlib.sha256((fonts / name).read_bytes()).hexdigest() != digest:
            raise SystemExit(f"draw: FAIL ({name} is not the file named in REPRODUCE.md)")
    V = {r["key"]: r for r in tsv("figure_values.tsv")}
    rates = tsv("rates.tsv")
    huawei, nvidia = (Decimal(r["usd_per_accelerator_hour_off_peak"]) for r in rates)
    ratio = nvidia / huawei
    date = Date.fromisoformat(rates[0]["estimate_date"])
    elements = []

    canvas = Image.new("RGB", (SIZE, SIZE), BACKGROUND)
    draw = ImageDraw.Draw(canvas)
    right = SIZE - MARGIN
    boxes = []

    def label(value, x, y, size, *, max_y, bold=False, fill=INK, anchor="lt", kind="", facts=""):
        weight = "Bold" if bold else "Regular"
        font = ImageFont.truetype(str(fonts / f"NotoSans-{weight}.ttf"), size)
        box = draw.textbbox((x, y), value, font=font, anchor=anchor)
        if not (MARGIN <= box[0] and box[2] <= right and y <= box[1] and box[3] <= max_y):
            raise SystemExit(f"draw: FAIL (text outside its box: {value})")
        for old_value, old in boxes:
            if not (box[2] <= old[0] or old[2] <= box[0] or box[3] <= old[1] or old[3] <= box[1]):
                raise SystemExit(f"draw: FAIL (overlap: {value} / {old_value})")
        boxes.append((value, box))
        draw.text((x, y), value, font=font, anchor=anchor, fill=fill)
        elements.append((kind, value, facts))
        return box

    def text(key_or_value, x, y, size, *, bold=False, fill=INK, anchor="lt", kind=None, facts=None):
        if key_or_value in V:
            row = V[key_or_value]
            value, kind, facts = row["text"], kind or f"text ({key_or_value})", row["fact_ids"]
        else:
            value = key_or_value
        label(value, x, y, size, max_y=y + size * 1.4, bold=bold, fill=fill, anchor=anchor, kind=kind, facts=facts)

    def divider(y):
        draw.line((MARGIN, y, right, y), fill=DIVIDER, width=5)

    def chapter(number, key, y):
        draw.ellipse((MARGIN, y - 2, MARGIN + 86, y + 84), outline=MUTED, width=5)
        text(str(number), MARGIN + 43, y + 20, 47, bold=True, anchor="mt", kind="panel number", facts="")
        text(key, MARGIN + 115, y + 5, 74, bold=True)

    text("model", MARGIN, 130, 55, bold=True, fill=MUTED)
    text("title1", MARGIN, 248, 126, bold=True)
    text("title2", MARGIN, 424, 133, bold=True)
    divider(609)

    chapter(1, "panel1", 669)
    events = ((510, "event1_date", "event1"), (1500, "event2_date", "event2"), (2490, "event3_date", "event3"))
    draw.line((510, 965, 2490, 965), fill=DIVIDER, width=12)
    for x, when, event in events:
        text(when, x, 854, 54, fill=MUTED, anchor="mt")
        draw.ellipse((x - 22, 943, x + 22, 987), fill=HUAWEI if x != 510 else MUTED)
        text(event, x, 1028, 50, bold=True, anchor="mt")
    elements.append(("mark", "three dots on a time line, the first grey, the other two in the Huawei colour", "v41-live sept30-ascend parent-commit-date"))
    divider(1156)

    chapter(2, "panel2", 1217)
    text("panel2_note", MARGIN, 1334, 54, fill=MUTED)
    colours = (HUAWEI, NVIDIA)
    date_label = f"{date:%b} {date.day}, {date.year}"
    start, stop = 850, 2410
    for row, r in enumerate(rates):
        rate = Decimal(r["usd_per_accelerator_hour_off_peak"])
        y = 1467 + row * 199
        text(r["vendor"], MARGIN, y, 62, bold=True, kind="vendor (rates.tsv)", facts=r["fact_ids"])
        text(r["configuration"], MARGIN, y + 78, 49, fill=MUTED, kind="configuration (rates.tsv)", facts=r["fact_ids"])
        bar_end = start + round((stop - start) * rate / nvidia)
        draw.rounded_rectangle((start, y + 3, stop, y + 84), radius=9, fill=TRACK)
        draw.rounded_rectangle((start, y + 3, bar_end, y + 84), radius=9, fill=colours[row])
        elements.append(("bar", f"{r['vendor']}: bar of {bar_end - start} of {stop - start} px (rate / larger rate)", r["fact_ids"]))
        text(date_label, start, y + 99, 46, fill=MUTED, kind="estimate date (rates.tsv)", facts=r["fact_ids"])
        text(f"${rate:.2f}", right, y, 92, bold=True, anchor="rt", kind="rate (rates.tsv)", facts=r["fact_ids"])
    ratio_note = V["ratio_note"]["text"].replace("{ratio}", f"{ratio:.1f}")
    text(ratio_note, MARGIN, 1891, 54, bold=True, kind="computed ratio (rates.tsv)", facts=V["ratio_note"]["fact_ids"])
    divider(2013)

    chapter(3, "panel3", 2072)
    text("deepinfer", 490, 2353, 65, bold=True, anchor="mt")
    text("deepinfer_date", 490, 2440, 45, fill=MUTED, anchor="mt")
    draw.line((830, 2406, 1080, 2406), fill=MUTED, width=9)
    draw.line((1080, 2317, 1080, 2521), fill=MUTED, width=9)
    for y, color, caption, detail in ((2317, HUAWEI, "published", "published_detail"),
                                      (2521, DIVIDER, "internal", "internal_detail")):
        draw.line((1080, y, 1440, y), fill=color, width=12)
        draw.ellipse((1417, y - 23, 1463, y + 23), fill=color)
        text(caption, 1520, y - 54, 61, bold=True)
        text(detail, 1520, y + 26, 50, fill=MUTED)
    elements.append(("mark", "a branch from DeepInfer to two dots: Published (Huawei colour), Partly internal (grey)", "readme-offline qa-internal"))
    divider(2700)
    text("foot", MARGIN, 2750, 48, fill=MUTED)
    text("credit", MARGIN, 2835, 45, bold=True, fill=MUTED)
    canvas.save(out / "figure.png")
    lines = ["element_id\tkind\ttext\tfact_ids"]
    lines += [f"E{i}\t{k}\t{t}\t{f}" for i, (k, t, f) in enumerate(elements, 1)]
    (out / "elements.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"draw: wrote figure.png and elements.tsv ({len(elements)} elements) to {out.name}/")


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    main()

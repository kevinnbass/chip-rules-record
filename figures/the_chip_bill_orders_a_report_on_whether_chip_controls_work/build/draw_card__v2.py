#!/usr/bin/env python3
"""Draws CARD__v2.png, the days in the chip bill, from tables/days_in_the_bill.tsv and build/card_settings__v2.json.

    python3 -IB build/draw_card__v2.py OUT.png

It compares the picture with CARD__v2.png, pixel for pixel. The last line is `card v2: PASS`."""
import csv, json, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
FONTS = ROOT / "build/fonts"
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = "#faf9f5", "#141413", "#4a4843", "#77736a", "#e1dcd0", "#c96442", "#9a3e20"
W, M, CW = 2000, 90, 1820


def font(name, size, *axes):
    f = ImageFont.truetype(str(FONTS / name), size)
    f.set_variation_by_axes(list(axes))
    return f


def inter(size, weight=400):
    return font("inter.woff2", size, min(32, max(14, size)), weight)


def serif(size, weight=650):
    return font("newsreader.woff2", size, weight, 72)


def wrap(text, f, width):
    out = []
    for para in text.split("\n"):
        cur = ""
        for w in para.split():
            t = (cur + " " + w).strip()
            if f.getlength(t) <= width:
                cur = t
            else:
                out.append(cur)
                cur = w
        out.append(cur)
    return out if max(f.getlength(l) for l in out) <= width else None


def lines(text, f, width):
    """as few lines as fit, and those as even as they get"""
    best, lo, hi = wrap(text, f, width), width * .5, width
    if len(best) > 1 and "\n" not in text:
        for _ in range(10):
            mid = (lo + hi) / 2
            q = wrap(text, f, mid)
            if q and len(q) <= len(best):
                hi, best = mid, q
            else:
                lo = mid
    return best


def draw():
    card = json.loads((ROOT / "build/card_settings__v2.json").read_text(encoding="utf-8"))
    table = list(csv.DictReader(open(ROOT / "tables/days_in_the_bill.tsv", encoding="utf-8", newline=""), delimiter="\t"))
    days = {r["step"]: int(r["latest_day"]) for r in table}
    if len(days) != len(table) or [r["step"] for r in card["rows"]] != list(sorted(days, key=days.get)):
        raise SystemExit("the rows of the card are not the rows of the table, in the order of their days")
    im = Image.new("RGB", (W, 9000), PAPER)
    d = ImageDraw.Draw(im)
    y = 78

    def text(t, f, fill, lh):
        nonlocal y
        for l in lines(t, f, CW):
            d.text((M, y), l, font=f, fill=fill)
            y += round(f.size * lh)

    def rule():
        nonlocal y
        d.rectangle([M, y, W - M, y + 3], fill=LINE)
        y += 4

    text(card["top"], serif(104), INK, 1.08)
    y += 16
    text(card["below"], inter(50), INK2, 1.3)
    y += 24
    rule()
    y += 28
    fv, bar, most = inter(58, 700), 74, max(days.values())
    room = max(fv.getlength(f"day {v}") for v in days.values()) + 30
    for r in card["rows"]:
        v, on = days[r["step"]], bool(r.get("point"))
        text(r["label"], inter(54, 600 if on else 500), ACCT if on else INK, 1.25)
        w = max(4, (CW - room) * v / most)
        y += 4
        d.rectangle([M, y, M + w, y + bar], fill=ACC if on else INK2)
        d.text((M + w + 22, y + bar / 2), f"day {v}", font=fv, fill=INK, anchor="lm")
        y += bar + 34
    rule()
    y += 22
    text(card["foot"], inter(48), MUTED, 1.32)
    return im.crop((0, 0, W, y + 66))


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        raise SystemExit(__doc__)
    im = draw()
    im.save(sys.argv[1])
    held = Image.open(ROOT / "CARD__v2.png").convert("RGB")
    if im.size != held.size or ImageChops.difference(im, held).getbbox():
        raise SystemExit("card v2: DIFFERENT")
    print("card v2: PASS")

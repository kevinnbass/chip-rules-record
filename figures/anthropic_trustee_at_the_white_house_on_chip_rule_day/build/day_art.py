"""Draw the card of one day: the date, two facts of that day, each under its own label, one of them a cut from a page and the other a clock time, then a strip with one dot for every day of a count, then the foot.
Layout only: every word, mark and day comes from the caller."""
from datetime import date
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

from art import STYLE, _DoesNotFit, _Text, _fonts

SIZE, MARGIN, GAP = 3000, 130, 150
SPAN, HALF = SIZE - 2 * MARGIN, (SIZE - 2 * MARGIN - GAP) // 2
TINT = (246, 206, 186)


def marked(data, marks, width):
    im = Image.open(BytesIO(data)).convert("RGB")
    under = Image.new("RGB", im.size, "white")
    for box in marks:
        ImageDraw.Draw(under).rectangle(box, fill=TINT)
    im, k = ImageChops.multiply(im, under), width / im.width
    return im.resize((width, round(im.height * k)), Image.Resampling.LANCZOS)


def draw(card, fonts, pictures):
    font = _fonts(Path(fonts))
    sans, serif = lambda px, weight="regular": font("sans", px, STYLE[weight]), lambda px: font("serif", px, STYLE["display_weight"])
    image, lines, dots, cuts = Image.new("RGB", (SIZE, 4600), STYLE["paper"]), [], [], []
    pen = ImageDraw.Draw(image)

    def put(words, face, left, top, color="ink", width=SPAN, limit=1):
        t = _Text(words, face, width, "text", limit)
        t.paint(pen, lines, left, top, color)
        return top + t.height

    def large(words, width, most):
        for px in range(most, 200, -4):
            if _Text(words, serif(px), 10**6, "number").width <= width:
                return serif(px)
        raise _DoesNotFit("the number is too long")

    def cut(c, left, top, width):
        im = marked(pictures[c["file"]], c["marks"], width - 8)
        pen.rectangle((left, top, left + width - 1, top + im.height + 7), fill="#d8d3c6")
        image.paste(im, (left + 4, top + 4))
        cuts.append(dict(file=c["file"], box=[left + 4, top + 4, left + 3 + im.width, top + 3 + im.height]))
        return top + im.height + 8

    page, log = card["page"], card["log"]
    y = put(card["title"], sans(132, "bold"), MARGIN, 125, "ink", SPAN, 3) + 90
    y = put(card["day"], serif(230), MARGIN, y, "emphasis") + 84
    top, x = y, (MARGIN, MARGIN + HALF + GAP)
    low = max(put(part["name"], sans(88, "bold"), left, top, "ink", HALF, 2) for part, left in zip((page, log), x)) + 50
    a = cut(page["cut"], x[0], low, HALF)
    b = put(log["time"], large(log["time"], HALF, 330), x[1], low + 10, "emphasis", HALF) + 66
    b = put(log["who"], sans(116, "bold"), x[1], b, "ink", HALF, 3) + 50
    b = put(log["said"], sans(84), x[1], b, "ink", HALF, 4) + 44
    y = max(a, put(log["small"], sans(72), x[1], b, "body", HALF, 2))
    pen.rectangle((SIZE // 2 - 2, top, SIZE // 2 + 2, y), fill=STYLE["line"])
    s, r = card["strip"], 32
    y += 100
    pen.rectangle((MARGIN, y, MARGIN + SPAN - 1, y + 3), fill=STYLE["line"])
    y = put(s["name"], sans(84, "bold"), MARGIN, y + 60) + 34
    days = [(date.fromisoformat(d), arrived) for d, arrived in s["days"]]
    first, last = date(days[0][0].year, days[0][0].month, 1), date(days[-1][0].year, days[-1][0].month, 28)
    at = lambda d: MARGIN + r + round((SPAN - 2 * r) * (d - first).days / (last - first).days)
    spots, levels = [], 0
    for d, arrived in days:
        up = 0
        while any(abs(at(d) - q[1]) < 2 * r + 8 and q[2] == up for q in spots):       # two days in a row stand one over the other
            up += 1
        spots.append((d, at(d), up, arrived))
        levels = max(levels, up)
    base = y + levels * (2 * r + 8) + 2 * r + 14
    pen.rectangle((MARGIN, base, MARGIN + SPAN - 1, base + 5), fill=STYLE["muted"])
    for d, cx, up, arrived in spots:
        cy = base - 14 - r - up * (2 * r + 8)
        tone = STYLE["accent"] if d.isoformat() == s["red"] else STYLE["ink"]
        pen.ellipse((cx - r, cy - r, cx + r, cy + r), fill=tone if arrived else STYLE["paper"], outline=tone, width=9)
        dots.append(dict(day=d.isoformat(), at=[cx, cy], arrived=arrived, color=tone))
    for d, words in ((date.fromisoformat(k), v) for k, v in s["labels"]):
        face = sans(70, "bold" if d.isoformat() == s["red"] else "regular")
        wide = _Text(words, face, SPAN, "label").width
        put(words, face, min(max(MARGIN, at(d) - wide // 2), MARGIN + SPAN - wide), base + 34, "emphasis" if d.isoformat() == s["red"] else "body")
    y = base + 34 + 60
    y = put(s["note"], sans(70), MARGIN, y + 34, "body")
    y += 84
    y = put(card["foot"][0], sans(108), MARGIN, y, "ink", SPAN, 3) + 48
    size = next((px for px in range(72, 65, -1) if sans(px).getlength(card["foot"][1]) <= SPAN), 72)      # on one line if it nearly fits
    y = put(card["foot"][1], sans(size), MARGIN, y, "body", SPAN, 2)
    height = y + 115
    if height > SIZE * 5 // 4:
        raise ValueError(f"shorten the text (the card gets too tall, {height})")
    return image.crop((0, 0, SIZE, height)), dict(lines=lines, dots=dots, cuts=cuts)

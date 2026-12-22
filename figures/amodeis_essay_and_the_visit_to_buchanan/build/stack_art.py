"""Draw a card as a stack: words, numbered steps and cuts from pages, one under the other. Layout only: every word, size and mark comes from the caller.
An item is one of
  {"kind": "words", "text", "size", "face": sans or serif, "weight", "color", "lines", "after"}      as many lines as fit, at most "lines"
  {"kind": "step", "mark", "text", "size", "after"}                                                 a mark in the accent, then large words
  {"kind": "cut", "file", "marks", "after"}                                                        the page's own pixels with a tint under the marked words
  {"kind": "rule", "after"}"""
from io import BytesIO
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw

from art import STYLE, _DoesNotFit, _Text, _fonts

SIZE, MARGIN = 3000, 130
SPAN = SIZE - 2 * MARGIN
TINT = (246, 206, 186)


def marked(data, marks, width):
    im = Image.open(BytesIO(data)).convert("RGB")
    under = Image.new("RGB", im.size, "white")
    for box in marks:
        ImageDraw.Draw(under).rectangle(box, fill=TINT)
    im = ImageChops.multiply(im, under)
    return im.resize((width, round(im.height * width / im.width)), Image.Resampling.LANCZOS)


def draw(card, fonts, pictures):
    font = _fonts(Path(fonts))
    image, lines, cuts = Image.new("RGB", (SIZE, 6000), STYLE["paper"]), [], []
    pen, y = ImageDraw.Draw(image), 125

    def put(words, item, left, top, width, color):
        face = font(item.get("face", "sans"), item["size"], STYLE["display_weight"] if item.get("face") == "serif" else STYLE[item.get("weight", "regular")])
        t = _Text(words, face, width, "text", item.get("lines", 1))
        t.paint(pen, lines, left, top, color)
        return top + t.height

    for n, item in enumerate(card["items"]):
        if item["kind"] == "words":
            y = put(item["text"], item, MARGIN, y, SPAN, item.get("color", "ink"))
        elif item["kind"] == "step":
            face = font("serif", item["size"], STYLE["display_weight"])
            line = _Text(item["text"], face, SPAN - 260, "step")
            mark = _Text(item["mark"], face, 200, "mark")
            base = round(item["size"] * .74)                                              # steps of one size stand at the same distance, whatever letters hang below a line
            mark.paint(pen, lines, MARGIN, y + base - mark.first_baseline, "accent")
            line.paint(pen, lines, MARGIN + 230, y + base - line.first_baseline, item.get("color", "ink"))
            y += round(item["size"] * .94)
        elif item["kind"] == "cut":
            im = marked(pictures[item["file"]], item["marks"], SPAN - 8)
            pen.rectangle((MARGIN, y, MARGIN + SPAN - 1, y + im.height + 7), fill="#d8d3c6")
            image.paste(im, (MARGIN + 4, y + 4))
            cuts.append(dict(file=item["file"], box=[MARGIN + 4, y + 4, MARGIN + 3 + im.width, y + 3 + im.height]))
            y += im.height + 8
        else:
            pen.rectangle((MARGIN, y, MARGIN + SPAN - 1, y + 5), fill=STYLE["line"])
            y += 6
        if n < len(card["items"]) - 1:
            y += item["after"]
    height = y + 115
    if height > SIZE * 5 // 4:
        raise ValueError(f"shorten the text (the card gets too tall, {height})")
    return image.crop((0, 0, SIZE, height)), dict(lines=lines, cuts=cuts)

#!/usr/bin/env python3
"""Draw CARD.png and ALT.txt beside this file. Needs pillow and the folder fonts/.

    python3 -IB draw_card.py [--out FOLDER]

All words stand here. The number of lines and circles is ours and stands for nobody in particular."""
import argparse
from io import BytesIO
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
PAPER, INK, RUST, GRAY = "#faf9f5", "#141413", "#9a3e20", "#6b675f"
W, H, M, UP = 3000, 2900, 130, 3                     # size, margin, oversampling of the lines
TITLE = ["Under this plan, giving away", "a big AI could be a crime."]
FROM, TO = "a big AI", "everybody"
# A Narrow Path, April 2025, page 38 of the PDF (tables/quotations.tsv, Q7), whole to the end of the sentence
QUOTE_BIG = ["“criminal", "action"]
QUOTE = ["taken against those involved", "in releasing the model publicly", "and found to be using the code", "in any other application”"]
FOOT = ["A plan, not a law, for new models above a set size.",
        "A Narrow Path, by Andrea Miotti, the head of ControlAI, and three others, April 2025, PDF pages 32, 37 and 38."]
ALT = ("Title: Under this plan, giving away a big AI could be a crime. One drawing: on the left a black disc with the words “a big AI”. "
       "Many thin lines run from it toward a long column of small circles on the right, “everybody”. Halfway they all end at an upright "
       "red-brown wall, and no line reaches a circle. In the empty space behind the wall stand the plan’s words: “criminal action taken "
       "against those involved in releasing the model publicly and found to be using the code in any other application”. "
       "Small print: A plan, not a law, for new models above a set size. Source: A Narrow Path, by Andrea Miotti, the head of ControlAI, and three others, April 2025, PDF pages 32, 37 and 38.\n")

# the drawing
AI_X, WALL_X, ALL_X = M + 230, 1330, W - M - 25
TOP, BOTTOM, COUNT = 850, 2590, 27
MID, DISC, RING = (TOP + BOTTOM) / 2, 230, 25


def font(name, size, weight):
    face = ImageFont.truetype(BytesIO((HERE / "fonts" / name).read_bytes()), size)
    axes = []
    for a in face.get_variation_axes():
        n = a["name"].decode() if isinstance(a["name"], bytes) else a["name"]
        axes.append(weight if n.lower().startswith("weight") else a["maximum"] if n.lower().startswith("optical") else a["default"])
    face.set_variation_by_axes(axes)
    return face


def serif(size, weight=650): return font("newsreader.woff2", size, weight)
def sans(size, weight=400): return font("inter.woff2", size, weight)


def ink(words, face):
    """Left, top, right, bottom of the ink itself, from an origin on the baseline."""
    pad = face.size
    im = Image.new("L", (round(face.getlength(words)) + 2 * pad, 3 * pad))
    ImageDraw.Draw(im).text((pad, 2 * pad), words, font=face, fill=255, anchor="ls")
    l, t, r, b = im.point(lambda v: 255 * (v > 100)).getbbox()
    return l - pad, t - 2 * pad, r - pad, b - 2 * pad


def draw():
    big = Image.new("RGB", (W * UP, H * UP), PAPER)
    d = ImageDraw.Draw(big)
    def s(*v): return [round(x * UP) for x in v]
    for i in range(COUNT):
        y = TOP + (BOTTOM - TOP) * i / (COUNT - 1)
        start = MID + (y - MID) * 0.93 * DISC / (MID - TOP)          # spread over the disc, straight toward its circle
        end = start + (y - start) * (WALL_X - AI_X) / (ALL_X - AI_X)
        d.line(s(AI_X, start, WALL_X, end), fill=INK, width=6 * UP)
        d.ellipse(s(ALL_X - RING, y - RING, ALL_X + RING, y + RING), fill=PAPER, outline=INK, width=6 * UP)
    d.ellipse(s(AI_X - DISC, MID - DISC, AI_X + DISC, MID + DISC), fill=INK)
    d.rectangle(s(WALL_X, TOP - RING, WALL_X + 30, BOTTOM + RING), fill=RUST)
    im = big.resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(im)

    def text(x, y, words, face, fill, anchor="l"):
        """x is the edge of the ink, y the baseline."""
        l, t, r, b = ink(words, face)
        x = x - l if anchor == "l" else x - r if anchor == "r" else x - (l + r) / 2
        box = (x + l, y + t, x + r, y + b)
        if box[0] < M - 1 or box[2] > W - M + 1:
            raise SystemExit("too wide: " + words)
        d.text((x, y), words, font=face, fill=fill, anchor="ls")
        return box

    face = serif(202)
    text(M, 300, TITLE[0], face, INK)
    text(M, 520, TITLE[1], face, RUST)
    label = serif(118, 600)
    text(AI_X, MID + 30, FROM, serif(98, 600), PAPER, "m")
    text(W - M, TOP - 84, TO, label, INK, "r")
    x = WALL_X + 235
    y = MID - 225
    for line in QUOTE_BIG:
        face = serif(284)
        hang = face.getlength(line) - face.getlength(line[1:]) + ink(line[1:], face)[0] - ink(line, face)[0] if line[0] == "“" else 0
        text(x - hang, y, line, face, RUST)          # the mark hangs, the letters stand in one line
        y += 265
    y -= 105
    for line in QUOTE:
        text(x, y, line, serif(80, 480), INK)
        y += 100
    text(M, H - 178, FOOT[0], sans(52, 600), INK)
    text(M, H - 100, FOOT[1], sans(50), GRAY)
    return im


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--out", type=Path, default=HERE)
    out = cli.parse_args().out
    out.mkdir(parents=True, exist_ok=True)
    draw().save(out / "CARD.png", optimize=True)
    (out / "ALT.txt").write_text(ALT, encoding="utf-8")
    print("drawn:", W, "x", H, "ALT", len(ALT))

#!/usr/bin/env python3
"""Draws the card from record/quotations.tsv and writes elements.tsv.
Usage: python3 build/build_card.py [OUT_DIR]   (default: the entry folder)
Writes OUT_DIR/card.png and OUT_DIR/elements.tsv and prints one line per file."""
import os, sys, csv, hashlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
from matplotlib.patches import FancyBboxPatch, Rectangle

ENTRY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else ENTRY
REC = {r["id"]: r for r in csv.DictReader(open(os.path.join(ENTRY, "record", "quotations.tsv"), encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)}
SRC = {r["source_id"]: r for r in csv.DictReader(open(os.path.join(ENTRY, "sources.tsv"), encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)}

FD = os.path.join(ENTRY, "build", "fonts")
FONTS = {  # bundled in build/fonts (SIL Open Font License; the licence texts are beside them)
    "display": os.path.join(FD, "InterDisplay-Bold.otf"),
    "bold": os.path.join(FD, "Inter-Bold.otf"),
    "semi": os.path.join(FD, "Inter-SemiBold.otf"),
    "regular": os.path.join(FD, "Inter-Regular.otf"),
    "italic": os.path.join(FD, "Inter-Italic.otf"),
    "serif": os.path.join(FD, "LiberationSerif-Regular.ttf"),
    "serifbold": os.path.join(FD, "LiberationSerif-Bold.ttf"),
}
INK, SOFT, FAINT, RED = "#1B1B1B", "#4A4A4A", "#6B6B6B", "#B3261E"
W = H = 3000
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]

# Each side: header lines (each a list of parts), then two rows (label part, quote spec), translation note, source line.
# A part is (element_id, kind, record_id, text). Quote spec: (element_id, record_id, emphasis words, trailing mark).
def fmt_date_us(iso):
    y, m, d = iso.split("-"); return "%s %d, %s" % (MONTHS[int(m) - 1][:3] + ("." if len(MONTHS[int(m) - 1]) > 3 else ""), int(d), y)
def fmt_date_full_us(iso):
    y, m, d = iso.split("-"); return "%s %d, %s" % (MONTHS[int(m) - 1], int(d), y)
def fmt_date_eu(iso):
    y, m, d = iso.split("-"); return "%d %s %s" % (int(d), MONTHS[int(m) - 1], y)

BILL_SIDE = {
    "side": "L", "year_from": "B01d", "tint": "#EDF1F5",
    "header": [
        [("title", "title", "C04", "SAFE AI Act")],
        [("heading", "label", "C01", "(d) RESIDENT EXAMINATION TEAMS")],
        [("status", "issuer", "B01", "Discussion draft text"), ("date", "date", "B01d", fmt_date_us(REC["B01d"]["doc_date"]))],
        [("sponsors", "issuer", "B03", "Reps. Sara Jacobs (CA-51), Celeste Maloy (UT-02), and Don Beyer (VA-08)")],
    ],
    "rows": [
        (("label1", "label", "C02", "(3) RESIDENCE"), ("quote1", "B05a", "on the premises of the covered developer on a continuous basis", " ...")),
        (("label2", "label", "C03", "(4) DEVELOPER DUTIES"), ("quote2", "B06b", "notice of and access to meetings", " ...")),
    ],
    "translation": None,
    "source": [("source", "source", "bill_pdf", "sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf")],
}
SIDE_1918 = {
    "side": "R", "year_from": "H09", "tint": "#F5EFEA",
    "header": [
        [("title", "title", "H00", "On Military Commissars and Members of Military Councils")],
        [("signer", "issuer", "H08c", "L. Trotsky"), ("office", "issuer", "H08", "People's Commissar of Military Affairs")],
        [("paper", "issuer", "H09", "Izvestiia"), ("date", "date", "H09", fmt_date_eu(REC["H09"]["doc_date"]))],
    ],
    "rows": [
        (("label1", "section", "H02", "para. 3"), ("quote1", "H02", "in the presence of the commissar", ", ...")),
        (("label2", "section", "H03", "para. 2"), ("quote2", "H03", "receives reports and dispatches", "")),
    ],
    "translation": ("translation", "translation", "H03", "English translation published by Seventeen Moments in Soviet History (Michigan State University); translator not named"),
    "source": [("source", "source", "h_1918_order_msu", "soviethistory.msu.edu")],
}
CARDS = [("card", BILL_SIDE, SIDE_1918)]

PX = {"year": 290, "title": 80, "label": 50, "issuer": 50, "date": 50, "rowlabel": 54, "quote": 90, "translation": 44, "source": 40}


class Painter:
    def __init__(self):
        self.fig = plt.figure(figsize=(W / 100, H / 100), dpi=100)
        self.fig.patch.set_facecolor("#FBFAF7")
        self.r = self.fig.canvas.get_renderer()
        self.fp = {k: FontProperties(fname=v) for k, v in FONTS.items()}

    def width(self, s, font, px):
        fp = self.fp[font].copy(); fp.set_size(px * 0.72)
        w, h, d = self.r.get_text_width_height_descent(s, fp, ismath=False)
        return w

    def put(self, x, y, s, font, px, color):
        fp = self.fp[font].copy(); fp.set_size(px * 0.72)
        self.fig.text(x / W, 1 - y / H, s, fontproperties=fp, color=color, va="top", ha="left")

    def wrap_words(self, words, font_of, px, maxw):
        """words: list of (word, emph). Returns lines of [(word, emph, x_offset)]."""
        lines, cur, x = [], [], 0.0
        sp = self.width("a a", "serif", px) - self.width("aa", "serif", px)
        for w, e in words:
            ww = self.width(w, font_of(e), px)
            if cur and x + ww > maxw:
                lines.append(cur); cur, x = [], 0.0
            cur.append((w, e, x)); x += ww + sp
        if cur:
            lines.append(cur)
        return lines


def quote_words(text, emph):
    k = text.find(emph) if emph else -1
    if emph and k < 0:
        raise SystemExit("emphasis not in quotation: " + emph)
    out, pos = [], 0
    for w in text.split(" "):
        start = text.find(w, pos); pos = start + len(w); end = start + len(w.rstrip(",.;:"))
        out.append((w, emph != "" and start >= k and end <= k + len(emph)))
    return out


class Overflow(Exception):
    pass


def draw_card(name, left, right, elements, qpx):
    PX["quote"] = qpx
    P = Painter()
    M, G = 120, 70
    colw = (W - 2 * M - G) / 2
    xs = {"L": M, "R": M + colw + G}
    pad = 70
    inner = colw - 2 * pad
    # panels
    for side in (left, right):
        P.fig.patches.append(FancyBboxPatch((xs[side["side"]] / W, 110 / H), colw / W, (H - 220) / H, boxstyle="round,pad=0,rounding_size=0.012",
                                            transform=P.fig.transFigure, facecolor=side["tint"], edgecolor="none", zorder=0))
    def add(side, eid, kind, rid, text, x, y, px):
        elements.append([name, side["side"] + "." + eid, kind, rid, text, "%d" % round(x), "%d" % round(y), "%d" % px])
    # header
    ybot = {}
    for side in (left, right):
        x0 = xs[side["side"]] + pad; y = 110 + 80
        year = REC[side["year_from"]]["doc_date"][:4]
        P.put(x0, y, year, "display", PX["year"], INK); add(side, "year", "year", side["year_from"], year, x0, y, PX["year"])
        y += PX["year"] * 1.12
        for line in side["header"]:
            x = x0
            for i, (eid, kind, rid, text) in enumerate(line):
                px = PX[kind] if kind in PX else PX["label"]
                font = "bold" if kind == "title" else ("semi" if kind == "label" else "regular")
                color = INK if kind in ("title", "label") else SOFT
                sep = ", " if i else ""
                if sep:
                    P.put(x, y, sep, font, px, color); x += P.width(sep, font, px)
                ws = [(w, False) for w in text.split(" ")]
                lines = P.wrap_words(ws, lambda e: font, px, inner - (x - x0))
                if len(lines) > 1:  # wrap whole part onto its own block
                    lines = P.wrap_words(ws, lambda e: font, px, inner)
                    if x > x0:
                        y += px * 1.3; x = x0
                add(side, eid, kind, rid, text, x, y, px)
                for li, ln in enumerate(lines):
                    for w, e, off in ln:
                        P.put(x + off, y, w, font, px, color)
                    if li < len(lines) - 1:
                        y += px * 1.3; x = x0
                x = x + (ln[-1][2] + P.width(ln[-1][0], font, px))
            y += (PX[line[0][1]] if line[0][1] in PX else PX["label"]) * 1.45 + (14 if line[0][1] == "title" else 0)
        ybot[side["side"]] = y
    y = max(ybot.values()) + 60
    # rows
    for ri in range(2):
        heights = {}
        for side in (left, right):
            x0 = xs[side["side"]] + pad
            (lid, lkind, lrid, ltext), (qid, qrid, emph, mark) = side["rows"][ri]
            if ltext:
                P.put(x0, y, ltext, "semi", PX["rowlabel"], RED); add(side, lid, lkind, lrid, ltext, x0, y, PX["rowlabel"])
            qy = y + PX["rowlabel"] * 1.55
            qtext = REC[qrid]["words"]
            words = quote_words(qtext, emph)
            lead = qtext[0].islower()  # a quotation that starts mid-sentence is drawn with a leading cut mark
            if lead:
                words[0] = ("... " + words[0][0], words[0][1])
                add(side, qid + "_cutlead", "cut", qrid, "...", x0 + 36, qy, PX["quote"])
            if mark:  # the cut mark is drawn joined to the last word, so it never stands alone on a line
                words[-1] = (words[-1][0] + mark.replace(" ", " "), words[-1][1])
            px = PX["quote"]
            lines = P.wrap_words(words, lambda e: "serifbold" if e else "serif", px, inner - 36)
            add(side, qid, "quote", qrid, qtext, x0 + 36, qy, px)
            if mark:
                add(side, qid + "_cut", "cut", qrid, mark.strip(), x0 + 36, qy, px)
            if emph:
                add(side, qid + "_emph", "emphasis", qrid, emph, x0 + 36, qy, px)
            for li, ln in enumerate(lines):
                for w, e, off in ln:
                    P.put(x0 + 36 + off, qy + li * px * 1.22, w, "serifbold" if e else "serif", px, RED if e else INK)
            qh = len(lines) * px * 1.22
            P.fig.patches.append(Rectangle(((x0) / W, 1 - (qy + qh) / H), 10 / W, (qh - 0.2 * px) / H, transform=P.fig.transFigure, facecolor="#9A9A9A", edgecolor="none"))
            heights[side["side"]] = qy + qh - y
        y += max(heights.values()) + 70
    # translation note and sources
    for side in (left, right):
        x0 = xs[side["side"]] + pad
        if side["translation"]:
            eid, kind, rid, text = side["translation"]
            ws = [(w, False) for w in text.split(" ")]
            lines = P.wrap_words(ws, lambda e: "italic", PX["translation"], inner)
            add(side, eid, kind, rid, text, x0, y, PX["translation"])
            for li, ln in enumerate(lines):
                for w, e, off in ln:
                    P.put(x0 + off, y + li * PX["translation"] * 1.3, w, "italic", PX["translation"], FAINT)
            ylow = y + len(lines) * PX["translation"] * 1.3
            if ylow > H - 110 - 70 - PX["source"] - 40:
                plt.close(P.fig); raise Overflow("%s %d" % (name, ylow))
        for eid, kind, rid, text in side["source"]:
            sy = H - 110 - 70 - PX["source"]
            if P.width("Source: " + text, "regular", PX["source"]) > inner:
                plt.close(P.fig); raise SystemExit("source line wider than its panel: " + text)
            P.put(x0, sy, "Source: " + text, "regular", PX["source"], FAINT)
            add(side, eid, kind, rid, text, x0, sy, PX["source"])
    if y > H - 110 - 70 - PX["source"] - 40:
        plt.close(P.fig); raise Overflow("%s %d" % (name, y))
    path = os.path.join(OUT, name + ".png")
    P.fig.savefig(path, dpi=100, metadata={"Software": None}, facecolor=P.fig.get_facecolor())
    plt.close(P.fig)
    return path


def main():
    os.makedirs(OUT, exist_ok=True)
    elements = []
    for name, l, r in CARDS:
        for qpx in (90, 86, 82, 78, 74):  # the largest quotation size at which the card fits
            mine = []
            try:
                p = draw_card(name, l, r, mine, qpx)
                break
            except Overflow:
                continue
        else:
            raise SystemExit("layout overflow in " + name)
        elements.extend(mine)
        print("%s.png quote size %d px sha256 %s" % (name, qpx, hashlib.sha256(open(p, "rb").read()).hexdigest()))
    ep = os.path.join(OUT, "elements.tsv")
    with open(ep, "w", encoding="utf-8") as f:  # plain tab-separated text, no quoting
        for row in [["card", "element", "kind", "rests_on", "text", "x_px", "y_px", "size_px"]] + elements:
            assert not any(("\t" in c or "\n" in c) for c in row), row
            f.write("\t".join(row) + "\n")
    print("elements.tsv rows %d sha256 %s" % (len(elements), hashlib.sha256(open(ep, "rb").read()).hexdigest()))


if __name__ == "__main__":
    main()

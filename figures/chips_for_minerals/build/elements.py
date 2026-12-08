"""Write elements.tsv: every string drawn on the figure, in the order of the figure's HTML, with its record rows.

  python3 -I -B build/elements.py --html <folder>/figure.html --out <folder>/elements.tsv
Each text run of the HTML (outside <style> and <title>) is one element: element id, the CSS class (or tag) of the
box that holds it, the text, the record rows it rests on (build/element_rows.tsv, matched on the exact text; "-" for
a heading or label that states no fact), and those rows' values as record/rows.tsv gives them. A text with no line in
build/element_rows.tsv, a row id missing from the record, or a line of element_rows.tsv matching nothing stops it.
"""
import argparse
import csv
import sys
from html.parser import HTMLParser
from pathlib import Path

ENTRY = Path(__file__).resolve().parent.parent


class Runs(HTMLParser):
    SKIP = {"style", "title", "script"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.runs = [], []

    def handle_starttag(self, tag, attrs):
        if tag in ("br", "meta", "img", "path", "circle", "input"):
            return
        self.stack.append((tag, dict(attrs).get("class") or ""))

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        if any(t in self.SKIP for t, _ in self.stack):
            return
        text = " ".join(data.split())
        if not text:
            return
        holder = next((c or t for t, c in reversed(self.stack) if c or t not in ("span", "b", "em", "strong")), "")
        for t, c in reversed(self.stack):
            if c:
                holder = " ".join(c.split())
                break
            if t not in ("span", "b", "em", "strong"):
                holder = t
                break
        self.runs.append((holder, text))


def read_tsv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--html", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    p = Runs()
    p.feed(Path(a.html).read_text(encoding="utf-8"))
    rows = {r["row_id"]: r for r in read_tsv(ENTRY / "record/rows.tsv")}
    mapping = {r["text"]: r["rows"] for r in read_tsv(ENTRY / "build/element_rows.tsv")}
    errors, used, out = [], set(), []
    for i, (holder, text) in enumerate(p.runs, 1):
        if text not in mapping:
            errors.append(f"no line in build/element_rows.tsv for the text: {text!r}")
            continue
        used.add(text)
        ids = [x for x in mapping[text].split(";") if x and x != "-"]
        for x in ids:
            if x not in rows:
                errors.append(f"row {x} (for {text!r}) is not in record/rows.tsv")
        values = " | ".join(f"{x}: {rows[x]['value']} ({rows[x]['label']})" for x in ids if x in rows)
        out.append((f"E{i:02d}", holder, text, ";".join(ids) or "-", values or "-"))
    for text in mapping:
        if text not in used:
            errors.append(f"build/element_rows.tsv names a text not drawn: {text!r}")
    if errors:
        print("elements: FAIL\n  " + "\n  ".join(errors), file=sys.stderr)
        return 1
    with open(a.out, "w", encoding="utf-8", newline="") as f:
        f.write("element_id\tkind\ttext\trecord_rows\trecord_values\n")
        for r in out:
            f.write("\t".join(r) + "\n")
    print(f"elements: {len(out)} elements written, every one matched to build/element_rows.tsv")
    return 0


if __name__ == "__main__":
    sys.exit(main())

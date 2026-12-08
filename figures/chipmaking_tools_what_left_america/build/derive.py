"""Total the trade cells in record/cells.tsv by series and year, and write record/derived.tsv.

  python3 -I -B build/derive.py --out <file>
For each series: the 2025 total, the 2026 total and the change in percent, rounded to one decimal.
Every record row whose fact names "(series <name>" must contain that series' change as printed here
("down 62.2%" or "up 9.4%"); a row that does not makes the script exit 1.
"""
import argparse
import csv
import re
import sys
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ENTRY = Path(__file__).resolve().parent.parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    out = Path(ap.parse_args().out)
    tot = defaultdict(lambda: defaultdict(int))
    unit = {}
    with open(ENTRY / "record/cells.tsv", encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            tot[r["series"]][r["year"]] += int(r["value"])
            unit[r["series"]] = r["unit"]
    lines = ["series\tunit\ttotal_2025\ttotal_2026\tchange_percent\n"]
    change = {}
    for s in sorted(tot):
        a, b = tot[s]["2025"], tot[s]["2026"]
        pct = ((Decimal(b) - a) * 100 / a).quantize(Decimal("0.1"), ROUND_HALF_UP)
        change[s] = pct
        lines.append(f"{s}\t{unit[s]}\t{a}\t{b}\t{pct}\n")
    bad = 0
    with open(ENTRY / "record/rows.tsv", encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE):
            for s in re.findall(r"\(series (\w+)", r["fact"]):
                pct = change.get(s)
                want = None if pct is None else (f"down {-pct}%" if pct < 0 else f"up {pct}%")
                if want is None or want not in r["fact"]:
                    print(f"derive: row {r['row_id']} names series {s} but does not state {want}")
                    bad += 1
    out.write_text("".join(lines), encoding="utf-8")
    print(f"derive: {len(change)} series totalled" + (f"; {bad} row(s) disagree" if bad else "; every row that names a series agrees"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())

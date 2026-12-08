"""Write record/numbers.tsv: every number drawn on the figure, the element that draws it, and the record row whose
fields hold it (the first of the element's rows that does), with that row's value, label, date and source id.

  python3 -I -B build/drawn_numbers.py --elements <elements.tsv> --out <numbers.tsv>
A drawn number that none of its element's rows holds stops it (exit 1).
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check import ENTRY, NUM, TR, numbers, read, row_text  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--elements", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    rows = {r["row_id"]: r for r in read(ENTRY / "record/rows.tsv")}
    out, errors = [], []
    for e in read(a.elements):
        ids = [x for x in e["record_rows"].split(";") if x and x != "-"]
        if not ids:
            continue
        for m in NUM.finditer(e["text"].translate(TR)):
            n = numbers(m[0])
            hit = next((x for x in ids if x in rows and n & numbers(row_text(rows[x]))), None)
            if not hit:
                errors.append(f"{e['element_id']}: {m[0]} is in none of rows {';'.join(ids)}")
                continue
            r = rows[hit]
            out.append((e["element_id"], m[0], hit, r["value"], r["label"], r["date"], r["source_id"]))
    if errors:
        print("numbers: FAIL\n  " + "\n  ".join(errors), file=sys.stderr)
        return 1
    with open(a.out, "w", encoding="utf-8", newline="") as f:
        f.write("element_id\tnumber_drawn\trow_id\trow_value\trow_label\trow_date\tsource_id\n")
        for r in out:
            f.write("\t".join(r) + "\n")
    print(f"numbers: {len(out)} drawn numbers, each held by a row its element names")
    return 0


if __name__ == "__main__":
    sys.exit(main())

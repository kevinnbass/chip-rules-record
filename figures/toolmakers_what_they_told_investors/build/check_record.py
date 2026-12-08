#!/usr/bin/env python3
"""Check that the entry's tables hold together (python3 -I -B build/check_record.py).

  1. every fact in record/facts.tsv names a source_id listed in sources.tsv;
  2. every fact id named in elements.tsv and in any record table's fact_ids or fact_id column is in record/facts.tsv;
  3. every source_id column of a record table names a source in sources.tsv;
  4. every sources.tsv row has an address and a sha256 of 64 hex digits;
  5. every fact is cited by elements.tsv, claims.tsv or a record table, or listed in build/unused_facts.tsv (and then
     cited by none).
Last line: "record: PASS" or "record: FAIL (...)". Reads only this entry.
"""
import csv
import re
import sys
from pathlib import Path

ENTRY = Path(__file__).resolve().parent.parent
csv.field_size_limit(10**9)


def read(p):
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


def ids(cell):
    return [x for x in re.split(r"[\s;,]+", cell or "") if x]


def main():
    bad = []
    src = {r["source_id"]: r for r in read(ENTRY / "sources.tsv")}
    for s, r in src.items():
        if not r["address"].startswith("http"):
            bad.append(f"sources.tsv {s}: no public address")
        if not re.fullmatch(r"[0-9a-f]{64}", r["sha256"] or ""):
            bad.append(f"sources.tsv {s}: no sha256")
    facts = {r["fact_id"]: r for r in read(ENTRY / "record/facts.tsv")}
    for f, r in facts.items():
        if r["source_id"] not in src:
            bad.append(f"facts.tsv {f}: source {r['source_id']!r} not in sources.tsv")
    tables = [("elements.tsv", read(ENTRY / "elements.tsv"))] + [
        (f"record/{p.name}", read(p)) for p in sorted((ENTRY / "record").glob("*.tsv")) if p.name != "facts.tsv"]
    for name, rows in tables:
        for i, r in enumerate(rows, 2):
            for col in ("fact_ids", "fact_id"):
                refs = []
                for x in ids(r.get(col)):
                    if ".tsv" in x or not refs or x in facts or ".tsv" not in refs[-1]:
                        refs.append(x)
                    else:
                        refs[-1] += " " + x  # a row of a computed table, named by words: "shares.tsv:Omdia SK hynix"
                for x in refs:
                    if ".tsv" in x:
                        if not (ENTRY / "record" / x.split(":")[0]).is_file():
                            bad.append(f"{name} line {i}: table {x.split(':')[0]!r} not in record/")
                    elif x not in facts:
                        bad.append(f"{name} line {i}: fact {x!r} not in record/facts.tsv")
            if r.get("source_id") and r["source_id"] not in src:
                bad.append(f"{name} line {i}: source {r['source_id']!r} not in sources.tsv")
    unused_p = ENTRY / "build/unused_facts.tsv"
    unused = {r["fact_id"] for r in read(unused_p)} if unused_p.is_file() else set()
    cited = set()
    for p in [ENTRY / "elements.tsv", ENTRY / "claims.tsv"] + [p for p in sorted((ENTRY / "record").glob("*.tsv")) if p.name != "facts.tsv"]:
        cited |= set(re.split(r"[\s;,|]+", p.read_text(encoding="utf-8")))
    for f in facts:
        if f not in cited and f not in unused:
            bad.append(f"facts.tsv {f}: cited by no element, claim or record table, and not listed in build/unused_facts.tsv")
        if f in cited and f in unused:
            bad.append(f"build/unused_facts.tsv lists {f}, which is cited")
    for f in unused - set(facts):
        bad.append(f"build/unused_facts.tsv lists {f}, which is not in record/facts.tsv")
    for b in bad:
        print(b)
    print(f"record: PASS ({len(facts)} facts, {len(src)} sources)" if not bad else f"record: FAIL ({len(bad)} problems)")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Check claims.tsv against the entry's own record (run from anywhere: python3 -I -B build/check_claims.py [--plant]).

For every row of claims.tsv:
  1. every id in record_rows names (ids separated by ";") something in the entry: a fact_id of record/facts.tsv, an element_id of elements.tsv,
     a whole table ("grants.tsv") or a row of one ("grants.tsv:sff-2024-tarbell", matched on the table's first column);
  2. every number in the claim (digits, with or without thousands commas or a decimal point) is found in record/ or
     elements.tsv (as written, or without its commas, or with commas added);
  3. every name in the claim (a capitalised word that does not open the sentence, and words in quotation marks are not
     exempt) is found in record/ or elements.tsv.
--plant changes, in the first claim that states one, a number the figure prints (its last digit plus 7); the check
must then fail. build/selftest.py runs it.
Last line: "claims: PASS (<n> claims)" or "claims: FAIL (...)". Reads only this entry; writes nothing.
"""
import csv
import re
import sys
from pathlib import Path

ENTRY = Path(__file__).resolve().parent.parent
csv.field_size_limit(10**9)
NOT_NAMES = {"A", "An", "And", "As", "At", "But", "By", "For", "From", "He", "His", "I", "If", "In", "It", "Its", "No",
             "Not", "Now", "Of", "On", "Or", "She", "So", "That", "The", "Their", "Then", "There", "These", "They",
             "This", "To", "Two", "What", "When", "Who", "With", "Both", "Same", "One", "Each", "All", "After", "Before",
             "Its", "Our", "We", "Q1", "Q2", "Q3", "Q4"}


def read(p):
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


def corpus():
    texts, ids, tables = [], set(), {}
    for p in sorted((ENTRY / "record").glob("*.tsv")):
        t = p.read_text(encoding="utf-8")
        texts.append(t)
        rows = read(p)
        tables[p.name] = {next(iter(r.values())) for r in rows} if rows else set()
        if p.name == "facts.tsv":
            ids |= {r["fact_id"] for r in rows}
    el = ENTRY / "elements.tsv"
    texts.append(el.read_text(encoding="utf-8"))
    ids |= {r["element_id"] for r in read(el)}
    return "\n".join(texts), ids, tables


def numbers(s):
    return [m.rstrip(".,") for m in re.findall(r"\d[\d,]*(?:\.\d+)?", s)]


def with_commas(n):
    whole, _, frac = n.partition(".")
    return f"{int(whole):,}" + (("." + frac) if frac else "")


def names(s):
    out = []
    for sent in re.split(r"(?<=[.?!:;])\s+", s):
        words = re.findall(r"[A-Za-z][\w'’&.-]*", sent)
        for i, w in enumerate(words):
            w = w.rstrip(".'’")
            w = re.sub(r"['’]s$", "", w)
            if i == 0 or not w or not w[0].isupper() or w in NOT_NAMES:
                continue
            out.append(w)
    return out


def main():
    text, ids, tables = corpus()
    flat = text.replace(",", "")
    claims = read(ENTRY / "claims.tsv")
    if "--plant" in sys.argv[1:]:
        # a number the figure prints, changed in the first claim that states one
        drawn = set(numbers((ENTRY / "elements.tsv").read_text(encoding="utf-8")))
        def changed(n):
            whole, dot, frac = n.partition(".")
            return whole[:-1] + str((int(whole[-1]) + 7) % 10) + dot + frac
        k, n, new = next((k, n, changed(n)) for k, c in enumerate(claims) for n in numbers(c["sentence"])
                         if n in drawn and not re.fullmatch(r"(19|20)\d\d", n) and len(n.replace(",", "").replace(".", "")) >= 2
                         and changed(n) not in text and changed(n).replace(",", "") not in flat)
        claims[k]["sentence"] = claims[k]["sentence"].replace(n, new, 1)
        print(f"planted: claim {claims[k]['claim_id']}: {n} -> {new} (a number the figure prints)")
    bad = []
    for c in claims:
        for ref in [x.strip() for x in c["record_rows"].split(";") if x.strip()]:
            table, _, row = ref.partition(":")
            if ref in ids or (table in tables and (not row or row in tables[table])):
                continue
            bad.append(f"{c['claim_id']}: rests on {ref!r}, which the entry does not hold")
        for n in numbers(c["sentence"]):
            if n in text or n.replace(",", "") in flat or with_commas(n.replace(",", "")) in text:
                continue
            bad.append(f"{c['claim_id']}: number {n} is not in record/ or elements.tsv")
        for w in names(c["sentence"]):
            if w not in text:
                bad.append(f"{c['claim_id']}: name {w!r} is not in record/ or elements.tsv")
    for b in bad:
        print(b)
    if bad:
        print(f"claims: FAIL ({len(bad)} problems in {len(claims)} claims)")
        sys.exit(1)
    print(f"claims: PASS ({len(claims)} claims)")


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    main()

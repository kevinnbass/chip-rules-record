#!/usr/bin/env python3
"""Checks elements.tsv against record/quotations.tsv and sources.tsv.
Usage: python3 build/check_card.py [ELEMENTS_TSV]        check one elements table (default: the entry's)
       python3 build/check_card.py --self-test WORK_DIR   plant each fault in FAULTS into a copy in WORK_DIR; each must fail
Rules: a quote element equals its record row's words; a title, label or issuer element is found in its row's words
(case aside); a date element names the same day as its row's doc_date; a year element is the year of its row; a
source element is found in the address of its source; each side of each card has a year, a date, an issuer, a
title, two quotes and a source line; a side whose quotations are translations carries a translation element that
names the translation's publisher; the table holds one card, `card`, and no other."""
import os, sys, csv, re
ENTRY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REC = {r["id"]: r for r in csv.DictReader(open(os.path.join(ENTRY, "record", "quotations.tsv"), encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)}
SRC = {r["source_id"]: r for r in csv.DictReader(open(os.path.join(ENTRY, "sources.tsv"), encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)}
MONTHS = {m: i + 1 for i, m in enumerate(["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november", "december"])}
MONTHS.update({k[:3]: v for k, v in list(MONTHS.items())})


def norm(s):
    s = s.replace(" ", " ")
    return re.sub(r"\s+", " ", s).strip()


def parse_date(s):
    t = s.lower().replace(".", "").replace(",", "").split()
    if len(t) == 3 and t[0].isdigit():
        d, m, y = t
    elif len(t) == 3:
        m, d, y = t
    else:
        return None
    if m not in MONTHS or not d.isdigit() or not y.isdigit():
        return None
    return "%s-%02d-%02d" % (y, MONTHS[m], int(d))


def read(path):
    return list(csv.DictReader(open(path, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))


def check(path):
    errs = []
    rows = read(path)
    sides = {}
    for r in rows:
        if r["card"] != "card":
            errs.append("a card this folder does not hold: %s %s" % (r["card"], r["element"]))
        k = (r["card"], r["element"].split(".")[0])
        sides.setdefault(k, []).append(r)
        kind, rid, text = r["kind"], r["rests_on"], r["text"]
        if kind == "source":
            if rid not in SRC or text not in SRC[rid]["address"]:
                errs.append("source line not in the source's address: %s %s" % (r["element"], text))
            continue
        if rid not in REC:
            errs.append("unknown record row %s for %s" % (rid, r["element"])); continue
        rec = REC[rid]
        if kind == "quote" and norm(text) != norm(rec["words"]):
            errs.append("quotation differs from the record: %s %s" % (r["card"], r["element"]))
        elif kind in ("title", "label", "issuer", "emphasis") and norm(text).lower() not in norm(rec["words"]).lower():
            errs.append("%s text not in its record row: %s %s" % (kind, r["element"], text))
        elif kind == "date" and parse_date(text) != rec["doc_date"]:
            errs.append("date differs from the record: %s %s (record %s)" % (r["element"], text, rec["doc_date"]))
        elif kind == "year" and text != rec["doc_date"][:4]:
            errs.append("year differs from the record: %s %s" % (r["element"], text))
        elif kind == "section" and text not in (rec["section"],):
            errs.append("section differs from the record: %s %s" % (r["element"], text))
        elif kind == "cut" and text not in ("...", ", ..."):
            errs.append("cut mark is not '...': %s" % r["element"])
        elif kind == "translation":
            t = text.lower()
            if "translation" not in t:
                errs.append("translation element does not say translation: %s" % r["element"])
            names = [n for n in ("Seventeen Moments", "Matthews", "Pearce", "Berman") if n in rec["translation"]]
            if not names or not all(n in text for n in names):
                errs.append("translation element does not name the record's translation: %s" % r["element"])
    for (card, side), rs in sorted(sides.items()):
        kinds = [r["kind"] for r in rs]
        for need in ("year", "date", "issuer", "title", "source"):
            if need not in kinds:
                errs.append("%s side %s has no %s" % (card, side, need))
        if kinds.count("quote") != 2:
            errs.append("%s side %s has %d quotes, not 2" % (card, side, kinds.count("quote")))
        if any(REC[r["rests_on"]]["translation"] for r in rs if r["kind"] == "quote") and "translation" not in kinds:
            errs.append("%s side %s quotes a translation and does not say so" % (card, side))
    return rows, errs


# The planted faults: (name, element to change, column, how)
FAULTS = [
    ("a changed word in the bill's quotation", "card", "L.quote1", "text", lambda s: s.replace("continuous", "continual")),
    ("a changed word in the 1918 quotation", "card", "R.quote1", "text", lambda s: s.replace("presence", "absence")),
    ("a wrong date on the 1918 side", "card", "R.date", "text", lambda s: s.replace("1918", "1919")),
    ("a wrong year on the bill's side", "card", "L.year", "text", lambda s: "2025"),
    ("a missing source line on the 1918 side", "card", "R.source", None, None),
    ("a missing source line on the bill's side", "card", "L.source", None, None),
    ("a missing translation mark", "card", "R.translation", None, None),
    ("a changed word in the second 1918 quotation", "card", "R.quote2", "text", lambda s: s.replace("countersigns", "reads")),
    ("a row of a card this folder does not hold", "card", "R.source", "card", lambda s: "card_other"),
]


def self_test(work):
    os.makedirs(work, exist_ok=True)
    base = os.path.join(ENTRY, "elements.tsv")
    rows, errs = check(base)
    ok = not errs
    base_errs = set(errs)
    print("control (no fault): %s" % ("passes" if ok else "FAILS: " + "; ".join(errs)))
    cols = list(rows[0].keys())
    for i, (name, card, el, col, fn) in enumerate(FAULTS):
        out = []
        hit = False
        for r in rows:
            r = dict(r)
            if r["card"] == card and r["element"] == el:
                hit = True
                if col is None:
                    continue
                r[col] = fn(r[col])
            out.append(r)
        p = os.path.join(work, "fault_%d.tsv" % i)
        with open(p, "w", encoding="utf-8") as f:  # plain tab-separated text, as elements.tsv
            for r in [dict(zip(cols, cols))] + out:
                f.write("\t".join(r[c] for c in cols) + "\n")
        _, e = check(p)
        e = [x for x in e if x not in base_errs]  # only errors the control does not have count
        caught = hit and bool(e)
        ok = ok and caught
        print("planted fault %d, %s: %s" % (i + 1, name, ("caught (" + e[0] + ")") if caught else "NOT CAUGHT"))
    print("self-test: %s" % ("all %d faults caught" % len(FAULTS) if ok else "FAILED"))
    return ok


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--self-test":
        sys.exit(0 if self_test(sys.argv[2]) else 1)
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ENTRY, "elements.tsv")
    rows, errs = check(path)
    for e in errs:
        print("ERROR", e)
    print("card check: %d elements, %d errors" % (len(rows), len(errs)))
    sys.exit(1 if errs else 0)

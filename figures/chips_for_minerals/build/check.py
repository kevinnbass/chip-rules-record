"""Check the figure's elements and the claims against the record.

  python3 -I -B build/check.py [--elements <elements.tsv>] [--claims <claims.tsv>] [--record <rows.tsv>]
(defaults: the entry's own elements.tsv, claims.tsv and record/rows.tsv)
C1 every row id named by an element or a claim is in the record, and every record row is named by one of them or
   listed in build/unused_rows.tsv (and then named by none);
C2 every number, month name and quotation in an element's text is found in the record rows that element names;
C3 every number, quotation and name in a claim is found in the record (any row) or in the drawn elements;
Then planted faults, each of which must be caught: a number changed in an element, a quotation changed in an
element (where an element quotes), a record value that the figure prints changed, a number the figure prints changed
in a claim, a name the figure prints replaced in a claim; and the clean tables must pass. A planted fault whose check
crashes is reported as not caught. Last line: "check: PASS (...)" or "check: FAIL (...)". Exit 0 or 1.
"""
import argparse
import copy
import csv
import re
import sys
from decimal import Decimal, InvalidOperation
from pathlib import Path

ENTRY = Path(__file__).resolve().parent.parent
MONTHS = "January February March April May June July August September October November December".split()
ABBR = {"Jan.": "January", "Feb.": "February", "Mar.": "March", "Apr.": "April", "Aug.": "August",
        "Sept.": "September", "Sep.": "September", "Oct.": "October", "Nov.": "November", "Dec.": "December"}
TR = str.maketrans({"‘": "'", "’": "'", "“": '"', "”": '"', "–": "-", "—": "-",
                    "−": "-", " ": " "})
NUM = re.compile(r"(?<![\w.])(\d{1,3}(?:,\d{3})+|\d+)(?:\.(\d+))?")
COMMON = set("""a an and as at but by for from in into is it its of on or the to up was were with than that this these
those then there their they he she we you i if not no so after before since until over under about more less down
read look now still also all one two three four five six seven eight nine ten first second last next new old""".split())


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


def norm(s):
    return " ".join(s.translate(TR).replace("``", '"').replace("''", '"').casefold().split())


def numbers(s):
    out = set()
    for m in NUM.finditer(s.translate(TR)):
        try:
            out.add(Decimal(m[1].replace(",", "") + ("." + m[2] if m[2] else "")))
        except InvalidOperation:
            pass
    return out


def months(s):
    for ab, full in ABBR.items():
        s = s.replace(ab, full)
    return {m for m in MONTHS if re.search(rf"\b{m}\b", s)}


def iso_words(date):
    out = []
    for y, m, d in re.findall(r"(\d{4})-(\d{2})(?:-(\d{2}))?", date):
        out.append(f"{MONTHS[int(m) - 1]} {int(d) if d else ''} {y}")
    return " ".join(out)


def row_text(r):
    return " ".join([r["subject"], r["fact"], r["value"], r["label"], r["date"], iso_words(r["date"]), r["words"]])


def quotes(s):
    s = s.translate(TR)
    return [q for q in re.findall(r'"([^"]+)"', s) if len(q.split()) > 1 or len(q) > 3]


def names(s):
    s = s.translate(TR)
    out = []
    for w in re.findall(r"\b[A-Z][\w.&-]*(?:'s)?", s):
        w = re.sub(r"'s$", "", w).rstrip(".")
        if w.casefold() in COMMON or len(w) < 2:
            continue
        out.append(w)
    return out


def check(elements, claims, rows):
    errors = []
    rid = {r["row_id"]: r for r in rows}
    named = set()
    for e in elements:
        ids = [x for x in e["record_rows"].split(";") if x and x != "-"]
        for x in ids:
            named.add(x)
            if x not in rid:
                errors.append(f"C1 element {e['element_id']} names row {x}, not in the record")
        if not ids:
            continue
        base = " ".join(row_text(rid[x]) for x in ids if x in rid)
        for n in numbers(e["text"]) - numbers(base):
            errors.append(f"C2 element {e['element_id']} {e['text']!r}: number {n} not in rows {';'.join(ids)}")
        for m in months(e["text"]) - months(base):
            errors.append(f"C2 element {e['element_id']} {e['text']!r}: month {m} not in rows {';'.join(ids)}")
        for q in quotes(e["text"]):
            if norm(q).strip(" ,.") not in norm(base):
                errors.append(f"C2 element {e['element_id']}: quotation {q!r} not in the words of rows {';'.join(ids)}")
    alltext = " ".join(row_text(r) for r in rows) + " " + " ".join(e["text"] for e in elements)
    all_numbers, all_norm = numbers(alltext), norm(alltext)
    words = set(re.findall(r"[\w.&-]+", alltext.translate(TR)))
    words |= {w.rstrip(".") for w in words}
    for c in claims:
        ids = [x for x in c["record_rows"].split(";") if x and x != "-"]
        if not ids:
            errors.append(f"C1 claim {c['claim_id']} names no record row")
        for x in ids:
            named.add(x)
            if x not in rid:
                errors.append(f"C1 claim {c['claim_id']} names row {x}, not in the record")
        for n in numbers(c["sentence"]) - all_numbers:
            errors.append(f"C3 claim {c['claim_id']}: number {n} not in the record or the elements")
        for q in quotes(c["sentence"]):
            if norm(q).strip(" ,.") not in all_norm:
                errors.append(f"C3 claim {c['claim_id']}: quotation {q!r} not in the record or the elements")
        for w in names(c["sentence"]):
            if w not in words:
                errors.append(f"C3 claim {c['claim_id']}: name {w!r} not in the record or the elements")
    unused = {r["row_id"] for r in read(ENTRY / "build/unused_rows.tsv")} if (ENTRY / "build/unused_rows.tsv").is_file() else set()
    for x in rid:
        if x not in named and x not in unused:
            errors.append(f"C1 record row {x} is named by no element and no claim")
        if x in named and x in unused:
            errors.append(f"C1 record row {x} is listed in build/unused_rows.tsv but an element or a claim names it")
    for x in unused - set(rid):
        errors.append(f"C1 build/unused_rows.tsv lists row {x}, which is not in the record")
    return errors


def plants(elements, claims, rows):
    out = []
    e = copy.deepcopy(elements)
    i = next(i for i, x in enumerate(e) if x["record_rows"] != "-" and NUM.search(x["text"]))
    e[i]["text"] = NUM.sub(lambda m: str(int(m[1].replace(",", "")) + 7), e[i]["text"], count=1)
    out.append(("a number changed in an element", e, claims, rows))
    e = copy.deepcopy(elements)
    i = next((i for i, x in enumerate(e) if x["record_rows"] != "-" and quotes(x["text"])), None)
    if i is not None:
        e[i]["text"] = re.sub(r"[“\"]([^”\"]+)[”\"]", "“sales tripled after the rule”", e[i]["text"], count=1)
        out.append(("a quotation changed in an element", e, claims, rows))
    r = copy.deepcopy(rows)
    rid = {x["row_id"]: k for k, x in enumerate(r)}
    pick = None
    for el in elements:
        ids = [x for x in el["record_rows"].split(";") if x and x != "-"]
        if len(ids) == 1 and ids[0] in rid:
            m = next((m for m in NUM.finditer(r[rid[ids[0]]]["value"])
                      if len(m[0]) >= 2 and not (len(m[0]) == 4 and m[0][:2] in ("19", "20")) and numbers(m[0]) & numbers(el["text"])), None)
            if m:
                pick = (rid[ids[0]], m[0])
                break
    j, old = pick
    new = str(int(old.replace(",", "").split(".")[0]) + 7)
    pat = re.compile(r"(?<![\w.])" + re.escape(old) + r"(?![\d])")
    v = r[j]["value"]
    for k in ("value", "fact", "words", "label", "date", "subject"):
        r[j][k] = pat.sub(new, r[j][k])
    out.append((f"a record value changed (row {r[j]['row_id']}: {v} -> {r[j]['value']})", elements, claims, r))
    drawn = numbers(" ".join(x["text"] for x in elements))
    c = copy.deepcopy(claims)
    known = numbers(" ".join(row_text(x) for x in rows) + " " + " ".join(x["text"] for x in elements))
    k, m, new = next((k, m, str(int(m[1].replace(",", "")) + 7)) for k, x in enumerate(c)
                     for m in NUM.finditer(x["sentence"].translate(TR))
                     if numbers(m[0]) & drawn and len(m[1].replace(",", "")) >= 2
                     and not (len(m[0]) == 4 and m[0][:2] in ("19", "20"))
                     and Decimal(int(m[1].replace(",", "")) + 7) not in known)
    c[k]["sentence"] = c[k]["sentence"].translate(TR)[:m.start(1)] + new + c[k]["sentence"].translate(TR)[m.end(1):]
    out.append((f"a number the figure prints changed in claim {c[k]['claim_id']} ({m[1]} -> {new})", elements, c, rows))
    drawn_words = set(re.findall(r"[\w.&-]+", " ".join(x["text"] for x in elements).translate(TR)))
    c = copy.deepcopy(claims)
    k, w = next((k, w) for k, x in enumerate(c) for w in names(x["sentence"])
                if w in drawn_words and w not in MONTHS and not x["sentence"].startswith(w))
    c[k]["sentence"] = re.sub(r"\b" + re.escape(w) + r"\b", "Reykjavik", c[k]["sentence"].translate(TR), count=1)
    out.append((f"a name the figure prints replaced in claim {c[k]['claim_id']} ({w} -> Reykjavik)", elements, c, rows))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--elements", default=str(ENTRY / "elements.tsv"))
    ap.add_argument("--claims", default=str(ENTRY / "claims.tsv"))
    ap.add_argument("--record", default=str(ENTRY / "record/rows.tsv"))
    a = ap.parse_args()
    elements, claims, rows = read(a.elements), read(a.claims), read(a.record)
    errors = check(elements, claims, rows)
    for line in errors:
        print("FAIL", line)
    caught = 0
    planted = plants(elements, claims, rows)
    for what, e, c, r in planted:
        try:
            found = check(e, c, r)
        except Exception as exc:  # a check that crashes has not caught the fault
            print(f"PLANT NOT CAUGHT (the check crashed: {exc!r}): {what}")
            continue
        if found:
            caught += 1
            print(f"plant caught: {what} ({found[0]})")
        else:
            print(f"PLANT MISSED: {what}")
    ok = not errors and caught == len(planted)
    print(f"check: {'PASS' if ok else 'FAIL'} ({len(elements)} elements, {len(claims)} claims, {len(rows)} record rows; "
          f"{len(errors)} faults in the tables; {caught} of {len(planted)} planted faults caught)")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

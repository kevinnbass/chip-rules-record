#!/usr/bin/env python3
"""Every number and every capitalised name in claims.tsv is found in the record rows it rests on (or, for a computed
difference, follows from them). Usage: python3 build/check_claims.py [CLAIMS_TSV]. Exit 1 on any failure."""
import os, sys, re, csv
ENTRY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REC = {r["id"]: r for r in csv.DictReader(open(os.path.join(ENTRY, "record", "quotations.tsv"), encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)}
path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ENTRY, "claims.tsv")
STOP = {"The", "A", "An", "In", "On", "Its", "Only", "Sec", "Reps", "Rep", "Examiners", "Act", "December", "October", "June", "April", "September", "Sep", "English"}
errs, n = [], 0
for c in csv.DictReader(open(path, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE):
    n += 1
    ids = c["rests_on"].split()
    if any(i not in REC for i in ids):
        errs.append("%s: unknown record row" % c["claim_id"]); continue
    hay = " ".join(" ".join([REC[i]["words"], REC[i]["section"], REC[i]["doc_date"], REC[i]["issuer"]]) for i in ids)
    s = c["sentence"]
    m = re.search(r"(\d+) years apart \((\d{4}) minus (\d{4})\)", s)
    if m:
        if int(m.group(2)) - int(m.group(3)) != int(m.group(1)):
            errs.append("%s: difference does not compute" % c["claim_id"])
        s = s.replace(m.group(0), "")
    for num in re.findall(r"\$?\d[\d,]*", s):
        num = num.rstrip(",")
        if num not in hay and not (num.isdigit() and len(num) <= 2 and num.zfill(2) in hay):
            errs.append("%s: number %s not in its rows" % (c["claim_id"], num))
    for name in re.findall(r"\b[A-Z][A-Za-z]+(?:\s+[A-Z][A-Za-z.]+)*", s):
        parts = name.split()
        while parts and parts[0].rstrip(".") in STOP:
            parts = parts[1:]
        name = " ".join(parts)
        if not name:
            continue
        if name not in hay:
            errs.append("%s: name %s not in its rows" % (c["claim_id"], name))
for e in errs:
    print("ERROR", e)
print("claims check: %d claims, %d errors" % (n, len(errs)))
sys.exit(1 if errs else 0)

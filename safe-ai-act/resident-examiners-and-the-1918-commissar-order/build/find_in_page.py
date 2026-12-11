#!/usr/bin/env python3
"""Finds every quotation of record/quotations.tsv again in the downloaded sources.
Usage: python3 build/find_in_page.py PAGES_DIR
PAGES_DIR holds one text file per source, named <source_id>.txt: for a PDF the output of `pdftotext <file> -`, for a
web page its visible text, for the post its text field. Prints one line per quotation not found and a total."""
import os, sys, re, csv
ENTRY = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def norm(s):
    s = s.replace("\u201c", '"').replace("\u201d", '"').replace("\u201e", '"').replace("\u00ab", '"').replace("\u00bb", '"')
    s = s.replace("\u2018", "'").replace("\u2019", "'")
    s = re.sub("[\u200b\u200c\u200d\ufeff\u00ad]", "", s)
    s = re.sub("[\u2010\u2011\u2012\u2013\u2014\u2015\u2212]", "-", s)
    s = s.replace("\u00a0", " ")
    s = re.sub(r"\s+", " ", s)
    return s.replace(" ,", ",").replace(" .", ".").strip()


def pdf_text(t):
    # drop the bill's line numbers (1 to 3 digits alone on a line) and its file-path footers
    keep = [l.strip() for l in t.split("\n")]
    keep = [l for l in keep if l and not re.fullmatch(r"\d{1,3}", l) and not l.startswith("G:\\") and not l.startswith("\\\\")]
    return norm(" ".join(keep))


pages = sys.argv[1]
cache, miss, n = {}, 0, 0
for r in csv.DictReader(open(os.path.join(ENTRY, "record", "quotations.tsv"), encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE):
    sid = r["source_id"]
    if sid not in cache:
        raw = open(os.path.join(pages, sid + ".txt"), encoding="utf-8").read()
        cache[sid] = " ".join(pdf_text(p) for p in raw.split("\f")) if sid == "bill_pdf" else norm(raw)
    n += 1
    if norm(r["words"]) not in cache[sid]:
        miss += 1; print("NOT FOUND", r["id"], sid, r["words"][:80])
print("find_in_page: %d quotations, %d found, %d not found" % (n, n - miss, miss))
sys.exit(1 if miss else 0)

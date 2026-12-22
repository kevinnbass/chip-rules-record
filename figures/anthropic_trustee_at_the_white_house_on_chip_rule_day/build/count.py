#!/usr/bin/env python3
"""Counts the visits again, apart from the program that drew the card, and looks whether the page and the card's text say the same.

    python3 -IB build/count.py --check"""
import re
import sys
from pathlib import Path

F = Path(__file__).resolve().parent.parent
wrong = []
head, *body = [x.split("\t") for x in (F / "tables/visits.tsv").read_text(encoding="utf-8").rstrip("\n").split("\n")]
at = head.index
days, came = [], []
for r in body:
    if len(r) != len(head) or not re.fullmatch(r"20\d\d-\d\d-\d\d", r[at("day")]) or not r[at("visitor")].startswith("MATHENY, JASON") or r[at("total_people")] != "1":
        wrong.append("a row of another form: " + " ".join(r)[:60])
    if r[at("visitee")].startswith("Chhabra"):
        if r[at("day")] not in days:
            days.append(r[at("day")])
        if r[at("arrived_as_printed")].strip() and r[at("day")] not in came:
            came.append(r[at("day")])
names, printed = (F / "tables/row_as_published.csv").read_text(encoding="utf-8").splitlines()
row = dict(zip(names.split(","), printed.split(",")))
want = {"Last Name": "MATHENY", "First Name": "JASON", "UIN": "U51795", "TOA": "Oct 17 2023 12:44PM", "Appointment Made Date": "9/27/2023 15:18", "Total People": "1", "Visitee Last Name": "Chhabra", "Meeting Location": "OEOB", "Meeting Room": "412A"}
wrong += [f"the published row has {k} {row.get(k)}" for k, v in want.items() if row.get(k) != v]
mine = [r for r in body if r[at("uin")] == row.get("UIN")]
if len(mine) != 1 or mine[0][at("arrived_as_printed")] != row.get("TOA") or mine[0][at("booking_made")] != row.get("Appointment Made Date"):
    wrong.append("visits.tsv differs from the published row")
page, card = (F / "README.md").read_text(encoding="utf-8"), (F / "ALT.txt").read_text(encoding="utf-8")
for text, part in ((page, f"on {len(days)} days"), (page, f"{len(came)} of the {len(days)} days"), (page, "12:44 PM"), (card, f"by the log: {len(days)} days"), (card, "12:44 PM"), (card, "October 17, 2023"), (card, "September 27")):
    if part not in text:
        wrong.append("the page or the card lacks " + part)
if page.count("\n| ") != len(body) + 2:
    wrong.append("the page's table has another number of rows")
if "--check" not in sys.argv:
    print("days", len(days), "with an arrival", len(came), *days)
print("count: PASS" if not wrong else "count: FAIL " + "; ".join(wrong))
sys.exit(bool(wrong))

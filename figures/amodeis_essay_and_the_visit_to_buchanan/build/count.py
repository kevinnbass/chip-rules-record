#!/usr/bin/env python3
"""Looks for every quotation of the card in the tables and the cuts, and counts the numbers again, apart from the program that drew the card.

    python3 -IB build/count.py --check"""
import json
import re
import sys
from pathlib import Path

F = Path(__file__).resolve().parent.parent
wrong = []


def table(name):
    head, *body = [x.split("\t") for x in (F / "tables" / name).read_text(encoding="utf-8").rstrip("\n").split("\n")]
    wrong.extend(f"{name}: a row of {len(b)} cells" for b in body if len(b) != len(head))
    return [dict(zip(head, b)) for b in body]


def flat(t):
    return " ".join(re.sub(r"[^a-z0-9' ]", "", t.lower().replace("’", "'").replace("\n", " ")).split())


record = [r["words_or_fields"] for r in table("record.tsv")]
cuts = [json.loads(p.read_text(encoding="utf-8")) for p in sorted((F / "page").glob("*.json"))]
card, page = (F / "ALT.txt").read_text(encoding="utf-8"), (F / "README.md").read_text(encoding="utf-8")
said = " ".join(x for x in card.splitlines() if not x.startswith("A cut from "))
quotes = re.findall(r"“([^”]+)”", said) + [m for c in cuts for m in c["marked_words"].split(" ... ")]
for q in quotes:
    if not any(flat(q) in flat(r) for r in record):
        wrong.append("a quotation that stands in no row of the record: " + q[:70])
for c in cuts:
    for m in c["marked_words"].split(" ... "):
        if m not in c["words"]:
            wrong.append("the marked words are not in the cut: " + m[:70])
for r in table("read_against_the_sound.tsv"):
    if not any(flat(r["words_as_heard"]) == flat(x) for x in record):
        wrong.append("a line as heard differs from the record: " + r["words_as_heard"][:70])
    if r["from"] not in page:
        wrong.append("the page lacks the time " + r["from"])
if (F / "tables/roll_call_382.tsv").exists():
    votes, seen = {}, []
    for r in table("roll_call_382.tsv"):
        votes[r["vote"]] = votes.get(r["vote"], 0) + 1
        seen.append(r["bioguide"])
    yes, no, none = votes.get("Yea", 0), votes.get("Nay", 0), votes.get("Not Voting", 0)
    if len(set(seen)) != len(seen) or yes + no + none != len(seen):
        wrong.append("a member twice, or another kind of vote")
    if f"{yes} to {no}\n" not in card or f"| Yea | {yes} |" not in page or f"| Nay | {no} |" not in page or f"| Not voting | {none} |" not in page:
        wrong.append(f"{yes} to {no}, {none} not voting, is not what the card and the page say")
if (F / "tables/rows_as_published.csv").exists():
    names, *printed = (F / "tables/rows_as_published.csv").read_text(encoding="utf-8").splitlines()
    rows = {r["UIN"]: r for r in (dict(zip(names.split(","), p.split(","))) for p in printed)}
    for v in table("visits.tsv"):
        r = rows.get(v["uin"], {})
        if (r.get("Last Name"), r.get("Visitee Last Name"), r.get("TOA"), r.get("Total People")) != (v["visitor"].split(",")[0], v["visitee"].split(",")[0], v["arrived_as_printed"], v["total_people"]):
            wrong.append("visits.tsv differs from the published row " + v["uin"])
    one = rows.get("U02776", {})
    if (one.get("TOA"), one.get("Total People"), one.get("Meeting Room")) != ("Jun 26 2024  4:45PM", "1", "492") or "June 26, 2024" not in card or "Group of 1, arrived 4:45 PM, OEOB 492" not in card:
        wrong.append("the card gives another visit than the published row")
print("count: PASS" if not wrong else "count: FAIL " + "; ".join(wrong))
sys.exit(bool(wrong))

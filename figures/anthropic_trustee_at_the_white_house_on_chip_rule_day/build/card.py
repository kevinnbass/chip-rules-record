"""What the card and the page say, made from tables/visits.tsv and the cut."""
from datetime import date, datetime
import json

from words import need, rows

ART, TABLES = "day_art", ("visits",)
RED = "2023-10-17"


def long(d):
    return f"{d:%B} {d.day}, {d.year}"


def facts(tables):
    """Every number and date of the card and the page."""
    r = rows(tables["visits"])
    need(all(x["visitor"] == "MATHENY, JASON G" and x["total_people"] == "1" for x in r), "another visitor, or a larger group")
    mine = [x for x in r if x["visitee"] == "Chhabra, Tarun"]
    days = sorted({x["day"] for x in mine})
    arrived = {d: any(x["arrived_as_printed"] for x in mine if x["day"] == d) for d in days}
    [one] = [x for x in mine if x["day"] == RED]
    came, made = datetime.strptime(" ".join(one["arrived_as_printed"].split()), "%b %d %Y %I:%M%p"), datetime.strptime(one["booking_made"], "%m/%d/%Y %H:%M")
    need(came.date() == date.fromisoformat(RED), "the arrival is on another day")
    [other] = [x for x in r if x["visitee"] != "Chhabra, Tarun"]
    return dict(rows=r, mine=mine, days=days, arrived=arrived, one=one, came=came, made=made, other=other)


def card(tables, pictures):
    f, cut = facts(tables), json.loads(pictures["CUT.json"])
    first, last = (date.fromisoformat(f["days"][i]) for i in (0, -1))
    need("released a package of rules" == cut["marked_words"] and "Today" in cut["words"], "another cut")
    return dict(
        title="An Anthropic trustee at the White House, the day the chip rules came out", day=long(f["came"]),
        page=dict(name="The Commerce Department", cut=dict(file="CUT.png", marks=cut["marks"], words=cut["words"], marked=cut["marked_words"])),
        log=dict(name="The White House visitor log", time=f"{f['came']:%I:%M %p}".lstrip("0"), who="Jason Matheny, Anthropic trustee, arrives alone", said="to see Tarun Chhabra, who led export controls at the White House", small=f"Group of {f['one']['total_people']}, {f['one']['room']}."),
        strip=dict(name=f"Matheny to see Chhabra, by the log: {len(f['days'])} days", days=[[d, f["arrived"][d]] for d in f["days"]], red=RED,
                   labels=[[f["days"][0], f"{first:%B %Y}"], [RED, f"{f['came']:%B} {f['came'].day}"], [f["days"][-1], f"{last:%B %Y}"]], note="Hollow: booked, with no arrival time in the log."),
        foot=[f"Matheny was also the chief executive of RAND. The visit was booked on {f['made']:%B} {f['made'].day}. The log gives no subject.", "Trustee of Anthropic’s Long-Term Benefit Trust from its start in 2023 to December 2023."])


def alt(c):
    s = c["strip"]
    return "\n".join([c["title"], c["day"], f"{c['page']['name']}: a cut from its press release, with these words marked: “{c['page']['cut']['marked']}”. The cut reads: {c['page']['cut']['words']}",
                      f"{c['log']['name']}: {c['log']['time']}. {c['log']['who']} {c['log']['said']}. {c['log']['small']}", f"{s['name']}, one dot a day from {s['labels'][0][1]} to {s['labels'][-1][1]}, {s['labels'][1][1]} in red. {s['note']}", *c["foot"]]) + "\n"


def page(tables, pictures):
    f, c, cut = facts(tables), card(tables, pictures), json.loads(pictures["CUT.json"])
    n, came = len(f["days"]), sum(f["arrived"].values())
    none = [long(date.fromisoformat(d)) for d in f["days"] if not f["arrived"][d]]
    need(n == 12 and came == 10 and none == ["January 18, 2024", "January 19, 2024"], "the page's sentences are about 12 days, 10 with an arrival")
    lines = "\n".join(f"| {long(date.fromisoformat(x['day']))} | {x['visitee'].split(',')[0]} | {x['booked_for']} | {' '.join(x['arrived_as_printed'].split()) or 'none'} | {x['room']} | {x['booking_made']} |" for x in f["rows"])
    readme = f"""# An Anthropic trustee was at the White House the day the new chip rules came out

![{c['day']}: a cut from the Commerce Department's release of a package of rules, beside {c['log']['time']}, when Jason Matheny arrives to see Tarun Chhabra by the White House visitor log, and a line with one dot for each of their {n} days in the log](CARD.png)

On {c['day']} the Commerce Department "released a package of rules designed to update export controls on advanced computing semiconductors". The same day at {c['log']['time']} Jason Matheny arrived to see Tarun Chhabra, by the White House's own visitor log, a group of one.

- **Jason Matheny** was then one of the first trustees of Anthropic's Long-Term Benefit Trust and the chief executive of RAND.
- **Tarun Chhabra** coordinated technology and national security at the National Security Council. The Hoover Institution's profile says that Chhabra "led the development of US policy on export controls".
- **Both came from CSET**, the Center for Security and Emerging Technology at Georgetown. Matheny was its founding director, Chhabra a senior fellow.
- **Chhabra later went to Anthropic.** By June 2025 the press had it, and the testimony to the Senate of December 2, 2025 gives the post as "Head of National Security, Anthropic".

## The visits in the log

| Day | To see | Booked for | Arrival in the log | Room | Booking made |
| --- | --- | --- | --- | --- | --- |
{lines}

Matheny was booked with Chhabra on {n} days from March 2023 to August 2024, each time as a group of one. {came} of the {n} days have an arrival time. The bookings of January 18 and 19, 2024 have none.

- **The table behind the card:** [visits.tsv](tables/visits.tsv), one row a booking, with the address of the monthly file it stands in. The row of October 17, 2023 as the file prints it is in [row_as_published.csv](tables/row_as_published.csv).
- **The sources**, with addresses and hashes: [sources.tsv](sources.tsv).
- **What it does not show:** what the two talked about. The log gives no subject, and Matheny had other reasons to be there. See [LIMITS.md](LIMITS.md).

## Check it

```sh
python3 -IB build/count.py --check
```

It counts the days and the arrivals again from the table, apart from the program that drew the card, and looks whether this page gives the same. The last line is `count: PASS`. To see the row in the White House's own file:

```sh
curl -O {f['one']['file']}
grep {f['one']['uin']} {f['one']['file'].rsplit('/', 1)[1]}
```

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/redraw.py
```

It checks every file against `MANIFEST.sha256`, makes the card and this page again and compares them. The last line is `redraw: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. The rules behind the card are in [REPRODUCE.md](REPRODUCE.md).
"""
    limits = f"""# Limits

- **Matheny had other reasons to be there.** Matheny was the chief executive of RAND and had held a White House post in technology and national security until June 2022.
- **The log gives no subject.** Nothing here says that the two talked about the rules that day, that Matheny helped to write them or that Anthropic sent anybody. The log prints no employer.
- **The visit was booked on {long(f['made'])}**, {(f['came'].date() - f['made'].date()).days} days before.
- **It was one of many.** The log has Matheny with Chhabra on {n} days from March 2023 to August 2024. The log's last month in the release used here is August 2024.
- A booking is not a visit. {came} of the {n} days have an arrival time, October 17 among them. Some days have two bookings, and the table gives both.
- The room, {f['one']['room']}, is in the Eisenhower Executive Office Building, on the White House grounds beside the West Wing.
- "Group of 1" is the log's field Total People. Nobody else is booked with Matheny. It does not say who else sat in the room.
- "Chip rules" are the rules that the Bureau of Industry and Security released on October 17, 2023, an update of those of October 7, 2022. No rule names an author.
- On October 23, 2023 Matheny came to see Ben Buchanan of the White House staff, also as a group of one.
- **Anthropic's page has changed.** On September 16, 2026 it said that Matheny stepped down in December 2023 "to preempt any potential conflicts of interest that might arise with RAND Corporation's policy-related initiatives". By November 12, 2026 it gave only the date. The same change took out the reasons of three other trustees.
- Chhabra's own days at Anthropic are not on record. In August 2026 the press reported a move to an advisory role.
"""
    reproduce = f"""# The rules behind the card

- {c['day']} and {c['log']['time']}: the field TOA (time of arrival) of the row {f['one']['uin']} in the log of October 2023.
- {n} days: the different days in `tables/visits.tsv` on which Matheny is booked with Chhabra. A day with two bookings counts once.
- A full dot is a day with an arrival time in at least one booking, {came} days. A hollow dot is a day with none, {n - came} days. The dots stand on one time line at their true days, and days too close together stand one over the other.
- Booked on {f['made']:%B} {f['made'].day}: the field Appointment Made Date of the same row.
- `page/CUT.png` is a cut from {cut['document']}, {cut['address']}. {cut['how']} The tint marks: "{cut['marked_words']}". The hash of the page and the place of the cut are in `page/CUT.json`.

`build/count.py --check` counts the table with its own rules. `build/redraw.py` makes the card and the page again and compares.
"""
    return {"README.md": readme, "LIMITS.md": limits, "REPRODUCE.md": reproduce}

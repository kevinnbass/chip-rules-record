"""What the card and the page say, made from tables/record.tsv, tables/visits.tsv, tables/read_against_the_sound.tsv and the cuts."""
from datetime import datetime

from page_parts import AGAIN, alt, cut, cuts_told, only, rule, words  # noqa: F401
from words import need, rows

ART, TABLES, COUNT, PARTS = "stack_art", ("record", "visits", "read_against_the_sound"), "count_words", ["build/page_parts.py"]


def facts(tables):
    r = rows(tables["record"])
    essay, form = only(r, what="Buchanan, on the essay"), only(r, where="disclosure form, page 1")["words_or_fields"]
    need(essay["date"] == "2018 to 2020" and essay["words_or_fields"].endswith("which certainly had an impact on me") and form == "I am an outside advisor to Anthropic", "another sentence")
    one, other = (only(rows(tables["visits"]), day=d) for d in ("2024-06-26", "2024-02-09"))
    need(one["visitor"] == "AMODEI, DARIO G" and one["visitee"] == "Buchanan, Benjamin" and one["total_people"] == "1", "another visit, or a larger group")
    came = datetime.strptime(" ".join(one["arrived_as_printed"].split()), "%b %d %Y %I:%M%p")
    need(f"{came:%Y-%m-%d}" == one["day"], "the arrival is on another day")
    return essay, form, one, other, came, rows(tables["read_against_the_sound"])[0]


def card(tables, pictures):
    essay, form, one, _, came, _ = facts(tables)
    return dict(items=[
        words("Dario Amodei’s essay, and the visit", 150, 84, weight="bold"),
        words(essay["date"], 104, 34, weight="bold", color="emphasis"), words("Ben Buchanan reads Amodei’s essay", 116, 40, weight="bold"),
        cut(pictures, "blob", "certainly had an impact on me", 80),
        words("October 7, 2022", 104, 34, weight="bold", color="emphasis"), words("First chip rules. Buchanan is at the White House.", 96, 84),
        words(f"{came:%B} {came.day}, {came.year}", 104, 44, weight="bold", color="emphasis"), words("Dario Amodei to see Ben Buchanan", 236, 44, face="serif", lines=2),
        words(f"Group of {one['total_people']}, arrived {came:%I:%M %p}, {one['room']}. White House visitor log.".replace("arrived 0", "arrived "), 84, 84, color="body"),
        words("July 21, 2026", 104, 34, weight="bold", color="emphasis"), words(f"“{form}”", 116, 36, weight="bold"),
        cut(pictures, "form", "I am an outside advisor to Anthropic", 66),
        words("Ben Buchanan, The Cognitive Revolution, Nov. 21, 2026, and disclosure form, House hearing, July 21, 2026. The log gives no subject.", 72, 0, lines=2, color="body")])


def page(tables, pictures):
    essay, form, one, other, came, sound = facts(tables)
    at = f"{came:%I:%M %p}".lstrip("0")
    readme = f"""# Dario Amodei's essay had "an impact on me", says a White House adviser behind the chip rules. Then Amodei came to visit

![Four dates: 2018 to 2020, Ben Buchanan reads Dario Amodei's essay. October 7, 2022, first chip rules. June 26, 2024, in the largest type, Dario Amodei to see Ben Buchanan. July 21, 2026, I am an outside advisor to Anthropic](CARD.png)

Ben Buchanan served on the National Security Council and as "the first ever White House Special Advisor for AI" under President Biden, by Buchanan's own testimony. The podcast The Cognitive Revolution says that Buchanan and Tantum Collins "were part of the small group that pushed to cut China off from the most advanced AI chips".

| When | What | Where it stands |
| --- | --- | --- |
| 2018 to 2020 | Buchanan reads an essay by Dario Amodei, later the head of Anthropic. "{essay['words_or_fields']}" | The Cognitive Revolution, November 21, 2026, {sound['from']} of the sound |
| October 7, 2022 | The first chip rules of the Biden administration come out. Buchanan "worked in the White House from 2021-2025". | Bureau of Industry and Security, Federalist Society biography |
| February 9, 2024 | Amodei comes with two others to see Tantum Collins, arrival 9:05 AM. | White House visitor log, row {other['uin']} |
| **June 26, 2024** | **Amodei comes to see Buchanan, a group of one, arrival {at}, room {one['room']}.** | White House visitor log, row {one['uin']} |
| July 21, 2026 | Buchanan to the House Intelligence Committee: "{form}" | Disclosure form of the hearing, page 1 |

- **The tables behind the card:** [record.tsv](tables/record.tsv), each passage with its place and its source, [visits.tsv](tables/visits.tsv), the two visits, [rows_as_published.csv](tables/rows_as_published.csv), the same two rows as the White House's files print them, and [read_against_the_sound.tsv](tables/read_against_the_sound.tsv), the sentence on the essay as it is heard.
- **The transcript and the sound.** The show's transcript is made by a machine, and its page says so. The sentence was read against the sound of the episode. The cut on the card is the page as it stands.
- **The sources**, with addresses and hashes: [sources.tsv](sources.tsv).
- **What it does not show:** what the two talked about, or that the visit led to any rule. See [LIMITS.md](LIMITS.md).

To see the row in the White House's own file:

```sh
curl -O {one['file']}
grep {one['uin']} {one['file'].rsplit('/', 1)[1]}
```
{AGAIN}"""
    limits = f"""# Limits

- **The essay was one of three things.** Buchanan names it with Rich Sutton's "The Bitter Lesson" and says that the release of GPT-3 in May 2020 brought the conviction. It "had an impact", in Buchanan's words. It did not decide anything by itself.
- **The chip rules were out before this visit.** Those of October 7, 2022 and of October 17, 2023 are older than June 26, 2024. Nothing here says that the visit led to a rule.
- **The log gives no subject and no employer.** It prints a name, a host, a room, an arrival at {at} and a group of one. It has no badge number for this visit. It does not say who else sat in the room.
- The room, {one['room']}, is in the Eisenhower Executive Office Building, on the White House grounds beside the West Wing.
- **Others came more often.** People from OpenAI and from Microsoft are in the same log, and more often than Anthropic's. Nothing here says that Amodei had more access than anyone.
- **Buchanan was not at Anthropic while in government**, as far as any record here shows. When the work for Anthropic began is not known. The press had it on June 4, 2025. The form goes on: "but I am not representing either entity".
- No chip rule names an author. That Buchanan was part of the small group is the show's word.
- "2018 to 2020" is how Buchanan dates the time in which these readings fell, not the day on which the essay was read.
"""
    reproduce = f"""# The rules behind the card

- "{essay['words_or_fields']}": `tables/record.tsv`, read against the sound at {sound['from']}. A repeated "the" and an "uh" are left out.
- June 26, 2024 and {at}: the field TOA (time of arrival) of the row {one['uin']} in the log of June 2024. "Group of 1" is the field Total People.
- October 7, 2022: the date in the title of the release of October 17, 2023, which updates the rules "Initially Released on October 7, 2022".
{cuts_told(pictures)}
`build/count.py --check` looks the quotations and the row up again with its own rules. `build/redraw.py` makes the card and the page again and compares.
"""
    return {"README.md": readme, "LIMITS.md": limits, "REPRODUCE.md": reproduce}

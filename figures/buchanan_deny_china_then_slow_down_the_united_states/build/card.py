"""What the card and the page say, made from tables/record.tsv, tables/read_against_the_sound.tsv and the cuts."""
from page_parts import AGAIN, alt, cut, cuts_told, only, rule, step, words  # noqa: F401
from words import need, rows

ART, TABLES, COUNT, PARTS = "stack_art", ("record", "read_against_the_sound"), "count_words", ["build/page_parts.py"]


def facts(tables):
    r = rows(tables["record"])
    now, then, form = (only(r, what=w, **more)["words_or_fields"] for w, more in (("Buchanan, on what to do now", {}), ("Buchanan, on the plan before the White House", {}), ("Buchanan, on Anthropic", {"where": "disclosure form, page 1"})))
    for part in ("deny China computing power", "build a lead over them", "go slowly", "from even before we showed up in the White House"):
        need(part in then, "the older plan lacks: " + part)
    need(now == "we need to act quickly to re-establish an even larger lead than we have. And then we've got to slow down the United States to make sure we are spending that lead well." and form == "I am an outside advisor to Anthropic", "another sentence")
    return now, then, form, {x["line"]: x for x in rows(tables["read_against_the_sound"])}


def card(tables, pictures):
    now, _, form, _ = facts(tables)
    first, large, last = now.partition("we've got to slow down the United States")
    return dict(items=[
        words("The plan, in the words of Biden’s AI adviser", 122, 84, weight="bold"),
        words("Then", 104, 44, weight="bold", color="body"),
        step("1", "“deny China computing power”", 158, 56), step("2", "“build a lead over them”", 158, 56), step("3", "“go slowly”", 158, 72),
        cut(pictures, "slowly", "go slowly and appropriately ... even before we showed up in the White House", 90),
        rule(70),
        words("Now", 104, 44, weight="bold", color="emphasis"),
        words("“" + first.strip(), 92, 50, lines=2), words(large.replace("'", "’"), 236, 46, face="serif", color="emphasis", lines=2), words(last.strip() + "”", 92, 84),
        rule(70),
        words(f"“{form}”", 122, 38, weight="bold"),
        cut(pictures, "form", "I am an outside advisor to Anthropic", 64),
        words("Ben Buchanan, The Cognitive Revolution, Nov. 21, 2026. Then: the plan “from even before we showed up in the White House”. Form of the House hearing of July 21, 2026.", 72, 0, lines=3, color="body")])


def page(tables, pictures):
    now, then, form, sound = facts(tables)
    readme = f"""# "We've got to slow down the United States": the plan behind the chip rules, in the words of Biden's AI adviser

![The plan in Ben Buchanan's own words. Then: deny China computing power, build a lead over them, go slowly. Now, in large red type: we've got to slow down the United States. Below, a cut from Buchanan's disclosure form: I am an outside advisor to Anthropic](CARD.png)

Ben Buchanan served on the National Security Council and as "the first ever White House Special Advisor for AI" under President Biden, by Buchanan's own testimony. On November 21, 2026 the podcast The Cognitive Revolution published a talk with Buchanan and Tantum Collins, who also worked there. The show says that the two "were part of the small group that pushed to cut China off from the most advanced AI chips".

**Then**, on the plan "from even before we showed up in the White House" ({sound['then']['from']} of the sound):

> {then}

**Now**, on what to do today ({sound['now']['from']} of the sound):

> {now}

**Today Buchanan advises Anthropic.** On the disclosure form for the House hearing of July 21, 2026 Buchanan wrote: "{form}". The testimony of that day says "an outside advisor to AI and cybersecurity companies, such as Anthropic".

- **The tables behind the card:** [record.tsv](tables/record.tsv), each passage with its place and its source, and [read_against_the_sound.tsv](tables/read_against_the_sound.tsv), the same lines as they are heard.
- **The transcript and the sound.** The show's transcript is made by a machine, and its page says so. Both passages were read against the sound of the episode. One word is missing in the transcript: Buchanan says "with the arms race dynamics pushed aside", and "race" is not there. The cut on the card is the page as it stands.
- **The sources**, with addresses and hashes: [sources.tsv](sources.tsv).
- **What it does not show:** that a chip rule says any of this. See [LIMITS.md](LIMITS.md).
{AGAIN}"""
    limits = """# Limits

- **Buchanan wants America ahead of China.** Buchanan and Collins call themselves China hawks, want a larger lead over China and say that the lead is there to be spent on safety. By the show's own summary Collins calls the hard line on China and the slowdown "inextricably linked".
- **Two times, two wordings.** The older plan said "go slowly and appropriately". The words "slow down the United States" are of November 2026. Nothing here says that the White House had that sentence as its policy.
- **The three steps are parts of one passage.** Between the second and the third Buchanan says "the phrase we used to use is spend that lead on safety". The whole passage is on the page.
- No chip rule names an author, and no rule says that the lead is for going slowly. That Buchanan was part of the small group is the show's word.
- **Buchanan was not at Anthropic while in government**, as far as any record here shows. When the work for Anthropic began is not known. The press had it on June 4, 2025. The form goes on: "but I am not representing either entity".
- The times are those of the sound file named in the sources. With other advertisements in the file they move.
"""
    reproduce = f"""# The rules behind the card

- Every quotation on the card stands word for word in `tables/record.tsv`. Repeated words and "um" are left out there, and `tables/read_against_the_sound.tsv` says which.
- The three steps are taken from the passage at {sound['then']['from']}, in its order. The sentence under "Now" is whole.
{cuts_told(pictures)}
`build/count.py --check` looks the quotations up again with its own rules. `build/redraw.py` makes the card and the page again and compares.
"""
    return {"README.md": readme, "LIMITS.md": limits, "REPRODUCE.md": reproduce}

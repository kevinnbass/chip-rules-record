"""What the card and the page say, made from tables/record.tsv, tables/roll_call_382.tsv, tables/read_against_the_sound.tsv and the cuts."""
from collections import Counter

from page_parts import AGAIN, alt, cut, cuts_told, only, rule, words  # noqa: F401
from words import need, rows

ART, TABLES, COUNT, PARTS = "stack_art", ("record", "roll_call_382", "read_against_the_sound"), "count_words", ["build/page_parts.py"]


def facts(tables):
    r = rows(tables["record"])
    told, now = only(r, date="2026-07-21")["words_or_fields"], only(r, date="2026-11-21")["words_or_fields"]
    need("it is an imperative that the United States lead the world, as it currently does." in told, "another testimony")
    need(now == "we need to act quickly to re-establish an even larger lead than we have. And then we've got to slow down the United States to make sure we are spending that lead well.", "another sentence")
    votes = Counter(x["vote"] for x in rows(tables["roll_call_382"]))
    need(set(votes) == {"Yea", "Not Voting"}, "a vote of another kind")
    return told, now, votes, rows(tables["read_against_the_sound"])[0]


def card(tables, pictures):
    _, _, votes, _ = facts(tables)
    return dict(items=[
        words("What Ben Buchanan told Congress, and a podcast", 112, 90, weight="bold"),
        words("To Congress, July 21, 2026", 92, 40, weight="bold", color="body"), words("“it is an imperative that the United States lead the world”", 150, 44, face="serif", lines=2),
        cut(pictures, "imperative", "it is an imperative that the United States lead the world", 90),
        words("To a podcast, Nov. 21, 2026", 92, 40, weight="bold", color="body"), words("“we’ve got to slow down the United States”", 150, 44, face="serif", color="emphasis", lines=2),
        cut(pictures, "slow", "we've got to slow down the United States", 90),
        rule(76),
        words(f"{votes['Yea']} to {votes['Nay']}", 400, 50, face="serif"),
        words("the House on chip controls, Dec. 21, 2026", 104, 70),
        words("Buchanan’s written testimony. The Cognitive Revolution, the show’s own transcript. Clerk of the House, roll call 382.", 72, 0, lines=2, color="body")])


def page(tables, pictures):
    told, now, votes, sound = facts(tables)
    readme = f"""# What Ben Buchanan told Congress about the lead over China, and what comes next: "slow down the United States"

![Ben Buchanan to Congress, July 21, 2026: it is an imperative that the United States lead the world. To a podcast, November 21, 2026, in red: we've got to slow down the United States. Below, very large: {votes['Yea']} to {votes['Nay']}, the House on chip controls, December 21, 2026](CARD.png)

Ben Buchanan served on the National Security Council and as "the first ever White House Special Advisor for AI" under President Biden, by Buchanan's own testimony, and now is "an outside advisor to AI and cybersecurity companies, such as Anthropic".

**To the House Intelligence Committee**, written testimony of July 21, 2026, page 2:

> {told}

**To the podcast The Cognitive Revolution**, November 21, 2026 ({sound['from']} of the sound):

> {now}

**The House on December 21, 2026**, S. 6088, the Export Controls Modernization Act of 2026. Its title says that it is to "require a license for the export, reexport, or in-country transfer of certain integrated circuits":

| Vote | Members |
| --- | ---: |
| Yea | {votes['Yea']} |
| Nay | {votes['Nay']} |
| Not voting | {votes['Not Voting']} |

- **The tables behind the card:** [record.tsv](tables/record.tsv), each passage with its place and its source, [roll_call_382.tsv](tables/roll_call_382.tsv), every member with the vote, and [read_against_the_sound.tsv](tables/read_against_the_sound.tsv), the sentence as it is heard.
- **The transcript and the sound.** The show's transcript is made by a machine, and its page says so. The sentence was read against the sound of the episode. The cut on the card is the page as it stands.
- **The sources**, with addresses and hashes: [sources.tsv](sources.tsv).
- **What it does not show:** what any member of Congress knew or thought. See [LIMITS.md](LIMITS.md).
{AGAIN}"""
    limits = f"""# Limits

- **The two sentences do not contradict each other.** Buchanan wants the United States ahead of China and says that the lead should then be spent on safety. By the show's own summary Tantum Collins, Buchanan's co-author, calls the hard line on China and the slowdown "inextricably linked".
- **Only the written testimony was read.** Its three pages do not advise to slow down. What Buchanan said aloud at the hearing was not checked. So nothing here says that Congress was never told.
- The hearing was that of the Intelligence Committee. The vote five months later was that of the whole House, on a bill that has nothing about slowing down.
- **The vote:** {votes['Yea']} yeas and no nays, and {votes['Not Voting']} members did not vote. A bill is not law until it is signed.
- Nothing here says why a member voted yes, or that Buchanan had a part in the bill.
- **Buchanan was not at Anthropic while in government**, as far as any record here shows. When the work for Anthropic began is not known. The press had it on June 4, 2025.
"""
    reproduce = f"""# The rules behind the card

- {votes['Yea']} to {votes['Nay']}: the members with Yea and with Nay in `tables/roll_call_382.tsv`, taken from the file of the Clerk of the House, one row a member.
- Both quotations stand word for word in `tables/record.tsv`. The sentence of the podcast is whole there and in the cut, repeated words and "um" are left out in the table.
{cuts_told(pictures)}
`build/count.py --check` counts the votes and looks the quotations up again with its own rules. `build/redraw.py` makes the card and the page again and compares.
"""
    return {"README.md": readme, "LIMITS.md": limits, "REPRODUCE.md": reproduce}

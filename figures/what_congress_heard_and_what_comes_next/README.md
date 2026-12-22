# What Ben Buchanan told Congress about the lead over China, and what comes next: "slow down the United States"

![Ben Buchanan to Congress, July 21, 2026: it is an imperative that the United States lead the world. To a podcast, November 21, 2026, in red: we've got to slow down the United States. Below, very large: 331 to 0, the House on chip controls, December 21, 2026](CARD.png)

Ben Buchanan served on the National Security Council and as "the first ever White House Special Advisor for AI" under President Biden, by Buchanan's own testimony, and now is "an outside advisor to AI and cybersecurity companies, such as Anthropic".

**To the House Intelligence Committee**, written testimony of July 21, 2026, page 2:

> In my view, it is an imperative that the United States lead the world, as it currently does. We must continue to take actions, such as denying advanced chips and chipmaking equipment to China, that ensure this lead endures.

**To the podcast The Cognitive Revolution**, November 21, 2026 (57:01 of the sound):

> we need to act quickly to re-establish an even larger lead than we have. And then we've got to slow down the United States to make sure we are spending that lead well.

**The House on December 21, 2026**, S. 6088, the Export Controls Modernization Act of 2026. Its title says that it is to "require a license for the export, reexport, or in-country transfer of certain integrated circuits":

| Vote | Members |
| --- | ---: |
| Yea | 331 |
| Nay | 0 |
| Not voting | 101 |

- **The tables behind the card:** [record.tsv](tables/record.tsv), each passage with its place and its source, [roll_call_382.tsv](tables/roll_call_382.tsv), every member with the vote, and [read_against_the_sound.tsv](tables/read_against_the_sound.tsv), the sentence as it is heard.
- **The transcript and the sound.** The show's transcript is made by a machine, and its page says so. The sentence was read against the sound of the episode. The cut on the card is the page as it stands.
- **The sources**, with addresses and hashes: [sources.tsv](sources.tsv).
- **What it does not show:** what any member of Congress knew or thought. See [LIMITS.md](LIMITS.md).

## Check it

```sh
python3 -IB build/count.py --check
```

It looks for every quotation of the card in the tables and in the cuts and counts the numbers again, apart from the program that drew the card. The last line is `count: PASS`. It needs nothing but Python.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/redraw.py
```

It checks every file against `MANIFEST.sha256`, makes the card and this page again and compares them. The last line is `redraw: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. The rules behind the card are in [REPRODUCE.md](REPRODUCE.md).

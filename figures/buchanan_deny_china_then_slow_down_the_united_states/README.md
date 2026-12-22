# "We've got to slow down the United States": the plan behind the chip rules, in the words of Biden's AI adviser

![The plan in Ben Buchanan's own words. Then: deny China computing power, build a lead over them, go slowly. Now, in large red type: we've got to slow down the United States. Below, a cut from Buchanan's disclosure form: I am an outside advisor to Anthropic](CARD.png)

Ben Buchanan served on the National Security Council and as "the first ever White House Special Advisor for AI" under President Biden, by Buchanan's own testimony. On November 21, 2026 the podcast The Cognitive Revolution published a talk with Buchanan and Tantum Collins, who also worked there. The show says that the two "were part of the small group that pushed to cut China off from the most advanced AI chips".

**Then**, on the plan "from even before we showed up in the White House" (30:26 of the sound):

> we can deny China computing power, build a lead over them without being unduly accelerationist ourselves. And then the phrase we used to use is spend that lead on safety with a big lead, with the arms race dynamics pushed aside, go slowly and appropriately through the hurdles in the period that we find ourselves in right now. And that was the theory of the case for better or for worse from even before we showed up in the White House.

**Now**, on what to do today (57:01 of the sound):

> we need to act quickly to re-establish an even larger lead than we have. And then we've got to slow down the United States to make sure we are spending that lead well.

**Today Buchanan advises Anthropic.** On the disclosure form for the House hearing of July 21, 2026 Buchanan wrote: "I am an outside advisor to Anthropic". The testimony of that day says "an outside advisor to AI and cybersecurity companies, such as Anthropic".

- **The tables behind the card:** [record.tsv](tables/record.tsv), each passage with its place and its source, and [read_against_the_sound.tsv](tables/read_against_the_sound.tsv), the same lines as they are heard.
- **The transcript and the sound.** The show's transcript is made by a machine, and its page says so. Both passages were read against the sound of the episode. One word is missing in the transcript: Buchanan says "with the arms race dynamics pushed aside", and "race" is not there. The cut on the card is the page as it stands.
- **The sources**, with addresses and hashes: [sources.tsv](sources.tsv).
- **What it does not show:** that a chip rule says any of this. See [LIMITS.md](LIMITS.md).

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

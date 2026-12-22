# Dario Amodei's essay had "an impact on me", says a White House adviser behind the chip rules. Then Amodei came to visit

![Four dates: 2018 to 2020, Ben Buchanan reads Dario Amodei's essay. October 7, 2022, first chip rules. June 26, 2024, in the largest type, Dario Amodei to see Ben Buchanan. July 21, 2026, I am an outside advisor to Anthropic](CARD.png)

Ben Buchanan served on the National Security Council and as "the first ever White House Special Advisor for AI" under President Biden, by Buchanan's own testimony. The podcast The Cognitive Revolution says that Buchanan and Tantum Collins "were part of the small group that pushed to cut China off from the most advanced AI chips".

| When | What | Where it stands |
| --- | --- | --- |
| 2018 to 2020 | Buchanan reads an essay by Dario Amodei, later the head of Anthropic. "I read the Dario essay, The Big Blob of Compute, which certainly had an impact on me" | The Cognitive Revolution, November 21, 2026, 7:04 of the sound |
| October 7, 2022 | The first chip rules of the Biden administration come out. Buchanan "worked in the White House from 2021-2025". | Bureau of Industry and Security, Federalist Society biography |
| February 9, 2024 | Amodei comes with two others to see Tantum Collins, arrival 9:05 AM. | White House visitor log, row U20120 |
| **June 26, 2024** | **Amodei comes to see Buchanan, a group of one, arrival 4:45 PM, room OEOB 492.** | White House visitor log, row U02776 |
| July 21, 2026 | Buchanan to the House Intelligence Committee: "I am an outside advisor to Anthropic" | Disclosure form of the hearing, page 1 |

- **The tables behind the card:** [record.tsv](tables/record.tsv), each passage with its place and its source, [visits.tsv](tables/visits.tsv), the two visits, [rows_as_published.csv](tables/rows_as_published.csv), the same two rows as the White House's files print them, and [read_against_the_sound.tsv](tables/read_against_the_sound.tsv), the sentence on the essay as it is heard.
- **The transcript and the sound.** The show's transcript is made by a machine, and its page says so. The sentence was read against the sound of the episode. The cut on the card is the page as it stands.
- **The sources**, with addresses and hashes: [sources.tsv](sources.tsv).
- **What it does not show:** what the two talked about, or that the visit led to any rule. See [LIMITS.md](LIMITS.md).

To see the row in the White House's own file:

```sh
curl -O https://bidenwhitehouse.archives.gov/wp-content/uploads/2024/10/2024.06_WAVES-Access-Records.csv
grep U02776 2024.06_WAVES-Access-Records.csv
```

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

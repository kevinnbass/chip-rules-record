# One bill, both halves: no new AI data centers in America, and no chips for AI data centers or large-scale AI in any country without comparable laws

![One bill, two halves, one above the other, each with a cut from the printed page. Section 3, page 8: no new AI data centers in America until laws require government approval of AI before release, and more. Section 4, pages 12 and 13: no chips for AI data centers or large-scale AI in any country without laws like that. Below them Senator Sanders: the bill "would slow down the development of AI"](CARD.png)

**A second card, with what is being built today:**

![Private data center construction in America, yearly pace, each month from January 2014 to October 2026, $105 billion in October 2026, over the two passages of the bill](CARD__v3.png)

The older one stands beside it: [CARD__v2.png](CARD__v2.png). The bars and the passages are the same. The title and the small print now name the year of the bill.

[That card in words](ALT_V3.txt) · [the 154 months behind the bars](build/card_v2/series.tsv), out of [the Census Bureau's own file](https://www.census.gov/construction/c30/xlsx/privsatime.xlsx) of December 1, 2026. The bars are all private data centers, the bill would stop the ones for AI, and the Census doesn't count those apart. It is a yearly pace, seasonally adjusted, October is preliminary, and the servers are [not in it](https://www.census.gov/construction/c30/definitions.html). To check and to draw it again: `python3 -IB build/card_v2/from_census.py && python3 -IB build/card_v2/draw_card_v3.py new` (the older card: `draw_card.py`)

The Artificial Intelligence Data Center Moratorium Act is 13 pages long. Section 3 stops the building of AI data centers in the United States. Section 4 stops the export of chips for AI data centers and large-scale AI to every country that does not have laws like the ones section 3 asks for. Senator Bernie Sanders introduced it on March 25, 2026 (S. 4214), Representative Alexandria Ocasio-Cortez on June 24, 2026 (H.R. 9442), with the same text. 22 members of Congress have their names on it. By December 22, 2026 it had not had a vote.

| | Where | The words |
| --- | --- | --- |
| **Here** | section 3(b), page 8 | "the construction or upgrading of new or existing artificial intelligence data centers may not commence or proceed until" [...] "the Federal Government shall review and approve artificial intelligence products before those products are released" |
| **Everybody else** | section 4(b), pages 12 and 13 | "the Secretary of Commerce shall prohibit the export, reexport, or in-country transfer of computing infrastructure hardware for an end-use described in subsection (c)" [...] "to or in any country that does not have in effect statutes or regulations that are comparable to the laws described in section 3(b)(1)" |

The printed bill: [S. 4214](https://www.govinfo.gov/content/pkg/BILLS-119s4214is/pdf/BILLS-119s4214is.pdf), [H.R. 9442](https://www.govinfo.gov/content/pkg/BILLS-119hr9442ih/pdf/BILLS-119hr9442ih.pdf). The page and line numbers are the same in both.

- **The tables:** [the two halves](tables/halves.tsv), [the 22 names](tables/names.tsv), [what has to be law before building may go on](tables/conditions.tsv), [others with both halves](tables/others_with_both.tsv), [every quotation with its place](tables/words.tsv).
- **The sources**, with addresses and hashes: [sources.tsv](sources.tsv).
- **What it does not show:** that chip controls lead to a stop in America, or that everybody who votes for chip controls wants one. See [LIMITS.md](LIMITS.md).

## What the chip half is for

Senator Sanders's own [release](https://www.sanders.senate.gov/press-releases/news-sanders-ocasio-cortez-announce-ai-data-center-moratorium-act/) of March 25, 2026 says it:

> Additionally, this bill will stop a global race to see which country is the first to eliminate hundreds of millions of jobs, or the first to build an AI that destroys the planet. It accomplishes this by banning U.S. exports of AI computing infrastructure to countries that do not have safeguards in place to guarantee AI is safe and effective, workers are protected and AI does not harm the environment.

And of the whole bill:

> The legislation would slow down the development of AI to give democracy a chance to catch up.

Representative Ocasio-Cortez's [release](https://ocasio-cortez.house.gov/media/press-releases/ocasio-cortez-introduces-house-version-ai-data-center-moratorium-act) of June 24, 2026:

> The legislation also bans U.S. exports of AI computing infrastructure to countries that lack equivalent safety and environmental laws

The chip bill that the House passed on December 21, 2026, [S. 6088](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm), names the opposite aim. It asks the government for an "American Artificial Intelligence Victory Strategy" with "a whole-of-government framework to win the artificial intelligence race".

## What has to be law before building may go on

Section 3 keeps the stop in place until one or more laws are passed that do all of this:

- 3(b)(1)(A): "the Federal Government shall review and approve artificial intelligence products before those products are released"
- 3(b)(1)(B): "the economic gains of artificial intelligence and robotics will benefit workers, not just the wealthy owners of Big Tech companies"
- 3(b)(1)(C): a new data center "does not increase utility or electricity bills of consumers", "does not exacerbate the threat of climate change or harm the environment", "communities that would be affected by the artificial intelligence data center are empowered to approve or reject the construction or upgrading", "no government subsidy is provided" for it, and it "creates union jobs with strong labor standards"
- 3(b)(2): and one of these laws "expressly terminates the moratorium"

A country gets the chips when it has laws "comparable" to those under 3(b)(1). The chips are "semiconductors, integrated circuits, and products containing integrated circuits, including computers, networking equipment, and data storage systems", when they are for use "in an artificial intelligence data center" or "otherwise in the training or deployment of artificial intelligence models at scale".

## The 22 names

21 House Democrats and Senator Sanders. On December 21, 2026 the House passed S. 6088, the Export Controls Modernization Act, 331 to 0. 12 of the 21 voted for it and 9 did not vote.

| Member | State | Since | Vote on chip controls, December 21 |
| --- | --- | --- | --- |
| Bernie Sanders | VT | March 25, 2026 | not a House member |
| Alexandria Ocasio-Cortez | NY | June 24, 2026 | yes |
| James McGovern | MA | June 24, 2026 | yes |
| Rashida Tlaib | MI | June 24, 2026 | did not vote |
| Bonnie Watson Coleman | NJ | June 24, 2026 | did not vote |
| Adelita Grijalva | AZ | June 24, 2026 | yes |
| Terri Sewell | AL | June 24, 2026 | did not vote |
| Jesús García | IL | June 24, 2026 | yes |
| Daniel Goldman | NY | June 24, 2026 | did not vote |
| Steve Cohen | TN | June 24, 2026 | did not vote |
| André Carson | IN | June 24, 2026 | yes |
| LaMonica McIver | NJ | June 29, 2026 | yes |
| Maxine Waters | CA | July 13, 2026 | did not vote |
| Mark DeSaulnier | CA | July 21, 2026 | did not vote |
| Shomari Figures | AL | July 22, 2026 | yes |
| Kweisi Mfume | MD | August 27, 2026 | did not vote |
| Chellie Pingree | ME | September 14, 2026 | yes |
| Summer Lee | PA | September 15, 2026 | yes |
| Greg Casar | TX | September 17, 2026 | yes |
| Analilia Mejia | NJ | September 21, 2026 | yes |
| Maxwell Frost | FL | October 5, 2026 | yes |
| Jared Huffman | CA | October 15, 2026 | did not vote |

3 of them are also on a bill on chips for China: James McGovern (RESTRICT Act, H.R. 6879), Steve Cohen (Chip Security Act, H.R. 3447), André Carson (Chip Security Act, H.R. 3447; No Advanced Chips for the CCP Act, H.R. 5022).

## Others with both halves

These members back chip controls on China and, in their own words or in a bill of their own, some stop at home. They do not all mean the same stop, so the last column says which.

| Member | On chips | At home | What the half at home is |
| --- | --- | --- | --- |
| Elissa Slotkin (D, MI) | ["any additional AI chips to China"](https://x.com/ElissaSlotkin/status/2130452615414550706) | ["developing new frontier AI models"](https://x.com/ElissaSlotkin/status/2130452615414550706) | a pause of new models, and of new data centers until states have a framework, all in one post |
| Elizabeth Warren (D, MA) | ["Stop advanced chips going to China"](https://x.com/SenWarren/status/2135156403606040930) | ["A ban on self-improving models"](https://x.com/SenWarren/status/2135156403606040930) | a ban on one kind of AI, no general pause, both in one post |
| Josh Hawley (R, MO) | ["I'm introducing legislation to institute the strongest chip ban proposed yet"](https://x.com/HawleyMO/status/2132504703787262291) | ["may not commence or proceed during the 1-year period"](https://www.govinfo.gov/content/pkg/BILLS-119s5889is/html/BILLS-119s5889is.htm) | one year without new AI data centers unless conditions on bills, disclosure and local hearings are met |
| Ro Khanna (D, CA) | ["I support the MATCH Act, the Chip Security Act"](https://x.com/RepRoKhanna/status/2128607400617795928) | ["We need to pause new AI model development"](https://x.com/RoKhanna/status/2134222401454166080) | a pause of new models |
| George Whitesides (D, CA) | [cosponsor of the Chip Security Act, H.R. 3447, and the MATCH Act, H.R. 8170](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/hr/BILLSTATUS-119hr3447.xml) | ["my call for a voluntary 30-day pause"](https://x.com/Rep_Whitesides/status/2124934800985489821) | a voluntary pause of 30 days |

Senator Slotkin's post of December 8, 2026 has all of it in one sentence:

> To me, that starts with three big pauses: 1) developing new frontier AI models 2) new data centers until states have their own development framework 3) any additional AI chips to China

Seven members who back a chip-export bill and are on record for a pause of new data centers stand on [a page of their own](https://github.com/kevinnbass/congress-nvidia-posts-anthropic-gifts/tree/main/figures/HK4-chip-export-bill-and-a-data-center-pause-7). The step from chip controls to a brake on American AI is on [the page on the trap](../the_trap_chip_controls_then_the_brakes/).

## Check it

```sh
python3 -IB build/count.py --check
```

It counts the names, the votes and the bills again from the tables and looks for every quotation of this page. The last line is `count: PASS`. It needs nothing but Python.

## Who read it

Claude, an AI model, read the bill, the two releases and every post quoted here, and chose the rows of the table of others. The names, dates and votes were counted by a program from the official files.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. The three cuts in `page/` are rendered from the printed bill S. 4214, https://www.govinfo.gov/content/pkg/BILLS-119s4214is/pdf/BILLS-119s4214is.pdf , at 864 dots an inch, with blank paper around them, nothing set anew: page 8, lines 5 to 7, page 12, line 25, and page 13, lines 3 to 5. The passage of section 4 runs over the end of page 12, so it stands in two pieces, without the words on the chips between them, "of computing infrastructure hardware for an end-use described in subsection (c)". The line numbers of the print are left off. The colour under the words is ours. The hash of the bill and the place of each cut are in the `.json` file beside it. The words over the cuts come from `tables/halves.tsv`.

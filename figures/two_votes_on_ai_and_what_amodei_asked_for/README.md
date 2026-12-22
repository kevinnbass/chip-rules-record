# Two votes on AI, 99 to 1 in the Senate and 331 to 0 in the House, and what Dario Amodei had written about both

![Two very large numbers. 99 to 1, the Senate strikes the pause on state AI laws, July 1, 2025. 331 to 0, the House passes the chip bill, December 21, 2026. Below them a cut from Dario Amodei's essay of November 2026: "We can get the best of both worlds by combining carefully designed domestic regulation of AI with strong export controls"](CARD.png)

In July 2025 the Senate took a ten-year pause on state AI laws out of the budget bill. In December 2026 the House passed the Export Controls Modernization Act. Dario Amodei, who runs Anthropic, had fought the pause in public and had asked Congress for three of the acts that are now in the chip bill. 431 votes were cast in the two, and one of them was a no. The essay puts both subjects into one sentence: "We can get the best of both worlds by combining carefully designed domestic regulation of AI with strong export controls".

| | The vote | What it did | What Amodei wrote |
| --- | --- | --- | --- |
| **Senate** | July 1, 2025, [99 to 1](https://www.senate.gov/legislative/LIS/roll_call_votes/vote1191/vote_119_1_00363.htm) | It struck a "Temporary Pause", so states may go on enforcing their AI laws | "Preemption was attempted in 2025 to try to prevent state regulation of AI without instituting any federal legislation (something I publicly fought against)." ([essay](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)) |
| **House** | December 21, 2026, [331 to 0](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s6088.xml) | It passed S. 6088, which the Senate had passed the day before without a roll call | "I urge Congress to pass the bipartisan MATCH, AI OVERWATCH, and Chip Security acts" ([the same essay](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)) |

- **The tables:** [both votes by party](tables/votes.tsv), [the essay beside the bill](tables/essay_beside_the_bill.tsv), [the three acts and where they stand](tables/three_acts.tsv), [every quotation with its place](tables/words.tsv).
- **The sources**, with addresses and hashes: [sources.tsv](sources.tsv).
- **What it does not show:** that Anthropic brought about either vote. See [LIMITS.md](LIMITS.md).

## One paragraph of the essay, beside the bill

"We Must Pace the Frontier, Part 2", November 2026, on China:

> We can get the best of both worlds by combining carefully designed domestic regulation of AI with strong export controls blocking the shipment of chips and semiconductor equipment to China, blocks on remote access to datacenters by China, and strong security to protect model weights and algorithmic secrets and crack down on distillation

And in the same paragraph:

> Export controls and improved security will increase the lead of the US and its democratic allies, giving us a larger "buffer" that we can partially spend on building more slowly and carefully, and strengthening our hand in negotiations on reducing risks. I urge Congress to pass the bipartisan MATCH, AI OVERWATCH, and Chip Security acts as part of the National Defense Authorization Act, which would strengthen chip and semiconductor equipment controls.

| The essay asks for | Section of S. 6088 | What the bill does |
| --- | --- | --- |
| "strong export controls blocking the shipment of chips" | 2 | the strongest chips are denied to China, the others need a license |
| "and semiconductor equipment to China" | 3 | reviews every year and controls together with the allies |
| "blocks on remote access to datacenters by China" | 2 | a license for remote access above a size that Commerce sets, and no block |
| "crack down on distillation" | 6 | an assessment by the president, a list of the firms, and power to put sanctions on them |
| "I urge Congress to pass the bipartisan MATCH, AI OVERWATCH, and Chip Security acts" | 2, 3, 4 | each of them in a rewritten form |
| "strong security to protect model weights and algorithmic secrets" | none | no rule for the security of the AI labs themselves was found in the bill |

## The three acts are in the bill

Representative Brian Mast, the chairman of the House Foreign Affairs Committee, moved the bill on December 21, 2026 ([Congressional Record, page H8129](https://www.govinfo.gov/content/pkg/CREC-2026-12-21/pdf/CREC-2026-12-21.pdf)):

> This package includes the AI OVERWATCH Act, the Chip Security Act, the MATCH Act, the Remote Access Security Act, the BLADE Act

Representative Gregory Meeks of the same committee went through it by section (page H8130): "Section 2 is the AI Overwatch Act", "Section 3 is the MATCH Act", "Section 4 is the Chip Security Act".

The wording says the same. Each act was cut into runs of eight words, and each run was looked for in every section of S. 6088:

| Act | Section | House bill | Senate bill | Highest share in any other section |
| --- | --- | --- | --- | --- |
| AI OVERWATCH Act | 2 | 26% of H.R. 6875 | 30% of S. 4456 | 3% |
| MATCH Act | 3 | 14% of H.R. 8170 | 21% of S. 4281 | 3% |
| Chip Security Act | 4 | 33% of H.R. 3447 | 33% of S. 1705 | 3% |

So the acts are in the bill in a rewritten form.

## What the Senate took out

The struck text said that no state or city that takes the new broadband money

> may enforce, during the 10-year period beginning on the date of enactment of this subsection, any law or regulation of that eligible entity or a political subdivision thereof limiting, restricting, or otherwise regulating artificial intelligence models

Amodei on it, in a [post of December 6, 2026](https://x.com/DarioAmodei/status/2129813875638100084):

> There were several attempts at preemption, all of which we spent a lot of resources to fight.

And in a [statement of October 21, 2025](https://www.anthropic.com/news/statement-dario-amodei-american-ai-leadership): "That specific provision was voted down by Republicans and Democrats in a 99-1 vote in the Senate."

## The votes by party

| Vote | Party | Yes | No | Did not vote |
| --- | --- | --- | --- | --- |
| Senate | Republicans | 52 | 1 | 0 |
| Senate | Democrats | 45 | 0 | 0 |
| Senate | independents | 2 | 0 | 0 |
| House | Republicans | 166 | 0 | 52 |
| House | Democrats | 165 | 0 | 48 |
| House | independents | 0 | 0 | 1 |

The one no in the Senate was Thom Tillis, a Republican of North Carolina.

## Check it

```sh
python3 -IB build/count.py --check
```

It counts the votes and the acts again from the tables and looks for every quotation of this page. The last line is `count: PASS`. It needs nothing but Python. To measure the wording again, save the seven bill texts of [sources.tsv](sources.tsv) (B1 and C1 to C6) in a folder and run `python3 -IB build/compare_wording.py FOLDER`.

## Who read it

Claude, an AI model, read the essay, the post, the statement, the debate and the bill, and set the lines of the essay beside the sections. The votes were counted by a program from the names in the official records.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. `page/CUT.png` is a cut from Dario Amodei, "We Must Pace the Frontier, Part 2", November 2026, https://darioamodei.com/post/we-must-pace-the-frontier-part-2 . It shows whole lines, as an ordinary browser 599 points wide showed the page on December 22, 2026, nothing set anew. The colour under the words is ours. The hash of the page and the place of the cut are in `page/CUT.json`. Both numbers on the card are summed from `tables/votes.tsv`.

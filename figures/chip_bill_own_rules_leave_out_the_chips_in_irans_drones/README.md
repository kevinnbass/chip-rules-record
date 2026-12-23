# The chip bill's own rules leave out the chips in Iran's drones

![The chip bill's own rules leave out the chips in Iran's drones. Cut from the bill, page 5, on what it does not cover: "(D) EXCLUSION.—The term 'covered integrated circuit' does not include— (i) covered integrated circuits or products containing a covered integrated circuit that are not designed or marketed for use in a data center;" Below, the chips in the drones, Nvidia Jetson, in Nvidia's words: "It's the ideal platform for advanced robotics and other autonomous products."](CARD.png)

On December 22, 2026 [The New York Times reported](https://x.com/nytimes/status/2135494206630289786) that Iranian drones used against American forces this year had Nvidia chips in them. They were Jetson Orin and Jetson Thor chips, as [The Independent](https://www.independent.co.uk/news/world/americas/us-politics/nvidia-chips-iran-drone-attack-us-soldiers-b3107344.html) and [The Jerusalem Post](https://www.jpost.com/international/article-919065) quote the report. The same evening Senator Tom Cotton [wrote](https://x.com/SenTomCotton/status/2135531675501072428): "A revolting example of why the Export Controls Modernization Act is so badly needed to protect our best chips from reaching enemy hands."

Page 5 of that bill, S. 6088, leaves out chips "that are not designed or marketed for use in a data center". Cotton is the [sponsor](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s6088.xml) of the bill. Nvidia makes Jetson for robots and other machines.

- **The tables:** [every quotation with its page](tables/quotations.tsv), [the bill part by part](tables/part_by_part.tsv), [words counted in the bill](tables/words_in_the_bill.tsv).
- **The bill:** [the official PDF](bill/S6088_enrolled.pdf), [its text](bill/S6088_enrolled.txt), and [the quoted pages as pictures](pages).
- **The sources:** addresses and hashes in [sources.tsv](sources.tsv).
- **What it does not show:** that the bill allows a sale to Iran, or that the government has said that Jetson falls outside it. See [LIMITS.md](LIMITS.md).

## Where the bill says it

| Page | Part | Words |
| --- | --- | --- |
| [5](pages/S6088_page_05.png) | Section 2, the license for chips | "(D) EXCLUSION.—The term 'covered integrated circuit' does not include— (i) covered integrated circuits or products containing a covered integrated circuit that are not designed or marketed for use in a data center;" |
| [6](pages/S6088_page_06.png) | Section 2, the same for the strongest chips | "(D) EXCLUSION.—The term 'restricted integrated circuit' does not include— (i) restricted integrated circuits or products containing a restricted integrated circuit that are not designed or marketed for use in a data center;" |
| [14](pages/S6088_page_14.png) | Section 4, checking where a chip is, an order to the Commerce Department | "The Under Secretary shall routinely modify the definition of the term "covered integrated circuit product" under subparagraph (A) for the purposes of this section to ensure only integrated circuits, computers, electronic assembly, or components designed or marketed for datacenter use are subject to the requirements of this section." |
| [14](pages/S6088_page_14.png) | Section 4, the exclusion | "(C) EXCLUSION.—The term "covered integrated circuit" does not include— (i) covered integrated circuits or products containing a covered integrated circuit that are not designed or marketed for use in a data center;" |
| [15](pages/S6088_page_15.png) | Section 4, again | "Nothing in this section may be construed to direct the Under Secretary—" ... "to require chip security mechanisms for exports of integrated circuits, computers, electronic assemblies, or components that are not designed or marketed for artificial intelligence datacenter use;" |

Senator Cotton is the sponsor of the whole of S. 6088. Section 4 comes from an earlier bill of Cotton's, the Chip Security Act. In the words of the senator's [press release](https://www.cotton.senate.gov/news/press-releases/cotton-bill-to-tighten-chip-export-controls-passes-senate/), "the Senate unanimously passed the Chip Security Act as part of the Export Controls Modernization Act".

## The chips, in Nvidia's words

> It's the ideal platform for advanced robotics and other autonomous products.

That is from Nvidia's [Jetson FAQ](https://developer.nvidia.com/embedded/faq). The same page has: "What Export Control Classification Number (ECCN) applies to Jetson modules and developer kits? The ECCN is 5A992.C." The bill starts from other classes, those "classified under Export Control Classification Number 3A090 or 4A090 or related Export Control Classification Numbers" (page [4](pages/S6088_page_04.png)), and from chips above certain numbers.

> the NVIDIA Jetson family is purpose-built physical AI hardware for robotics deployment

That is from Nvidia's page on [the Jetson family](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/).

## The whole bill, part by part

Does it reach a Jetson that is sent to Iran?

| Pages | About | Answer |
| --- | --- | --- |
| 1 | The name | No. The name of the law |
| 1 to 6 | A license for chips sent to countries of concern | No. Leaves out chips that are not designed or marketed for use in a data center (pages 5 and 6) |
| 6 to 13 | Machines that make chips | No. Covers the machines, and goods sent to chip factories in countries of concern |
| 13 to 21 | Checking where a chip is after it was sold | No. Leaves out the same chips (page 14) and says it again (page 15) |
| 22 to 27 | Fines, officers, licensing | **Yes.** Holds for every good under the export law |
| 27 to 35 | Copying of AI models | No. Covers models and accounts, not chips |
| 36 | Fentanyl sanctions | No. Another subject |

## What the bill does about every violation

These parts of section 5 hold for all goods under the export law, a Jetson too.

- **Higher civil fines** (page [22](pages/S6088_page_22.png)): "by striking "$300,000" and inserting "$1,200,000"" and "by striking "twice the value of the transaction" and inserting "four times the value of the transaction"".
- **More officers abroad** (page [24](pages/S6088_page_24.png)): "to station not less than 30 export control officers at United States diplomatic or consular posts", for "Managing and conducting end-use checks with persons involved in transactions of items subject to the export controls policies".
- **More time to prosecute** (page [25](pages/S6088_page_25.png)): an indictment is possible "within 10 years after the latest date of the violation".

## What is already the law

**Iran.** President Clinton's [Executive Order 12959](https://www.govinfo.gov/content/pkg/WCPD-1995-05-15/html/WCPD-1995-05-15-Pg784.htm) of May 6, 1995 prohibited "the exportation from the United States to Iran, the Government of Iran, or to any entity owned or controlled by the Government of Iran, or the financing of such exportation, of any goods". Today's rule, [31 CFR 560.204](https://www.ecfr.gov/api/versioner/v1/full/2026-12-18/title-31.xml?part=560&section=560.204), says that the export "from the United States, or by a United States person, wherever located, of any goods, technology, or services to Iran or the Government of Iran is prohibited". [31 CFR 560.205](https://www.ecfr.gov/api/versioner/v1/full/2026-12-18/title-31.xml?part=560&section=560.205) covers people in other countries who send American goods on to Iran.

**Strong chips.** The Commerce Department's own rule goes further than the bill on one point. The bill leaves out every chip that is not for a data center, however strong. The rule leaves such a chip out only when it is below a certain strength. Both sentences:

> The bill, page 5: "(D) EXCLUSION.—The term 'covered integrated circuit' does not include— (i) covered integrated circuits or products containing a covered integrated circuit that are not designed or marketed for use in a data center;"

> The rule, Note 2 to 3A090, [15 CFR part 774](https://www.ecfr.gov/api/versioner/v1/full/2026-12-18/title-15.xml?part=774), as in force on December 18, 2026: "3A090.a and 3A090.b do not apply to items that are not designed or marketed for use in datacenters and do not have a 'total processing performance' of 4800 or more."

By Nvidia's own class, 5A992.C, Jetson is not under 3A090 either. The bill does not repeal the rule, and section 4 says that it is not meant "to limit any other enforcement authority of the Under Secretary" (page [15](pages/S6088_page_15.png)).

## Words in the bill

| Word | Times | Pages |
| --- | --- | --- |
| drone | 0 | none |
| unmanned | 0 | none |
| robot | 0 | none |
| weapon | 0 | none |
| Iran | 1 | 2 |
| data center, also written datacenter | 6 | 5, 6, 14, 15, 28 |
| smuggling | 3 | 13, 15, 18 |
| artificial intelligence | 46 | 2, 3, 13, 15, 16, 18, 26, 27, 28, 29, 30, 31, 33, 34, 35 |

Iran stands in "a list of remote end users located in Belarus, China, Cuba, Iran, Macau, North Korea, and Russia" (page [2](pages/S6088_page_02.png)), a list that somebody who asks for a license must hand in.

## Check it

```sh
python3 -IB build/count.py --check
```

It finds every quotation from the bill again on its page, holds this page against the tables, and counts the words. The last line is `count: PASS`. It needs nothing but Python.

## Who read it

Claude, an AI model, read all 36 pages of the bill on December 22, 2026 and looked at the quoted pages as pictures. Claude also read the rules, the order of 1995 and Nvidia's pages. No lawyer has read this page.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. `page/CUT_OUT.png` and `page/CUT_NOT.png` are the two parts of one passage on page 5 of the enrolled bill, rendered from the PDF at 864 dots an inch, the second part larger. `page/CUT_JETSON.png` is a part of Nvidia's page as a browser showed it on December 22, 2026, four times enlarged, with the optional cookies declined. Each passage is cut in pieces, and no word is left out. Nothing is set anew. The color under the words is ours. The addresses are in `sources.tsv`, the hash of each source and the place of each cut in the `.json` files beside the pictures.

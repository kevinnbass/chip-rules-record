# An AI safety group wrote a law for Congress, and everybody who buys, gives or gets one of the strongest chips would have had to report it to the government. By the law's own number, Nvidia's best gaming card is one of them

![You would've had to report your kid's Christmas present to the government. It never passed. A drawing of a GeForce RTX 5090 with a ribbon and a tag: To my kid, From Dad, Copy to the government. 10 days to report it on a government website, at least $5,000 if you forgot, up to 5 days in jail. Two bars over the law's number of 4,800, the Nvidia A100 with 4,992 and the GeForce RTX 5090 with 6,704. Below them prints of the law's pages 27 and 33, and $538,000 to the group from Jaan Tallinn.](CARD.png)

The Center for AI Policy put out [a model law](https://web.archive.org/web/20250106023856/https://assets.caip.org/caip/RAAIA%20%28April%202024%29.pdf) of 40 pages in April 2024, together with [a guide](https://web.archive.org/web/20250503035413/https://assets.caip.org/caip/RAAIA%20Section-by-Section%20%28April%202024%29.pdf) of 13 pages. It was a draft and never became law. Section 12 has a duty to report for certain chips, and Section 3 says which ones: those that reach a certain number. The GeForce RTX 4090, a card for games, reaches it by Nvidia's own data, and so does the GeForce RTX 5090 that came after it. Neither card is named in the law.

- **The tables:** [six chips and the number](tables/chips.tsv), [every passage quoted](tables/quotations.tsv), [three payments](tables/tallinns_payments.tsv).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What it does not show:** [LIMITS.md](LIMITS.md).

## What the law says

- **Which chips, page 3.** "any integrated circuit covered by ECCN 3A090.b in the October 25, 2023 Advanced Computing Chips Rule (AC/S IFR), 88 FR 73458, to wit, any single integrated circuit with (1) a total processing performance of 4800 or more, or (2) a total processing performance of 1600 or more and a performance density of 5.92 or more."
- **Who reports, page 27.** "all persons who buy, sell, gift, receive, trade, or transport one or more high-performance AI hardware units must record that transaction using the form." It is a form on a website of a new government office.
- **When, page 27.** Whoever gets or moves such a chip has to report by the earlier of two times: "24 hours after the person first uses one or more of the newly acquired or transported high-performance AI hardware units" and "10 days after the person acquires or transports the high-performance AI hardware units." And whoever gives it away: "A person who destroys or transfers a high-performance AI hardware unit must complete the form within 10 days after destroying or transferring the unit."
- **What counts as moving it, page 26.** "a person "transports" such a unit if they cause its location to change by at least 10 miles."
- **What goes into the form, page 27.** "information about the identity of the previous owner, the identity of the new owner, the type of high-performance AI hardware, the quantity of high-performance AI chips" and the computing power.
- **If you don't, page 33.** A person who doesn't report in time "shall be guilty of an infraction, and, upon conviction, shall be imprisoned for up to 5 days." And: "The fine for this infraction shall be no less than $5,000 or twice the total price of the high-performance AI hardware, whichever is greater."
- **Where the fines go, page 39.** "The Administrator may spend civil and criminal penalties collected pursuant to this Act as necessary to carry out the purposes of this Act."
- **What it is for, pages 9 and 27.** The office "shall develop and maintain an awareness of the physical locations and ownership of high-performance AI hardware". Every month it would look for collections of such chips "in the hands of persons who do not have a current frontier AI hardware permit."

Claude read all 40 pages and found no exception for private people, for games or for gifts.

## The law and the guide side by side

| | The guide for Congress | The law |
|---|---|---|
| Which chips | "In practice, this means the advanced AI chips such as the A100 and H100, which retail for approximately $30,000 each." (page 9) | "a total processing performance of 4800 or more" (page 3) |
| If you don't report | "Failing to self-report your high-performance GPUs is a criminal infraction, like running a red light. Technically you could spend a few days in jail, but unless you're a repeat offender, it usually gets handled by a fine of several hundred dollars." (page 11) | "imprisoned for up to 5 days", and a fine of "no less than $5,000 or twice the total price" (page 33) |

About the whole law the guide says: "we hope that Congressional offices will find some or all of it useful".

## The sum

[The export rule](https://www.govinfo.gov/content/pkg/FR-2023-10-25/html/2023-23055.htm) that the law points to explains how the number is counted, with an example: "For example, the 'TPP' threshold of 4800 can be met with 600 tera integer operations (or 2 x 300 'MacTOPS') at 8 bits or 300 tera FLOPS (or 2 x 150 'MacTOPS') at 16 bits." So it is the operations per second at 8 bits, in trillions, times 8. "the 'TPP' values are the values for processing of dense matrices (e.g., without sparsity)."

| Chip | Made for | Trillion operations per second at 8 bits | Times 8 | 4,800 or more? |
|---|---|---:|---:|---|
| Nvidia H100 | data center | 1,979.0 | 15,832 | yes |
| GeForce RTX 5090 | games | 838.0 | 6,704 | yes |
| GeForce RTX 4090 | games | 660.6 | 5,285 | yes |
| Nvidia A100 | data center | 624.0 | 4,992 | yes |
| GeForce RTX 5080 | games | 450.2 | 3,602 | no |
| GeForce RTX 4080 | games | 389.9 | 3,119 | no |

The numbers are Nvidia's own: [the GeForce cards](https://images.nvidia.com/aem-dam/Solutions/geforce/blackwell/nvidia-rtx-blackwell-gpu-architecture.pdf), [the RTX 4090 once more](https://images.nvidia.com/aem-dam/Solutions/geforce/ada/nvidia-ada-gpu-architecture.pdf), [the A100](https://www.nvidia.com/content/dam/en-zz/Solutions/Data-Center/a100/pdf/nvidia-a100-datasheet-nvidia-us-2188504-web.pdf), [the H100](https://www.nvidia.com/en-us/data-center/h100/). For the H100 Nvidia prints 3,958 with sparsity, and half of it is counted here. So by the law's own number the gaming card stands above the A100, which the guide gives as an example. That is one measure, and a chip for data centers is better in others, such as memory.

Nvidia itself counts the RTX 4090 among the products above the lines of that rule. In [its report of May 20, 2026](https://d18rn0p25nwr6d.cloudfront.net/CIK-0001045810/927dc2d6-a76c-4006-9f34-8769b2c665fb.pdf) it writes of "our products exceeding certain performance thresholds, including, but not limited to, the A100, A800, H100, H800, L4, L40, L40S RTX 4090, GB200 NVL72, and B200."

[Nvidia's page](https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5090/) says that the GeForce RTX 5090 "is the most powerful GeForce GPU ever made". It came out at [$1,999](https://nvidianews.nvidia.com/news/nvidia-blackwell-geforce-rtx-50-series-opens-new-world-of-ai-computer-graphics), the RTX 4090 at [$1,599](https://nvidianews.nvidia.com/news/nvidia-delivers-quantum-leap-in-performance-introduces-new-era-of-neural-rendering-with-geforce-rtx-40-series).

## The version of 2025

A year later, in April 2025, the group put out [a newer version](https://web.archive.org/web/20260110082750/https://assets.caip.org/caip/RAIA%20Full%20Text%20%28April%202025%29.pdf) of 43 pages, again with [a guide](https://web.archive.org/web/20260210051540/https://assets.caip.org/caip/RAIA%20Section-by-Section%20Explainer%20%28April%202025%29.pdf) of 13. Its director wrote of "a very modest reporting requirement for wholesalers who sell at least 100 specialized AI chips in the same quarter" ([May 7, 2025](https://www.lesswrong.com/posts/J7Ju6t6QCpgbnYx4D/please-donate-to-caip-post-1-of-7-on-ai-governance)). One gaming card would not have to be reported under it, because it begins at 100 chips a quarter. The lowest fine is ten times as high, $50,000, and the guide still speaks of several hundred dollars.

| | The law of 2024 | The law of 2025 |
|---|---|---|
| Who reports | whoever buys, sells, gives, gets, trades or moves "one or more" of the chips (page 27) | "a person who, during the immediate previous quarter, bought, sold, gifted, received, rented, traded, destroyed, or transported at least 100 high-performance AI chips." (page 5) |
| How often | each time (page 27) | "Within 30 days of the start of each quarter, each significant AI hardware trader must submit a report to the Administrator" (page 13) |
| The lowest fine | "$5,000 or twice the total price", whichever is greater (page 33) | "The fine for this infraction shall be no less than $50,000 or twice the total price of the high-performance AI chips, whichever is greater." (page 35) |
| What the guide says about it | "a fine of several hundred dollars" (page 11) | "A wholesaler who fails to self-report their high-volume trading in high-performance GPUs commits a criminal infraction, like running a red light. Technically they could spend a few days in jail, but unless they're a repeat offender, it would usually get handled by a fine of several hundred dollars." (page 11) |
| Which chips | 4,800 or more, with paragraph 3A090.b of the export rule (page 3) | "any integrated circuit covered by ECCN 3A090.a in the October 25, 2023 Advanced Computing Chips Rule (AC/S IFR), 88 FR 73458, to wit, any single integrated circuit with (1) a total processing performance of 4800 or more, or (2) a total processing performance of 1600 or more and a performance density of 5.92 or more." (page 5) |

## Who wrote it, and who gave money

The Center for AI Policy lobbied Congress. [Jaan Tallinn's own list of donations](https://jaan.online/philanthropy/donations.html) has three payments to it, $538,000 together: $250,000 on November 17, 2023, before the law came out, and $10,000 on June 5 and $278,000 on November 15, 2024, after it. The list says general support each time. [Anthropic, May 28, 2021](https://www.anthropic.com/news/anthropic-raises-124-million-to-build-more-reliable-general-ai-systems): "The Series A round was led by Jaan Tallinn, technology investor and co-founder of Skype."

On May 15, 2025 the group came out for the Chip Security Act: "Tracking the location of advanced AI chips is good policy" ([its newsletter](https://aipolicyus.substack.com/p/ai-policy-weekly-75)). A form of that act is part of [S. 6088](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/pdf/BILLS-119s6088enr.pdf), the chip bill that both houses passed in December 2026. It is about chips that go abroad.

[The page on both groups with Tallinn's money](../graphics_cards_illegal_then_the_lobbyists/) has more.

## Check it

```sh
python3 -IB build/count.py --check
```

It counts the sums again from the tables and holds this page against them. The last line is `count: PASS`. It needs Python 3 and nothing else.

## Who read it

The law, the guide and Nvidia's papers were read by Claude, an AI model made by Anthropic. Of the version of 2025 it read the parts on chips and on the fines. This page touches the company that made its reader. So please open [the law](https://web.archive.org/web/20250106023856/https://assets.caip.org/caip/RAAIA%20%28April%202024%29.pdf) yourself, pages 3, 26, 27 and 33 are enough.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. The present is a drawing of ours: a gaming card with two fans, a ribbon and a tag. It has no brand on it and isn't to scale. The prints in `page/` are whole lines of the group's PDF of the law, pages 27 and 33, rendered from the file. Nothing is set anew, address and hash are in the `.json` beside each, the yellow under the words is ours. A bar is Nvidia's number of trillion operations per second at 8 bits, times 8, as the export rule counts it.

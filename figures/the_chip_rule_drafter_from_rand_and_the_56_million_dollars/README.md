# A think tank lent Biden a man to draft chip limits. One billionaire's group awarded that think tank $56 million.

**In 2024 Joe Biden's Commerce Department brought in a RAND analyst whose job was "designing export controls on advanced AI chips". RAND's own records had the analyst on its staff in 2025, too, by The New York Times. From 2020 to 2025 the group of Dustin Moskovitz, one of Anthropic's first investors, awarded RAND $56,030,751 for work on advanced AI. The analyst is now a cofounder of a center in Washington whose founder, Saif Khan, designed the architecture of Biden's limits on AI chips.**

![Two passages from a center's own page: the man from RAND, at the Commerce Department from 2024 to 2025, "designing export controls on advanced AI chips"; Saif Khan, in Biden's White House from 2021 to 2023, "designed the technical and regulatory architecture of export controls on advanced AI chips". Below, the awards of Dustin Moskovitz's group to RAND for work on advanced AI by year, $56 million](CARD.png)

## The two men

| | The RAND analyst | Saif Khan |
|---|---|---|
| Worked for | RAND | CSET, a think tank at Georgetown University |
| In the government | Commerce Department, Bureau of Industry and Security, "from 2024 – 2025" | National Security Council at the White House, 2021 to 2023; then counselor to the Commerce Secretary, 2023 to 2025 |
| The work | "responsible for designing export controls on advanced AI chips and semiconductor manufacturing equipment" | "designed the technical and regulatory architecture of export controls on advanced AI chips"; "lead NSC architect of the 2022–2023 semiconductor manufacturing export controls" |
| At the center | Cofounder and senior fellow | Founder and director |

Export controls are limits on what may be sold abroad. All quotations in the table are from the page of the Center for Technology & Statecraft. A third founder of the center had worked at RAND, too.

The New York Times of December 17, 2026, says that the analyst was "assigned to the Commerce Department on a short-term contract to draft regulations that would have limited the sale of Nvidia's chips", and was "the only RAND staff member working at the agency last year, according to the think tank's records".

## What the donor awarded RAND for work on advanced AI

| Year | Awards | Dollars |
|---|---:|---:|
| 2020 | 1 | $30,751 |
| 2021 | 0 | $0 |
| 2022 | 0 | $0 |
| 2023 | 2 | $16,000,000 |
| 2024 | 4 | $19,500,000 |
| 2025 | 4 | $20,500,000 |
| **All** | **11** | **$56,030,751** |

By the end of 2024, the year in which the analyst went to the Commerce Department, it was $35,530,751.

The awards are those of Coefficient Giving, called Open Philanthropy until November 2025, under its heading "Navigating Transformative AI", on its list as of December 23, 2026.

## The three think tanks

![Three bars: what Dustin Moskovitz's group awarded CSET at Georgetown, $108 million, RAND, $87 million, and the Institute for Progress, $21 million](CARD_2.png)

| Think tank | Its place in this story | All awards on the list | Dollars |
|---|---|---:|---:|
| CSET | Saif Khan was a research fellow | 5 | $107,750,000 |
| RAND | the analyst was on its staff | 17 | $86,955,751 |
| Institute for Progress | sponsors the center | 3 | $21,456,660 |

These are awards for all purposes. None of them names the center.

## Anthropic

- **Moskovitz was in Anthropic's first round of money** in May 2021, by the company's own notice.
- **RAND's head was one of the first five trustees** of Anthropic's Long-Term Benefit Trust, a body with "an authority to select and remove a portion of our Board that will grow over time". The seat ended in December 2023.
- **Anthropic asked for stronger limits.** On April 30, 2025, it said that it "has submitted detailed analysis and recommendations for maintaining and strengthening export controls on advanced semiconductors" to the Commerce Department. It also asked for more resources for enforcement: "Enhanced resources for the Bureau of Industry and Security would significantly improve control effectiveness."

## What the other side says

- **Agencies borrow people from think tanks all the time.** The analyst's own biography gives the job in plain words.
- **RAND lives mostly on the government.** See the next table.
- **The trustees had no financial interest in Anthropic,** by Anthropic's page, and the seat ended before the analyst's job began.

| Year to | Federal money spent by RAND | RAND's total revenue | Share |
|---|---:|---:|---:|
| September 30, 2023 | $299,789,823 | $467,202,380 | 64% |
| September 30, 2024 | $315,370,704 | $461,536,647 | 68% |
| September 30, 2025 | $323,041,591 | $534,596,094 | 60% |

## What speaks against a big reading

- **Nothing here says who paid the analyst,** or that a dollar of the donor's went to this job.
- **Nothing here says that RAND, the donor or Anthropic wrote a rule,** or that a draft by the analyst came into force.
- **The first limits weren't the analyst's.** The rules of October 2022 came before the analyst's time at the Commerce Department.
- **The heading is wider than chips.** "Navigating Transformative AI" covers research, fellowships and a policy center.

More in [LIMITS.md](LIMITS.md).

## Files and how to check

- `tables/`: the awards by year, the three think tanks, all 25 awards, the quotations, RAND's federal money.
- `sources/`: the rows out of the donor's list, the quotations, RAND's audits and tax returns. `sources.tsv`: addresses and checksums.
- `python3 build/count.py --check` counts again and stops on one changed digit. With `list=FILE` it compares every award with a copy of the donor's list; with `center=FILE`, `anthropic_chips=FILE` and so on it looks up the quotations in a page that you saved yourself.
- `python3 build/draw.py` draws the cards (needs Pillow). Checksums: `sha256sum -c MANIFEST.sha256`.

## Sources

1. Center for Technology & Statecraft, "About": https://techstatecraft.org/about/
2. The New York Times, December 17, 2026: https://www.nytimes.com/2026/12/17/us/politics/nvidia-secretive-influence-campaign.html
3. Coefficient Giving, list of grants, as of December 23, 2026: https://coefficientgiving.org/funds/navigating-transformative-ai/
4. Federal Audit Clearinghouse, RAND's audit for the year to September 30, 2025: https://app.fac.gov/dissemination/summary/2025-09-GSAFAC-0000405795
5. RAND, IRS Form 990 for the years to September 30, 2023, 2024 and 2025
6. Anthropic, May 28, 2021, on its first round: https://www.anthropic.com/news/anthropic-raises-124-million-to-build-more-reliable-general-ai-systems
7. Anthropic, September 19, 2023, with a later note, on the trust: https://www.anthropic.com/news/the-long-term-benefit-trust
8. Anthropic, April 30, 2025, on the chip rules: https://www.anthropic.com/news/securing-america-s-compute-advantage-anthropic-s-position-on-the-diffusion-rule

# The man who led Anthropic's first funding round said that governments could make powerful graphics cards illegal, then gave $3,159,000 to two groups that lobbied Congress

![A line of time in five stops. November 13, 2023, cut from the printed transcript of a podcast, Jaan Tallinn on what governments could do: "You can also say that producing graphics cards above a certain capability level is now illegal". Then seven bars, $3,159,000 from Tallinn to two groups that lobbied Congress, November 17, 2023 to November 15, 2024. May 7, 2025, the director of the Center for AI Policy on its own model law: it "creates a greater ability for the government to press the 'off switch' or a 'pause button'". May 15, 2025, the same group: "The Center for AI Policy supports the Chip Security Act. Tracking the location of advanced AI chips is good policy". December 21, 2026, Congress passes a version of that act inside the chip bill. The group wasn't asking for a pause.](CARD.png)

Jaan Tallinn led [Anthropic's first funding round](https://www.anthropic.com/news/anthropic-raises-124-million-to-build-more-reliable-general-ai-systems) in May 2021. In November 2023 Tallinn said on a podcast that governments could make graphics cards above a certain level illegal. After that day [Tallinn's own list of donations](https://jaan.online/philanthropy/donations.html) has seven payments to two groups that lobbied Congress. One of them wrote a model law, with grants for research into chips that are "easier to remotely monitor or remotely disable". Its head wrote that this law would help the government to press a "pause button" on AI, and eight days later the group backed the Chip Security Act. The other one named that act in its lobbying reports and endorsed it. A version of the act is part of [S. 6088](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/pdf/BILLS-119s6088enr.pdf), the chip bill that both houses of Congress have passed.

- **The tables:** [the seven payments](tables/seven_payments.tsv), [five more that are not in the sum](tables/not_in_the_sum.tsv), [the lobbying reports](tables/lobbying_reports.tsv), [every passage quoted](tables/quotations.tsv).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What it does not show:** [LIMITS.md](LIMITS.md).

## The talk

The show is called AI and You, and it prints its own transcripts. In [part 1](https://humancusp.files.wordpress.com/2023/11/transcript-178-3803.pdf), November 13, 2023, the host asks what governments should do about AI.

- **Page 7.** "So yeah, governments can make things illegal", says Tallinn, about the biggest AI projects. The host says that computers get cheaper all the time. Tallinn: "you can make hardware illegal. You can also say that producing graphics cards above a certain capability level is now illegal, and suddenly you have much, much more runway as a civilization." And then: "But I can certainly imagine scenarios where you have requirements to report the possession of hardware chips that can be used for AI training".
- **Page 8.** "So you can have them do random checks on companies". About all of this Tallinn says: "This is going to be a very harsh trade-off to navigate, like to what degree we sacrifice the freedom against our hopes to survive." The host says that it isn't about surveillance of individuals "until you start worrying about people with M3 MacBooks". Tallinn answers that "if you let the Moore's Law continue, then the surveillance has to be more and more pervasive".

In [part 2](https://humancusp.files.wordpress.com/2023/11/transcript-179-7296.pdf), November 20, 2023, the host looks back on page 1 and calls it "the first credible argument I've heard for how a pause in AI development could actually be implemented: Jaan said that governments could put controls on the hardware, the high-power GPU chips." On page 6 Tallinn says about research on AI safety that "their research is not going to be there in time. So my focus for the foreseeable future will be on regulatory interventions and trying to educate lawmakers, and helping and perhaps hiring lobbyists to try to make the world safer."

## The payments

Seven payments after November 13, 2023, $3,159,000 together: $538,000 to the Center for AI Policy and $2,621,000 to the Center for AI Safety Action Fund. This is how they stand on Tallinn's list.

| Day | To | US dollars | What the list says |
|---|---|---:|---|
| November 17, 2023 | Center for AI Policy | 250,000 | General support |
| April 18, 2024 | Center for AI Safety Action Fund | 720,000 | General support |
| April 24, 2024 | Center for AI Safety Action Fund | 1,000,000 | Unconditional gift |
| June 5, 2024 | Center for AI Policy | 10,000 | Grant for general support |
| June 5, 2024 | Center for AI Safety Action Fund | 400,000 | General support |
| November 15, 2024 | Center for AI Policy | 278,000 | Grant for general support |
| November 15, 2024 | Center for AI Safety Action Fund | 501,000 | General support |

Not in the sum: $600,000 to the Action Fund on August 22, 2023, before the talk, and four payments to the Center for AI Safety, the sister group of the Action Fund, which has no lobbying reports here. One of these four has a purpose on the list, $300,000 on December 13, 2024: "To support research and analysis of relevance to the Bureau of Industry and Security". That is the office for chip exports in the Department of Commerce.

## The pause button

On April 9, 2024 the Center for AI Policy [put out a model law](https://www.centeraipolicy.org/work/model-legislation-release-april-2024) of its own. It has "requirements on permitting, hardware monitoring, civil liability reform, the formation of a dedicated federal government office, and instructions for emergency powers". [The law itself](https://web.archive.org/web/20250106023856/https://assets.caip.org/caip/RAAIA%20%28April%202024%29.pdf) has 40 pages, and at the foot of page 1 it says "This is a draft version of the bill." In [13 more pages](https://web.archive.org/web/20250503035413/https://assets.caip.org/caip/RAAIA%20Section-by-Section%20%28April%202024%29.pdf) the group explains it section by section, and it writes: "we hope that Congressional offices will find some or all of it useful". Where the two differ, both are quoted here.

- **Who has to report.** The law, page 27: "all persons who buy, sell, gift, receive, trade, or transport one or more high-performance AI hardware units must record that transaction using the form". There are 10 days for it, or "24 hours after the person first uses one or more of the newly acquired or transported high-performance AI hardware units", if that is earlier. The explanation, page 9: people have to "report the transaction using a website that the Administration will set up", the new owner "within 10 days, or within 24 hours of when they first use the high-performance chip, whichever comes first".
- **Which chips.** The law names no product, it has a number, page 3: "any single integrated circuit with (1) a total processing performance of 4800 or more, or (2) a total processing performance of 1600 or more and a performance density of 5.92 or more". In the explanation, page 9, the group says that in practice this means chips like "the A100 and H100, which retail for approximately $30,000 each". By the number of the law there are more. The GeForce RTX 4090, a card for games, has 660.6 tera operations per second at 8 bits by [Nvidia's own paper](https://images.nvidia.com/aem-dam/Solutions/geforce/ada/nvidia-ada-gpu-architecture.pdf), page 30, and that times 8 is 5,285.
- **The penalty.** The law, page 33: whoever doesn't report in time "shall be guilty of an infraction, and, upon conviction, shall be imprisoned for up to 5 days". And: "The fine for this infraction shall be no less than $5,000 or twice the total price of the high-performance AI hardware, whichever is greater." The explanation, page 11, is much milder: "Failing to self-report your high-performance GPUs is a criminal infraction, like running a red light. Technically you could spend a few days in jail, but unless you're a repeat offender, it usually gets handled by a fine of several hundred dollars."
- **A switch in the chip.** The law, page 10, has grants for research into the safety of hardware, especially "on-chip features that enhance the transparency or verifiability of high-performance AI hardware or that render such hardware easier to remotely monitor or remotely disable". That is money for research and not a duty to build such a thing in.
- **The emergency.** The explanation, pages 11 and 12: if the President or the head of the new office finds that AI is a major security risk, "either of them can declare a state of emergency, which immediately activates a suite of emergency powers". The head of the office could then "generally impose a moratorium on further AI research and development". The President could do that, too, and also "destroy AI hardware, delete model weights, permanently cancel permits, and physically seize AI laboratories with guards to directly prevent companies from accessing their own labs. These powers last for 1 year, or longer if confirmed by Congress." In the law, pages 35 and 36, it is "issue a general moratorium on the use or development of frontier AI", "seize or destroy hardware that is used or designed or intended for use in frontier AI systems", and to enforce it "conducting inspections, placing guards, physically removing any unauthorized persons from specified facilities related to AI".
- **How people hear of it.** The law, page 36: "the Administrator shall instead announce the moratorium via television, radio, and the front page of its website". The explanation: "a general moratorium would be announced by television and radio".

It never became law. After it came out, on June 5 and November 15, 2024, Tallinn's list has $288,000 more for the group, as general support.

In April 2025 the group put out a second version, [the law](https://web.archive.org/web/20260110082750/https://assets.caip.org/caip/RAIA%20Full%20Text%20%28April%202025%29.pdf) with 43 pages and [the explanation](https://web.archive.org/web/20260210051540/https://assets.caip.org/caip/RAIA%20Section-by-Section%20Explainer%20%28April%202025%29.pdf) with 13. Fewer people would have to report, and the lowest fine is ten times as high.

| | The law of 2024 | The law of 2025 |
|---|---|---|
| Who has to report | whoever buys, sells, gives, gets, trades or moves one such chip (page 27) | whoever has, "during the immediate previous quarter, bought, sold, gifted, received, rented, traded, destroyed, or transported at least 100 high-performance AI chips" (page 5) |
| How often | each time (page 27) | "Within 30 days of the start of each quarter, each significant AI hardware trader must submit a report to the Administrator" (page 13), with "all of the addresses at which at least 10 of the high-performance AI chips they own are currently located" (page 14) |
| The lowest fine | $5,000 or twice the price of the chips (page 33) | "The fine for this infraction shall be no less than $50,000 or twice the total price of the high-performance AI chips, whichever is greater." (page 35) |
| What the explanation says about the fine | "several hundred dollars" (page 11) | "Technically they could spend a few days in jail, but unless they're a repeat offender, it would usually get handled by a fine of several hundred dollars." (page 11) |
| Grants for research into chips | "easier to remotely monitor or remotely disable" (page 10) | "on-chip features that enhance the transparency or verifiability of high-performance AI chips or that render such hardware easier to remotely monitor or remotely disable" (page 11) |
| How people hear of a moratorium | "via television, radio, and the front page of its website" (page 36) | "if the Administrator issues a general moratorium under paragraph (c)(6) above, then the Administrator shall instead announce the moratorium via television, radio, and the front page of its website" (page 38) |

Whoever has at least 3,000 of these chips for a common purpose would need a license first (page 5). Page 14: "A person must seek and receive a hardware license before owning, importing, leasing, renting, controlling, or knowingly possessing a major AI hardware cluster."

On May 7, 2025 its executive director, Jason Green-Lowe, [asked for donations](https://www.lesswrong.com/posts/J7Ju6t6QCpgbnYx4D/please-donate-to-caip-post-1-of-7-on-ai-governance) and explained the parts of that law. The director calls the duty to report "a very modest reporting requirement for wholesalers who sell at least 100 specialized AI chips in the same quarter", and big data centers would have to know their customers. "Much of the point of these requirements is to help the government build an internal model of who's accumulating AI chips, what they plan to do with them, and what (if any) sudden changes are showing up in the market." The director goes on that "it also creates a greater ability for the government to press the 'off switch' or a 'pause button' if and when it decides that it is no longer tolerable for private companies to be developing superintelligence." And: "We're not advocating for a pause on AI development, but we do think the government should have the capacity to implement a pause if and when it decides to do so." Without a list of the data centers "it might be too late, so we have to start building that capacity now." If the government wanted to stop advanced research tomorrow, "it would not know who owns advanced AI chips".

On May 15, 2025, eight days later, [its newsletter wrote](https://aipolicyus.substack.com/p/ai-policy-weekly-75) about the bill of Senator Cotton: "The Center for AI Policy supports the Chip Security Act. Tracking the location of advanced AI chips is good policy".

Its lobbying reports, like [this one for the second quarter of 2025](https://lda.gov/filings/public/filing/37949a93-765b-4671-a642-3177320c7375/print/), speak of "mitigating catastrophic risks from advanced, general-purpose artificial intelligence".

## The other group

The Center for AI Safety Action Fund named the Chip Security Act in the reports of five quarters in a row.

| Quarter | Filed | |
|---|---|---|
| 2025, second quarter | July 21, 2025 | [report](https://lda.gov/filings/public/filing/ab9ea806-85cc-4b21-88ba-dc0a52f1c811/print/) |
| 2025, third quarter | October 20, 2025 | [report](https://lda.gov/filings/public/filing/6e9f0c72-7bfc-4dd8-b8bd-ebb5f0f614d8/print/) |
| 2025, fourth quarter | January 20, 2026 | [report](https://lda.gov/filings/public/filing/f2ac9705-c541-4afd-bcd5-e0e5bd6925db/print/) |
| 2026, first quarter | April 20, 2026 | [report](https://lda.gov/filings/public/filing/fe3e8e64-0a1f-4b3f-9476-17530065e2bd/print/) |
| 2026, second quarter | July 20, 2026 | [report](https://lda.gov/filings/public/filing/22733f13-895b-41de-a771-70314f1de096/print/) |

From December 2, 2024 it also had [an outside lobbying firm](https://lda.gov/filings/public/filing/cc304a4b-fef3-4be5-9663-c976a937a662/print/) for "national security threats, and export controls". On March 2, 2026 the group was "proud to endorse the Chip Security Act" [in a statement](https://action.safe.ai/news/center-for-ai-safety-action-fund-endorses-the-chip-security-act). The tracking works "without kill switches, backdoors, or hardware changes", it says there.

## The bill

The Chip Security Act is inside S. 6088 now.

- **Page 16.** Within one year of becoming law, every covered chip that goes abroad has "to be secured by a chip security mechanism that enables reliable verification of whether the product has been illegally diverted to destinations of concern".
- **Page 21.** The government may "maintain a record of covered integrated circuit products and include in the record the location and current end-user of each such product".
- **Page 15.** It may not ask for anything that "may hinder the capability or functionality of a covered integrated circuit product, such as a kill switch or geofencing mechanism".

Corrected on Dec. 25, 2026: this page and its card said that Congress passed the Chip Security Act. What stands in the chip bill is a version of it. And it said of the two groups that they lobby Congress. Their reports are for past quarters, so the page says lobbied now.

## Check it

`python3 -IB build/count.py --check` counts every number of this page again from the tables. With `--web` it also asks Tallinn's list, the newsletter, the release and the five reports. The last line is `count: PASS`.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. `page/CUT_talk.png` is two lines of page 7 of the show's printed transcript, rendered from the PDF. `page/CUT_lw.png` and `page/CUT_week.png` are lines of the two saved pages, set by a browser with the sites' own type. Nothing is set anew, address and hash are in the `.json` beside each, the color under the words is ours. The bars are drawn from `tables/seven_payments.tsv`, all on one scale from zero.

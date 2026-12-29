# Anthropic’s CEO asked for eight things. Eight days later: eight for eight.

![Eight rows. On the left Dario Amodei’s essay of November 30, 2026: a risk check, outside tests, evaluators inside the company, a waiting period, a brake on the pace, and three chip bills by name. On the right the words of two California bills of December 7 and of the House’s defense bill of December 8 for each. Below, how old the chip bills are, and the waiting period: 14 days at Anthropic, 60 to 90 in the essay, blank in the bill, like its cap on computing power.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

60 Minutes asked Dario Amodei, the head of Anthropic: ["just is there a definite link between things that you say in your essays and the way the lobbyists who work for you operate in Washington, DC?"](https://www.cbsnews.com/video/extended-interview-anthropic-ceo-dario-amodei/) Amodei: "Yes." Told that people hear a difference between the two, Amodei gave "an example that just happened in the last few days of those things aligning. I wrote my essay last week. This week, just yesterday, a bill-- two bills came out in California that included many of the elements of-- that I used in that essay." And: "there’s a lot to work out. But fundamentally, we like the idea behind these bills."

[The essay](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) is of November 30, 2026. It lists five elements that a law on AI should have, and urges Congress to pass three chip acts "as part of the National Defense Authorization Act".

| | The essay | The bill | Its words |
| --- | --- | --- | --- |
| 1 | "Companies should be required to complete risk assessments" | [AB 1](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202720280AB1), 22757.12.3(b)(1), Dec. 7 | "Assess the frontier model for catastrophic risks" |
| 2 | "The government should have the ability to block both commercial model releases and internal frontier training/deployments" | AB 1, 22757.13.7(b)(1), by emergency order | "Cease research, development, assessment, use, or release" |
| 3 | "employee-like access to embedded evaluators" | AB 1, 22757.12.7(a)(4) | "assign one or more embedded evaluators" |
| 4 | "waiting period", "set at perhaps 60 to 90 days initially" | [SB 27](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202720280SB27), 22757.22(b), Dec. 7 | "during the first ____ days" |
| 5 | "legislation should moderate the rate at which AI capabilities advance" | SB 27, 22757.22(a)(2)(A) | "Limit the level or rate of advancement" |
| 6 | "AI OVERWATCH" | [House text of the defense bill](https://docs.house.gov/billsthisweek/20261207/NDAA27_HR_xml.pdf), Dec. 8, section 10321 | "shall require a license for the export" |
| 7 | "Chip Security" | the same, sections 10301 to 10306 | "may be cited as the ‘Chip Security Act’" |
| 8 | "MATCH" | the same, section 10323 | "all deep ultraviolet immersion photolithography machines" |

[The eight with more words](tables/eight_things.tsv). For 1 to 4 [Amodei wrote it on X](https://x.com/DarioAmodei/status/2130409054237298715) on December 8, "principle 1 in my essay" to "principle 4 in my essay". Number 5 is our reading. Numbers 6 to 8 have [a page of their own](https://github.com/kevinnbass/chip-rules-record/tree/main/figures/three_chip_acts_in_the_defense_bill).

## California’s own report came first

On November 16, 2026, two weeks before the essay, the state’s Government Operations Agency gave the governor a [report](https://www.govops.ca.gov/wp-content/uploads/sites/11/2026/11/FINAL_-AI-Safety-in-2026-and-Beyond-v2.pdf) with recommendations for new laws. It asks for baseline standards, for outside verifiers who "must have full access to the people and information they need", for a tested way of "shutting down models in case of emergency", and for an "authority to cap the development and use" of AI that builds AI. AB 1 is, in its author’s release, "[incorporating recommendations from Governor Newsom’s landmark AI Safety Report](https://bauer-kahan.asmdc.org/press-releases/20261207-assemblymember-bauer-kahan-introduces-ab-1-ai-safety-standards-uniform)". The report has no waiting period.

## Who sponsors the two bills

[AB 1](https://bauer-kahan.asmdc.org/press-releases/20261207-assemblymember-bauer-kahan-introduces-ab-1-ai-safety-standards-uniform) and [SB 27](https://sd13.senate.ca.gov/news/press-release/december-7-2026/senator-becker-introduces-first-its-kind-legislation-to-ensure) have the same three sponsors: Attorney General Rob Bonta, Encode AI and the Secure AI Project. The Survival and Flourishing Fund prints an advance grant of $520,000 for the Secure AI Project, with [Jaan Tallinn as the funder](https://survivalandflourishing.fund/2025/recommendations). Tallinn led [Anthropic’s first round of investors](https://www.anthropic.com/news/anthropic-raises-124-million-to-build-more-reliable-general-ai-systems). The group’s head, Nick Beckstead, says: "I know OpenAI and Anthropic published their feedback and included support for the embedded evaluators."

## What speaks against a big reading

1. **The bills are older than a week.** The three chip acts were filed in [May 2025, December 2025 and April 2026](tables/before_the_essay.tsv), they stood together in [Senator Wicker’s amendment](https://www.govinfo.gov/content/pkg/CREC-2026-07-14/pdf/CREC-2026-07-14-senate.pdf) of July 14 to the Senate’s defense bill (S.Amdt. 6691), and Axios had them in the Senate managers’ package by September 8, 2026. All three stand on Anthropic’s own [lobbying report for April to June 2026](https://lda.gov/filings/public/filing/812e5787-90df-48ef-a801-500468d63047/print/).
2. **The ideas are older, too.** The state’s report of November 16 has most of them. Nick Beckstead, head of the Secure AI Project, a sponsor of both California bills, [says](https://80000hours.org/podcast/episodes/nick-beckstead-california-ai-regulation/) of them: "A lot of that has been a conversation that’s been going on for months."
3. **Nobody shows that Anthropic wrote a line.** Beckstead’s host said that it "sounds like Anthropic and OpenAI, and maybe the other companies, weren’t consulted at this stage of the drafting".
4. **No position.** Amodei wrote on X that it’s "too early for us to take a position on them", and that there are concerns.
5. **The rules would bind Anthropic itself.**
6. **Others want them, too.** OpenAI [told Congress](https://openai.com/index/combatting-adversarial-distillation/) that it supports the three chip acts, and backed embedded evaluators in California, by Beckstead.
7. **Number 5 is the loosest match.** The essay names two ways: "limiting the amount of compute that can be used for AI capabilities R&D", and blocking models by what they can do. Amodei is "open to both" and "more enthusiastic" about the second. SB 27 has the first, and lets the state limit "the level or rate of advancement".
8. **In the defense bill they are versions.** None is word for word the act that the essay names. Both houses of Congress passed the three later in a bill of their own, [S. 6088](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm), the House on December 21, 2026.

## The wait and the brake

| Who | Days |
| --- | --- |
| Anthropic, on itself, "as an experiment" | 14 |
| The essay, for a law, at first | 60 to 90 |
| SB 27 | blank |

[With the words](tables/the_waiting_period.tsv). The brake is blank, too: a very large developer "shall not use more than ____ percent of the total computing power" for research and development, which is everything but serving customers, safety and security, and what the state exempts. So are two percentages for fines. [All four blanks in SB 27](tables/blank_in_sb_27.tsv). AB 1 has blanks of its own, for dollars of damage and for fines. "We’ll be engaging with legislators directly over the coming weeks", Amodei wrote about the bills.

## How to check it

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved papers, `--papers FOLDER` finds every quotation again. [Addresses, dates and file hashes](sources.tsv). The mark on the passage is ours.

# The chip controls were step one. Open-source AI is step two.

![Chris McGuire's words on limiting open-source AI, in two steps, with the days on which more of it was said, a House bill of December 2026, and 243 dots for the people who answered the government in 2024.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

Chris McGuire was at the National Security Council from 2022 to 2024. By [the biography on the page of the Council on Foreign Relations](https://www.cfr.org/expert/chris-mcguire) McGuire "crafted and implemented the Biden administration's technology protection strategy, including all semiconductor and dual-use technology export controls."

An open model is an AI whose file, the model weights, anybody can download and run.

## The question and the answer

[The Council's podcast "The Spillover," March 25, 2026](https://www.cfr.org/podcasts/spillover/u-s-china-ai-race-escalates-chip-bans-arent-working-a-lesson-from-nuclear-proliferation), by its own transcript.

**The host, Sebastian Mallaby:** "So there's two very important advantages you get from banning powerful open source models. And it seems to me that an important US objective, which has never been embraced really by either the Biden team or the current one, would be to get serious about limiting open source. I guess the threshold question is, do you agree with that?"

**McGuire:** "I do. I think that look, the open source debate is also very difficult. Politically and also constitutionally, in some ways."

**The order, a few minutes later:** "And I think that the first step is making sure that we maintain the lead and that the countries also that are developing those open source models struggle to do so. But then we have to ask ourselves, what does it mean? What do we want to do independently? There's a question even separate from China, right? Because regardless of where Chinese models are, if we believe this is actually such a big international security issue and also domestic security issue, then we should have our own laws to regulate that domestically." The subject is open source.

**What the lead is good for, by McGuire on [July 31, 2026](https://www.cfr.org/articles/the-latest-in-u-s-china-ai-competition):** "If the United States significantly expands its lead over China by forcing Chinese AI to be developed exclusively with Chinese technology, it buys the United States the time and space it needs to develop smart regulations that do not hinder innovation."

"Step two" is our name for the second part. McGuire says "the first step" and then goes on to America's own laws.

## How it went on

| Day | Where | Words |
| --- | --- | --- |
| May 14, 2026 | [McGuire on X](https://x.com/ChrisRMcGuire/status/2054958448345768255) | "If the United States is (correctly) concerned about non-state actors obtaining powerful models, at some point the United States must restrict what AI capabilities can and cannot be open-sourced." |
| July 31, 2026 | [McGuire's answers at the Council](https://www.cfr.org/articles/the-latest-in-u-s-china-ai-competition) | For Chinese models, rules against business with them and against running them on American cloud, "as well as export controls that prohibit U.S. AI chips globally from being used to run Chinese models." The next sentence: "These should apply to all Chinese models, regardless of whether they are open-weight or closed-weight, but would not apply to U.S. open-weight models." |
| September 12, 2026 | [McGuire on X](https://x.com/ChrisRMcGuire/status/2098854080596619699) | Export controls "could be used to establish license requirements related to the release of models with sufficient WMD capabilities (e.g., biological weapons)." |
| October 16, 2026 | [McGuire on X](https://x.com/ChrisRMcGuire/status/2111285532474908809) | On safety tests: "Yeah open-weight models are exempt right now. But it's only a matter of time until that changes. It is total nonsense to require US models to go through safety testing, but let Chinese models be completely unregulated." |
| December 15, 2026 | [H.R. 11453, Rep. Rob Menendez](https://www.govinfo.gov/content/pkg/BILLS-119hr11453ih/xml/BILLS-119hr11453ih.xml) | A commission of five members could in an emergency, "by majority vote," order "temporarily suspending deployment or distribution of model weights." |

[Every quotation with its address](tables/the_words.tsv).

## What people answered in 2024

In February 2024 the Commerce Department asked the public about limits on powerful open models, docket NTIA-2023-0009. It holds 334 comments. Every one was read twice, by readers who didn't see each other's answer.

| Who | Comments | Leave them open | A binding limit | Wait, or be ready | No clear side |
| --- | ---: | ---: | ---: | ---: | ---: |
| People | 243 | **169** | **19** | 6 | 49 |
| Groups and research centers | 43 | 13 | 11 | 2 | 17 |
| Companies | 42 | 19 | 4 | 7 | 12 |

[Every comment with its answer, the sentence that decides and its address](tables/the_334_comments.tsv). Three comments came twice and count once there. In July 2024 the government advised against limits "at this time" and wanted to stay ready for them.

## What speaks against a big reading

1. **McGuire doesn't ask for a general ban.** In July: "nobody in Washington is currently pushing to ban open-weight models," and no ban on frontier open models within a year, "but open models will be subject to the same pre-release safety regulations as closed frontier models."
2. **The ban McGuire wants is on business with Chinese models,** open or closed. It "would NOT mean an individual who downloads a Chinese model on the internet and uses it would go to jail."
3. **The bill has limits.** An emergency order needs written findings that one specific model is an imminent and substantial risk of catastrophe, a court can review it, and "The Commission shall not issue a categorical ban of open-weight models under this section" stands in the section on testing. It covers closed models, too. No paper here ties McGuire to the bill.
4. **Chips first isn't everybody's order.** In our search for people and groups who want both, two of ten asked for the chips first.
5. **McGuire was one of a team** that wrote the controls.

## How to check it

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

It needs Python 3.11 or later and [Pillow](build/requirements.txt), counts the comments again, finds each quotation of the card in the table and draws the card again. Success ends with `count: PASS`. [Addresses, dates and file hashes](sources.tsv).

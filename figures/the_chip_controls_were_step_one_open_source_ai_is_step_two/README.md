# The chip controls were step one. Open-source AI is step two.

![Chris McGuire's words on limiting open-source AI, in two steps. Below, a table of what a maker can still do once a closed or an open model is out, a sentence of a House bill of December 2026, and who expects or wants one test for both.](CARD.png)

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

## The same test for both, and what an open model loses

| Once the model is out, can the maker | Closed model | Open model |
| --- | :---: | :---: |
| spot misuse and stop it | yes | no |
| repair the guardrails | yes | no |
| decide who gets in | yes | no |
| pull it back | yes | no |

The table is ours. It puts into rows what [the UK's AI Security Institute](https://www.aisi.gov.uk/blog/how-far-behind-the-frontier-are-leading-open-weight-models-on-cyber) wrote on July 17, 2026: "The same openness underpinning these benefits precludes many of the safety measures that closed model developers can use to detect and disrupt misuse, iterate on safeguards as vulnerabilities emerge, control user access and withdraw models. Once open weight models are released, these options are lost permanently: safeguards can be removed, and copies can be downloaded, redistributed, and run on private systems beyond monitoring."

**McGuire says it, too,** on July 31, 2026: "The risk with open-weight models is that because a user has access to the weights, it is relatively easy to strip out any safeguards built into the model that prevent it from performing dangerous activities."

**The House bill puts it into the test.** [H.R. 11453](https://www.govinfo.gov/content/pkg/BILLS-119hr11453ih/xml/BILLS-119hr11453ih.xml), section 204, is about "systemic-risk systems", picked by a new commission. One of six criteria is "the effectiveness and durability of safeguards." After release the developer would have to "monitor relevant capabilities, misuse, and incidents, and safeguard performance." The general duty in section 201 is smaller: a developer "shall monitor serious incidents within its knowledge". Those three words stand once in the bill, and not in section 204; why, no paper here says, and the commission writes the detailed rules. And: "Open distribution of model weights shall be evaluated in light of the reasonably foreseeable loss of safeguards." A knowing violation could cost up to "$1,000,000 per day" (section 301).

**A Senate bill would let a new office recall a model.** [S. 5856](https://www.govinfo.gov/content/pkg/BILLS-119s5856is/xml/BILLS-119s5856is.xml), the MONITOR Act, by Senator Adam Schiff, December 3, 2026. Upon a written finding "that an imminent risk of severe harm exists", the director of a new AI Assurance Office could order a developer to "restrict or recall continued deployment of an artificial intelligence model if necessary to address the identified risk" (section 10). To deploy covers making "the model weights of an artificial intelligence model available in interstate or foreign commerce to a third party for use, modification, copying, or combination with other software" (section 2). So a free download counts. The bill never names open models. Its limits: the order runs 90 days and can be renewed, the developer can ask for a hearing, and it binds the developer, its affiliates and successors, and anybody who with actual notice acts together with them. It doesn't say that every private copy has to stop. The developer can always end its own downloads.

**California's own report says what can't be done.** [The report to the governor of November 16, 2026](https://www.govops.ca.gov/wp-content/uploads/sites/11/2026/11/FINAL_-AI-Safety-in-2026-and-Beyond-v2.pdf), page 78: "The decision to openly release model weights presents further challenges, as developers generally cannot recall or shut down independently operated copies of models once their weights have been released publicly." The next sentence says that third parties with access to such models may have a responsibility to act.

**A lab that makes open models says how durable that is.** [Thinking Machines, July 31, 2026](https://thinkingmachines.ai/blog/a-safe-path-to-open-weights/): "Because open weights can be customized to strip a model of its safety training, refusal behavior cannot be treated as a durable safeguard for an open-weight release."

**The head of Anthropic wants one test for both.** [Dario Amodei, July 27, 2026](https://www.anthropic.com/news/position-open-weights-models): "All sufficiently capable models, open and closed, should go through mandatory safety testing." In the same essay, on open models: "it is very difficult to apply guardrails to them or monitor their usage, and once weights are released they cannot be withdrawn." And: "Anthropic has never advocated for a ban on open-weights models."

**California had the question in 2024.** Its bill SB 1047 asked for a "full shutdown". [The Assembly's analysis of June 18, 2024](https://apcp.assembly.ca.gov/system/files/2024-06/sb-1047-wiener-apcp-analysis_0.pdf), page 17, calls that "a source of constant consternation for the open-source community" and quotes the California Chamber of Commerce: developers "may be held liable for downstream uses over which they have no control, impeding their ability to open-source their models." The amendments: "The amendments also serve to exclude covered model derivatives that are outside of the developer's control." An unmodified copy counts as such a derivative, too (page 3). The governor vetoed the bill.

## What people answered in 2024

In February 2024 the Commerce Department asked the public about limits on powerful open models, docket NTIA-2023-0009. It holds 334 comments. Every one was read twice, by readers who didn't see each other's answer.

| Who | Comments | Leave them open | A binding limit | Wait, or be ready | No clear side |
| --- | ---: | ---: | ---: | ---: | ---: |
| People | 243 | **169** | **19** | 6 | 49 |
| Groups and research centers | 43 | 13 | 11 | 2 | 17 |
| Companies | 42 | 19 | 4 | 7 | 12 |

[Every comment with its answer, the sentence that decides and its address](tables/the_334_comments.tsv). Three comments came twice and count once there. A newer count of the people alone leaves out four more second copies and adds three researchers who wrote in their own names: 165 of 242 for leaving them open, 22 for a binding rule, on [its own page](https://github.com/kevinnbass/chip-rules-record/tree/main/figures/165_of_242_comments_told_washington_leave_ai_models_open). In July 2024 the government advised against limits "at this time" and wanted to stay ready for them.

## What speaks against a big reading

1. **McGuire doesn't ask for a general ban.** In July: "nobody in Washington is currently pushing to ban open-weight models," and no ban on frontier open models within a year, "but open models will be subject to the same pre-release safety regulations as closed frontier models."
2. **The ban McGuire wants is on business with Chinese models,** open or closed. It "would NOT mean an individual who downloads a Chinese model on the internet and uses it would go to jail."
3. **The bill has limits.** An emergency order needs written findings that one specific model is an imminent and substantial risk of catastrophe, a court can review it, and "The Commission shall not issue a categorical ban of open-weight models under this section" stands in the section on testing. It covers closed models, too. No paper here ties McGuire to the bill.
4. **An open model can be tested, too, and can pass.** The bill has no pass mark: the developer tests, is audited and files. It covers only the systems that the commission picks. In one place it is lighter for open models: section 206 asks for incident reports on a system within the developer's control. And whoever "substantially modifies and markets" a system takes over the duties for the risks of that change (section 201). In July 2026 [Thinking Machines](https://thinkingmachines.ai/blog/a-safe-path-to-open-weights/) tested two open models and released both.
5. **Testing should decide, Amodei writes,** not a judgment in advance: "Whether open models do or don't pose an increased risk, and whether that risk can be mitigated, is something that should emerge from testing, rather than be decided in advance".
6. **Chips first isn't everybody's order.** In our search for people and groups who want both, two of ten asked for the chips first.
7. **McGuire was one of a team** that wrote the controls.

## How to check it

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

It needs Python 3.11 or later and [Pillow](build/requirements.txt), counts the comments again, finds each quotation of the card in the table and draws the card again. Success ends with `count: PASS`. [Addresses, dates and file hashes](sources.tsv).

## Another version of the card

[CARD_v2.png](CARD_v2.png) makes the same point as a drawing, with its words in [ALT_v2.txt](ALT_v2.txt). It has no data of its own. The program is [build/draw_card_v2.py](build/draw_card_v2.py).

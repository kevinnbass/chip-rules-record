# A member of Anthropic's board listed 12 "tentative" ideas for American AI policy in April 2023. Five of them were in the chip bill or in a California law in December 2026, in one form or another

![Twelve numbered squares for the 12 ideas of Luke Muehlhauser's list of April 17, 2023, "12 tentative ideas for US AI policy". Numbers 2 and 3 are filled in black: in the chip bill that Congress passed. Numbers 5, 6 and 10 are filled in green: in California's AI safety law. The other seven are empty: in neither. Under them his own words, cut from the page: "most of the policies in the main text help with slowing AI progress in the future". Then three of the ideas and where they were in 2026. Number 3, "Track stocks and flows of cutting-edge chips, and license big clusters.": in the chip bill, for chips abroad, with no license for clusters in it. Number 10, "Require certain kinds of AI incident reporting": law in California, SB 53, 2025. Number 12, "Create means for rapid shutdown of large compute clusters and training runs.": passed in California, vetoed, SB 1047, 2024.](CARD__v2.png)

The older card stands beside it, [CARD.png](CARD.png). The words now say 2026; the numbers are the same.

Luke Muehlhauser worked at Open Philanthropy, the charity that is called Coefficient Giving now, and was a member of Anthropic's board when he published [12 tentative ideas for US AI policy](https://web.archive.org/web/20230601120910/https://www.openphilanthropy.org/research/12-tentative-ideas-for-us-ai-policy/) on April 17, 2023. This page holds the list against laws and bills that came after it.

**What most of the ideas do, by his own note 5:** "Moreover, I think creating the ability to slow AI progress during the most dangerous period (in the future) is more important than slowing AI progress now, and most of the policies in the main text help with slowing AI progress in the future, whereas some policies that slow AI today don't help much with slowing AI progress in the future."

**It was all said openly, and nothing here shows that anybody in Congress or in Sacramento used the list.** He wrote that none of the ideas are original to him. That an idea of the list and a law are alike is the reading of this page.

## The twelve and where they stand

As of December 23, 2026. The chip bill, S. 6088, had passed both houses of Congress. It became law on January 2, 2027.

| | The idea | Where it stands | What is different |
| ---: | --- | --- | --- |
| 1 | Export controls on the strongest AI models | A federal rule of January 2025, withdrawn | The rule covered some closed models. In May 2025 the Commerce Department announced that it rescinds the whole rule. |
| 2 | Security features built into the chips | In the chip bill | Only for chips that go abroad and only against smuggling. Nothing in the section directs a kill switch. |
| 3 | Track the chips, license big clusters of them | Tracking: in the chip bill. License for clusters: found in none of these papers | The government may keep a record of the chips abroad with their location and user. Nothing in the section is for chips in the United States. |
| 4 | A license to develop the strongest AI | No law found | In 2026 Muehlhauser said that the White House has "kind of a de facto licensing regime for model releases", so for releases and not for development. |
| 5 | Rules on locking up the models | In California's law, SB 53 | Large developers have to publish how they secure unreleased models, and to do what they publish. The law sets no standard of its own. |
| 6 | Safety tests, some of them by an independent auditor | In California's law, SB 53 | Large developers have to publish how they use third parties to assess risks. No auditor is ordered. |
| 7 | Money for research on alignment and testing | A federal program was running already | It opened in February 2023, two months before the list, and Muehlhauser's own charity was a partner in it. $10.9 million in awards were announced in October 2023. |
| 8 | Money for research on information security | No federal program found | One search on December 23, 2026 found public money for AI security in general and no program for exactly this. |
| 9 | A narrow antitrust safe harbor for work on safety | Not in the chip bill | In June 2026 Anthropic asked Congress for clearer antitrust rules, but for sharing what it sees of Chinese labs that copy its models. The word is not in the bill. |
| 10 | Reports on AI incidents | In California's law, SB 53 | Within 15 days, for critical safety incidents, by every developer of a frontier model. |
| 11 | Clear liability for harm by AI | In part in SB 1047, vetoed | The bill let the attorney general sue over deaths and damage. |
| 12 | A way to shut down large clusters and training runs fast | In SB 1047, vetoed | Passed by both houses in California in August 2024, vetoed on September 29, 2024. It would have bound developers and whoever runs the cluster. |

Numbers 2, 3, 5, 6 and 10 are the five. His words for each idea and the words of each paper are in [the_twelve.tsv](tables/the_twelve.tsv) and [quotations.tsv](tables/quotations.tsv).

- **The papers, whole:** [the chip bill](papers/S6088_enrolled.txt), [SB 53](papers/SB53_2025_chaptered.txt), [SB 1047](papers/SB1047_2024_as_passed.txt), [the veto](papers/SB1047_2024_veto_message.txt).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What it does not show:** [LIMITS.md](LIMITS.md).

## The chips

- **Idea 2:** "Require hardware security features on cutting-edge chips." What such features are good for: "to verify compliance with export controls and domestic regulations, monitor chip activity without leaking sensitive IP, limit usage (e.g. via interconnect limits), or even intervene in an emergency (e.g. remote shutdown)".
- **Idea 3:** chips over a certain threshold "should be tracked, and a license should be required to bring together large masses of them".
- **The chip bill, page 16:** every covered chip that goes abroad has "to be secured by a chip security mechanism that enables reliable verification of whether the product has been illegally diverted to destinations of concern".
- **Page 21:** the Commerce Department may "maintain a record of covered integrated circuit products and include in the record the location and current end-user of each such product".
- **Page 13, the reason that the bill gives:** "illegal diversion of advanced integrated circuits and computing hardware, particularly illegal diversion to the People's Republic of China and the Russian Federation, is a significant and growing issue".

## The off switch

- **Idea 12:** "Create means for rapid shutdown of large compute clusters and training runs."
- **SB 1047 of Senator Scott Wiener, before the training of a covered model:** "Implement the capability to promptly enact a full shutdown." Whoever runs a computing cluster had to be able to do the same for a customer's models. Governor Newsom: "I am returning Senate Bill 1047 without my signature."
- **Muehlhauser in August 2026, on emergency options such as the shutdown of data centers** ([80,000 Hours](https://80000hours.org/podcast/episodes/luke-muehlhauser-ai-safety-grantmaking-founding/)): "They all have various costs, and in many cases there's a danger created by creating them at all. It's a dicey area to work in and figure out, but I think probably we want to have some emergency brakes for AI."

## What was left off the list

Note 5 names other options that he has "purposely not mentioned" in the list, and says why:

- **Money for chip factories and for AI research:** ""US boosting" interventions, such as semiconductor manufacturing subsidies or AI R&D funding. One year ago I was weakly in favor of these policies, but recent analyses have nudged me into weakly expecting these interventions are net-negative given e.g. the likelihood that they shorten AI timelines. But more analysis could flip me back."
- **Skilled immigrants:** ""US boosting" by increasing high-skill immigration may be an exception here because it relocates rather than creates a key AI input (talent), but I'm unsure, e.g. because skilled workers may accelerate AI faster in the US than in other jurisdictions."
- **A national research cloud:** "I'd guess this is unhelpful because it accelerates AI R&D broadly and creates a larger number of people who can train dangerously large models, though the implementation details matter."
- **Export controls on chips and on the machines that make them:** "These controls have both pros and cons from my perspective, though it's worth noting that they may be a necessary complement to some of the policies I tentatively recommend in this post. For example, the controls on semiconductor manufacturing equipment help to preserve a unified supply chain to which future risk-reducing compute governance mechanisms can be applied."

The word "China" is not in the post, notes included. That is 2,110 words. "Export control" stands there 8 times ([the count](tables/words_in_the_post.tsv)).

## What speaks for Muehlhauser

- **Tentative, and his own:** "These are my own tentative opinions, not Open Philanthropy's." And in note 4: "Besides my day job at Open Philanthropy, I am also a Board member at Anthropic, though I have no shares in the company and am not compensated by it. Again, these opinions are my own, not Anthropic's."
- **Open to change:** "I might easily change my opinions in response to further analysis or further developments."
- **Not his invention:** "None of these ideas are original to me."
- **No friend of rules in general:** "I think the US generally over-regulates, and that most people underrate the enormous benefits of rapid innovation."
- **What the list is for:** "below are some of my current personal guesses about US policy options that would reduce existential risk from AI in expectation (in no order)."
- **The board:** he left it in May 2024. "Luke Muehlhauser has decided to step down from his Board role to focus on his work at Open Philanthropy." ([Anthropic](https://www.anthropic.com/news/jay-kreps-appointed-to-board-of-directors))

## Check it

```sh
python3 -IB build/count__v2.py --check
```

It looks up the words of the chip bill, of both California bills and of the veto in the papers, counts the five, and holds this page against the tables. The last line is `count: PASS`. It needs Python 3 and nothing else.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card__v2.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. `build/draw_card.py` does the same for the older card. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. `page/CUT_most.png`, `page/CUT_track.png`, `page/CUT_inc.png` and `page/CUT_stop.png` are four passages of the list, each set by a browser from the saved copy of the page, address and hash are in the `.json` beside each. The copy has no style files, so the passages stand in the browser's own type: the words are the page's, the typeface is not. On the card each part of a line has its own frame, so that the letters can be larger. The color under the words is ours. The squares are the twelve rows of `tables/the_twelve.tsv`, filled where `one_of_the_five` says yes, and the numbers are the page's own.

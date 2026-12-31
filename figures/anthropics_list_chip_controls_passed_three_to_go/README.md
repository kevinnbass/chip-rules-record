# Anthropic’s list had 4 points. Chip controls passed. Three to go.

![The four points that Anthropic printed on February 12, 2026, word for word, each with a box and where it stands. Only the third, on chips, has a check mark. Below, 324 dots for the bills of this Congress with AI, chatbots or deepfakes in the title, one of them red: it became law. Then four quotations on what comes after the chips, and three dates of 2027.](CARD.png)

**A second card, one point only:**

![Rep. Meeks: China chip bill removes the excuse for not regulating AI](CARD__v2.png)

[That card in words](ALT__v2.txt). Draw it again: `python build/bigcard.py build/card_v2.json CARD__v2.png`.

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

On February 12, 2026 Anthropic announced $20 million for a political group, Public First Action. [The announcement](https://www.anthropic.com/news/donate-public-first-action) says that the group will work with everybody "who share the same policy priorities", and lists four. The third is "smart export controls on AI chips". In December 2026 Congress passed a whole chip bill, [S. 6088](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s6088.xml), 331 to 0 in the House. The other three are rules for AI in America.

Anthropic announced $20 million for Public First Action on Feb. 12, 2026, and another $20 million on July 21. It says that its money can’t be used to influence elections. ([The second announcement](https://www.anthropic.com/news/donation-public-first-action).)

## Where the four points stand

| | The point, in short | In Congress, for example | As a law of a state |
| --- | --- | --- | --- |
| 1 | AI companies show how they handle risk | [H.R. 9925](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/hr/BILLSTATUS-119hr9925.xml), in committee since July 23, 2026 | California, New York (from January 1, 2027), Illinois (the Act from January 1, 2027, the published framework from 2028) |
| 2 | a federal framework, and no override of state laws without stronger rules | [H.R. 9363](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/hr/BILLSTATUS-119hr9363.xml), a federal center that tests AI by voluntary agreement: a full committee’s yes, 29 to 0, June 25, 2026. [S. 2938](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s2938.xml), tests as a duty: a hearing on September 30, 2026 | no state can do it |
| 3 | export controls on AI chips | [S. 6088](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s6088.xml), **passed both houses, December 20 and 21, 2026**, with the President since December 21 | no state can do it |
| 4 | biological weapons and cyberattacks | [H.R. 3029](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/hr/BILLSTATUS-119hr3029.xml), standards for the screening of DNA orders, [with words on AI](https://www.govinfo.gov/content/pkg/BILLS-119hr3029rfs/html/BILLS-119hr3029rfs.htm): passed the House on July 20, 2026. [S. 3741](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s3741.xml), screening as a duty for the sellers: out of committee since November 18, 2026, no vote of the Senate | California, on DNA orders |

The bills are examples, not all. H.R. 9363 and S. 2938 say nothing on the second half of point 2, the states’ laws. H.R. 9925 would even stop the states from making new rules of the same kind.

[The four in Anthropic’s words](tables/the_four_points.tsv) · [with bills and days](tables/where_the_four_stand.tsv) · [the state laws with their words](tables/state_laws.tsv)

## 324 bills with AI, chatbots or deepfakes in the title

| How far | Bills |
| --- | ---: |
| became law: [S. 146](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s146.xml), TAKE IT DOWN, on intimate pictures posted without consent, made by AI or not | 1 |
| passed one chamber | 12 |
| got the yes of a full committee | 26 |
| none of these | 285 |

[All 324, one by one](tables/ai_bills_of_this_congress.tsv), out of all 17,706 House and Senate bills in the government’s bulk files of December 28, 2026. A bill counts when one of its own titles, at any stage, has AI, artificial intelligence, machine learning, chatbot, deepfake or the like. By the words "AI" and "artificial intelligence" alone it’s fewer, and none of them became law: S. 146 has only "Deepfakes". A bill can pass inside another one, too: H.R. 6875, one of the 26, went into the chip bill. **Nine more laws of this Congress have words on AI somewhere in the text**, most of them giant bills like the defense act.

The chip bill has no AI in its title, so it isn’t among them. It was filed on December 20, 2026 and was through both houses on December 21. That is the last version only. It was put together out of [older bills](tables/the_older_chip_bills.tsv), filed from April 2025 to August 2026. One of them, on chips that China rents by remote access, had passed the House in January 2026, 369 to 22.

## What comes after the chips

Five people who wanted the chip controls, [with the whole sentences](tables/what_the_chips_are_for.tsv):

- **[Dario Amodei](https://darioamodei.com/essay/the-adolescence-of-technology)**, CEO of Anthropic, January 2026, weeks before the list: "That path involves slowing down the march of autocracies towards powerful AI for a few years by denying them the resources they need to build it, [...] namely chips and semiconductor manufacturing equipment. This in turn gives democratic countries a buffer that they can “spend” on building powerful AI more carefully, with more attention to its risks, while still proceeding fast enough to comfortably beat the autocracies. The race between AI companies within democracies can then be handled under the umbrella of a common legal framework, via a mixture of industry standards and regulation." And the next sentence is about the company: "Anthropic has advocated very hard for this path, by pushing for chip export controls and judicious regulation of AI, but even these seemingly common-sense proposals have largely been rejected by policymakers in the United States". Amodei calls it "a path to a slight moderation in AI development".
- **[Chris McGuire](https://www.cfr.org/articles/how-to-reach-an-ai-arms-control-deal-with-china)**, September 24, 2026, names two steps for America. The first is to cut off China from American chips. That gives "critical breathing room to take the second necessary step to create the conditions for a negotiated agreement with China: imposing some regulations on the development of U.S. frontier AI systems."
- **[Ben Buchanan](https://www.northcountrypublicradio.org/news/npr/nx-s1-6044820/how-big-a-deal-is-chinese-chip-smuggling-anyway)**, President Biden’s AI adviser, November 18, 2026. Buchanan also advises Anthropic, the host says so in the interview: "Anthropic, where you are an advisor". Asked how the new Democrats in Congress should regulate AI: "So the table-stakes move is the passing the export controls on China in statute. Hopefully, that gets done before the new Congress comes in, but we'll see. Then there's the question of: how do you manage these companies in the United States?" And: "our theory of the case, just to make it explicit, was you build a lead over China by slowing China down, and that essentially makes AI development a one-player game for democracies, and that reduces the arms race incentives that would make it hard to slow American companies down and regulate American companies." "Was": that is the theory of the Biden years. Then come four things for 2027: tests before release, evaluators inside the companies, a security standard, and slowing down.
- **[Rep. Gregory Meeks](https://www.govinfo.gov/content/pkg/CREC-2026-12-21/html/CREC-2026-12-21-pt1-PgH8119.htm)**, December 21, 2026, page H8133, closing the debate for the Democrats, hours before the vote: "For the past year, we have been told by this administration and tech billionaires that we cannot regulate the development of artificial intelligence because of China. We were told that if we regulated AI, China will win the AI race." Then: "By passing this bill, Congress removes the but-China justification for inaction. I believe this package would create a foundation for Congress to pursue commonsense AI regulations." Meeks also gives other reasons for the bill, national security first.
- **[Rep. George Whitesides](https://www.govinfo.gov/content/pkg/CREC-2026-12-21/html/CREC-2026-12-21-pt1-PgH8119.htm)**, December 21, 2026, page H8132, before the vote: "we can't get safety right if China is racing right behind us. Every month our export controls keep our most advanced chips out of our adversary's hands is a month we buy to build real safeguards here in America and keep our lead."

## What speaks against a big reading

1. **The list has no order.** Chips stand third of four, and the announcement doesn’t say what should come first. Amodei’s essay of January 2026 does: first the chips, then a legal framework at home. No paper shows that Congress followed a plan.
2. **McGuire wants both steps now.** "Taking these two steps today—closing loopholes in export controls and imposing some domestic safety regulations—would minimize short-term AI-related risks and preserve U.S. AI leadership."
3. **Buchanan wants the controls anyway.** [Asked on November 9, 2026](https://www.buzzsprout.com/2615320/episodes/20100322-biden-s-ai-policy-czar-on-the-past-present-and-future-of-ai-and-national-security) about a world without powerful AI: "would you control advanced computing chips to China? I would still say yes unambiguously".
4. **Others had other reasons.** In the House debate members spoke of China’s military, of smuggling and of winning the race.
5. **A point on a list isn’t a bill.** The list says "smart export controls" and names no bill. That the point is done is our reading.
6. **On December 28, 2026 the record has the bill with the President,** not yet as a law.

## Next

The new Congress begins on January 3, 2027. The House [will vote](https://democraticleader.house.gov/media/press-releases/speaker-designate-jeffries-house-democratic-commission-ai-and-innovation) on an AI Bill of Rights "early in the 120th Congress", says the office of its next Speaker, Hakeem Jeffries. It’s a resolution and binds no company. On February 9, 2027 the House Committee on Energy and Commerce [will hear](https://democrats-energycommerce.house.gov/media/press-releases/pallone-announces-february-9-hearing-ai-ceos) the heads of Anthropic, Google, Meta, OpenAI and SpaceX. [The dates with the words](tables/what_is_on_the_calendar.tsv).

[An older page](../four_things_on_anthropics_list_and_the_chip_bill/) has the ten months from the list to the vote, day by day, and who lobbied on the three bills.

## How to check it

Python 3.11 or later and [Pillow](build/requirements.txt). From this directory:

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

Success ends with `count: PASS`. With the saved papers, `--papers FOLDER` finds every quotation again. With the government’s two bulk files, [House](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/hr/BILLSTATUS-119-hr.zip) and [Senate](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119-s.zip), `--bills FOLDER` counts all titles from the start. Later files have more bills. [Addresses, dates and file hashes](sources.tsv).

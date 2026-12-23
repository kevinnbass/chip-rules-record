# The head of AI governance grants at Coefficient Giving says that chip controls create "a lot of hooks" for more rules on the chips. The chip bill has them on pages 20 and 21

![Are chip controls good for AI safety? Luke Muehlhauser, who leads the AI governance grants at Coefficient Giving, on a podcast, cut from the show's own transcript: "It creates a lot of hooks on requiring this or that about the chips, and that can lead to more compute governance options." Under it two cuts from the chip bill that Congress passed: page 20, the government may ask for additional mechanisms later, page 21, it may keep a record with the location and current end-user of each chip. Last, for 2027, the next bill of Rep. Bill Foster, cut from MIT Technology Review: "The new rule would require licenses to operate advanced GPUs"](CARD.png)

Coefficient Giving, until November 2025 Open Philanthropy, is the charity behind much of the work on AI safety. Luke Muehlhauser runs its grants on AI governance and international policy, and sat on the board of Anthropic until May 2024. In August 2026 a podcast asked Muehlhauser whether the export controls on chips are good for AI safety. The answer gives two reasons. The first is China. The second is what the controls make possible later.

**Muehlhauser never says that the controls were made for this, and nothing here says so.** That the bill has places for more rules is what the bill prints. That one fits the other is the reading of this page.

- **The tables:** [the places in the bill](tables/the_bill.tsv), [the grants](tables/the_grants.tsv), [every passage quoted, with its place](tables/quotations.tsv).
- **The bill, whole:** [as PDF](bill/S6088_enrolled.pdf), [as text](bill/S6088_enrolled.txt).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What it does not show:** see [LIMITS.md](LIMITS.md).

## The answer

[80,000 Hours, episode 258](https://80000hours.org/podcast/episodes/luke-muehlhauser-ai-safety-grantmaking-founding/), recorded on August 16 and 17, 2026, published on October 29. The minutes are those of the sound.

- **50:20, the host:** "Were NGO, nonprofit-y groups involved in that?"
- **Luke Muehlhauser:** "Yeah, I think very much so." Then on the controls under both administrations: "government policymakers were relying quite a lot on support from various think tanks and the analyses that they did." And: "So yeah, I think nonprofits had a big influence on that."
- **51:20, the host:** "there are people on both sides of the argument about whether export controls have been net positive or net negative for AI safety. Is that something you have a take on?"
- **Luke Muehlhauser:** "Yeah, I think it is a debatable question. It has tradeoffs. It has positive effects and negative effects."
- **The first reason, China:** "So limiting the amount of compute that goes to the most powerful authoritarian country in the world does seem kind of good from that angle."
- **52:16, the second reason:** "Then from an AI-takeover-risk angle, I think it's also helpful for that. The details of the export control regime matter a lot, but in general, these kinds of export controls will make where the chips are more trackable. It creates a lot of hooks on requiring this or that about the chips, and that can lead to more compute governance options."
- **Right behind it:** "overall I think it's probably positive for AI safety — and it's maybe the most impactful thing that has happened in AI governance."

"Compute governance" means to govern AI through the chips it runs on. "AI takeover" is Muehlhauser's word for machines that nobody controls any more.

## What the chip bill says

S. 6088 passed the Senate on December 20 and the House on December 21, 2026. "Section 4 is the Chip Security Act, which addresses chip diversions", said Representative Gregory Meeks in the debate ([Congressional Record, page H8130](https://www.govinfo.gov/content/pkg/CREC-2026-12-21/pdf/CREC-2026-12-21.pdf)). From that section ([the bill](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/pdf/BILLS-119s6088enr.pdf)):

| Page | Place | In plain words | The words of the bill |
| ---: | --- | --- | --- |
| 16 | (e)(1)(A) | Within one year Commerce shall require every covered chip that goes abroad to carry it | shall require any covered integrated circuit product that is exported, reexported, or in-country transferred to or within a foreign country to be secured by a chip security mechanism |
| 14 | (b)(2)(C) | One kind of such a mechanism | ping-based location verification through a trusted landmark server |
| 20 | (e)(2)(C)(i) | After a study within two years, Commerce may require more | require any covered integrated circuit product to incorporate the enhanced chip security mechanisms, or for additional mechanisms to be otherwise implemented |
| 20 | (e)(3)(A) | Commerce may check who has the chip and where | the ownership and location of a covered integrated circuit product that has been exported |
| 21 | (e)(3)(B) | Commerce may keep a record of them | maintain a record of covered integrated circuit products and include in the record the location and current end-user of each such product |
| 15 | (c)(1)(A) | Nothing in the section directs a kill switch | may hinder the capability or functionality of a covered integrated circuit product, such as a kill switch or geofencing mechanism |
| 15 | (c)(6) | Nothing in the section is for chips in the United States | to apply any requirements or regulations under this section to any covered integrated circuit products in the United States |

## The next rule

Representative Bill Foster of Illinois calls the chip security part his own: "Now, after a 331-0 vote in the House, my bill to address that is headed to the president's desk to become law." ([on X, December 22, 2026](https://x.com/RepBillFoster/status/2135459315930538018)). In November he had told a magazine what comes after it: "Foster told MIT Technology Review he intends to introduce new, stricter legislation in the new year that would offer a workaround. The new rule would require licenses to operate advanced GPUs, and before a GPU could connect, its valid license would need to be verified." ([MIT Technology Review](https://www.technologyreview.com/2026/11/12/1148483/nvidia-chip-tracking/)). More on that bill is on [a page of its own](../foster_next_bill_a_license_to_operate_a_gpu/).

A license for chips is an older idea. The call for proposals further down has a part on it, and asks for prototypes: "AI chips could be designed to require a valid, cryptographically-signed license to operate at full capacity. Without a valid license, chips would automatically throttle performance or disable key capabilities. Combined with location verification, this could allow automatic enforcement of export controls by denying licenses to chips located in restricted countries." "We're seeking to fund prototypes of their designs, or new designs that address flaws or ambiguities in their approaches." One of its open questions is who keeps the keys: "Private keys will be needed to sign and issue cryptographic licenses. How should those keys be stored and secured to protect against sabotage?" ([Longview Philanthropy](https://www.longview.org/request-for-proposals-on-hardware-enabled-mechanisms-hems-for-ai-verification/)). **Nothing here says that Foster has the idea from there.**

## The list for "pacing"

On August 9, 2026, a week before the recording, Muehlhauser wrote on X: "Policymakers who read the Pacing the Frontier letter will ask "What exactly would it mean to develop options for pacing the frontier of AI?" Here are 23 low-regret candidates:" ([the post](https://x.com/lukeprog/status/2086485644734312943)). The link went to a paper of the Institute for Progress, a think tank. The letter is one of over 1,000 employees of AI companies. On the podcast Muehlhauser gave its sense in these words: "We wish we could have the option to slow down. We need the government's help to create the options for how to slow down collectively." ([80,000 Hours](https://80000hours.org/podcast/episodes/luke-muehlhauser-ai-safety-grantmaking-founding/))

- **Its recommendation 16:** "Congress should also pass the Chip Security Act, which would mandate privacy-preserving location verification of AI chips to prevent smuggling." ([the paper](https://ifp.org/preparing-for-ai-research-automation/))
- **The heading over it:** "Extend the US AI lead to give the US more time and leverage to manage AI R&D automation risks"
- **What the lead would allow, by the same part:** "US companies could then shift compute resources they would otherwise use for automated AI R&D to accelerate alignment and security research, as well as commercial AI deployments that broadly benefit society."

## One technology for two jobs

On June 6, 2025 Coefficient Giving committed $4,000,000 to Longview Philanthropy for an "RFP on Hardware-Enabled Mechanisms for AI Compliance" ([its list](https://coefficientgiving.org/grants/rfp-on-hardware-enabled-mechanisms-for-ai-compliance/)). The call for proposals says what such mechanisms are good for: "For example, a location verification mechanism could allow AI chips to reliably attest to their location, enabling more effective enforcement of American export controls on AI chips. Similarly, if the US and China wanted to agree on a treaty to avoid an AI arms race, hardware-enabled mechanisms could enable verification of that agreement." And: "One unique benefit of governing chips is they can verify and enforce compliance with rules about their own use" ([Longview Philanthropy](https://www.longview.org/request-for-proposals-on-hardware-enabled-mechanisms-hems-for-ai-verification/))

On the podcast Muehlhauser said of an agreement with China to slow down: "That's the most promising path to international agreement, I think, is some kind of compute-verification stuff." And on what the program pays for: "we fund work on R&D for technical verification mechanisms that could be used in an agreement to verify that each party is abiding by the agreement." ([80,000 Hours](https://80000hours.org/podcast/episodes/luke-muehlhauser-ai-safety-grantmaking-founding/))

| Day | Given to | Name of the grant | Committed | Area on the list |
| --- | --- | --- | ---: | --- |
| 2021-10-19 | Institute for Progress | Policy Research (Predates Fund) | $1,615,000 | Abundance & Growth; Innovation Policy |
| 2023-03-15 | Institute for Progress | General Support (Predates Fund) | $9,341,660 | Abundance & Growth; Innovation Policy |
| 2025-06-06 | Longview Philanthropy | RFP on Hardware-Enabled Mechanisms for AI Compliance | $4,000,000 | Navigating Transformative AI |
| 2026-07-13 | Institute for Progress | General Support | $10,500,000 | Abundance & Growth |

The 3 grants to the Institute for Progress are $21,456,660 together. They stand under other areas than AI, and no page says that any of them paid for the paper ([the list](https://coefficientgiving.org/grants/)).

## What speaks for Muehlhauser

- **It was said openly,** on a podcast, with China as the first reason.
- **It is a guess and not a plan.** "Yeah, I think it is a debatable question. It has tradeoffs. It has positive effects and negative effects."
- **The worry is named, too.** When the host said that the controls may make China less willing to slow down together: "That's totally one of the ways that it can turn out to be net negative. That's something I worry about." And a deal with China? "It's clearly not very realistic right now."
- **The bill has limits of its own.** Page 15: nothing in the section directs a kill switch, and nothing in it is for chips in the United States.
- **The paper is careful with the word.** "Any decision to slow down AI progress should not be taken lightly." ([the paper](https://ifp.org/preparing-for-ai-research-automation/))

## Check it

```sh
python3 -IB build/count.py --check
```

It looks up every line of the bill on its page, adds up the grants, and holds this page against the tables. The last line is `count: PASS`. It needs Python 3 and nothing else.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. `page/CUT_say1.png` and `page/CUT_say2.png` are one sentence of the show's transcript, `page/CUT_next.png` is a passage of MIT Technology Review, each set by a browser from the saved page in the page's own type. `page/CUT_p20.png` and `page/CUT_p21.png` are cut from pages 20 and 21 of S. 6088 as both houses passed it, rendered from the PDF. Address, hash and place are in the `.json` beside each. On the card each line, or part of a line, has its own frame, so that the letters can be larger. The color under the words is ours. The black line parts the bill from the next one, which is not written yet: 2027 is the new year of which the article of November 2026 speaks.

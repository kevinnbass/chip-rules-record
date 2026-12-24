# In the House debate on the chip bill smuggling comes up 17 times. Jensen Huang's plan against it, given to a House committee eleven days earlier, doesn't come up once

![The House debate on the chip bill, December 21, 2026. Two large numbers: 17 times smuggling, 0 times Jensen Huang's plan against it. Below, one line from Huang's statement of December 10, A cloud provider cannot resell systems it does not own, and one from the debate, that Nvidia hid behind the supply chain it called too complicated to police.](CARD.png)

On December 10, 2026 Jensen Huang, the head of Nvidia, gave the House Intelligence Committee [a written statement](https://gsmglobalnews.com/article/d20261210-huangintel2.html). In it Nvidia changes how regional cloud companies get its newest machines, "to stop diversion and better protect our national security". On December 21 [the House debated the chip bill](https://www.govinfo.gov/content/pkg/CREC-2026-12-21/html/CREC-2026-12-21-pt1-PgH8119.htm), S. 6088, for 40 minutes. 14 members spoke, and nine of them used the word smuggling. Nobody mentioned Huang's plan. The bill passed [331 to 0](https://clerk.house.gov/evs/2026/roll382.xml).

- **The tables:** [the two numbers](tables/two_numbers.tsv), [the 17 places with their pages](tables/smuggling_in_the_debate.tsv), [member by member](tables/by_member.tsv), [the words of the plan in both papers](tables/words_of_the_plan.tsv), [every passage quoted](tables/quotations.tsv).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What it does not show:** [LIMITS.md](LIMITS.md).

## Huang's plan, December 10

- "For regional cloud providers, we plan to adopt an end-to-end compliance business model for delivering NVIDIA AI infrastructure."
- "NVIDIA will supply complete, integrated computer systems and retain ownership of them for their entire useful life, giving us visibility into where every system is and who is using it."
- "The framework will include performing periodic physical inspections and deploying NVIDIA Fleet Intelligence designed to verify GPU identity and location."
- "Cloud providers will be required to disclose end users to NVIDIA and obtain any required U.S. Department of Commerce licenses before providing access."
- "A cloud provider cannot resell systems it does not own." That sentence is about Megaspeed, the cloud company that the scandal is about.
- "Starting immediately, and in coordination with the U.S. government, we plan to offer Vera Rubin to regional cloud providers only under this framework." Vera Rubin is the newest generation.

Huang's word for it is diversion. "Smuggling" is the word of the debate and is not in the statement.

## The debate, December 21

| Member | Party, state | Smuggling | Huang's plan |
|---|---|---:|---:|
| Brian Mast | R, FL | 2 | 0 |
| Gregory Meeks | D, NY | 0 | 0 |
| Brett Guthrie | R, KY | 0 | 0 |
| Bill Foster | D, IL | 1 | 0 |
| Bill Huizenga | R, MI | 1 | 0 |
| Raja Krishnamoorthi | D, IL | 2 | 0 |
| John Moolenaar | R, MI | 3 | 0 |
| George Whitesides | D, CA | 2 | 0 |
| Michael Baumgartner | R, WA | 0 | 0 |
| James Walkinshaw | D, VA | 3 | 0 |
| Keith Self | R, TX | 2 | 0 |
| Michael McCaul | R, TX | 0 | 0 |
| Aumua Amata Radewagen | R, AS | 1 | 0 |
| Randy Fine | R, FL | 0 | 0 |
| Zoe Lofgren | D, CA | 0 | 0 |
| Sydney Kamlager-Dove | D, CA | 0 | 0 |
| **Together** |  | **17** | **0** |

Zoe Lofgren and Sydney Kamlager-Dove handed in statements, all others spoke.

How a plan is looked for that nobody names: by its own words. Each of these is in the statement, and none is in the debate.

| Words | In Huang's statement | In the debate |
|---|---:|---:|
| plan | 2 | 0 |
| ownership | 1 | 0 |
| useful life | 1 | 0 |
| inspections | 2 | 0 |
| Fleet Intelligence | 2 | 0 |
| regional cloud | 2 | 0 |
| framework | 2 | 0 |
| Vera Rubin | 2 | 0 |
| resell | 1 | 0 |
| end user | 1 | 0 |

## The three places that come nearest

- **Raja Krishnamoorthi** sits on [the committee that got the statement](https://clerk.house.gov/xml/lists/MemberData.xml). Smuggling was a subject of the speech, and so was a bill against it that Krishnamoorthi co-led: "It also includes the Chip Security Act, which I co-led with Bill Foster to require tracking safeguards against chip smuggling."
- **Keith Self** said that Nvidia "hid behind the supply chain it called too complicated to police." In the statement stands on that supply chain: "The supply chain for chips and computers is vast and complex. That complexity explains how diversion happens. It does not excuse it."
- **Gregory Meeks** spoke of what Huang had told Congress: "Nvidia CEO Jensen Huang's testimony to the Foreign Affairs Committee and others in Congress exposed his company's serious compliance failures." The plan is not mentioned there.

## What the bill does about it

The bill has rules of its own against smuggling. Bill Huizenga told the House that it does this by "requiring the development of a chip security mechanism that gives visibility to the location of those exported chips." [The bill](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/pdf/BILLS-119s6088enr.pdf) names what a seller can show, among others "periodic on-site audits or inventories" (page 13) and "ping-based location verification" (page 14). [Another page here](../the_chip_bill_and_what_huang_offered_before_the_vote/) has both side by side. What Anthropic asked Congress for in June, and what the bill has on it, is [on this page](../what_anthropic_asked_congress_for_and_the_chip_bill/).

## Check it

Open [the page of the Congressional Record](https://www.govinfo.gov/content/pkg/CREC-2026-12-21/html/CREC-2026-12-21-pt1-PgH8119.htm) and search for "smuggl". You get 20 places. The first three are in the text of the bill, which stands in front, and 17 are in the debate. Then search for "useful life", "regional cloud", "resell" or "Vera Rubin", words of Huang's plan. None of them is on the page at all. The same debate in print is in [the PDF of that day](https://www.govinfo.gov/content/pkg/CREC-2026-12-21/pdf/CREC-2026-12-21.pdf), page H8132 is its page 66.

```sh
python3 -IB build/count.py --check
```

It holds this page against its tables. With `--web` it counts both papers again on the pages of the Government Publishing Office and GSM Global, member by member. The last line is `count: PASS`.

## Who read it

The debate and the statement were read whole by Claude, an AI model made by Anthropic, and Anthropic has asked Congress for chip controls. So please search both papers yourself.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. The two lines of Huang are cut from GSM Global's page in its own type, the two of Keith Self from page H8132 of [the Congressional Record of that day](https://www.govinfo.gov/content/pkg/CREC-2026-12-21/pdf/CREC-2026-12-21.pdf), rendered from the PDF. Nothing is set anew, address and hash are in the `.json` beside each cut, the yellow under the words is ours. The two prints are not a question and its answer, Self didn't speak about Huang's plan.

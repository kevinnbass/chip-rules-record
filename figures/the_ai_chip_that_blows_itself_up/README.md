# The man who led Anthropic's first funding round gave $1,229,000 to a company whose product blows up AI chips from the inside

![Four pictures from the company's own video: a graphics card on a workbench, a flash, and the card jumps in the smoke. Under them, cut from the table of the company's tests, the result "GPU pulverized", and two lines of Jaan Tallinn's own list of donations of January 9, 2025: $682,000 and $547,000 to Earendil, $1,229,000 together. Tallinn led Anthropic's first funding round. The charge is there for somebody who opens the chip.](CARD.png)

Jaan Tallinn led [Anthropic's first funding round](https://www.anthropic.com/news/anthropic-raises-124-million-to-build-more-reliable-general-ai-systems) in May 2021. [Tallinn keeps a list of donations](https://jaan.online/philanthropy/donations.html) on a website, and two of them went to a company called Earendil on January 9, 2025: $682,000 and $547,000. [Earendil's product](https://earendil.ai/) is called SquibSink. It is a small explosive charge inside a graphics card, and it destroys the chip when somebody tampers with it.

- **The tables:** [the nine payments](tables/nine_payments.tsv), [what is down for 2026](tables/also_down_for_money.tsv), [every passage quoted](tables/quotations.tsv).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What it does not show:** [LIMITS.md](LIMITS.md).

## The product

Earendil's front page says "Instant, irreversible hardware destruction upon tampering attempts." and "Designed for large-scale implementation across GPU arrays and custom hardware configurations." It has [a video of 4 seconds](https://earendil.ai/SecureSinkLowRes.mp4): a graphics card on a workbench, a bang, and the card jumps. On safety it says "SquibSink is designed with comprehensive safety protocols for routine handling, installation, and transport."

Earendil's founder, Mehmet Sencan, [gave a talk about it](https://pretalx.com/security-bsides-las-vegas-2025/talk/NV9MUC/) at Security BSides Las Vegas on August 5, 2025. The title has the words "Detonating GPUs". "This talk argues physical destruction provides stronger guarantees than other methods", it says. The card in the tests was an Nvidia P100. In the table of eight tests the last result is "GPU pulverized". Some of the others did not work. The talk ends with thanks: "The author would like to acknowledge the financial support of the Survival and Flourishing Fund, Good Forever Foundation".

On the same day Nvidia [wrote on its blog](https://blogs.nvidia.com/blog/no-backdoors-no-kill-switches-no-spyware/): "NVIDIA GPUs do not and should not have kill switches and backdoors."

## What it is for

The talk says of the method: "It is particularly relevant in the context of emerging AI safety and governance frameworks such as FlexHEG". FlexHEG is short for a second, sealed processor beside the AI chip that watches what the chip does and can enforce rules.

A program of Speculative Technologies that took the founder in [describes the work](https://blog.spec.tech/p/meet-the-2025-brains-fellows) like this: "This hardware could encode laws restricting certain usages of AI or requiring use of safety best-practices". It would work "if the hardware itself could check usage against policies, and disable itself in the event of a violation".

A group called Atlas [says that it had the idea](https://atlasignota.org/): "Atlas identified the need for tamper-response systems to protect AI hardware, and made the case to" Mehmet Sencan "that he was the one to build them".

## The money

Nine payments on Tallinn's list are for this field, $3,569,000 together. The first two columns and the purpose are the list's own words.

| Day | To | Dollars | Purpose on the list |
| --- | --- | ---: | --- |
| August 21, 2024 | Saturn Data | 500,000 | General support grant |
| December 4, 2024 | Amodo Design | 1,094,000 | General support |
| December 11, 2024 | TamperSec | 376,000 | General support |
| December 13, 2024 | Center for Applied Rationality | 100,000 | General support for flexHEG prototyping |
| December 20, 2024 | FAR AI | 100,000 | To support the running of events, workshops, conferences, or similar, focused on the R&D of FlexHEG mechanisms |
| December 23, 2024 | Center for Applied Rationality | 100,000 | General support for flexHEG prototyping |
| January 9, 2025 | Earendil, LLC | 682,000 | General support for the Security Layers Project |
| January 9, 2025 | Earendil, LLC | 547,000 | General support for the Standards Infrastructure Project |
| January 21, 2025 | Saturn Data | 70,000 | To recognize the speed of your work on prototyping FlexHEGs leading up to IDAIS-Venice |

The grants to Amodo Design, Earendil and TamperSec came out of [one round of the Survival and Flourishing Fund](https://survivalandflourishing.fund/2024/flexhegs-recommendations) that was only about flexHEGs. The fund hands out money of Tallinn and of others. For Earendil it also lists $113,000 from Blake Borgeson. Tallinn's list ends in March 2025. For 2026 [the fund lists](https://survivalandflourishing.fund/recommendations) money of Tallinn and of Dustin Moskovitz, who was in Anthropic's first round, too: for TamperSec $274,000 and $324,000, for Atlas Computing $2,049,000 and $727,000.

## The kill switch in Tallinn's own words

The Generalist [asked Tallinn](https://www.generalist.com/p/jaan-tallinn-would-like-us-to-survive) on October 8, 2026: "You list a series of AI priorities on your website, and one of them is having a kill switch. What does that look like?" The answer: "But a kill switch that's well done is more like a dead man's switch. It's something that keeps the system, the data center or whatnot, alive as long as some criteria are met."

On Manifold [Tallinn had said](https://www.manifold1.com/episodes/jaan-tallinn-ai-risks-investments-and-agi-59/transcript) on May 2, 2024 that chips "should expect some kind of signed tokens", and that when the tokens stop, they would "turn off the rest of the, rest of the graphics card or TPU".

## The license, and a "bill of rights"

The [design paper](https://arxiv.org/abs/2506.15093) of April 2025, commissioned by a British government agency, says on page 33 that a chip could need a license that runs out, "making the license requirement effectively a remote off-switch". On page 35 it has a cure for that. "In this sense a baseline ruleset could be thought of as a "bill of rights" that guarantees that some forms of computation are always irrevocably allowed."

The chip bill, S. 6088, doesn't ask for it. Congressman Bill Foster has told a reporter about a bill with a license to run an advanced GPU: [the page on that](../foster_next_bill_a_license_to_operate_a_gpu/).

## Check it

```sh
python3 -IB build/count.py --check
python3 -IB build/count.py --web
```

The first command adds up the tables and holds this page against them. This page does not say how the charge is built. The second command also loads Tallinn's list, Earendil's page and the page of the talk and looks for the payments and the passages. The last line is `count: PASS`. It needs Python 3 and nothing else.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. The four pictures in `page/` are whole pictures of the video on Earendil's front page, unchanged. The three other cuts are one cell and two lines of the tables on the saved pages, set by a browser with the sites' own type, nothing set anew. Address and hash are in the `.json` beside each. The color under the words is ours. The two sums are taken from `tables/nine_payments.tsv`.

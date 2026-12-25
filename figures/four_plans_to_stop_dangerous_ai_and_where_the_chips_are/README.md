# Four plans to stop dangerous AI, and they're very different. But all four come to the same question: where are the chips?

![The title says, Four plans to stop dangerous AI, and they're very different. But all four come to the same question. Below it are four rows, one for each plan, with what stands out in it. A line goes from each row to one black box on the right, and the box asks, where are the chips? Under that are four prints, one from each paper, on how each plan wants to keep track of the chips, with the words on the place, the owner and the tracking marked in yellow. The small print says that none of the four is law, what speaks for them, and that the rules would hit Anthropic, too](CARD.png)

All four come from the AI safety world, and each one speaks only for itself. None of them is law. You can read all four online. The page numbers below are those of the PDF. ControlAI's draft prints a number that is one higher, and A Narrow Path one that is two lower.

| The plan | What stands out in it |
|---|---|
| [ControlAI's draft law](https://drafts.controlai.org/bill.pdf) | **Up to life in prison** |
| [MIRI's draft treaty](https://arxiv.org/pdf/2511.10783v3) | **A Chinese inspector in American data centers** |
| [PauseAI's proposal](https://pauseai.info/proposal) | **A world agency keeps the superhuman AI** |
| [A Narrow Path](https://pdf.narrowpath.co/A_Narrow_Path.pdf) | **One lab for the whole world** |

## What each plan has in it

- **ControlAI's draft law for Congress.** It wants to ban what it calls runaway machine intelligence. Nobody may "develop an AI system, fund AI development, or provide advice or assistance to another person's AI development, with intent that" such an AI is the result (page 4). Money counts, too, even without that intent: nobody may "fund AI development by an entity that the person knows is developing, or attempting to develop, runaway machine intelligence" (page 4). The draft counts a few early signs of such an AI, too, like one that does AI research by itself, to a substantial extent (page 7). The penalty, page 8: "Any individual who violates section 3(a)(1) or 3(a)(2) shall be imprisoned for any term of years or for life". So that's the most a court could give, and "any term of years" can be short. Whoever is only reckless would "be imprisoned for not more than 20 years".
- **MIRI's draft treaty for America and China.** Above a certain size it takes two signatures, page 23: "Training runs above the Monitored Threshold require explicit approval from inspectors representing the U.S. and the PRC, physically present at the training facility. Inspectors must provide written approval before training may commence. Either may withhold approval or require modifications." So in America a Chinese inspector would have to sign, and in China an American. How big is that? Page 25: such a "training run on 16 H100s would take around one week." Above a second, higher line it's banned, page 23: "Each Party agrees to not conduct training runs above these thresholds, and to not permit any entity within its jurisdiction to conduct training runs above these thresholds." There can be exceptions, for medicine or self-driving cars for example, "subject to the Executive Council’s veto power under Article III." (page 24)
- **PauseAI's proposal.** "Implement a temporary pause on the training of the most powerful general AI systems, until we know how to build them safely and keep them under democratic control." That goes by treaty. If somebody can build a safe superhuman AI later, a new world agency, the AISA, keeps it at first: "Until a deployment is agreed, the weights and access to the AI must be kept strictly under the stewardship of the AISA. The agency may use the AI to enforce the treaty against belligerent nations, but not for any other purpose."
- **A Narrow Path.** For the most advanced AI there would be "a central multilateral lab which is the only organization authorized to pursue frontier AI research." (page 64) The authors are Andrea Miotti, Tolga Bilge, Dave Kasten, James Newport (page 1). "Andrea Miotti is the founder and CEO of ControlAI", says [its own page](https://controlai.org/about). So the head of ControlAI is one of its four authors.

## Where are the chips?

| The plan | Who | What they do | How firm |
|---|---|---|---|
| ControlAI's draft law | the head of the intelligence agencies | watches how much computing power for AI there is, where it is and who owns it | a duty |
| MIRI's draft treaty | each country, for a body of the treaty | keeps a register with the place, the kind, the number and the serial numbers of the chips in every bigger cluster | a duty |
| PauseAI's proposal | a new agency of the treaty | has chip location tracking on its list of ways to check | one way of several |
| A Narrow Path | cloud companies and big data centers | track their chips, for the time being maybe with GPS trackers | a duty, the GPS trackers are a suggestion |

- **ControlAI,** page 11: "The Director of National Intelligence shall monitor the state of runaway machine intelligence precursors, both domestically and abroad." That includes "the global and national stocks of each designated runaway machine intelligence precursor resource, including geographic distribution and ownership;" The one resource that the draft names is computing power for AI, "computational capacity designed or configured primarily for artificial intelligence workloads." (page 9) The government would also set limits on how much of it "a resource provider may produce, possess, or make available to any person" (page 13)
- **MIRI,** page 26: "The register must include the location, type, quantity, serial or other unique identifiers where available, and associated interconnects of all AI chips in the CCCs." A CCC is a covered chip cluster, "a set of chips with capacity greater than 16 H100-equivalents" (page 25). "16 H100s collectively cost around $500,000 in 2025 and these are rarely owned by individuals" (page 25) Smaller sets of chips stay out of it.
- **PauseAI,** on how the agency would check: "This can be done in numerous ways : tracking GPUs , incentivizing whistleblowers, energy monitoring, data center inspections, financial intelligence, semiconductor manufacturing facility inspections, AI developer inspections, chip location tracking and chip-based reporting."
- **A Narrow Path,** page 32: whoever runs cloud services or data centers above a certain size "must obtain a license to operate these and comply with specific know-your-customer regulations as well as physical GPU tracking requirements." Page 39: "Companies will be required to track the physical hardware used in their data centers." Until the chips can do that themselves it has an idea for the time in between, companies "would use physical GPS trackers on their existing hardware to comply with tracking and security standards." (page 40)

## The chip bill in Congress is something else

In December 2026 Congress passed [S. 6088](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm). It's about chips that go abroad. One way to check in it is "ping-based location verification through a trusted landmark server utilizing secure software- or firmware-enabled mechanisms". Its reason: "implementing chip security mechanisms may help with the detection of smuggling or exploitation of advanced integrated circuits and computing hardware". And it says that nothing in that section tells the government to require a mechanism that "may hinder the capability or functionality of a covered integrated circuit product, such as a kill switch or geofencing mechanism". We found none of these four plans named in it. It isn't a plan to stop AI.

## What speaks for the four

- **Their reason isn't a small one.** They think that this kind of AI could be the end of all of us. ControlAI writes that it "poses a risk of human extinction." ([page of the draft](https://drafts.controlai.org/)). A Narrow Path writes that it "threatens humanity with extinction." (page 3) PauseAI writes of its pause: "That is the only way to ensure the safety of humanity."
- **The rules would hit Anthropic, too,** and every other company that builds the biggest AI models. MIRI, page 24: "The training limit we have suggested as a starting point is low enough that some AI models trained today would exceed it;"
- **They say what it would cost.** MIRI writes that its treaty "cedes the U.S. technological lead in AI" (page 2), and that "there does not yet exist the political will to put such an agreement in place." (page 1)
- **They printed it all openly.**

- **The tables:** [the four plans](tables/the_four_plans.tsv), [where are the chips](tables/where_are_the_chips.tsv), [every quotation](tables/quotations.tsv).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What this page does not show:** [LIMITS.md](LIMITS.md).

> **Who wrote this.** Claude, which is made by Anthropic, read the four plans and wrote this page. Anthropic would have to live with such rules, too. Please read the plans yourself, the addresses are here.

## Check it

```sh
python3 -IB build/count.py --check
```

It holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources, the PDFs by their page. That needs the program `pdftotext`.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. The four rows are the rows of [the_four_plans.tsv](tables/the_four_plans.tsv), and the program refuses if there are more or fewer. The box holds our question, it isn't in the papers in these words. Each print is one whole sentence of its paper, three as `pdftoppm` draws the saved PDFs (pages 11, 26 and 39), PauseAI's as a browser shows the saved page. In ControlAI's draft it's a point of a list, and the gray behind it is a piece of the word DRAFT across the page. The yellow is ours. The `.json` beside each print has its source, its hash and its places.

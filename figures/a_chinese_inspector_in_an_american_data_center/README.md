# Under an AI safety group's draft treaty, a Chinese inspector could stop an American company from training a mid-sized AI in an American data center

![The title says, Under an AI safety group's draft treaty, a Chinese inspector could stop an American company from training a mid-sized AI in an American data center. Below it are three columns. Small AI is allowed, up to what 16 of Nvidia's H100 chips can do in about a week, with a tiny square. Mid-sized AI needs two signatures, and under it are two empty lines to sign, one for an American inspector and one for a Chinese inspector. Bigger AI is banned, from 100 times as much computing on, with a black square of 100 times the area. Under them is the sentence of the draft treaty, page 23, with the two inspectors and the words, either may withhold approval or require modifications, marked in yellow, and one line of the group's memo, medium-scale training must be overseen. The small print says that MIRI is an AI safety group in Berkeley, that this is a draft and the political will isn't there yet, that it works both ways, that today's AI could stay, and that exceptions are possible](CARD.png)

The group is MIRI, the Machine Intelligence Research Institute in Berkeley. The treaty would be between America and China, and other countries could join later. MIRI's [summary](https://intelligence.org/2026/05/12/summary-an-international-agreement-to-prevent-the-premature-creation-of-artificial-superintelligence/) says: "this draft is framed as a bilateral agreement between the two countries, to be later joined by other nations." It's a [draft](https://arxiv.org/pdf/2511.10783v3) and no law. The first version came in November 2025, and the page numbers here are those of the version of May 8, 2026. The authors write themselves: "Additionally, there does not yet exist the political will to put such an agreement in place." (page 1)

## The two signatures

**Page 23,** Article IV, 2(b), on training a mid-sized AI:

> Training runs above the Monitored Threshold require explicit approval from inspectors representing the U.S. and the PRC, physically present at the training facility. Inspectors must provide written approval before training may commence. Either may withhold approval or require modifications.

The PRC is China. "Either" means each of the two inspectors alone. It works both ways: in a data center in China, an American inspector would have to sign, too.

MIRI's summary says it in one sentence: "Such runs still require approval from both U.S. and Chinese inspectors onsite."

## Three sizes of AI

| The AI | Computing steps | What the draft says | Where |
|---|---|---|---|
| small | up to 10^22 | no approval | page 24, Article IV, 3 |
| mid-sized | 10^22 to 10^24 | written approval of an American and a Chinese inspector | page 23, Article IV, 2(b) |
| bigger | above 10^24 | banned, unless both countries let an exception through | page 23, Article IV, 1, and page 24, Article IV, 4 |

The numbers are computing steps, and the draft calls them FLOP. 10^22 is a 1 with 22 zeros behind it, and 10^24 is 100 times that.

- **Small,** page 24: "Each Party, and entities within its jurisdiction, may conduct training runs of less FLOP than the Monitored Threshold without oversight or approval from the CTB." The CTB is the world body that the treaty would set up.
- **The two lines,** page 5: "AI training runs above the Strict Threshold (i.e., 10^24 FLOP) are prohibited. Training runs below this threshold but above the Monitored Threshold (i.e., 10^22 FLOP) must be approved and monitored by coalition authorities. Training runs below the Monitored Threshold require no approval or monitoring."
- **How small the middle starts,** page 25: "A 10^22 FLOP (Monitored Threshold) training run on 16 H100s would take around one week." The H100 is a chip by Nvidia. On 16 of them the summary says in a note: "This is about the size of a compute cluster at a well-funded university lab." So the professor in Ohio in our post is an example. We took it from these two sentences, it isn't in the draft.
- **Exceptions,** page 24: the world body "may authorize specific carveouts for activities such as safety evaluations, self-driving vehicles, medical technology, and other activities deemed safe" But America and China each have a veto. Page 21: "The Executive Council initially consists of the United States of America and the People's Republic of China." And: "Each member of the Executive Council has veto power over decisions by the CTB."
- **The AI of today could stay.** The draft wants to stop the next ones "while preserving access to current, safe AI applications" (page 1). But on the line for the ban it says: "The training limit we have suggested as a starting point is low enough that some AI models trained today would exceed it" (page 24)

## What America would give up

Page 2 has it in the authors' own words:

> Our proposed agreement is not without tradeoffs and risks: it forgoes beneficial AI capabilities, creates some pathways for authoritarian risk (although we think less risk than the current trajectory), cedes the U.S. technological lead in AI, risks leaking sensitive information due to verification, and would impose costs on industry and financial markets.

And right behind it: "Despite these downsides, we believe this agreement is worth pursuing because the alternative of racing towards ASI poses even greater risks."

## The memo

MIRI also has a [memo of one page](https://intelligence.org/wp-content/uploads/MIRIs-International-Agreement-Plan-S-1-Pager.pdf) on the plan. The line on the middle size is: "Medium-scale training must be overseen." We searched the memo for the word "inspector", and it isn't there. It does say that America and China would sit in the council, and where to find the rest: "The full agreement text and commentary are available at intelligence.org/agreement."

## What else is in the draft

- **Chips have to move together.** From 16 H100s on, they'd have to stand in centers that the world body knows and watches (page 25).
- **Moving them takes a yes.** Page 26: "Parties provide the CTB with advance notice of any planned transfer of AI chips, whether domestic or international, no less than 14 days before the planned transfer. The CTB must approve any transfer before it proceeds." Sales between member countries have it easier, there the draft has "a presumption of approval" (page 29).
- **Force, as the last resort.** If a country is about to build a superintelligence against the rules, others could answer with "military actions to disable or destroy AI hardware" (page 43). Outside of emergencies, sanctions and the UN come first.
- **A country can leave,** with notice "12 months in advance" (page 46).

## Inspectors in the country before

America and the Soviet Union did that once, for missiles. Page 30: "Article XI of the 1987 INF allowed for thirteen years of inspections of designated facilities where intermediate-range nuclear delivery systems had previously been produced" [That treaty of 1987](https://nuke.fas.org/control/inf/text/inf.htm) says in Article XI where the inspectors stood: "Upon entry into force of this Treaty, the facilities to be inspected by continuous monitoring shall be: in accordance with subparagraph (b), for the United States of America, Hercules Plant Number 1, at Magna, Utah; in accordance with subparagraph (a), for the Union of Soviet Socialist Republics, the Votkinsk Machine Building Plant" So Soviet inspectors could stand at a plant in Utah, and American ones at a plant in Russia. They checked what came out. In the draft on AI they'd decide if anybody may start.

The draft has an example for that, too, but with a country's own inspectors. Page 32: "U.S. meat producers cannot conduct slaughter operations if inspection personnel" of the government "are not on site to oversee them."

## Who MIRI is

MIRI writes about itself: "MIRI has been warning about the extinction threat from superintelligent AI for over two decades." ([September 23, 2026](https://www.lesswrong.com/posts/jszKCKwvzfmsNetNZ/miri-s-position-on-the-ban-artificial-superintelligence-act)) Two of its best-known people, Eliezer Yudkowsky and Nate Soares, wrote the book "If Anyone Builds It, Everyone Dies". The draft begins with that book. Its four authors are others: Aaron Scher, David Abecassis, Peter Barnett and Brian Abeyta.

## What speaks for the authors

- **They think that it's about survival.** The draft names "the risk of human extinction from misaligned ASI" (page 1). Whoever believes that will pay a high price to stop it.
- **They say the price themselves,** on page 2 of 55.
- **It works both ways,** and it isn't only about signatures: each side could check the other one.
- **They thought of secrets.** Inspectors "may not remove electronic storage devices or data from the training facility" (page 23). And places that matter for national security could get "less extensive physical access for foreign inspectors" (page 32).
- **MIRI doesn't hide the inspectors.** They're in its summary, in plain words.

- **The tables:** [the three sizes](tables/the_three_sizes.tsv), [every quotation](tables/quotations.tsv).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What this page does not show:** [LIMITS.md](LIMITS.md).

> **Who wrote this.** Claude, which is made by Anthropic, read the draft and wrote this page. Anthropic builds some of the biggest AI models, so a treaty like this would hit Anthropic, too. Please read page 23 yourself, the address is here.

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

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. Each column is one row of [the_three_sizes.tsv](tables/the_three_sizes.tsv). The small square is the size at which a training needs two approvals, 10^22 computing steps, and the big one the size at which it's banned, 10^24. That's 100 times as much, and the big square has 100 times the area. The program refuses if the squares aren't to scale or if the sizes don't meet. The first print is three whole sentences of page 23, the second one a line of the group's memo, both as `pdftoppm` draws the saved file. The yellow is ours. The `.json` beside each print has its source, its hash and its places.

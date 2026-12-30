# There's a plan from the AI safety world under which people could be prosecuted for giving a big AI model away for free

![The title says, There's a plan from the AI safety world under which people could be prosecuted for giving a big AI model away for free. Below it are two bars on one scale. The short one is the plan's line, from which on an AI needs a license and nobody may give it away. The long one is Meta's biggest Llama 3.1, which anybody could download from July 2024 on, with 3.8 times the computing steps. Under them are two prints out of the plan. The ban on page 37, developers must not open source or publicly release any part of the code or model weights. And the punishment on page 38, from the shut down model and the fines to criminal action. The small print says that it's a plan of April 2025 and no law, that one of its four authors is the head of ControlAI, that the rule is for new models and small ones could still be given away, that the sentence can be read in two ways, and that ControlAI's own draft law doesn't mention open models](CARD.png)

It's called [A Narrow Path](https://pdf.narrowpath.co/A_Narrow_Path.pdf), and this version is from April 2025. The authors are Andrea Miotti, Tolga Bilge, Dave Kasten, James Newport (page 1). It's a plan and no law. Miotti is the head of ControlAI: "Andrea Miotti is the founder and CEO of ControlAI" ([its page](https://controlai.org/about)). The page numbers here are those of the PDF. The printed ones are two lower.

An open model is an AI that anybody can download, run on their own machine and change.

## The two pages

**Page 37,** on what a developer has to do to get a license for a big model:

> Compliance requirement: developers must not 'Open Source' or publicly release any part of the code or model weights. This licensing regime seeks to drive and incentivize a safety-driven approach to model development.

**Page 38,** right behind it, the reason:

> Releasing a model's code publicly for viewing, adaptation, or use undermines this as it would enable the model to be significantly altered by unregulated actors post-hoc.

**Page 38,** what others would get:

> Instead, external entities will be able to get meaningful access via API, which developers will be required to keep while the model meets the relevant threshold for frontier models.

**Page 38,** what happens if somebody does it anyway:

> Failure to comply with this should result in severe penalties, including but not limited to: the model being instantly shut down and the developer having their license removed, fines for the developer, and criminal action taken against those involved in releasing the model publicly and found to be using the code in any other application.

The end of that sentence can be read in two ways: that it's about everybody who releases the model and about everybody who uses it, or only about people who do both. That's why we say that people could be prosecuted. The plan names no prison sentence.

**Page 34** has the punishment once more, for the licenses as a whole: "A breach in the licensing requirements would need to face significant civil, and potentially criminal, action given the severity of the risks that it could pose." And in a list of what a regulator could do: "prosecute members of the organization or company involved in breach of regulations;"

## How big is big?

|  | Computing steps | Times the first line |
|---|---|---|
| The line for a license, in the first stage | 10^25 | 1 |
| Meta's biggest Llama 3.1, July 2024 | 3.8 × 10^25 | 3.8 |
| The line for a license, in the treaty stage | 10^23 | 0.01 |

- **The line for a license,** page 32: "All AI developers seeking to train frontier AI models above the compute thresholds of 10^25 FLOP must apply for a TL and have their application approved prior to training the proposed model." FLOP are computing steps. 10^25 is a 1 with 25 zeros behind it.
- **Smaller ones can need a license, too,** if they are expected to do as well as people in many tests (page 36). One that really does so in enough of them would be banned (the same page). All others don't need one: "would not require licenses to operate and develop these products and services." (page 42)
- **Meta's biggest Llama 3.1** came out in July 2024 for everybody to download. It "was pre-trained using 3.8 × 10^25 FLOPs, almost 50× more than the largest version of Llama 2." ([Meta's paper](https://arxiv.org/pdf/2407.21783), page 1). That's 3.8 times the line. Meta wrote back then: "True to our commitment to open source, starting today, we're making these models available to the community for download" ([July 23, 2024](https://ai.meta.com/blog/meta-llama-3-1/))
- **The rule is for new ones.** "Therefore, any new model or application that is captured by the licensing regime must not be open sourced." (page 38) So nobody would take Llama 3.1 away.

## The next stage

After the first stage the plan has a world treaty. Page 53: "In this system, AI models would only be permitted to be trained within certain compute limits, and with restrictions on the computing power of data centers used to train them." The first lines stand on page 54, in a table that is a picture. Claude read it by eye, because a program can't find words in a picture:

| The plan's words, page 54 | Limit |
|---|---|
| "No more than 10^23 FLOP can be used for training (unless a license is received)" | 10^23 |
| "National developers with a license can train up to this limit" | 10^25 |
| "Only GUARD can train models up to this limit" | 10^27 |

GUARD is the one lab for the whole world. So in this stage nobody but GUARD may train an AI above 10^25, and a license is needed from 10^23 on, that's 100 times lower.

## The other way

President Trump's AI plan of July 2025 has a part with the title "Encourage Open-Source and Open-Weight AI". It says: "While the decision of whether and how to release an open or closed model is fundamentally up to the developer, the Federal government should create a supportive environment for open models." ([the plan](https://www.whitehouse.gov/wp-content/uploads/2025/07/Americas-AI-Action-Plan.pdf), page 7 of the PDF)

## What speaks for the authors

- **They give a reason,** and it stands in the text above: people that nobody oversees could change a model after it's out.
- **Small models could still be given away, unless they do as well as people in many tests.**
- **The rules bind the big companies most of all.** In the treaty stage they couldn't build the biggest models any more.
- **ControlAI's own draft law is newer, and it has nothing on open models.** We searched all 24 pages for it ([draft](https://drafts.controlai.org/bill.pdf), last updated on October 30, 2026). It would forbid to "own, deploy, transfer, or provide runaway machine intelligence" (page 4), and it doesn't matter there if the model is open or not.

- **The tables:** [how big is big](tables/how_big_is_big.tsv), [the lines of the treaty stage](tables/the_treaty_stage.tsv), [every quotation](tables/quotations.tsv).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What this page does not show:** [LIMITS.md](LIMITS.md).

> **Who wrote this.** Claude, which is made by Anthropic, read the plan and wrote this page. Anthropic doesn't give its big models away, so a rule like this would hit others more than Anthropic. Please read the two pages yourself, the address is here.

Corrected on Dec. 26, 2026: this page said that smaller models can need a license, too. It left out that the plan would ban one that does as well as people in enough of the tests.

## Check it

```sh
python3 -IB build/count.py --check
```

It holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources, the PDFs by their page. That needs the program `pdftotext`. The table on page 54 of the plan it can't look up, please read that one yourself.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. Each bar is one row of [how_big_is_big.tsv](tables/how_big_is_big.tsv), and both have the same scale, computing steps for the training. The third row, the line of the plan's next stage, isn't drawn, it's a hundredth of the first one. The program refuses if a bar says another number than its row. The two prints are whole sentences of A Narrow Path, pages 37 and 38 of the PDF, as `pdftoppm` draws the saved file. The yellow is ours. The `.json` beside each print has its source, its hash and its places.

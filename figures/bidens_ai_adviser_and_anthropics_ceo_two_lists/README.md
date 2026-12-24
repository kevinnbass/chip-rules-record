# Biden's AI adviser wants five AI laws from the new Democratic Congress. Four of them are on the list of Anthropic's CEO, too

![Two numbered lists side by side. Ben Buchanan, Biden's AI adviser, who advises Anthropic now: 1 "mandatory pre-deployment testing", 2 "embedded evaluators in the companies", 3 "cybersecurity standards", 4 "ban full recursive self-improvement", 5 "pace the frontier". Dario Amodei, the head of Anthropic: 1 "risk assessment requirements", 2 "testing and auditing", 3 "embedded evaluators", 4 "speed limits to prevent full recursive self-improvement", 5 "pacing the frontier of AI". Four lines join 1 with 2, 2 with 3, 4 with 4 and 5 with 5, what is left over is gray. Below, cut from the show's own transcript of December 15, 2026, what Buchanan's fifth is for: "A fifth one is I'd be in support of some kind of mechanism to 'pace the frontier,' as it's called, basically to force the companies to slow down so that we have more time to adjust."](CARD.png)

Ben Buchanan was President Biden's special adviser for AI and advises Anthropic now. In [an interview](https://writing.yaschamounk.com/p/ben-buchanan) that came out on December 15, 2026 Buchanan counts off five things that the new Congress should do. On November 30, 2026 Dario Amodei, the CEO of Anthropic, had published [a paper](https://darioamodei.com/post/we-must-pace-the-frontier-part-2) with five principles for AI laws. Four of the five are about the same thing.

| | Ben Buchanan, December 15 | Dario Amodei, November 30 |
| --- | --- | --- |
| testing | 1. mandatory pre-deployment testing | 2. testing and auditing |
| evaluators inside the companies | 2. embedded evaluators in the companies | 3. embedded evaluators |
| AI that builds AI | 4. ban full recursive self-improvement | 4. speed limits to prevent full recursive self-improvement |
| pace | 5. some kind of mechanism to "pace the frontier," | 5. pacing the frontier of AI |
| security | 3. cybersecurity standards | not on this list |
| risk papers | not on this list | 1. risk assessment requirements |

The numbers are the place on each list. The words on the right are from one sentence of the paper that names all five.

- **The tables:** [the two lists](tables/the_two_lists.tsv), [every passage quoted, word for word](tables/quotations.tsv).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What it does not show:** [LIMITS.md](LIMITS.md).

## Buchanan's list, whole

> With the new Democratic Congress coming in, I think they should do a number of things. The first is they should set up a mechanism for the federal government to do mandatory pre-deployment testing before systems are released to the public. The second is, because there are risks that come to this technology even before release, as the Hugging Face and OpenAI incident shows, they should have embedded evaluators in the companies to make sure the development and deployment practices are safe and secure. The third is they should set cybersecurity standards such that these companies are more robust against foreign hacking. The fourth is they should ban full recursive self-improvement, this loop that would accelerate the technology very quickly but also, I think, creates real risks of not being able to understand the systems that are being created. A fifth one is I'd be in support of some kind of mechanism to "pace the frontier," as it's called, basically to force the companies to slow down so that we have more time to adjust. You can go on from there, but those are five good things to get started that I would support happening tomorrow.

The host asks whether President Trump would veto such laws. Buchanan says that the political part is the one to worry about, and goes on:

> I feel better about that than ever before, given the results of the election, given how many voters voted on AI and said it was important to them, also given the ways in which state laws are being passed, and this movement in states where you don't have Donald Trump's veto pen pushing on some of the regulatory fronts that I just mentioned.

## Amodei's list

> In this essay, I suggest an early outline of possible frontier AI legislation focused on five principles: risk assessment requirements, testing and auditing, embedded evaluators, speed limits to prevent full recursive self-improvement, and pacing the frontier of AI.

How each of the five begins:

> Risk Assessment Requirements. Anthropic has long advocated for risk assessment requirements on commercially released models.
>
> Testing and Auditing. In addition to risk assessments by the company itself, frontier AI models should go through rigorous, mandatory testing by government agencies and/or third-party organizations they license.
>
> Embedded Evaluators with Employee-Like Access. All frontier AI companies should be required to grant roughly employee-like access to embedded evaluators who can independently assess whether the company's safety practices and risk controls are adequate, and verify that they operate as described.
>
> A Speed Limit to Prevent Full RSI. Recursive self-improvement (RSI) — the process of using AI models to improve the next generation of AI models — has quickly gained attention in AI policy.
>
> Pacing the Frontier. In my September essay on pacing the frontier, I suggested that legislation should moderate the rate at which AI capabilities advance across the industry.

"To force the companies to slow down" is Buchanan's sentence alone. On the fifth principle Amodei names two ways, (a) a limit on computing power and (b) a stop for models that reach a certain capability without the safety for it, and writes: "Although I remain open to both, I am currently more enthusiastic about (b), because it more directly incentivizes making models safer, rather than merely slowing the development of models that may or may not be safe."

On the fourth the paper says further: "A promising proposal for doing so is to impose a "waiting period" — set at perhaps 60 to 90 days initially, with discretion for a qualified agency (see below) to increase it substantially". And to the second belongs security: "Included in this testing and auditing should be red teaming (that is, strong adversarial testing) of companies' protection of model weights and algorithmic secrets, since theft of these poses national security risks."

## The other half: China

In the same interview the host, Yascha Mounk, asks how America can rush ahead and be able to slow down. Buchanan:

> I didn't say rushing. I think this is very important, which is, I said build a lead for the United States, and the mechanism we use to build that lead is slowing down China. [...] It's possible to proceed at a fairly deliberate pace, regulating our companies carefully, and yet still enjoy a very significant lead, because we can essentially make this a one-player game at the frontier of AI. That's the policy for which we advocated.

Amodei's paper puts both halves together:

> We can get the best of both worlds by combining carefully designed domestic regulation of AI with strong export controls blocking the shipment of chips and semiconductor equipment to China, blocks on remote access to datacenters by China, and strong security to protect model weights and algorithmic secrets and crack down on distillation

## Who says what about whom

Buchanan says in the interview, in a later answer: "One of the things I support as an interim measure is a waiting period between the completion of a trained system and the use of that system in creating a more powerful system. Anthropic is a company that I advise. They've said that they support this." Amodei's paper has such a waiting period, too, under the fourth principle. And on AI in general: "I am not a cheerleader for this technology. I'm very worried about this technology. I think we need to aggressively regulate the companies, but I also think it's important that the United States be able to be in the lead on this technology".

More from the same people: [the plan behind the chip rules, in Buchanan's words](../buchanan_deny_china_then_slow_down_the_united_states/), [Amodei's essay and the visit to Buchanan at the White House](../amodeis_essay_and_the_visit_to_buchanan/).

## Check it

```sh
python3 -IB build/count.py --check
python3 -IB build/count.py --web
```

The last line is `count: PASS`. It needs Python 3 and nothing else. The first command holds this page against the tables. The second also loads the interview and the paper and looks up every passage in them.

## Who read it

The interview and the paper were read by Claude, an AI model made by Anthropic, the company that this page is about. Every passage on this page was found again in the saved pages by a program.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. `page/CUT_five.png` is one whole sentence of the interview, set by a browser from the saved page of The Good Fight with the site's own type, nothing set anew. Address and hash are in the `.json` beside it. On the card each line has its own frame, and the color under the words is ours. The two lists and the lines between them are drawn from `tables/the_two_lists.tsv`, the words from `tables/quotations.tsv`.

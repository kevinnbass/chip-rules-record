# Amazon owns more than 14 percent of Anthropic. Its CEO says that it's "very dangerous" to have all the power over AI in just a couple of companies, and he doesn't think that we'll want governments to do the checking

![The title says, Amazon owns 14.6 percent of Anthropic. Its CEO says that it's "very dangerous" to have all the power over AI in just a couple of companies. A bar shows what Amazon owns of Anthropic, by the prospectus of November 18, 2026, 14.6% now and 23.6% if all its notes were turned into shares. Is it dangerous? Andy Jassy, Amazon's CEO, on the All-In podcast, December 16, 2026, says, Having all that power invested in just a couple of companies is very dangerous. Who should check new models? Andy Jassy says, I don't think we're going to want governments doing it. Dario Amodei, Anthropic's CEO, writes on July 27, 2026, All sufficiently capable models, open and closed, should go through mandatory safety testing. Ban open models? Andy Jassy says, we will be making a huge mistake as a country if we fall prey to legislating out open models. Dario Amodei writes, Anthropic has never advocated for a ban on open-weights models. The small print says that Jassy wants new models checked, too, but by the industry and not by governments, that Amodei is against a ban on open models and Jassy says that he believes him, that small models would be exempt by the proposals that Amodei praises, that Amazon sells an open model of its own, and that Jassy's words are from a machine's transcript](CARD.png)

**A new card, one point only:**

![Amazon's CEO: AI power in a couple of companies is "very dangerous"](CARD__v3.png)

[That card in words](ALT__v3.txt). Draw it again: `python build/bigcard.py build/card_v3.json CARD__v3.png`.

| Question | Who | In his own words |
|---|---|---|
| Is it dangerous? | Andy Jassy, Amazon, December 16, 2026 | ["Having all that power invested in just a couple of companies is very dangerous."](https://podcasts.happyscribe.com/all-in-with-chamath-jason-sacks-friedberg/andy-jassy-amazon-s-ai-buildout-1t-aws-open-source-nyc-vs-amazon-the-data-center-fight) |
| Who should check new models? | Andy Jassy, Amazon, December 16, 2026 | ["I don't think we're going to want governments doing it"](https://podcasts.happyscribe.com/all-in-with-chamath-jason-sacks-friedberg/andy-jassy-amazon-s-ai-buildout-1t-aws-open-source-nyc-vs-amazon-the-data-center-fight) |
| Who should check new models? | Dario Amodei, Anthropic, July 27, 2026 | ["All sufficiently capable models, open and closed, should go through mandatory safety testing."](https://www.anthropic.com/news/position-open-weights-models) |
| Ban open models? | Andy Jassy, Amazon, December 16, 2026 | ["we will be making a huge mistake as a country if we fall prey to legislating out open models"](https://podcasts.happyscribe.com/all-in-with-chamath-jason-sacks-friedberg/andy-jassy-amazon-s-ai-buildout-1t-aws-open-source-nyc-vs-amazon-the-data-center-fight) |
| Ban open models? | Dario Amodei, Anthropic, July 27, 2026 | ["Anthropic has never advocated for a ban on open-weights models."](https://www.anthropic.com/news/position-open-weights-models) |

## Andy Jassy, December 2026

Andy Jassy runs Amazon. In an interview for the All-In podcast that came out on December 16, 2026, David Friedberg asked him what happens to the world if open AI models are regulated away. Those are models that anybody can download and run. Jassy, by [the transcript on Happy Scribe](https://podcasts.happyscribe.com/all-in-with-chamath-jason-sacks-friedberg/andy-jassy-amazon-s-ai-buildout-1t-aws-open-source-nyc-vs-amazon-the-data-center-fight):

> Having all that power invested in just a couple of companies is very dangerous.

> It's dangerous in every imaginable way. It's dangerous from a security perspective, from a control perspective, from an affordability perspective, from a decision-making perspective, from a pace of innovation perspective.

> We will not like a world where there's really just two or three players in that space.

And on the open models:

> I think it would be a very significant mistake to get rid of or to legislate out open-weights models.

> And we will be making a huge mistake as a country if we fall prey to legislating out open models.

Then Friedberg came to Anthropic. He said that Amazon owns "20 to 25 percent" of it. The prospectus has two numbers for that, 14.6 and 23.6, see below. Jassy on Anthropic's CEO:

> I think he would tell you that he actually believes there should be open-weights models. I don't actually believe that he thinks there shouldn't be.

And in the same answer, on who should check the models:

> And I really believe the industry needs to stop talking about it and do something about it.

> Needs to get together and do something about it because I don't think we're going to want governments doing it because the industry is going to know more about where the real risks are.

So Jassy wants new models looked at before they come out, too:

> we need a way for there to be a small group of people that can vet those models.

And a few sentences later:

> They can find some of the escapes from the guardrails before those models are out in the open.

He doesn't say who picks that small group of people.

## Dario Amodei, July 2026

Dario Amodei runs Anthropic. On July 27, 2026 he published [Anthropic's position on open-weights models](https://www.anthropic.com/news/position-open-weights-models):

> Anthropic has never advocated for a ban on open-weights models.

> Open-weights models that don't have dangerous capabilities are a public good

His third point:

> All sufficiently capable models, open and closed, should go through mandatory safety testing.

He says that recent proposals of the industry come close to that, with tests for the most capable models only,

> while exempting less capable models, such as those from startups and academia, entirely

And he writes that this is close to a consensus:

> I have been heartened both that the Trump administration has moved in this direction in recent months, and by recent industry proposals

And at the end:

> We should instead focus on keeping powerful chips out of authoritarian hands, stopping industrial-scale distillation, and requiring safety testing of all sufficiently capable models, open and closed.

He has two worries about open models. It's hard to put guardrails on them, and "once weights are released they cannot be withdrawn". A model that's good enough could be used for cyberattacks or biological attacks. He doesn't write there that the government itself has to run the tests.

## What Amazon owns

[Anthropic's prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) of November 18, 2026, page 22, on the shares after the sale, as of September 30, 2026:

> representing 34.4% and 31.5% of our outstanding Class N common stock, respectively, and 14.6% and 13.4% of our outstanding capital stock, respectively.

It says that this is class N stock for Amazon and Google. On page 21:

> Shares of our Class N common stock have no voting rights, except as otherwise required by law.

That is without the 147,000,000 extra shares that the banks could buy. They bought all of them ([Anthropic, November 20, 2026](https://www.anthropic.com/news/ipo-close)). Page 20 of the prospectus counts 13,366,642,276 shares for that case. Amazon's 1,936,452,353 of them are 14.5 percent. The first card still has the 14.6 of the prospectus.

Amazon also has notes that can be turned into more shares. They aren't in either number. The next sentence on page 22 says what it would be

> if the Amazon Notes (as defined below) were converted in full without giving effect to the ownership cap

> Amazon would hold 3,484,128,662 shares of our Class N common stock, representing 48.5% of our outstanding Class N common stock and 23.6% of our outstanding capital stock.

And it says that Amazon "has elected not to waive" that cap for the offering. So Friedberg's "20 to 25 percent" can be the number with the notes.

## What speaks for them

- **Amodei is against a ban on open models,** and Jassy says that he believes him.
- **By the proposals that Amodei praises, small models wouldn't be tested at all.**
- **Jassy wants checks before a model comes out, too.** He wants the industry to get together and do it, and Amodei wants it to be mandatory.
- **Jassy sells an open model of his own.** It's called Ergo, he praises it in the same answer, and [TIKR](https://www.tikr.com/blog/banning-open-weight-models-would-be-a-very-significant-mistake-per-andy-jassy-awss-cheaper-inference-plan-depends-on-them), a site on stocks, writes that Amazon's plan for cheaper AI leans on it.
- **Jassy doesn't expect that only two or three are left.** He thinks that in about three years there will be "about half a dozen to eight Western models that are about as good as each other", with Anthropic, OpenAI and Amazon among them.
- **Nobody asked Jassy about a law that Amodei wants.** He speaks about laws against open models.

## What is in this folder

- **The tables:** [who said what](tables/the_days.tsv), [every quotation](tables/quotations.tsv).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What this page does not show:** [LIMITS.md](LIMITS.md).

> **Who wrote this.** Claude, which is made by Anthropic, read these papers and wrote this. It's about Anthropic's own CEO and one of its biggest owners. Please read them yourself.

## Check it

```sh
python3 -IB build/count.py --check
python3 -I data/recount.py FOLDER
```

The first program holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. The second one takes the same folder, holds the percentages of Amazon and Google in the prospectus against their numbers of shares, and looks if Jassy's sentences stand in this order in the transcript. Its last line is `recount: PASS`.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. The bar is drawn from two sentences of the prospectus in [quotations.tsv](tables/quotations.tsv), its whole width is all of Anthropic's stock, and the lighter piece is what Amazon would have on top if all its notes were turned into shares. The five prints are lines of the saved pages in the browser's own plain letters, nothing is set anew, and the yellow is ours. "[...]" stands where a sentence begins earlier or goes on. Slate is Jassy and orange is Amodei. The program finds every print on its page again, holds the two shares against the numbers of shares in the prospectus, and looks if Jassy's sentences stand in this order in the transcript. The `.json` beside each print has its source, its hash and its places.

## Another version of the card

[CARD_v2.png](CARD_v2.png) makes the same point as a drawing, with its words in [ALT_v2.txt](ALT_v2.txt). It has no data of its own. The program is [build/draw_card_v2.py](build/draw_card_v2.py).

# 165 of 242 comments told Washington: Leave AI models open

**In February 2024 the Commerce Department asked the public what to do about powerful AI models that anybody can download and run. 242 different comments came from people writing for themselves. 165 said to leave such models open. 22 asked for a binding rule. 55 took neither side.**

![242 dots, one for each comment from a person: 165 leave them open, 55 on neither side, 22 a binding rule. Below, a sentence of comment 0299: "AI needs to be free and open source, not some prisoner in a corporate jail."](CARD.png)

| Who wrote | Comments | Leave them open | A binding rule | Wait, or be ready | No clear side |
|---|---:|---:|---:|---:|---:|
| People | 242 | **165** | **22** | 6 | 49 |
| Groups and research centers | 40 | 13 | 8 | 2 | 17 |
| Companies and trade groups | 42 | 19 | 4 | 7 | 12 |
| Letters that several experts signed in their own names | 2 | 1 | 0 | 1 | 0 |
| Government | 1 | 0 | 0 | 1 | 0 |
| **All** | **327** | **198** | **34** | **17** | **78** |

[Every comment, one row each](tables/one_row_a_comment.tsv), with its answer, the sentence that decides it and its address. Private people are not named there.

"A binding rule" means that the comment asks the government for a binding rule, a license, a required test or a power over the release of such models, for liability or for takedowns, now or from some line on. A few ask the government to consider one.

## In their words

| Comment | Words |
|---|---|
| [0009](https://www.regulations.gov/comment/NTIA-2023-0009-0009) | "Restricting access to open-weight models could unintentionally concentrate this power within the hands of a privileged few, essentially enabling a form of digital oligarchy." |
| [0054](https://www.regulations.gov/comment/NTIA-2023-0009-0054) | "AIs are going to get more and more important in many different areas of life, and if people aren't allowed to own them locally on their own devices, then a large part of their lives would be literally owned by corporations." |
| [0299](https://www.regulations.gov/comment/NTIA-2023-0009-0299) | "AI needs to be free and open source, not some prisoner in a corporate jail." |
| [0199](https://www.regulations.gov/comment/NTIA-2023-0009-0199), for a rule | "The United States government should impose a moratorium on making model weights widely available for AI models substantially more capable than those available as of early 2024." |

## The groups, and one donor

![40 dots, one for each group. Eight asked for a rule, three of them had been funded by Open Philanthropy. Of the 32 others it had funded six.](CARD_2.png)

Eight of the 40 groups asked for a binding rule on releasing powerful models, or asked the government to consider one. Open Philanthropy, now called Coefficient Giving, had funded three of the eight. Its [main funders](https://coefficientgiving.org/team/dustin-moskovitz/) are Cari Tuna and Dustin Moskovitz, a Facebook co-founder and [early investor in Anthropic](https://www.anthropic.com/news/anthropic-raises-124-million-to-build-more-reliable-general-ai-systems).

| Groups | All | For a rule | Leave them open | Wait, or be ready | No clear side |
|---|---:|---:|---:|---:|---:|
| The donor had funded | 9 | 3 | 2 | 0 | 4 |
| The donor had not | 31 | 5 | 11 | 2 | 13 |

| The nine | Answer | Awarded by March 2024 |
|---|---|---:|
| Johns Hopkins Center for Health Security, for work on epidemics and biosecurity | a rule (to consider one) | $59,001,983 |
| Machine Intelligence Research Institute | a rule | $14,756,250 |
| Future of Life Institute | a rule | $1,912,000 |
| EleutherAI | leave them open | $2,642,273 |
| Center for Democracy and Technology | leave them open | $82,416 |
| Center for Security and Emerging Technology, Georgetown | no clear side | $105,250,000 |
| RAND | no clear side | $32,658,751 |
| OpenMined | no clear side | $6,028,320 |
| Joint letter of four groups, two of them funded | no clear side | $975,000 |

EleutherAI, with the same donor's money, wrote: "Restrictions on open-weight models are a costly intervention with comparatively little benefit." ([0291](https://www.regulations.gov/comment/NTIA-2023-0009-0291))

[The 40 groups](tables/the_40_groups.tsv) · [every award](tables/awards_before_the_comments.tsv)

## What the government answered

On July 30, 2024 the Commerce Department's report concluded "that the government should not restrict the wide availability of model weights for dual-use foundation models at this time". It wanted to keep "the option to restrict the wide availability of certain classes of model weights in the future." ([report](https://www.ntia.gov/sites/default/files/publications/ntia-ai-open-model-report.pdf))

## What speaks against a big reading

1. **It is no poll.** People who write to an agency are not a sample of the country. 57 of the 242 comments came in on one day, March 6, 2024, and 93 on the last two days, March 26 and 27. Word probably went round on a few forums, among people who already care: some comments name Reddit, Hugging Face or LessWrong. So this page counts comments and says nothing about what Americans want.
2. **The question was about strong models,** powerful enough to do serious harm, not about all open AI. The Machine Intelligence Research Institute wrote that "current AI systems likely do not pose such risks."
3. **The donor proves no order.** None of the awards names this docket, and all came before the comments. No document here says that the donor asked for a comment. Three of nine funded groups and five of 31 others are small numbers, and two of the nine argued for open models.

More, and why an older page prints 243, 169 and 19: [LIMITS.md](LIMITS.md).

## How to check

```sh
python3 -B build/count.py --check
```

It counts 242, 165, 22, 40, 8 and 3 again from the rows, adds up the awards and compares every file with [MANIFEST.sha256](MANIFEST.sha256). It fails when a row is changed. `--selftest` changes each row once in memory and shows that the count notices. `--older ../the_chip_controls_were_step_one_open_source_ai_is_step_two/tables/the_334_comments.tsv` compares row by row with the older table as it was on December 31, 2026. `python3 -B build/draw.py` draws both cards (it needs [Pillow](build/requirements.txt)).

By hand: open any address in the table and read the sentence beside it.

[Sources, days and checksums](sources.tsv) · [the cards in words](ALT.txt)

# A Chinese delivery company says it trained its AI on 50,000 Chinese chips

![Meituan's words of June 30, 2026 in Chinese and English, with "on a cluster of 50,000 Chinese-made chips" marked. Below, a passage of a report from China Telecom: a 285B-parameter model on 8,192 Ascend 910C cards.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

Meituan is best known for delivering food. Its AI is called LongCat-2.0.

## Meituan's own words

[Meituan's technology blog, June 30, 2026](https://tech.meituan.com/2026/06/30/LongCat2.0.html), in Chinese: "作为业界首个在五万卡国产算力集群上完成全流程训练与推理的万亿参数模型". In our English: "the industry’s first trillion-parameter model to complete the whole process of training and running on a cluster of 50,000 Chinese-made chips".

It was trained from scratch: "LongCat-2.0 从零开始预训练". The team began in 2023 with about a thousand chips: "LongCat 团队对国产算力的探索始于 2023 年，三年来，团队从千卡起步".

[The model's page on Hugging Face](https://huggingface.co/meituan-longcat/LongCat-2.0) has the files for download under an MIT license. It gives the size as 1.6 trillion parameters and says: "Both the full training run and the large-scale deployment are built entirely on **AI ASIC superpods**." An ASIC is a chip built for one job. That page gives no number of chips.

## China Telecom's report

[Xingchen AGI Lab, China Telecom, "TeleChat to Xing4", arXiv 2611.22115](https://arxiv.org/abs/2611.22115), version of November 29, 2026, page 1: "Together, these mechanisms support the pretraining of a 285B-parameter model on 8,192 Ascend 910C cards drawn from a large-scale production cluster". 285B is 285 billion. The Ascend 910C is Huawei's AI chip. The title of the report speaks of "domestic chips".

## What the chip rule was for

[The rule of October 2022](https://www.govinfo.gov/content/pkg/FR-2022-10-13/html/2022-21658.htm) says that the controls are meant "to limit the PRC's ability to obtain advanced computing chips or further develop AI and ``supercomputer'' capabilities for uses that are contrary to U.S. national security and foreign policy interests".

| Who | Chips | Size of the model | Whose chips |
| --- | ---: | ---: | --- |
| Meituan | 50,000 | 1.6 trillion parameters | "Chinese-made", maker not named in the post |
| China Telecom | 8,192 | 285 billion parameters | Huawei, Ascend 910C |

## What speaks against a big reading

1. **Both accounts are the companies' own.** No outside test of the chips or of their number is on this page. China Telecom made its report "in collaboration with Huawei", whose chip it is.
2. **It says nothing on how good the AI is.** Most of the scores on the model's page were measured by Meituan itself.
3. **It doesn't show that China has caught up.** The page has no count of the computing power that American companies used. The House committee's letter named below says that "the United States has accumulated roughly 75 percent of the world’s AI computing power".
4. **It doesn't show what the controls cost China.** Meituan describes breakdowns, communication faults and memory trouble on the way. With American chips it might have gone faster or cheaper.
5. **"Chinese" may mean the design and not the factory.** [The House Select Committee on China](https://chinaselectcommittee.house.gov/sites/evo-subsites/selectcommitteeontheccp.house.gov/files/evo-media-document/select-committee-h200-letter-to-lutnick-december-2025.pdf) wrote on December 12, 2025, page 2, of Huawei's Ascend 910C: "the critical components of the 910C were manufactured by Taiwan’s TSMC and South Korea’s Samsung and SK Hynix". The letter takes that from the analysts of TechInsights. That concerns China Telecom's chips. Meituan says "Chinese-made" and gives no maker and no factory.
6. **The rule wanted to limit,** not to make it impossible. It covers uses against American security, and a food delivery company isn't the Chinese military.

[Every number with its line](tables/numbers.tsv), [every quotation](tables/words.tsv).

## How to check it

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

It needs Python 3.11 or later and [Pillow](build/requirements.txt), checks the numbers and the quotations against the tables and draws the card again. Success ends with `count: PASS`. With `--papers FOLDER` it looks every number and quotation up in the saved documents (a PDF needs its text beside it, made with `pdftotext -layout`). To draw the card again: `python3 -B build/draw_card.py --write`. [Addresses, days and file hashes](sources.tsv).

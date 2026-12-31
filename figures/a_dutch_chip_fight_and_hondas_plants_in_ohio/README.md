# A fight over a Dutch chip company slowed down Honda's plants in Ohio

![Honda's words of November 7, 2025: export restrictions from China have created supply challenges for semiconductors. Below, the vehicles that Honda built in the United States in October, November and December of 2024 and 2025. November fell from 81,773 to 33,186.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

Nexperia is a chipmaker in the Netherlands with a Chinese owner, Wingtech. It makes simple chips that go into cars. The last step, cutting, packing and testing, is done mainly in China, Malaysia and the Philippines, [the Dutch minister wrote on November 19, 2025](https://zoek.officielebekendmakingen.nl/kst-32637-717.html).

## What happened, in order

| Day | What | Who says so |
| --- | --- | --- |
| September 30, 2025 | The Dutch economics minister invokes the Goods Availability Act at Nexperia. "The order imposed under the Act allows me as Minister of Economic Affairs to block decisions if they are harmful or potentially harmful to the company’s production capacity, knowledge position, or continuity". The reason: "the improper transfer of production capacity, financial resources, and intellectual property rights to a foreign entity owned by the CEO and not connected to Nexperia". | [The minister's letter to parliament, October 14, 2025, page 2](https://www.government.nl/documents/parliamentary-documents/2025/10/14/letter-to-the-parliament-on-the-invoked-goods-availability-act) |
| October 4, 2025 | "On 4 October 2025, the Chinese Ministry of Commerce issued an export control notice prohibiting Nexperia China and its subcontractors from exporting specific finished components and sub-assemblies manufactured in China." | [Nexperia, October 14, 2025](https://www.nexperia.com/about/news-events/press-releases/update-on-company-developments) |
| Later | Beijing: "the root cause of the Nexperia issue lies in the Dutch government’s improper administrative intervention in corporate operations". | [China's Ministry of Commerce](https://english.mofcom.gov.cn/News/SpokesmansRemarks/art/2025/art_3a7e44c1fd05442e8f1dd0ca6c691414.html) |
| October 28, 2025 | "In Mexico, operations have been halted since October 28, while in Canada and the United States, production adjustments have been made, reducing the daily production volume." | [Honda's questions and answers of November 7, 2025, page 2](https://global.honda/en/investors/library/financialresult/main/08/teaserItems3/016/linkList/04/link/FY202603_2Q_financial_minutes_e_2.pdf) |
| October 28, 2025 | Ohio, plants in Marysville and Anna: "Honda employees will have the option to work at impacted facilities, use their paid time off, or take time off with no pay" | [Springfield News-Sun](https://finance.yahoo.com/news/honda-reduces-production-ohio-plants-010300308.html) |
| October 31, 2025 | Greensburg, Indiana: "our Honda associates have the option to work at the impacted facilities, use their paid time off, or take time off with no pay" | [812NOW](https://www.812noww.com/post/honda-in-greensburg-reduces-production-due-to-global-supply-chain-issue) |

**Honda on the reason,** page 1 of the same questions and answers: "Regarding the semiconductor company Nexperia, export restrictions from China have created supply challenges for semiconductors. This occurred in early October, and since then, supply has been delayed." Page 5: "The semiconductor in question was sourced from a single company." For all of North America Honda counted on 110,000 fewer vehicles.

## What Honda built in the United States

| Month | 2024 | 2025 | Honda's release |
| --- | ---: | ---: | --- |
| October | 98,069 | 83,822 | [November 27, 2025](https://global.honda/en/newsroom/news/2025/c251127beng.html) |
| November | 81,773 | 33,186 | [December 25, 2025](https://global.honda/en/newsroom/news/2025/c251225eng.html) |
| December | 53,550 | 76,353 | [January 29, 2026](https://global.honda/en/newsroom/news/2026/c260129eng.html) |

November 2025 is 59% below November 2024.

## What speaks against a big reading

1. **Not every missing vehicle is due to the chip.** Honda gives no number for the United States alone, and October was already below the year before.
2. **It was short.** In December Honda built more than a year earlier. Over the three months it built 193,361 vehicles against 233,392, that is 17% fewer.
3. **It was China that stopped the exports.** The Dutch order itself didn't stop any delivery. The minister writes that it doesn't impede regular production.
4. **The Dutch minister gives reasons that have to do with how the company was run,** and writes: "I issued this order without any pressure from or consultation with any other country". A court in Amsterdam suspended the chief executive separately.
5. **Honda depended on one supplier** and says that its stock wasn't enough. That was Honda's own choice.
6. **Nexperia names an American rule of September 29, 2025, too,** that reached companies owned by blacklisted ones. Beijing's statement above names the Dutch order as the root cause. By then, it says, China had already made exceptions for chips for civilian use.
7. **Nobody counted lost wages here.** Workers had three options, and one of them was time off without pay.

[Every number with its line](tables/numbers.tsv), [every quotation](tables/words.tsv).

## How to check it

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

It needs Python 3.11 or later and [Pillow](build/requirements.txt), checks the numbers and the quotations against the tables and draws the card again. Success ends with `count: PASS`. With `--papers FOLDER` it looks every number and quotation up in the saved documents (a PDF needs its text beside it, made with `pdftotext -layout`). To draw the card again: `python3 -B build/draw_card.py --write`. [Addresses, days and file hashes](sources.tsv).

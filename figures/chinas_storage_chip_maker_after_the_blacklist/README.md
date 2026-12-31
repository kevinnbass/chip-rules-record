# Washington blacklisted China's biggest maker of storage chips in 2022. Its sales more than tripled from 2023 to 2025.

![A sentence of the analysts at TrendForce from December 2022: the company is at risk of exiting the market by 2024. Below, its sales in billion yuan: 18.7 in 2023, 45.2 in 2024, 63.2 in 2025.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

Yangtze Memory, YMTC for short, makes flash memory, the storage chips in phones, drives and servers. By its draft prospectus it was number one in China and number three in the world in the first quarter of 2026, by sales and by shipments, on figures of TrendForce: "2026 年 1-3 月公司在全球 NAND Flash 厂商中按销售金额和出货量排名，均位列全球第三、中国第一" (PDF page 22).

## The blacklist

The Biden administration put YMTC on the Entity List, the export blacklist. [The rule](https://www.govinfo.gov/content/pkg/FR-2022-12-19/html/2022-27151.htm): "This rule is effective December 16, 2022." From then on a delivery of American goods or technology needs a license, and the answer is presumed to be no.

[TrendForce, a market research firm, the same day](https://www.trendforce.com/presscenter/news/20221216-11503.html): "Chinese memory manufacturer YMTC is now at risk of exiting the market for 3D NAND Flash products by 2024 following its formal placement on the Entity List of the US Commerce Department on December 15."

## The sales since

From [YMTC's draft prospectus](https://static.sse.com.cn/stock/disclosure/announcement/c/202608/002251_20260821_7075.pdf) for its listing in Shanghai, PDF page 24 (printed 1-1-23), whole company, in units of 10,000 yuan as printed:

| Year | Sales, as printed | In billion yuan |
| --- | ---: | ---: |
| 2023 | 1,874,380.21 | 18.7 |
| 2024 | 4,520,321.51 | 45.2 |
| 2025 | 6,318,462.42 | 63.2 |

2025 is 3.37 times 2023.

**The same from the year of the blacklist on.** The prospectus begins with 2023. Gartner's estimates, printed by the Korean institute KIET, go back further, for flash memory alone:

| Year | Flash sales, million dollars | Share of the world | Where |
| --- | ---: | ---: | --- |
| 2022 | 2,090 | 3.61% | [KIET, table 3-4, PDF page 108](https://www.kiet.re.kr/upload/podata/357/63531AF3EF_1706505481585_357.pdf) |
| 2024 | 5,645 | 8.9% | [KIET, table 2-5, PDF page 43](https://www.kiet.re.kr/upload/futbrief/43/1C600F913F_1747181608116_43.pdf) |

2024 is 2.7 times 2022.

## What speaks against a big reading

1. **2023 was a weak year.** It was also the first full year on the blacklist. YMTC lost money (net result -1,918,064.00, in 10,000 yuan). It names low sales volumes and prices ("产品销量及价格处于相对低位", PDF page 180), a second line that was still being built, and high spending on research. A count that begins there looks steeper. The Gartner figures from 2022 on rise, too.
2. **Nothing here says that the blacklist made YMTC grow.** The company credits a better market, more output and better yields.
3. **The controls did bite.** The prospectus says that they made it harder for Chinese chip companies to buy equipment and materials. The next sentence says that this pushed China's makers of equipment and materials to spread out faster: "前述情况促使我国半导体关键设备和材料领域加快多元化进程" (PDF page 110).
4. **TrendForce wrote "at risk",** not that YMTC would leave the market.
5. **Without the blacklist YMTC might have grown more.** Nobody can read that off these numbers.
6. **The sales are YMTC's own figures,** from a draft prospectus. They hold a small contract business beside flash memory.

More on YMTC, by quarter, with staff and shares: [the older page in this repository](../ymtc_after_the_listing/README.md). [Every number with its line](tables/numbers.tsv), [every quotation](tables/words.tsv).

## How to check it

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

It needs Python 3.11 or later and [Pillow](build/requirements.txt), checks the numbers and the quotations against the tables and draws the card again. Success ends with `count: PASS`. With `--papers FOLDER` it looks every number and quotation up in the saved documents (a PDF needs its text beside it, made with `pdftotext -layout`). To draw the card again: `python3 -B build/draw_card.py --write`. [Addresses, days and file hashes](sources.tsv).

# Trump's accounts traded Nvidia within a week of 19 of 21 chip decisions, and of 92% of all weekdays

![Trump's accounts traded Nvidia about as often around any weekday as around chip decisions](CARD.png)

[The picture in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

**A second card, the calendar of all 429 weekdays:**

![One square a weekday, January 27, 2025 to September 17, 2026. On 394 of 429 weekdays Trump's accounts had an Nvidia trade that day or within a week](CARD__v2.png)

[That card in words](ALT_V2.txt). Each square is counted from the [106 Nvidia trades](tables/trades_decisions_weekdays.csv): 94 weekdays with a trade, 300 more within seven days of one, 35 without. One of the 106 is a note issued by Nvidia (March 3, 2026); without it the count is still 394. To draw it again: `python3 -IB build/card_v2/draw_calendar.py calendar.png`. It stops when the count is not 394 of 429.

**Question:** Did Trump's accounts trade Nvidia around his chip decisions?

They did, but about as often as around other days. They traded Nvidia on 95 days, so nearly every date has a trade close by; the last is from September 24, 2026.

President Trump's reports to the ethics office list 106 Nvidia trades since he took office, 79 of them purchases. We set them beside 21 dated decisions of the Trump administration on AI chips, from a corrected license rule in February 2025 to the opening for the United Arab Emirates in July 2026.

Nineteen of the 21 had an Nvidia trade within seven days, before or after. So did 394 of 429 weekdays. The exceptions are January 14, 2026, when Trump signed a 25% tariff on some advanced chips, and May 31, 2026, the date of guidance on the chip license rules. Within three days it was 16 of 21 decisions, and 66% of weekdays. On the day itself it was four of 21, against 22% of weekdays. In the week before, 15 of 21 had one, against 68% of weekdays. In the week after, it was 17 of 21, against 68%; so many or more would come up by chance about 15% of the time.

**Who picks the trades?** The reports don't say. The Trump Organization told [PBS](https://www.pbs.org/newshour/politics/trump-stock-trades-fuel-accusations-of-corruption-and-profiting-off-presidency) on May 28, 2026 that the holdings are in "fully discretionary accounts managed by independent third-party financial institutions" with "sole and exclusive authority over all investment decisions", and that the president and the family "receive no advance notice of trades". It said the firms use automated model portfolios, which would explain why they trade so often. A White House spokesman told [NOTUS](https://www.notus.org/money/donald-trump-stock-investments-portfolio-disclosure) that the assets are "in a trust managed by his children".

Single cases point both ways. On May 6, 2025, an account bought $1 million to $5 million of Nvidia. It was one of 226 stocks that the account bought that day (pages 316 to 323 of the annual report), with Amazon, Apple and Microsoft in the same range. The next day the Commerce Department confirmed to the press that it would replace a rule limiting chip exports, and Nvidia's stock rose 3%. [Reuters had reported the week before](https://www.koreatimes.co.kr/world/20250508/trump-administration-to-rescind-and-replace-biden-era-global-ai-chip-export-curbs) that changes to the rule were being worked on. The formal announcement came on May 13. On January 6, 2026, one bought $500,001 to $1 million, a week before the rule on H200 sales to China was filed, but 29 days after Trump had made the change public; the report marks this line "unsolicited". On April 17, 2026, one sold $1 million to $5 million, the day Cerebras made known licenses to ship its AI systems to the Emirates; that filing came in after the close of trading. But on December 4, 2025, one sold $500,001 to $1 million, four days before Trump wrote that Nvidia could ship its H200 chips to approved customers in China; that such a permission was being considered had been [in the press since late November](https://www.thestar.com.my/business/business-news/2025/11/24/us-mulls-letting-nvidia-sell-h200-chips-to-china). And on April 8, 2025, one bought $100,001 to $250,000, the day before the government told Nvidia that its H20 chips needed a license for China. Nvidia made that public on April 15.

April 8 was also the day before Trump paused most of his new tariffs. The accounts made 327 purchases that day and no sale, but nine other days in 2025 had at least as many.

Trades over $500,000: ten of 21 decisions had one within a week, against 52% of weekdays.

**[What this page does not show](LIMITS.md)**

## How it was counted

A decision is a dated public step on export licenses, export rules, a share of sales or a tariff for AI chips. Spoken words of Trump count if they name a rate, a chip or a buyer and tell something new. Seven are known from companies: three from Nvidia, three from buyers, one from Cerebras; six of these carry the day the company made it public. Rules carry the day they were filed; with the H200 rule on January 15, when it took effect, it is 18 of 21. With the end of the diffusion rule on May 7, when the plan was confirmed, none of the counts above change. With 12 wider steps, such as blacklist rules, it is 28 of 33. With 17 more that we left out, each with its reason in the table, it is 43 of 50. This page first had ten decisions and nine hits; that list missed steps its own rule takes. The weekdays run from January 27, 2025 to September 17, 2026. One account in the annual report repeats almost every line of another and is counted once.

## Sources

- [Trump's annual report, July 1, 2026](https://extapps2.oge.gov/201/Presiden.nsf/PAS+Index/69AEAA9D7455ACD585258E27002DDEE1/$FILE/Donald-J-Trump-2026-278ANNUAL.pdf); trade reports: see table
- Decisions: [H20 license](https://www.sec.gov/Archives/edgar/data/1045810/000104581025000082/nvda-20250409.htm), [end of the diffusion rule](https://www.bis.gov/press-release/department-commerce-announces-rescission-biden-era-artificial-intelligence-diffusion-rule-strengthens) ([plan confirmed on May 7](https://www.nbcsandiego.com/news/business/money-report/nvidia-shares-climb-on-report-trump-will-end-chip-export-restrictions/3820703/)), [H20 assurance](https://blogs.nvidia.com/blog/nvidia-ceo-promotes-ai-in-dc-and-china/), [15% deal](https://www.govinfo.gov/content/pkg/DCPD-202500841/html/DCPD-202500841.htm), [G42 and Humain](https://www.commerce.gov/news/press-releases/2025/11/statement-uae-and-saudi-chip-exports) ([copy](https://www.globalsecurity.org/military/library/news/2025/11/mil-251119-commerce01.htm)), [H200 post](https://truthsocial.com/api/v1/statuses/115686072737425841), [H200 rule](https://www.federalregister.gov/d/2026-00789), [chip tariff](https://www.federalregister.gov/d/2026-01052), [chip designers](https://www.federalregister.gov/d/2026-06851), [Emirates](https://www.federalregister.gov/d/2026-14132), [license correction](https://www.federalregister.gov/documents/full_text/text/2025/02/14/2025-02655.txt), [25% and higher](https://www.govinfo.gov/content/pkg/DCPD-202500276/html/DCPD-202500276.htm), [tariff memo](https://www.govinfo.gov/content/pkg/DCPD-202500470/pdf/DCPD-202500470.pdf), [path for the Emirates](https://www.govinfo.gov/content/pkg/DCPD-202500611/html/DCPD-202500611.htm), [100% chip tariff](https://www.govinfo.gov/content/pkg/DCPD-202500828/html/DCPD-202500828.htm), [Microsoft](https://blogs.microsoft.com/on-the-issues/2025/11/03/microsofts-15-2-billion-usd-investment-in-the-uae/), [Firebird](https://tools.prnewswire.com/en-us/live/20823/release/20251120EN29951), [Firebird, second license](https://www.intellinews.com/us-firm-firebird-to-expand-ai-supercomputing-hub-in-armenia-with-4bn-investment-425305/), [H200 license](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm), [Cerebras](https://www.sec.gov/Archives/edgar/data/2021728/000162828026025762/cerebras-sx1april2026.htm), [guidance](https://www.bis.gov/media/documents/bis-guidance-may-31-2026.pdf)
- [Tariff pause, order of April 9, 2025](https://www.federalregister.gov/d/2025-06462)

## How to check it

From this folder, with [these packages](build/requirements.txt):

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

The first line counts every number on the picture and in the main text again from the tables and draws the picture a second time.

- [chip_decisions.csv](tables/chip_decisions.csv)
- [trades_decisions_weekdays.csv](tables/trades_decisions_weekdays.csv)
- [sources.tsv](sources.tsv): the papers with their addresses and hashes

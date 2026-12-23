# Nvidia booked a $4.5 billion charge from the China chip rules. No study was found that measures how far the rules held back the AI models that China released

![Four rows with a number and one without. Nvidia: $4.5 billion charge. AMD: about $800 million in charges, about $360 million reversed. American processor exports to China: an estimated 56% drop. Leading AI models: a gap of seven months on average. And the months that the rules bought: no estimate](figure.png)

One side of the figure is what the rules on chips for China cost, by the companies' own filings. The other side is what has been measured of their effect: fewer processors shipped, and a gap between American and Chinese models, of which nobody was found to have measured the rules' share.

## What the record shows

- In April 2025 H20 exports to China came to need a U.S. license. ([Nvidia quarterly report on Form 10-Q for the quarter ended April 27, 2025, filed May 28, 2025](https://www.sec.gov/Archives/edgar/data/1045810/000104581025000116/nvda-20250427.htm))
- Nvidia, of Santa Clara, California, booked a $4.5 billion charge for "excess inventory and purchase obligations". ([Nvidia quarterly report on Form 10-Q for the quarter ended April 27, 2025, filed May 28, 2025](https://www.sec.gov/Archives/edgar/data/1045810/000104581025000116/nvda-20250427.htm))
- Nvidia's filing ties the charge to that license requirement. ([Nvidia quarterly report on Form 10-Q for the quarter ended April 27, 2025, filed May 28, 2025](https://www.sec.gov/Archives/edgar/data/1045810/000104581025000116/nvda-20250427.htm))
- MI308 exports to China came to need a U.S. license too, in April 2025. ([AMD annual report on Form 10-K for fiscal 2025](https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/amd-20251227.htm))
- AMD said that requirement led it to book about $800 million in "inventory and related charges". ([AMD annual report on Form 10-K for fiscal 2025](https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/amd-20251227.htm))
- AMD began shipping under licenses and reversed about $360 million. ([AMD annual report on Form 10-K for fiscal 2025](https://www.sec.gov/Archives/edgar/data/2488/000000248826000018/amd-20251227.htm))
- In October 2022 Commerce tightened the chip rules. ([Commerce Department](https://www.bis.gov/press-release/commerce-strengthens-export-controls-restrict-chinas-capability-produce-advanced-semiconductors-military))
- Kazunobu Hayakawa, an economist, estimated a 56% drop in the "quantities of processors" the U.S. exported to China and Hong Kong, against what his model estimates would have shipped otherwise. ([Kazunobu Hayakawa, discussion paper on the effects of U.S. export controls on processor exports to China](https://ir.ide.go.jp/record/2000788/files/IDP000911_001.pdf))
- Hayakawa's data run through September 2023. ([Kazunobu Hayakawa, discussion paper on the effects of U.S. export controls on processor exports to China](https://ir.ide.go.jp/record/2000788/files/IDP000911_001.pdf))
- Epoch AI's January 2026 study found that "Chinese models have trailed US capabilities by an average of seven months" since 2023. ([Epoch AI data insight of Jan. 2, 2026 comparing U.S. and Chinese models on the Epoch Capabilities Index](https://epoch.ai/data-insights/us-vs-china-eci))
- No study was found that uses the performance of models China actually released to estimate how much the chip rules since October 2022 held them back; the studies found measure exports, training runs or training compute. ([Commerce Department](https://www.bis.gov/press-release/commerce-strengthens-export-controls-restrict-chinas-capability-produce-advanced-semiconductors-military), [Kazunobu Hayakawa, discussion paper on the effects of U.S. export controls on processor exports to China](https://ir.ide.go.jp/record/2000788/files/IDP000911_001.pdf), [Alfredo Merlet, preprint on U.S. and Chinese training runs and the export-control rounds](https://doi.org/10.21203/rs.3.rs-11153363/v1), [Rahman, author abstract of an SSRN preprint as deposited at Crossref](https://api.crossref.org/works/10.2139/ssrn.7182242))

## What it does not show

- The share of the gap between American and Chinese models that is owed to the rules.
- Merlet's and Rahman's studies, held in the record as the studies searched (rows R10, R11).

All of it, and what cuts against the figure: [LIMITS.md](LIMITS.md).

## The tables and the sources

- [claims.tsv](claims.tsv): every statement with the rows it rests on
- [elements.tsv](elements.tsv): every string on the figure with its rows
- [record/numbers.tsv](record/numbers.tsv)
- [record/rows.tsv](record/rows.tsv)
- [sources.tsv](sources.tsv): all 7 sources with address, the day each was saved and SHA-256

## Check it

In this folder:

```sh
python3 -I -B build/check.py
```

It ends in a line with `PASS`. How to draw the figure again and to find the words in the sources: [REPRODUCE.md](REPRODUCE.md). What was checked before it was published: [AUDIT.md](AUDIT.md).

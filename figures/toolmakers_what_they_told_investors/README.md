# Lam Research told investors that the chip rules of October 2022 would cost it $2 billion to $2.5 billion in 2023. Four more American toolmakers gave their own numbers

![Five rows, one for each maker of chipmaking tools, with a place and what it told investors after October 7, 2022: Lam Research $2 billion to $2.5 billion, KLA, Applied Materials $490 million for one quarter, MKS $250 million to $350 million a year, Entegris about $20 million a quarter. The last row: no count of jobs lost or of security gained in the calls and filings](figure.png)

After the Commerce Department's rules of October 7, 2022 five American makers of chipmaking tools told investors what the rules would cost them. The figure has each forecast or loss from the companies' own calls and filings, and the place where the record puts their people. None of these calls and filings gives a count of jobs lost.

## What the record shows

- The Commerce rules on advanced computing and semiconductor manufacturing items took effect on October 7, 2022. ([Interim final rule on advanced computing and semiconductor manufacturing items](https://www.govinfo.gov/content/pkg/FR-2022-10-13/html/2022-21658.htm))
- After the rules, Lam Research said it had ceased shipments and support as the rules required. ([Lam Research earnings call transcript, Oct. 19, 2022](https://www.fool.com/earnings/call-transcripts/2022/10/19/lam-research-lrcx-q3-2022-earnings-call-transcript/))
- On Oct. 19, 2022, Lam estimated the calendar 2023 revenue impact of the restrictions at $2 billion to $2.5 billion. ([Lam Research earnings call transcript, Oct. 19, 2022](https://www.fool.com/earnings/call-transcripts/2022/10/19/lam-research-lrcx-q3-2022-earnings-call-transcript/))
- China was 42% of Lam revenue in fiscal 2024 and 26% in fiscal 2023. ([Lam Research annual report on Form 10-K, fiscal year ended June 30, 2024](https://www.sec.gov/Archives/edgar/data/707549/000070754924000106/lrcx-20240630.htm))
- In its quarterly report for the period ended December 31, 2024, KLA said it reduced its remaining performance obligations, which consist primarily of sales orders, by about $430 million. ([KLA quarterly report on Form 10-Q, quarter ended Dec. 31, 2024](https://www.sec.gov/Archives/edgar/data/319201/000031920125000006/klac-20241231.htm))
- KLA gave as the reason that it could not ship the products ordered by affected customers without an export license. ([KLA quarterly report on Form 10-Q, quarter ended Dec. 31, 2024](https://www.sec.gov/Archives/edgar/data/319201/000031920125000006/klac-20241231.htm))
- Applied Materials said that in its fiscal fourth quarter of 2022 the new rules reduced its Semi Systems and AGS revenue by about $280 million. ([Applied Materials earnings call transcript, Nov. 17, 2022](https://www.roic.ai/quote/AMAT%3ALN/transcripts/2022-year/4-quarter))
- On Nov. 17, 2022, Applied expected the rules to reduce that revenue by about $490 million in fiscal Q1 2023, as part of its guidance for the next quarter. ([Applied Materials earnings call transcript, Nov. 17, 2022](https://www.roic.ai/quote/AMAT%3ALN/transcripts/2022-year/4-quarter))
- MKS expected an annualized reduction of net revenues of $250 million to $350 million. ([MKS Instruments quarterly report on Form 10-Q, quarter ended Sept. 30, 2022](https://www.sec.gov/Archives/edgar/data/1049502/000095017022022565/mksi-20220930.htm))
- MKS estimated its net revenues were reduced by about $200 to $250 million in 2023 by the rules. ([MKS Instruments annual report on Form 10-K, 2023](https://www.sec.gov/Archives/edgar/data/1049502/000095017024021071/mksi-20231231.htm))
- Entegris estimated the new regulations would reduce net sales by about $20 million per quarter in 2023. ([Entegris annual report on Form 10-K, 2022](https://www.sec.gov/Archives/edgar/data/1101302/000110130223000021/entg-20221231.htm))
- The record places the toolmakers' people in Tualatin, Oregon (Lam), Milpitas, California and Ann Arbor, Michigan (KLA), Austin, Texas (Applied), Andover, Massachusetts (MKS) and Chaska, Minnesota (Entegris). ([Oregon CHIPS program report no. 4](https://www.oregon.gov/biz/Publications/ORCHIPS_Report4.pdf), [California WARN report, July 1, 2022 to June 30, 2023](https://edd.ca.gov/siteassets/files/jobs_and_training/warn/warn-report-for-7-1-2022-to-06-30-2023.pdf), [KLA press release on the opening of its Ann Arbor, Michigan headquarters](https://ir.kla.com/news-events/press-releases/detail/415/kla-announces-grand-opening-of-200-million-second), [City of Austin document 458844](https://services.austintexas.gov/edims/document.cfm?id=458844))
- A City of Austin document records that Applied Materials states it employs over 5,500 people in the Austin area. ([City of Austin document 458844](https://services.austintexas.gov/edims/document.cfm?id=458844))

## What it does not show

- A count of people at a place: a place pin marks where the record puts a company's people.

To be read with it:

- California's March 2023 layoff notice listed 72 affected KLA workers in Milpitas and gave no reason.
- Orders held up for a license are to be counted separately from orders the companies never got back.

All of it, and what cuts against the figure: [LIMITS.md](LIMITS.md).

## The tables and the sources

- [claims.tsv](claims.tsv): every statement with the rows it rests on
- [elements.tsv](elements.tsv): every string on the figure with its rows
- [record/facts.tsv](record/facts.tsv)
- [record/figure_rows.tsv](record/figure_rows.tsv)
- [sources.tsv](sources.tsv): all 16 sources with address, the day each was saved and SHA-256

## Check it

In this folder:

```sh
python3 -I -B build/check_record.py
python3 -I -B build/check_claims.py
```

Each one ends in a line with `PASS`. How to draw the figure again and to find the words in the sources: [REPRODUCE.md](REPRODUCE.md). What was checked before it was published: [AUDIT.md](AUDIT.md).

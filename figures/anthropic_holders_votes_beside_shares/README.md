# In Anthropic's own table of stockholders one share carries 50.1% of the votes. Each co-founder's Class A shares carry 1.6%

![The table of principal and selling stockholders as rows, largest vote first. On top the Founder LLC with one Class F share and a bar of 50.1%. Under it the seven co-founders with a short bar of 1.6% each, then four officers and directors at less than 1%, and the Long-Term Benefit Trust, which is left out of the votes column](figure.png)

The figure draws the table "Principal and Selling Stockholders" of Anthropic's prospectus of November 18, 2026. The votes are those "on matters submitted to stockholders generally". The one share belongs to a company of the seven co-founders themselves, so the figure shows in which share the vote sits, and not that the co-founders have little of it.

Corrected on Dec. 23, 2026: page numbers. What was wrong stands at the top of [LIMITS.md](LIMITS.md).

## What the record shows

Every line is from one paper, [Anthropic, PBC, prospectus filed under Rule 424(b)(4)](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm).

- One share, held by the seven co-founders' company, carries 50.1% of the voting power on matters submitted to stockholders generally.
- Its members, by page 255: "Our seven co-founders will initially be the sole members."
- All Class A votes together are limited to 49.9%.
- Pages 112 and 311: holders of Class A stock "generally will not be able to affect the outcome of any matter submitted to a vote of our stockholders or the election of our directors, regardless of how they vote," unless a majority of the Continuing Founders (the seven co-founders and any successors in the Founder LLC) cannot agree.
- The Trust "generally has the authority to elect and remove the Class T directors, who together will constitute a majority of the authorized members of our board of directors."
- The table's column of shares offered prints 3,378,378 on the row of each of the seven co-founders and a dash on every other holder's row (page 298).
- The cover says the selling stockholders are selling 23,648,646 shares.

## What it does not show

- More than one day. The table is "as of September 30, 2026", adjusted for the offering, with assumptions of its own (page 297).
- That the co-founders have little of the vote. With the Founder LLC they hold approximately 61.1%, without it 11.0%, by the prospectus's own sums (page 113).
- All holders. The table lists officers, directors, holders of more than 5% of a class that votes and the sellers, and it has no column for Class N stock.

All of it, and what cuts against the figure: [LIMITS.md](LIMITS.md).

## The tables and the sources

- [claims.tsv](claims.tsv): every statement with the rows it rests on
- [elements.tsv](elements.tsv): every string on the figure with its rows
- [record/facts.tsv](record/facts.tsv)
- [record/ownership_notes.tsv](record/ownership_notes.tsv)
- [record/ownership_rows.tsv](record/ownership_rows.tsv)
- [record/strings.tsv](record/strings.tsv)
- [sources.tsv](sources.tsv): its one source with address, the day it was saved and SHA-256

## Check it

In this folder:

```sh
python3 -I -B build/check_figure.py
python3 -I -B build/check_claims.py
```

Each one ends in a line with `PASS`. How to draw the figure again and to find the words in the sources: [REPRODUCE.md](REPRODUCE.md).

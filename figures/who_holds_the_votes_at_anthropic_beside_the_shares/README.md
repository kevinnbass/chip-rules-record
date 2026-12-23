# One share has 50.1% of the votes at Anthropic. 7,583,103,996 Class A shares have 49.9% together

![Two bars side by side. Left the shares after the offering: 7,583,103,996 Class A, 5,636,538,278 Class N, and one Class F share as a thin line. Right the votes: the one Class F share widens to 50.1%, all Class A shares have 49.9%, Class N has none. Below three boxes on Class E, Class T and the shares under voting proxies](figure.png)

The figure sets Anthropic's shares, class by class, beside their votes, as Anthropic's prospectus of November 18, 2026 counts them after its offering. The votes are those "on matters submitted to stockholders generally". Class N has no vote except as required by law. The one Class F share belongs to a company of the seven co-founders.

Corrected on Dec. 23, 2026: page numbers. What was wrong stands at the top of [LIMITS.md](LIMITS.md).

## What the record shows

Every line is from one paper, [Anthropic, PBC, prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm).

- Anthropic's prospectus of November 18, 2026 counts 13,219,642,276 shares of common stock to be outstanding after the offering and the concurrent private placement: 7,583,103,996 Class A, 5,636,538,278 Class N, 1 Class T, 0 Class E and 1 Class F (pages 19 and 20), without the underwriters' option.
- The one share of Class F common stock "is entitled to a fixed 50.1% of the voting power of our outstanding capital stock as of the applicable record date on matters submitted to stockholders generally." (page 298)
- The Class F share is held of record by the Founder LLC (page 300) and is voted as the Continuing Founders (the seven co-founders and any successors in the Founder LLC, page 255) determine, "with each Continuing Founder entitled to one vote" (page 299); the prospectus expects "our seven co-founders" to enter into the Founder LLC Agreement (page 299).
- All Class A stock together is limited to 49.9% of the voting power on the record date; each Class A share has one vote on all matters submitted to stockholders generally (page 298).
- Class N stock is "Not entitled to vote except as required by law" (page 16). It is "approximately 42.6% of our outstanding capital stock following the completion of this offering" (page 120), Class T, F and E left out of that count.
- Amazon and Google will hold 1,936,452,353 and 1,774,959,745 shares of Class N stock after the offering (page 121).
- The co-founders together hold "approximately" 61.1% of the voting power on matters submitted to stockholders generally counting the Founder LLC, and 11.0% without it, "based on beneficial ownership as of September 30, 2026" (page 113).
- The one share of Class T common stock is held by the Long-Term Benefit Trust, which "generally has the authority to elect and remove the Class T directors, who together will constitute a majority of the authorized members of our board of directors"; Class T is "generally not entitled to vote with respect to matters submitted to a vote of stockholders".
- No Class E share is outstanding (0 after the offering, page 20). Class E is to be issued to employees, one share for each six months worked and one for each Class A share an employee has pledged to donate through the donation matching program; the co-founders receive none; "The timing for issuing Class E common stock will be determined after the completion of this offering." (page 258)
- Class E "will not have any right to vote except on certain specified matters (or as otherwise required by law)": the Specified Class T Director, "one of the Class T director seats", where the NGC does not concur with the LTBT, and certain proposals on the terms of the LTBT and the Class T stock (pages 252 and 257).
- The prospectus says the chief executive "has the right to vote shares of our voting securities currently owned or subsequently acquired by the DAFs", two donor-advised funds, Daffy Charitable Fund and Dechomai Asset Trust (pages 292 and 293).
- The ownership table, as of September 30, 2026, lists 4,621,120 Class A "Shares subject to voting proxies" under the chief executive's name, marked as less than 1% (pages 297 and 298).
- Where the Continuing Founders cannot agree, the Class F stock "will generally be voted proportionately with the votes of our Class A common stock cast on the matter" (page 112).

## The second view

![The same bars with another headline, which adds the total of the shares and the board: the holder of one Class T share elects four of the board's seven seats](figure_b.png)

The same bars with another headline, which adds the total of the shares and the board: the holder of one Class T share elects four of the board's seven seats. Every string on it is in [elements_b.tsv](elements_b.tsv).

## What it does not show

- The vote on the directors whom the trust elects. The Class F share votes on the others.
- That the one share decides every time and for good. Where the founders cannot agree it is voted in proportion to Class A (page 112), and some time after fewer than three of them are left it is redeemed (page 255).
- Who holds the Class A stock, or where a share goes after it is given.

All of it, and what cuts against the figure: [LIMITS.md](LIMITS.md).

## The tables and the sources

- [claims.tsv](claims.tsv): every statement with the rows it rests on
- [elements.tsv](elements.tsv): every string on the figure with its rows
- [record/blocks.tsv](record/blocks.tsv)
- [record/facts.tsv](record/facts.tsv)
- [record/strings.tsv](record/strings.tsv)
- [sources.tsv](sources.tsv): all 3 sources with address, the day each was saved and SHA-256

## Check it

In this folder:

```sh
python3 -I -B build/check_figure.py
python3 -I -B build/check_claims.py
```

Each one ends in a line with `PASS`. How to draw the figure again and to find the words in the sources: [REPRODUCE.md](REPRODUCE.md).

# The defense bill text of December 8, 2026 lists all deep ultraviolet immersion machines. Its test is whether a country of concern can make enough to meet 75 percent of the demand, the number in the Senate's MATCH Act

![A table of eight provisions in four texts: H.R. 8170, S. 4281, the substitute offered in the House committee, and section 10323 of the defense bill text. A filled mark where the text has the provision, a hollow one where it has not, and the numbers 75 percent, 150 days and 240 days where the text gives one](figure.png)

The MATCH Act asks allies to match American controls on chipmaking equipment. The figure compares it in four texts, provision by provision: H.R. 8170 as introduced by Representative Michael Baumgartner, S. 4281 as introduced in the Senate, the substitute that Baumgartner offered in committee, and section 10323 of the defense bill text as posted in the House on December 8, 2026. A "country of concern" is what American law calls a covered nation. **A later text is not compared here:** S. 6088, the chip bill that Congress passed on December 21, 2026, has a MATCH Act as its section 3 ([a page on that bill](../two_votes_on_ai_and_what_amodei_asked_for/)).

## What the record shows

The four texts are [H.R. 8170, MATCH Act](https://www.govinfo.gov/content/pkg/BILLS-119hr8170ih/html/BILLS-119hr8170ih.htm), [S. 4281, MATCH Act](https://www.govinfo.gov/content/pkg/BILLS-119s4281is/html/BILLS-119s4281is.htm), [Amendment in the nature of a substitute to H.R. 8170 offered by Mr. Baumgartner of Washington](https://docs.house.gov/meetings/FA/FA00/20260422/119191/BILLS-1198170ANSih-U1.pdf), [Text of the National Defense Authorization Act for Fiscal Year 2027 posted in the House, its pages stamped December 8](https://docs.house.gov/billsthisweek/20261207/NDAA27_HR_xml.pdf).

- **Lists all deep ultraviolet immersion machines:** in H.R. 8170 as introduced, S. 4281 and section 10323; by number in his substitute.
- **Volume test, as a share of demand:** none in H.R. 8170 as introduced, 75 percent in S. 4281, none in his substitute, 75 percent in section 10323.
- **Lists cryogenic etch and cobalt deposition tools:** in H.R. 8170 as introduced and S. 4281; not in his substitute or section 10323.
- **Names them only for the review to consider:** in section 10323; not in H.R. 8170 as introduced, S. 4281 or his substitute.
- **Lists advanced hybrid and thermocompression bonding tools:** in section 10323; not in H.R. 8170 as introduced, S. 4281 or his substitute.
- **Days until the rules on U.S. equipment:** 150 days in H.R. 8170 as introduced, 150 days in S. 4281, 240 days in his substitute, 150 days in section 10323.
- **An ally that does not match: U.S. controls on its equipment:** in H.R. 8170 as introduced, S. 4281, his substitute and section 10323.
- **Ends after five years:** in H.R. 8170 as introduced, his substitute and section 10323; not in S. 4281.
- Congressman Michael Baumgartner on X, Dec. 8, 2026: "Very pleased that my MATCH act bill - to keep the world's most advanced microchip manufacturing equipment from being sold to China - is in the draft National Defense Authorization Act bill that has been released." ([Congressman Michael Baumgartner](https://x.com/RepBaumgartner/status/2130465216060371266))

## What it does not show

- That the two tests are the same. S. 4281 counts "current demand", section 10323 "current and reasonably foreseeable demand", and the section joins its list and its test with "and". Whether a machine on the list must also meet the test is left open here.
- The rest of the bill. It is section 10323 alone, there are other chip sections, and the words "MATCH Act" are not in the bill.
- Which machines are more or less advanced: no text here ranks them.
- How many machines, or how much in sales, any of the tests would reach. No text gives a count.

All of it, and what cuts against the figure: [LIMITS.md](LIMITS.md).

## The tables and the sources

- [claims.tsv](claims.tsv): every statement with the rows it rests on
- [elements.tsv](elements.tsv): every string on the figure with its rows
- [record/cells.tsv](record/cells.tsv)
- [record/comparison_rows.tsv](record/comparison_rows.tsv)
- [record/facts.tsv](record/facts.tsv)
- [record/section_rows.tsv](record/section_rows.tsv)
- [record/strings.tsv](record/strings.tsv)
- [sources.tsv](sources.tsv): all 6 sources with address, the day each was saved and SHA-256

## Check it

In this folder:

```sh
python3 -I -B build/check_card.py
python3 -I -B build/check_claims.py
```

Each one ends in a line with `PASS`. How to draw the figure again and to find the words in the sources: [REPRODUCE.md](REPRODUCE.md). What was checked before it was published: [AUDIT.md](AUDIT.md).

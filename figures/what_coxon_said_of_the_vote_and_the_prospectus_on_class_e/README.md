# Jacob Coxon, who had worked at Anthropic, said that "the more you promise to donate your equity, the more vote you have in the say of the company". The prospectus has the rule, and its vote is narrower

![Two boxes side by side. Left what Jacob Coxon said in a video of December 4, 2026, with "the more you promise to donate your equity, the more vote you have" marked. Right two passages of Anthropic's prospectus: one Class E share "for each share of Class A common stock that such employee has pledged to donate" (page 258), and that Class E stock "will not have any right to vote except on certain specified matters" (page 257)](figure.png)

The figure sets one answer from a Jubilee video beside Anthropic's prospectus of November 18, 2026. The company gives employees a class of stock of its own, Class E, and part of it depends on what they pledge to charity.

Corrected on Dec. 23, 2026: page numbers. What was wrong stands at the top of [LIMITS.md](LIMITS.md).

## What the record shows

- In a Jubilee video published on YouTube on December 4, 2026, "20 People Ask Anthropic Insider Anything (ft. Jacob Coxon)", the guest says at 19:18 in the automatic captions: "the vote is in proportion to how much of your equity you've promised to donate to charity. So the more you promise to donate your equity, the more vote you have in the say of the company." ([YouTube's automatic English captions](https://www.youtube.com/watch?v=su7u4Ign1H8), [The YouTube watch page of the same video, channel Jubilee](https://www.youtube.com/watch?v=su7u4Ign1H8))
- The answer follows the question "What were the differences uh you found working at OpenAI and then working at Anthropic?" and the vote it speaks of is for "a employee board seat or like seat on a trust". ([YouTube's automatic English captions](https://www.youtube.com/watch?v=su7u4Ign1H8))
- IBTimes reported on September 10, 2026 that "Coxon had worked at Anthropic for four months." ([International Business Times, "An AI Researcher Gave Up His Anthropic Equity To Quit. His Warning Is Dominating The](https://www.ibtimes.com/ai-researcher-gave-his-anthropic-equity-quit-his-warning-dominating-public-debate-3807329), [Anthropic, PBC, prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm))
- Anthropic's prospectus of November 18, 2026 says Class E common stock "will be issued to our employees as follows: (i) one share of Class E common stock for each six months of employment completed with us and (ii) one share of Class E common stock for each share of Class A common stock that such employee has pledged to donate through our donation matching program, or any similar program we may establish in the future." (page 258) ([Anthropic, PBC, prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm))
- The prospectus says "Our Class E common stock will not have any right to vote except on certain specified matters (or as otherwise required by law)" and names them: "the nomination or proposed removal of the Specified Class T Director or a change in the director designated as the Specified Class T Director (in circumstances where our NGC does not concur with the LTBT's proposed action) and certain proposals to amend the terms of the LTBT and the rights of our Class T common stock or to redeem our Class T common stock." (page 257) ([Anthropic, PBC, prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm))
- A note under the ownership table says Class E "is not entitled to vote for the election of directors" (page 298). ([Anthropic, PBC, prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm))
- The prospectus says "Our co-founders will not receive any shares of Class E common stock". ([Anthropic, PBC, prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm))
- The prospectus says "The timing for issuing Class E common stock will be determined after the completion of this offering." ([Anthropic, PBC, prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm))

## What it does not show

- That a pledge buys a say in the whole company. "The say of the company" is Coxon's phrase, the prospectus lets Class E vote only on one board seat in one case and on some changes to the trust and to Class T stock.
- That all of the Class E stock depends on a pledge: "one share of Class E common stock for each six months of employment completed with us" (page 258).
- Whether any Class E share has been issued. The prospectus counts none as of September 30, 2026.
- Who is speaking, beyond the title of the video. The words are from YouTube's automatic captions, which print no speaker names.

All of it, and what cuts against the figure: [LIMITS.md](LIMITS.md).

## The tables and the sources

- [claims.tsv](claims.tsv): every statement with the rows it rests on
- [elements.tsv](elements.tsv): every string on the figure with its rows
- [record/facts.tsv](record/facts.tsv)
- [record/strings.tsv](record/strings.tsv)
- [sources.tsv](sources.tsv): all 4 sources with address, the day each was saved and SHA-256

## Check it

In this folder:

```sh
python3 -I -B build/check_figure.py
python3 -I -B build/check_claims.py
```

Each one ends in a line with `PASS`. How to draw the figure again and to find the words in the sources: [REPRODUCE.md](REPRODUCE.md).

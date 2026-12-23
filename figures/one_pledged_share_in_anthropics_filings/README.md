# A share that an Anthropic employee pledges to charity can go only where the company's plan approves. At two funds the CEO holds its vote, and no filing names where it ends up

![One share in six stations, each in the words of Anthropic's filings: the employee pledges, the Administrator approves who may receive it, the employee directs it onward from a fund while the Administrator selects who first gets the company's match, the CEO holds the vote at two funds, a recipient may be a 501(c)(4), and the company is told each recipient while the public is not. At the foot three numbers of the program, among them $2.1 billion and 553,441,297 shares](figure.png)

Employees of Anthropic can pledge their shares to charity, and the company adds shares of its own. The figure follows one share through the company's Donation Matching Plan, its agreements with two charitable funds and its prospectus. It shows the rules, not where any share or any dollar went.

## What the record shows

- Anthropic's employees can pledge their stock "to a donor-advised fund or other nonprofit organization". ([Anthropic, PBC, prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm))
- The prospectus says employees are to get "one share of Class E common stock for each share of Class A common stock that such employee has pledged to donate". ([Anthropic, PBC, prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm))
- The vote is narrow: a disputed Trust board seat and certain changes to the Trust. ([Anthropic, PBC, prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm))
- Under the Donation Matching Plan, a share may go only to a fund or nonprofit "approved by the Administrator". ([Anthropic, PBC, Donation Matching Plan](https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/exhibit107-sx1.htm))
- The Administrator is the board or its committee. ([Anthropic, PBC, Donation Matching Plan](https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/exhibit107-sx1.htm))
- The company's shares go "to any Donor-Advised Fund or Non-Profit Organization selected by the Administrator". ([Anthropic, PBC, Donation Matching Plan](https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/exhibit107-sx1.htm))
- From a donor-advised fund, shares and match alike "will generally be distributed" to a fund or nonprofit "directed by the applicable Participant". ([Anthropic, PBC, Donation Matching Plan](https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/exhibit107-sx1.htm))
- Anthropic is party to irrevocable proxy agreements with two donor-advised funds, Daffy Charitable Fund and Dechomai Asset Trust. ([Anthropic, PBC, prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm))
- At those funds, "the Proxyholder shall have the sole right to vote the Shares". ([Irrevocable Proxy Agreement among Anthropic, PBC, Daffy Charitable Fund and the Proxyholder](https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/exhibit1012-sx1.htm))
- The Proxyholder is the CEO, unless the board names another officer or director. ([Irrevocable Proxy Agreement among Anthropic, PBC, Daffy Charitable Fund and the Proxyholder](https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/exhibit1012-sx1.htm), [Irrevocable Proxy Agreement among Anthropic, PBC, Dechomai Asset Trust and the Proxyholder](https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/exhibit1013-sx1.htm))
- The prospectus's table counts 4,621,120 shares under those proxies. ([Anthropic, PBC, prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm))
- Its mark for that: less than 1%. ([Anthropic, PBC, prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm))
- The plan's word: "a Code Section 501(c)(3) or 501(c)(4) nonprofit organization". ([Anthropic, PBC, Donation Matching Plan](https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/exhibit107-sx1.htm))
- The plan's notice to the company "shall include the legal name, address, and employer identification number (EIN) of the intended recipient". ([Anthropic, PBC, Donation Matching Plan](https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/exhibit107-sx1.htm))
- No filing names a recipient beyond those two funds. ([Anthropic, PBC, prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm), [Anthropic, PBC, Donation Matching Plan](https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/exhibit107-sx1.htm), [Irrevocable Proxy Agreement among Anthropic, PBC, Daffy Charitable Fund and the Proxyholder](https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/exhibit1012-sx1.htm), [Irrevocable Proxy Agreement among Anthropic, PBC, Dechomai Asset Trust and the Proxyholder](https://www.sec.gov/Archives/edgar/data/2130357/000162828026067168/exhibit1013-sx1.htm))
- In the nine months to Sept. 30, 2026, Anthropic recognized $2.1 billion of expense for donation matching. ([Anthropic, PBC, prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm))
- Up to 553,441,297 more matching shares may be issued on pledges of vested awards. ([Anthropic, PBC, prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm))

## What it does not show

- Where any share or any dollar went, who pledged, or how much.
- That any 501(c)(4) organization received anything. The plan makes one eligible, no filing here names one.
- That the CEO votes every donated share. It is the shares at two funds, less than 1%, and not those that the CEO or the CEO's family gave.
- That the plan stays as it is: "The Board may at any time amend or terminate the Plan".

All of it, and what cuts against the figure: [LIMITS.md](LIMITS.md).

## The tables and the sources

- [claims.tsv](claims.tsv): every statement with the rows it rests on
- [elements.tsv](elements.tsv): every string on the figure with its rows
- [record/cells.tsv](record/cells.tsv)
- [record/facts.tsv](record/facts.tsv)
- [record/strings.tsv](record/strings.tsv)
- [sources.tsv](sources.tsv): all 9 sources with address, the day each was saved and SHA-256

## Check it

In this folder:

```sh
python3 -I -B build/check_card.py
python3 -I -B build/check_claims.py
```

Each one ends in a line with `PASS`. How to draw the figure again and to find the words in the sources: [REPRODUCE.md](REPRODUCE.md). What was checked before it was published: [AUDIT.md](AUDIT.md).

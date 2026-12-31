# Anthropic told a federal court that the GAIN Act is a safety bill. The word "safety" isn't in it. It puts American buyers first in line for Nvidia's chips

![A print of the sentence on two bipartisan safety bills, one of them the GAIN AI Act. Under it the title of that bill, which wants United States persons to have priority in acquiring the chips. Then how often a word stands in the whole bill, a large 0 for safety and a 3 for priority. Nothing here says that the statement is false](CARD.png)

In March 2026 Anthropic sued the Department of War, and its Head of Policy told the court under penalty of perjury that the company works for AI safety. One of the examples is the GAIN Act. The bill is about the sale of AI chips to China and other countries of concern: American buyers get the first chance at them. This page has the sentence, the whole bill to search yourself, what Anthropic was buying at the time, and how it talks about the same thing to investors.

**Nothing here says that the statement is false.** "Safety" is a wide word, Anthropic backs chip controls openly, and fewer chips for China can be meant as safety, too. But the statement has a paragraph of its own on national security, and the bill isn't in that one.

- **The tables:** [the words in the bills](tables/words_in_the_bills.tsv), [the days](tables/the_days.tsv), [Anthropic's computing deals by its prospectus](tables/computing_deals_in_the_prospectus.tsv), [every passage quoted](tables/quotations.tsv).
- **The bills:** [S. 3150](bills/s3150_as_introduced.txt), [H.R. 5885](bills/hr5885_as_introduced.txt), [the version that the Senate passed](bills/s2296_as_passed_by_the_senate_gain_part.txt), and beside them [the CREATE AI Act](bills/hr2385_create_ai_act_as_introduced.txt).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What this page does not show:** [LIMITS.md](LIMITS.md).

> **Who read it.** The bills were counted and the papers read by Claude, which is made by Anthropic, the company in this story. So please open them yourself: [the statement, signed under penalty of perjury](https://storage.courtlistener.com/recap/gov.uscourts.cand.465515/gov.uscourts.cand.465515.6.2.pdf), [the bill](https://www.govinfo.gov/content/pkg/BILLS-119s3150is/html/BILLS-119s3150is.htm), [the prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm).

## The statement

Sarah Heck, Anthropic's Head of Policy, in [the declaration of March 9, 2026](https://storage.courtlistener.com/recap/gov.uscourts.cand.465515/gov.uscourts.cand.465515.6.2.pdf) ([a copy](pages/dkt_6_2_declaration_of_sarah_heck_march_9_2026.pdf)), paragraph 6:

> Anthropic has also actively engaged with bipartisan legislative efforts on Capitol Hill, including advocacy in support of the CREATE AI Act of 2025 and the GAIN Act of 2025—both bipartisan safety bills that align with the company's policy priorities.

The paragraph begins: "Importantly, in developing its relationship with the government, Anthropic has strived to build a reputation as a nonpartisan advocate dedicated to building a safer AI ecosystem." And it ends: "Anthropic invests in and undertakes this public policy work because it is committed to AI safety and the policies that underpin it." and a sentence on working with both parties. National security comes after that, in paragraph 7: "Anthropic has also been committed to developing its AI systems to advance U.S. national security interests", it says there, and names the departments it works with.

The sentence on the two bills stands in three papers: in this declaration, in [the one of March 10](https://storage.courtlistener.com/recap/gov.uscourts.cadc.42923/gov.uscourts.cadc.42923.01208829653.2.pdf) for the appeals court in Washington, and in [the complaint](https://storage.courtlistener.com/recap/gov.uscourts.cand.465515/gov.uscourts.cand.465515.1.0.pdf): "And it has backed the CREATE AI Act of 2025 and the GAIN Act of 2025—bipartisan safety bills that align with the company's policy priorities."

## The bill

Its title in both chambers: "To require entities seeking a license to export advanced artificial intelligence chips to countries of concern to certify that United States persons have priority in acquiring those chips." ([the printed bill](https://www.govinfo.gov/content/pkg/BILLS-119s3150is/pdf/BILLS-119s3150is.pdf)) Whoever wants to sell advanced AI chips for data centers to a buyer in China or another country of concern needs a license, and for that has to certify that "United States persons had a right of first refusal for the covered circuit or product". The seller must have "provided not fewer than 15 business days for a United States person to inquire and request to purchase the covered circuit or product". An American who wants the chips and takes steps to pay for them goes first. Without the certificate the license is denied.

[The version that the Senate passed](https://www.govinfo.gov/content/pkg/BILLS-119s2296es/html/BILLS-119s2296es.htm) in October 2025 says why: "the demand for advanced artificial intelligence chips far exceeds the supply, and United States persons are forced to wait many months, if not longer, to acquire the latest chips".

How often some words stand in it, as anybody finds them by searching:

| | "safety" | "risk" | "model" | "priority" |
|---|---:|---:|---:|---:|
| [S. 3150, the Senate](bills/s3150_as_introduced.txt) | 0 | 0 | 0 | 3 |
| [H.R. 5885, the House](bills/hr5885_as_introduced.txt) | 0 | 0 | 0 | 3 |
| [S. 2296, the part that the Senate passed](bills/s2296_as_passed_by_the_senate_gain_part.txt) | 0 | 0 | 0 | 1 |
| [H.R. 2385, CREATE AI Act](bills/hr2385_create_ai_act_as_introduced.txt) | 4 | 2 | 2 | 1 |

The other bill in the sentence, [the CREATE AI Act](https://www.govinfo.gov/content/pkg/BILLS-119hr2385ih/html/BILLS-119hr2385ih.htm), sets up shared computers and data for researchers: "To establish the National Artificial Intelligence Research Resource, and for other purposes." There "safety" stands four times, each time in a list with privacy and ethics.

In these two statements the sponsors don't speak of AI safety, either. Senator Jim Banks, Republican, [on the day it was introduced](https://www.banks.senate.gov/news/press-releases/senator-banks-introduces-gain-ai-act/): "The GAIN AI Act makes sure we use American-made technology to strengthen our own economy and security before sending it to adversaries overseas." Senator Elizabeth Warren, Democrat, [when the Senate passed it](https://www.banking.senate.gov/newsroom/minority/statement-by-senator-elizabeth-warren-on-senate-passage-of-landmark-bipartisan-gain-ai-act): "Today, the Senate acted to make sure American customers — including small businesses and startups — aren't forced to wait in line behind China's tech giants when purchasing the latest AI chips." Nvidia [was against it](https://www.tomshardware.com/tech-industry/artificial-intelligence/nvidia-says-we-never-deprive-american-customers-in-order-to-serve-the-rest-of-the-world-company-says-gain-ai-act-addresses-a-problem-that-doesnt-exist): "In trying to solve a problem that does not exist, the proposed bill would restrict competition worldwide in any industry that uses mainstream computing chips."

## Who wanted it, and when

| Day | What | Paper |
|---|---|---|
| October 9, 2025 | The Senate passes its defense bill with the GAIN AI Act in it | [S16](https://www.banking.senate.gov/newsroom/minority/statement-by-senator-elizabeth-warren-on-senate-passage-of-landmark-bipartisan-gain-ai-act) |
| October 20, 2025 | Anthropic files its lobbying report for July to September. It names the GAIN AI Act as Senate amendment 3505 | [S10](https://lda.gov/filings/public/filing/ba2fc44f-6b7a-42c0-abc8-a833ef824d69/print/) |
| October 31, 2025 | The GAIN AI Act is introduced in the House, H.R. 5885 | [S5](https://www.govinfo.gov/content/pkg/BILLS-119hr5885ih/html/BILLS-119hr5885ih.htm) |
| November 6, 2025 | The GAIN AI Act is introduced in the Senate, S. 3150 | [S4](https://www.govinfo.gov/content/pkg/BILLS-119s3150is/html/BILLS-119s3150is.htm) |
| November 13, 2025 | The Wall Street Journal reports that Anthropic backs the bill, by way of Reuters | [S11](https://finance.yahoo.com/news/amazon-microsoft-back-effort-restrict-022042913.html/) |
| November 18, 2025 | Anthropic announces $30 billion of computing from Microsoft, "powered by NVIDIA". Nvidia commits to invest up to $10 billion in Anthropic | [S12](https://www.anthropic.com/news/microsoft-nvidia-anthropic-announce-strategic-partnerships) |
| January 20, 2026 | Anthropic files its lobbying report for October to December. It names H.R. 5885, and the report of one of its outside firms names S. 3150 | [S8](https://lda.gov/filings/public/filing/f1f12efe-e53f-4396-886b-2fb674e4e22e/print/), [S9](https://lda.gov/filings/public/filing/b0e6f976-3cb6-499d-885e-9ae42150c81e/print/) |
| March 9, 2026 | Anthropic sues in San Francisco. The complaint calls the bill a safety bill, and Anthropic's Head of Policy swears to it | [S3](https://storage.courtlistener.com/recap/gov.uscourts.cand.465515/gov.uscourts.cand.465515.1.0.pdf), [S1](https://storage.courtlistener.com/recap/gov.uscourts.cand.465515/gov.uscourts.cand.465515.6.2.pdf) |
| March 10, 2026 | The same officer signs the same sentence for the appeals court in Washington | [S2](https://storage.courtlistener.com/recap/gov.uscourts.cadc.42923/gov.uscourts.cadc.42923.01208829653.2.pdf), page 46 of the file |

In the lobbying report the line reads "H.R.5885 - GAIN AI Act of 2025; all provisions". The Reuters story has it that the bill "is also backed by AI startup Anthropic, the report said". And Anthropic's own release of November 18: "Anthropic is scaling its rapidly-growing Claude AI model on Microsoft Azure, powered by NVIDIA", and: "Anthropic has committed to purchase $30 billion of Azure compute capacity and to contract additional compute capacity up to one gigawatt."

The bill isn't law. It isn't in [the defense act for 2026](https://www.govinfo.gov/content/pkg/BILLS-119s1071enr/html/BILLS-119s1071enr.htm) that passed in December 2025, either. One piece of it is in the chip bill of December 2026, S. 6088, which was with the President when this page was made: a seller has to certify that the export "would not result in any delay in fulfilling any existing or new orders of covered integrated circuits from customers in the United States" ([the bill](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/html/BILLS-119s6088enr.htm)).

## What Anthropic tells investors and the public

[The prospectus](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm) of November 18, 2026, on the competition for computing: "These competitors can outbid us for scarce compute, secure priority allocations from chip manufacturers and CSPs, and make long-term capital commitments that we cannot match." And on chips from Taiwan: "we have not always been able to obtain sufficient quantities of chips on a timely basis".

[Its own report for 2026](https://assets.claude.com/a9ceec76a54d28d27affffcdab6faf7c142cd587.pdf), under the heading "AI strengthens democracy and global stability":

> The democratic lead in AI is supported by US labs' access to the most advanced chips and frontier capabilities. To protect that access, we have argued for tighter export controls on AI chips, and we updated our regional restrictions to prohibit sales to companies subject to control from the Chinese Communist Party.

## Check it

```sh
python3 -IB build/count.py --check
```

It counts the words in the bills again and holds this page against its tables. Its last line is `count: PASS`. It needs Python 3 and nothing else.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. Two prints and two numbers. The first print is one whole sentence of [the declaration](pages/dkt_6_2_declaration_of_sarah_heck_march_9_2026.pdf), paragraph 6, page 3, lines 8 to 11. It begins in the middle of a line, so its first words stand on the right. The second is the title of [the printed bill](https://www.govinfo.gov/content/pkg/BILLS-119s3150is/pdf/BILLS-119s3150is.pdf), page 1. The yellow is ours. Address and hash are in the `.json` beside each cut. The two numbers are counted in [the whole bill](bills/s3150_as_introduced.txt).

Corrected on Dec. 24, 2026: two tables of the page named the printed pages of Anthropic's prospectus one too high, 38 for 37 and so on. The sentences, the sums and the card are as they were.

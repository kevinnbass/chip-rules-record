# The House voted on the chip bill. America owns about $17.8 billion of Intel. In the debate nobody said Intel.

![Eighteen pieces of the Congressional Record's own print, each with the word Nvidia, over an empty frame of the same size for the word Intel, which nobody said in the debate. Under them what America's own shares of Intel were worth, $17.8 billion when the House voted and $700 million less a day later](CARD.png)

The chip bill is S. 6088, the Export Controls Modernization Act of 2026. The House debated it for forty minutes on December 21, 2026, and passed it that afternoon, 331 to 0 ([status file](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s6088.xml)).

- **The tables:** [the words](tables/words_in_the_debate.tsv), [the 18 places of Nvidia](tables/nvidia_18_places.tsv), [the shares](tables/shares.tsv), [what they were worth](tables/value_of_the_stake.tsv), [the clock of the day](tables/clock_dec_21.tsv), [the chip stocks a day later](tables/chip_stocks_dec_22.tsv), [every quotation](tables/quotations.tsv).
- **The data:** [every line of the debate](data/debate.tsv), [Intel's closing prices since June](data/intel_closing_prices.tsv), [the roll call](data/roll382.xml).
- **The sources:** addresses and hashes in [sources.tsv](sources.tsv).
- **What it does not show:** that the bill made the stock fall. See [LIMITS.md](LIMITS.md).

## The debate

| Word | Spoken | Handed in, in writing |
| --- | ---: | ---: |
| Nvidia | 18 | 0 |
| Intel | 0 | 0 |
| cost | 0 | 0 |
| taxpayer | 0 | 0 |
| stock | 0 | 0 |
| shareholder | 0 | 0 |
| equity | 0 | 0 |
| semiconductor | 7 | 4 |
| Lutnick | 4 | 0 |
| China | 70 | 2 |

Counted in the [Congressional Record](https://www.govinfo.gov/content/pkg/CREC-2026-12-21/pdf/CREC-2026-12-21.pdf), pages H8129 to H8134, 5,910 spoken words and 1,207 that two members handed in. The Record prints what was handed in and not spoken in another typeface, so the two can be told apart. All 18 places of Nvidia were spoken, by 8 members. For cost, taxpayer, stock, shareholder and semiconductor every form of the word counts. For Intel only the name counts, not the word intelligence.

| No. | Page | Column | Line | Member |
| ---: | --- | ---: | ---: | --- |
| 1 | H8129 | 2 | 51 | Mr. Mast |
| 2 | H8129 | 3 | 55 | Mr. Meeks |
| 3 | H8129 | 3 | 56 | Mr. Meeks |
| 4 | H8129 | 3 | 65 | Mr. Meeks |
| 5 | H8129 | 3 | 69 | Mr. Meeks |
| 6 | H8129 | 3 | 72 | Mr. Meeks |
| 7 | H8131 | 2 | 31 | Mr. Krishnamoorthi |
| 8 | H8131 | 2 | 74 | Mr. Moolenaar |
| 9 | H8132 | 1 | 77 | Mr. Walkinshaw |
| 10 | H8132 | 2 | 4 | Mr. Walkinshaw |
| 11 | H8132 | 2 | 8 | Mr. Walkinshaw |
| 12 | H8132 | 2 | 35 | Mr. Self |
| 13 | H8132 | 2 | 42 | Mr. Self |
| 14 | H8132 | 2 | 57 | Mr. Self |
| 15 | H8132 | 2 | 64 | Mr. Self |
| 16 | H8132 | 3 | 45 | Mr. McCaul |
| 17 | H8132 | 3 | 49 | Mr. McCaul |
| 18 | H8132 | 3 | 79 | Mrs. Radewagen |

Line is the line of print in that column, the running head counted.

Brett Guthrie, the chairman of the Energy and Commerce Committee, page H8130:

> Unfortunately, the process to advance this legislation on a bicameral basis did not provide for the typically robust legislative process needed to fully vet the various downstream effects of the bill, but I thank the chairman and his staff for meeting with my staff at multiple points to work together.

![The passage in the Congressional Record](pages/record_H8130_guthrie.png)

He was speaking of his committee and of one part of the bill: "This legislation, particularly the BLADE Act, touches on House Energy and Commerce Committee jurisdiction, including matters related to consumer protection, fraud, AI safety, and interstate and foreign commerce." He did not speak of Intel or of stocks. He voted yes ([roll call 382](https://clerk.house.gov/evs/2026/roll382.xml)).

## America's shares

On August 22, 2025, [Intel said](https://www.sec.gov/Archives/edgar/data/50863/000005086325000129/a08222025form8-kex991.htm) that "the government agrees to purchase 433.3 million primary shares of Intel common stock at a price of $20.47 per share, equivalent to a 9.9 percent stake in the company". The money: "The government’s equity stake will be funded by the remaining $5.7 billion in grants previously awarded, but not yet paid, to Intel under the U.S. CHIPS and Science Act and $3.2 billion awarded to the company as part of the Secure Enclave program."

Not all of these shares are America's yet. A part stands in escrow until Intel gets paid for its work on the program Secure Enclave. [The agreement](https://www.sec.gov/Archives/edgar/data/50863/000005086325000129/a08222025formex101stockand.htm), section 4.4(a):

> Commerce shall have no ownership, voting, economic or other rights in, nor shall Commerce have any right to Transfer, any Escrowed Shares unless and until such Escrowed Shares are released from Escrow

![The clause in the agreement](pages/contract_section_4_4.png)

[Intel's last quarterly report](https://www.sec.gov/Archives/edgar/data/50863/000005086326000191/intc-20260926.htm), note 4: "Of the 132 million Escrowed Shares not yet released as of September 26, 2026, 66 million are considered not contingently issuable".

![The paragraph in the quarterly report](pages/quarterly_report_escrow.png)

| | Shares |
| --- | ---: |
| in the agreement | 433,323,000 |
| in escrow on September 26, 2026 | 132,000,000 |
| America's own | 301,323,000 |

More may have been released since then, so America's own are at least about 301 million.

## What they were worth

| | Close | America's own | With the escrow |
| --- | ---: | ---: | ---: |
| Monday, December 21, half an hour before the vote | $59.20 | $17.8 billion | $25.7 billion |
| Tuesday, December 22 | $56.87 | $17.1 billion | $24.6 billion |
| the difference | $2.33 | $702 million | $1,010 million |

The post and the card use America's own. The market closes at 4 PM Eastern, and the vote is down for 4:33 PM. The prices are from [Yahoo Finance](https://finance.yahoo.com/quote/INTC/history/). The Latin Times has the first one, too: "Intel had closed Monday at $59.20." ([December 22](https://www.latintimes.com/intel-china-crescent-island-ai-chips-603265)). [CNBC](https://www.cnbc.com/quotes/INTC) has the second.

## The next day

| | December 21 | December 22 | |
| --- | ---: | ---: | ---: |
| Philadelphia Semiconductor Index | 10,125.62 | 9,662.64 | -4.6 percent |
| Nvidia | 141.44 | 134.93 | -4.6 percent |
| AMD | 504.94 | 475.64 | -5.8 percent |
| Lam Research | 191.13 | 180.08 | -5.8 percent |
| KLA | 147.04 | 138.40 | -5.9 percent |
| Applied Materials | 317.75 | 299.94 | -5.6 percent |
| Micron | 800.00 | 773.91 | -3.3 percent |
| Intel | 59.20 | 56.87 | -3.9 percent |

Three papers on the reason. [Stocktwits](https://finance.yahoo.com/technology/ai/articles/trump-reportedly-says-chip-export-022745305.html): "the chip export-control legislation Congress passed this week – which weighed on chip stocks". [24/7 Wall St.](https://finance.yahoo.com/markets/stocks/articles/intel-slides-6-congress-sends-150654001.html): "Washington's sweeping new China chip package is dragging the semiconductor group lower", and also that "profit taking may be mixing with policy worries". The Latin Times, before the market opened: Intel was down "amid a broad chip selloff tied partly to the export legislation" ([December 22](https://www.latintimes.com/intel-china-crescent-island-ai-chips-603265)).

President Trump to the Wall Street Journal on that day, as Stocktwits prints it: "That's the other thing with the CHIPS Act—that could drive these stocks down very substantially, which isn't good for us because we're making chips." He said CHIPS Act. The reports take it for this bill. [Investing.com](https://finance.yahoo.com/technology/ai/articles/trump-signals-skepticism-chip-export-233142309.html) has the first half of the sentence, too.

## Check it

```sh
python3 -IB build/count.py --check
```

It counts the words in the lines of the debate anew, works out the shares, the values and the days again, reads the roll call, and holds this page against the tables. The last line is `count: PASS`. It needs nothing but Python. With `--saved FOLDER` it also looks for the quotations in saved copies of the sources, named S4.htm, S5.htm and so on.

## Who read it

Claude, an AI model, read the debate, the agreement, the note in the quarterly report and the articles on December 23, 2026. Nobody asked Intel or the Department of Commerce.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. `page/CUT_SAID.png` has the 18 places of the word in the Congressional Record, cut out of its PDF at 864 dots an inch, in the order of `tables/nvidia_18_places.tsv`, nothing set anew. Where each piece stands on its page is in `page/CUT_SAID.json`. The empty frame has the size of the field above it. The two sums are worked out from `tables/shares.tsv` and `tables/value_of_the_stake.tsv`, only on the shares that are America's own, and rounded, the first to a tenth of a billion and the second to a hundred million dollars.

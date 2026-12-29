# In June Anthropic asked Congress for three things. The chip bill has something on all three.

![What Anthropic asked Congress for in June. Cut from its letter to two senators of June 10, 2026: "Congress should advance measures that facilitate threat information sharing between US AI labs, close loopholes allowing PRC AI labs to access advanced US chips, and penalize PRC labs responsible for distillation attacks." Below, what the chip bill has on it: information sharing, only with the government, page 30; loopholes for chips, pages 3 and 16; penalties, pages 30 and 31.](CARD.png)

On June 10, 2026 Anthropic wrote [a letter of three pages](https://web.archive.org/web/20260728030644/https://www.musicbusinessworldwide.com/files/2026/06/Anthropic-letter.pdf) to Tim Scott and Elizabeth Warren, the chairman and the ranking member of the Senate Banking Committee. The chip bill that Congress passed in December is [S. 6088](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/pdf/BILLS-119s6088enr.pdf), the Export Controls Modernization Act, 36 pages. This page puts them side by side.

- **The tables:** [the three wishes](tables/three_wishes.tsv), [every quotation with its page](tables/quotations.tsv), [words in the letter](tables/words_in_the_letter.tsv).
- **The papers, to search:** [the letter](letter/letter_June_10_2026.txt) ([PDF](letter/letter_June_10_2026.pdf)), [the bill](bill/S6088_enrolled.txt) ([PDF](bill/S6088_enrolled.pdf)), [the House bill of April](bill/HR8283_introduced.txt).
- **The sources:** addresses and hashes in [sources.tsv](sources.tsv), the quoted pages as pictures in [pages](pages).
- **What it does not show:** that the letter brought anything into the bill. A House bill had two of the three parts eight weeks before it. See [LIMITS.md](LIMITS.md).

## The whole list in one sentence

Page [1](pages/letter_page_1.png) of the letter:

> Congress should advance measures that facilitate threat information sharing between US AI labs, close loopholes allowing PRC AI labs to access advanced US chips, and penalize PRC labs responsible for distillation attacks.

PRC is China. Distillation is training a model on the answers of another one.

## Side by side

### 1. Information sharing: only with the government

| The letter, page [3](pages/letter_page_3.png) | The bill, page [30](pages/S6088_page_30.png) |
| --- | --- |
| "First, Congress should advance legislation that would enable deeper collaboration to combat distillation attacks, both between the US government and leading frontier labs as well as between the frontier labs themselves. Congress should clarify antitrust guidelines to allow AI labs to share information about tactics used by PRC AI labs that engage in distillation attacks, enabling more effective detection and prevention of these activities." | The Secretary of Commerce "shall establish an information-sharing mechanism that allows owners of closed-source artificial intelligence models to voluntarily, quickly, and confidentially share information about model extraction attacks and fraudulent account network providers with the Department of Commerce". |

The letter wants both, with the government and between the companies. The bill has the first. It has nothing on sharing between the companies, and the word antitrust is nowhere in its 36 pages.

### 2. Loopholes for chips

| The letter, page [3](pages/letter_page_3.png) | The bill, pages [3](pages/S6088_page_03.png), [4](pages/S6088_page_04.png) and [16](pages/S6088_page_16.png) |
| --- | --- |
| "Today, PRC AI labs continue to be able to access American AI chips through illicit and evasive means, including through smuggling networks and by accessing data centers outside of China's borders. We encourage Congress to advance legislation that would close these loopholes" | On data centers abroad: the Under Secretary of Commerce "shall publish final regulations to require a license for access on a purposeful, knowing, reckless, or negligent basis to a covered integrated circuit or restricted integrated circuit", for persons in or from a country of concern, "at an aggregate compute threshold determined by the Under Secretary". And "access includes access through a network connection, such as through the internet or a cloud computing service". On smuggling: the Under Secretary "shall require any covered integrated circuit product that is exported, reexported, or in-country transferred to or within a foreign country to be secured by a chip security mechanism that enables reliable verification of whether the product has been illegally diverted to destinations of concern". |

### 3. Penalties

| The letter, page [3](pages/letter_page_3.png) | The bill, pages [30](pages/S6088_page_30.png) and [31](pages/S6088_page_31.png) |
| --- | --- |
| "Accordingly, Anthropic supports efforts that would leverage the US economic security toolkit to penalize PRC AI labs responsible for conducting distillation campaigns in order to deter this behavior, including measures that would limit those actors' ability to use US AI models, acquire advanced US chips, and access data centers located outside China." | The Secretary of Commerce shall "maintain a list, to be known as the "AI Model Extraction Attackers List"". A committee of agencies "shall make a determination, by majority vote of the Committee, with respect to whether each entity described in paragraph (2) should be added to the Entity List". |

The Entity List is the export blacklist. The bill also lets the President impose sanctions, but only on "any foreign person that the President determines is a foreign person identified as a fraudulent account network provider" (page [32](pages/S6088_page_32.png)), so on dealers in accounts and not on the labs that copy.

## Who asked before, and who else

| Date, 2026 | What |
| --- | --- |
| April 15 | [H.R. 8283](https://www.govinfo.gov/content/pkg/BILLS-119hr8283ih/html/BILLS-119hr8283ih.htm) is introduced in the House. It has the channel: Commerce "shall establish an information sharing mechanism that allows owners of closed-source AI models to voluntarily, quickly, and confidentially share information about model extraction attacks and fraudulent account network providers with the Department of Commerce". It has the list: "maintain a list, to be known as the "AI Model Extraction Attackers List"". It has the vote on who "should be added to the Entity List maintained by the Bureau of Industry and Security". It has nothing on access to chips and nothing on antitrust. |
| June 10 | Anthropic's letter, 56 days later. |
| June 17 | [22 people](https://www.fddaction.org/wp-content/uploads/2026/06/NDAA-AI-Export-Controls-Coalition-Letter-6.17.2026.pdf) who work at FDD Action, the Heritage Foundation, the Hudson Institute, Americans for Responsible Innovation and other houses, and who signed as persons and not for their houses, ask the leaders of both houses for five things, among them chips, smuggling, access through the cloud and copying. "We support the imposition of sanctions and other penalties that make such attacks cost more than they yield." They do not ask for anything on antitrust. |
| December 22 | President Trump on S. 6088, asked if he will sign it: "We'll see, I'm looking at it now". Asked if the bill was sent to him: "I just got it." ([ABC News](https://abcnews.com/Politics/trump-noncommittal-signing-chip-export-control-bill-congress/story?id=139132170)) |

What the bill's part on copying does, and what was said about it on the House floor, is on [a page of its own](../a_quarter_of_the_chip_bill_is_about_copying_ai_models/). What Anthropic's chief executive wrote in November is on [another one](../two_votes_on_ai_and_what_amodei_asked_for/).

## What the letter is about, and a word that is not in it

The letter complains of copying. Anthropic says that the campaign was "conducted by operators affiliated with Alibaba and Alibaba Qwen, Alibaba's AI lab. Between April 22 and June 5, 2026, this campaign generated more than 28.8 million exchanges with Claude through almost 25,000 fraudulent accounts" (page [1](pages/letter_page_1.png)). It was written for a hearing on AI: "We write ahead of the Committee's June 11 hearing, "AI and the American Dream," with new, confidential evidence of the largest campaign to illicitly extract Claude's capabilities we have ever measured" (page [1](pages/letter_page_1.png)).

Anthropic calls itself "an AI safety and research company" ([source](https://www.anthropic.com/company)). The letter has 1,246 words from the greeting to the end. These are some of them:

| Word | Times |
| --- | --- |
| safety | 0 |
| safeguards | 1 |
| safeguard, as a verb | 1 |
| security | 5 |
| antitrust | 1 |
| chips | 3 |
| distillation | 23 |

What comes nearest to safety is on China's models. "PRC AI labs tend to invest fewer resources than their US counterparts in ensuring models are deployed responsibly." (page [1](pages/letter_page_1.png)) China's models are "often released with weak safeguards that are easily jailbroken" (page [2](pages/letter_page_2.png)).

## Check it

```sh
python3 -IB build/count.py --check
```

It finds the quotations from the letter and from both bills on their pages, counts the words in the letter anew, and holds this page against the tables. The last line is `count: PASS`. It needs nothing but Python. The words of ABC News, of Anthropic's page and of the letter of June 17 have to be read at their addresses.

## Who read it

Claude, an AI model, read the letter, all 36 pages of the bill, H.R. 8283 and the letter of June 17 on December 22, 2026, and looked at the quoted pages of the letter and of the bill as pictures. No lawyer has read this page.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. `page/CUT_CONGRESS.png` and `page/CUT_THREE.png` are the two parts of one sentence on page 1 of the letter, rendered from the PDF at 864 dots an inch, the second part larger. The sentence is cut in pieces, and no word is left out. Nothing is set anew. The color under the words is ours. The pages of the bill are in `tables/three_wishes.tsv`. The address is in `sources.tsv`, the hash of the source and the place of each cut in the `.json` files beside the pictures.

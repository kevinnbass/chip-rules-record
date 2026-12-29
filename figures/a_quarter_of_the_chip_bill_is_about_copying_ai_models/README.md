# A quarter of the chip bill isn't about chips. It is about copying AI models, and it covers only closed ones.

![A quarter of the chip bill isn't about chips. A bar of the whole bill, counted by words, a quarter of it in color: copying AI models. "It protects only closed AI models. The bill's words:", over the cut from page 33 of the bill: "(2) CLOSED-SOURCE ARTIFICIAL INTELLIGENCE MODEL.—The term "closed-source artificial intelligence model" means any artificial intelligence model with all of the following characteristics: (A) Proprietary key technical information, such as underlying model weights, that are necessary to reproduce and independently recreate the model and that are not willingly shared with third parties or otherwise made publicly available by the owner of the model;"](CARD.png)

S. 6088, the Export Controls Modernization Act, passed the House on December 21, 2026, [331 to 0](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s6088.xml). Section 6 of it has the heading "BLOCKING LARGE-SCALE ADVERSARIAL DISTILLATION EFFORTS" (page [27](pages/S6088_page_27.png)). It has 24.8% of the bill's words. The words "integrated circuit", the bill's name for a chip, do not stand in it once. "Closed-source" stands in it 25 times.

- **The tables:** [the bill by section](tables/sections.tsv), [words in section 6](tables/words_in_section_6.tsv), [every quotation](tables/quotations.tsv), [the letter of June 10](tables/letter_of_june_10.tsv), [the letter of June 17](tables/letter_of_june_17.tsv).
- **The bill:** [the official PDF](bill/S6088_enrolled.pdf), [its text](bill/S6088_enrolled.txt), [the quoted pages as pictures](pages).
- **The sources:** addresses and hashes in [sources.tsv](sources.tsv).
- **What it does not show:** that any letter or any company brought section 6 into the bill. See [LIMITS.md](LIMITS.md).

## Who asked

Anthropic and others asked for a law of this kind. A bill in the House is older than the letters.

| Date, 2026 | What |
| --- | --- |
| February 23 | Anthropic says that DeepSeek, Moonshot and MiniMax copied from Claude, and that "distillation attacks at this scale require a coordinated response across the AI industry, cloud providers, and policymakers" ([source](https://www.anthropic.com/news/detecting-and-preventing-distillation-attacks)). |
| April 15 | [H.R. 8283](https://www.govinfo.gov/content/pkg/BILLS-119hr8283ih/html/BILLS-119hr8283ih.htm) is introduced in the House, against "extracting key technical features of closed-source, American-owned artificial intelligence models". |
| April 20 | Bill Huizenga announces that bill: "Companies such as OpenAI, Google, and Anthropic have all indicated publicly that they have faced "distillation" attacks from State-backed Chinese AI companies" ([source](https://huizenga.house.gov/news/documentsingle.aspx?DocumentID=404341)). |
| April 22 | The House Foreign Affairs Committee: "Ordered to be Reported (Amended) by the Yeas and Nays: 43 - 0." ([source](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/hr/BILLSTATUS-119hr8283.xml)) |
| April 23 | The White House, in a memorandum on "Adversarial Distillation of American AI Models": the administration will "Explore a range of measures to hold foreign actors accountable for industrial-scale distillation campaigns", and "the United States will continue to foster a vibrant open-source ecosystem" ([source](https://www.whitehouse.gov/wp-content/uploads/2026/04/NSTM-4.pdf)). |
| June 10 | Anthropic writes to Tim Scott and Elizabeth Warren, chairman and ranking member of the Senate Banking Committee ([the letter](https://web.archive.org/web/20260728030644/https://www.musicbusinessworldwide.com/files/2026/06/Anthropic-letter.pdf), [CNBC](https://www.cnbc.com/2026/06/24/anthropic-alibaba-distillation-campaign.html)). Warren is one of the seven cosponsors of S. 6088, Scott is not ([source](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s6088.xml)). |
| June 17 | 22 people write to the leaders of both houses ([source](https://www.fddaction.org/wp-content/uploads/2026/06/NDAA-AI-Export-Controls-Coalition-Letter-6.17.2026.pdf)). |
| July 28 | The Center for Data Innovation on H.R. 8283: "Congress should add clear, statutory safe harbors for open-source development, academic research, and legitimate security testing." It also writes that the limit to closed models "appropriately targets the primary concern" ([source](https://datainnovation.org/2026/07/how-to-fix-the-ai-model-theft-bill-before-it-becomes-law/)). S. 6088 has words on research and testing (page 35), none on open-source development. |
| November | Dario Amodei of Anthropic wants "strong export controls blocking the shipment of chips and semiconductor equipment to China, blocks on remote access to datacenters by China, and strong security to protect model weights and algorithmic secrets and crack down on distillation" ([source](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)). |
| December 20 and 21 | Section 6 passes as a part of S. 6088. |

**Anthropic's letter of June 10** has three pages and is signed by its head of policy ([archived copy](https://web.archive.org/web/20260728030644/https://www.musicbusinessworldwide.com/files/2026/06/Anthropic-letter.pdf)). What it wants stands in one sentence on page 1:

> Congress should advance measures that facilitate threat information sharing between US AI labs, close loopholes allowing PRC AI labs to access advanced US chips, and penalize PRC labs responsible for distillation attacks.

S. 6088 has something on all three. The House bill, eight weeks older than the letter, had something on two:

| Number | Asked for | In S. 6088 | In H.R. 8283 of April 15 |
| --- | --- | --- | --- |
| 1 | Sharing information between the labs | Half. Section 6, page 30: a channel from each company to the Commerce Department. Nothing on sharing between the companies, and the word antitrust is not in the bill | The same channel |
| 2 | Loopholes to American chips: smuggling, data centers abroad | Section 4, pages 13 to 21, and section 2, new subsection (f), pages 3 and 4 | Nothing |
| 3 | Penalties for the labs that copy | Section 6: a public list, page 30, and a vote on the export blacklist, page 31. The sanctions on page 32 are for dealers in accounts | A public list, a vote on the export blacklist and sanctions |

Page 3 of the letter says more on each. On sharing, that it should be "both between the US government and leading frontier labs as well as between the frontier labs themselves", and: "Congress should clarify antitrust guidelines to allow AI labs to share information about tactics used by PRC AI labs that engage in distillation attacks". On the loopholes: "including through smuggling networks and by accessing data centers outside of China's borders". On the penalties: "including measures that would limit those actors' ability to use US AI models, acquire advanced US chips, and access data centers located outside China".

The channel to the government stood in the House bill in April almost word for word. The Secretary of Commerce "shall establish an information sharing mechanism that allows owners of closed-source AI models to voluntarily, quickly, and confidentially share information about model extraction attacks and fraudulent account network providers" with the Department of Commerce.

[Decrypt](https://decrypt.co/372130/anthropic-urges-congress-crack-down-ai-distillation-chinese-rivals) counted five things in the letter: "Anthropic urged lawmakers to expand intelligence sharing between frontier AI developers and the U.S. government, clarify antitrust rules to allow AI companies to share information about distillation attacks, strengthen export controls on advanced AI chips and compute, close loopholes that allow Chinese firms to access overseas data centers, and impose penalties on companies responsible for large-scale model extraction."

**The letter of June 17** asks for five things. All five are in S. 6088:

| Number | Asked for | In the bill |
| --- | --- | --- |
| 1 | AI chips for China | Section 2, pages 1 to 6 |
| 2 | Access to such chips from afar | Section 2, new subsection (f), pages 3 and 4 |
| 3 | Stolen and smuggled chips, checking where a chip is | Section 4, pages 13 to 21 |
| 4 | Machines that make chips | Section 3, pages 6 to 13 |
| 5 | Copying of AI models | Section 6, pages 27 to 35 |

The letter wants them in the defense bill, names H.R. 8283 by its number, and on copying it says: "We support the imposition of sanctions and other penalties that make such attacks cost more than they yield." The 22 signed as persons, among them people who work at FDD Action, the Heritage Foundation, the Hudson Institute and Americans for Responsible Innovation. The letter says that "affiliations are provided for identification purposes only". Anthropic is not among them.

**The older bill.** Representative Bill Huizenga, who introduced H.R. 8283, calls it one of the bills in this package (below). 46.8% of the words of section 6 stand in it as introduced, in runs of six words or more. What Amodei's essay asks for beside the rest of the bill is on [a page of its own](../two_votes_on_ai_and_what_amodei_asked_for/).

## What section 6 does

**It is against** "the unauthorized, industrial-scale extracting of the capabilities of a closed-source artificial intelligence model to replicate, develop, train, or improve another artificial intelligence model" (page [34](pages/S6088_page_34.png)).

**It covers only closed models.** The definition, whole (page [33](pages/S6088_page_33.png)):

> (2) CLOSED-SOURCE ARTIFICIAL INTELLIGENCE MODEL.—The term "closed-source artificial intelligence model" means any artificial intelligence model with all of the following characteristics: (A) Proprietary key technical information, such as underlying model weights, that are necessary to reproduce and independently recreate the model and that are not willingly shared with third parties or otherwise made publicly available by the owner of the model; (B) Access and use governed by terms of service or contractual agreements that are established by the owner of the model; and (C) Access that is provided via an application program interface or another consumer-facing, owner-controlled interface without enabling third parties to obtain, modify, or host the closed-source artificial intelligence model on their own data servers or other technology unless specifically authorized by the owner of the model.

| Page | What it does | Words |
| --- | --- | --- |
| [29](pages/S6088_page_29.png) | The companies and others are heard | "the President shall consult with owners of closed-source artificial intelligence models that have been the targets or victims of model extraction attacks, cloud hosting platforms that host closed-source artificial intelligence models, academic experts, industry fora, and other appropriate entities" |
| [30](pages/S6088_page_30.png) | The companies can tell the government in confidence | The Secretary of Commerce "shall establish an information-sharing mechanism that allows owners of closed-source artificial intelligence models to voluntarily, quickly, and confidentially share information about model extraction attacks and fraudulent account network providers with the Department of Commerce" |
| [30](pages/S6088_page_30.png) | A public list of those who copy | The Secretary shall "maintain a list, to be known as the "AI Model Extraction Attackers List"". Before that whoever is to be put on it gets "notice of the proposed designation, a summary of the supporting evidence, and a reasonable opportunity to respond" |
| [31](pages/S6088_page_31.png) | A vote on the blacklist for exports, by a committee of agencies | A majority decides "with respect to whether each entity described in paragraph (2) should be added to the Entity List" |
| [31](pages/S6088_page_31.png) | What the companies tell the President stays secret | "Any confidential information provided to the President by the owner of a closed-source artificial intelligence model shall be exempt from disclosure under section 552(b)(3) of title 5, United States Code (commonly referred to as the "Freedom of Information Act"), unless the owner expressly consents to the disclosure." |
| [32](pages/S6088_page_32.png) | The President may impose sanctions, on dealers in accounts | On "a foreign person identified as a fraudulent account network provider" who knowingly helps such an attack |

A "fraudulent account network provider" "means any foreign person that" gives a person of concern access to a closed model that it could not get by itself (page [34](pages/S6088_page_34.png)).

## On the House floor

The House debated S. 6088 on December 21, 2026, before the vote ([Congressional Record](https://www.govinfo.gov/content/pkg/CREC-2026-12-21/pdf/CREC-2026-12-21.pdf), pages H8129 to H8134, [the text of the debate](bill/House_debate_December_21.txt)). Five members spoke of the copying of AI models:

| Member | Words |
| --- | --- |
| Brian Mast | "If China cannot buy our chips, rent our chips online, smuggle our chips, distill our models, or use our tools to make their own chips" |
| Gregory Meeks | "the Deterring American AI Model Theft Act will direct the Department of Commerce to address China's industrial-scale AI distillation attacks against America's labs" |
| Brett Guthrie | "China is engaged in an industrial-scale effort to copy America's leading frontier AI models through a process known as distillation" |
| Bill Huizenga | "My second bill, the BLADE Act, originally called the Deterring American AI Model Theft Act, stops systematic extraction of model weights and architecture characteristics from proprietary, closed-source U.S. models" |
| George Whitesides | "down on large-scale theft of American AI models" |

In the debate, and in the two written statements printed with it (Zoe Lofgren and Sydney Kamlager-Dove), nobody says "open source", "open-weight" or "open model". The same search finds "closed-source" once. The file has 7,438 words, with the page heads and the last lines of the bill.

Bill Huizenga said why copying belongs to the chips: Chinese AI companies "use this information to build their own models, circumventing compute restrictions". Brett Guthrie, chairman of the Committee on Energy and Commerce, said of the part on copying: "This legislation, particularly the BLADE Act, touches on House Energy and Commerce Committee jurisdiction, including matters related to consumer protection, fraud, AI safety, and interstate and foreign commerce. Unfortunately, the process to advance this legislation on a bicameral basis did not provide for the typically robust legislative process needed to fully vet the various downstream effects of the bill, but I thank the chairman and his staff for meeting with my staff at multiple points to work together."

## The other bill, for open models

Tom Cotton, the sponsor of S. 6088, introduced [S. 5896](https://www.cotton.senate.gov/wp-content/uploads/2026/12/12.10.26-Open-AI-Bill.pdf), the Open-Source AI Leadership Act, on December 10, 2026, with Mike Rounds: "To direct the Secretary of Commerce to support the adoption and use of open artificial intelligence models developed by United States persons, and for other purposes."

| | S. 5896, open models | S. 6088, with the part on closed models |
| --- | --- | --- |
| Introduced | December 10, 2026 | December 20, 2026 |
| Then | To the Senate's Commerce Committee, December 10 ([record](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s5896.xml), opened on December 29, 2026) | Passed the Senate on December 20 and the House on December 21 |

The House has a bill of the same name, [H.R. 10152](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/hr/BILLSTATUS-119hr10152.xml) by Gabe Evans, of August 27, 2026. The Committee on Energy and Commerce voted for it on September 16, 26 to 21. The record, opened on December 29, 2026, shows no vote of the House. Both bills die with this Congress on January 3, 2027 if nobody passes them.

## The bill by section

| Section | About | Pages | Words | Share of words | Share of letters | Share of lines |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Name of the law | 1 | 17 | 0.1% | 0.1% | 0.2% |
| 2 | A license for chips sent to countries of concern | 1 to 6 | 2,055 | 14.8% | 14.0% | 13.6% |
| 3 | Machines that make chips | 6 to 13 | 2,940 | 21.2% | 21.3% | 20.0% |
| 4 | Checking where a chip is after it was sold | 13 to 21 | 3,301 | 23.8% | 24.8% | 25.8% |
| 5 | Fines, officers, licensing | 22 to 27 | 2,059 | 14.9% | 14.3% | 15.1% |
| 6 | Copying of AI models | 27 to 35 | 3,436 | 24.8% | 25.3% | 25.1% |
| 7 | Fentanyl sanctions | 36 | 41 | 0.3% | 0.2% | 0.2% |

Counted without the lines at the head of each page. By words and letters section 6 is the longest, by lines section 4 is.

## Words in section 6

| Word | In section 6 | In the whole bill |
| --- | --- | --- |
| closed-source | 25 | 25 |
| open-source | 0 | 0 |
| integrated circuit | 0 | 107 |
| chip | 0 | 42 |
| semiconductor | 0 | 29 |
| antitrust | 0 | 0 |

## Check it

```sh
python3 -IB build/count.py --check
```

It finds every quotation from the bill again on its page, counts the sections and the words, compares section 6 with the older bill, and holds this page against the tables. The last line is `count: PASS`. It needs nothing but Python.

## Who read it

Claude, an AI model, read all 36 pages of the bill, H.R. 8283 and both letters on December 22, 2026, and looked at the quoted pages of the bill as pictures. No lawyer has read this page.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. `page/CUT_TERM.png` and `page/CUT_OPEN.png` are the two parts of one passage on page 33 of the enrolled bill, rendered from the PDF at 864 dots an inch, the second part larger. The passage is cut in pieces, and no word is left out. Nothing is set anew. The color under the words is ours. The bar goes by the words in `tables/sections.tsv`. The address is in `sources.tsv`, the hash of the source and the place of each cut in the `.json` files beside the pictures.

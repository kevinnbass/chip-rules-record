# Seven AI bills in Congress, in their own words: in some the AI company gets protected, in others you could get the bill

![The title says, I had 218 AI bills in Congress read to the last page. In some of them the AI company gets protected. In others you could get the bill. Below it are seven bills in rows, with two columns, you and the AI company. Dark fields could hit that side, light ones protect it. S. 2937, AI LEAD Act. You, You used a faulty AI, it hurt somebody, its maker is broke? They could sue you. The company, It's liable first, as long as it can pay. H.R. 9619, People-First Chatbot Act. You, Your chatbot hurts a user? The user could sue you, even if you were careful. The company, The same goes for its own chatbots. H.R. 9917, AI Kill Switch Act. You, Homeland Security names your account? The company must be able to cut you off. The company, Up to $20 million a day if it breaks an order, but it could go to court. S. 5493, Ban Artificial Superintelligence Act of 2026. You, Up to 20 years in prison for recklessly having a banned AI. The company, The same for its bosses. An engineer is out of the business for 10 years. H.R. 8516, American Leadership in AI Act. The company, What it tells the government's testers couldn't be used to regulate it. H.R. 9477, AI Incident Reporting Act. You, The company's report could name you as a suspect. The company, In court that report couldn't be used against it, with a few exceptions. S. 4915, AI Labeling Act of 2026. You, A realistic AI fake of you, spread for money to get around its label? You aren't on the bill's list of who could sue. The company, It's on the list, if it's harmed. Under them are two prints, page 18 of S. 2937, where the deployer may be held liable to the same extent as the developer, and page 14 of H.R. 8516, where what a company shares may not be used to regulate it. The small print says how the seven were picked, that all seven put duties or penalties on the company, too, that five have names from both parties, and that none is a law](CARD.png)

**A second card, one point only:**

![A Senate bill could make you liable for a broke AI maker](CARD__v2.png)

[That card in words](ALT__v2.txt). Draw it again: `python build/bigcard.py build/card_v2.json CARD__v2.png`.

Claude read 218 AI bills of the 119th Congress. A search for words like "AI" and "chatbot" in the titles had found them. They're in [the list of the 218](data/the_218_bills.tsv), and [this page](data/HOW_THE_218_WERE_CHOSEN.md) says how they were chosen. We picked these seven because each has a sentence that matters to somebody who only uses AI. None of the seven is law.

| | Bill | What it means for you | Sponsor | Cosponsors |
|---|---|---|---|---|
| 1 | [S. 2937, AI LEAD Act](https://www.govinfo.gov/content/pkg/BILLS-119s2937is/pdf/BILLS-119s2937is.pdf) | If a faulty AI that you used hurts somebody and its maker can't pay, they could sue you. | [Richard Durbin, Democrat, Illinois](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s2937.xml) | 2 Democrats, 2 Republicans, 1 independent |
| 2 | [H.R. 9619, People-First Chatbot Act](https://www.govinfo.gov/content/pkg/BILLS-119hr9619ih/pdf/BILLS-119hr9619ih.pdf) | If you put a chatbot online and it hurts a user, the user could sue you, even if you were careful. | [Valerie Foushee, Democrat, North Carolina](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/hr/BILLSTATUS-119hr9619.xml) | 3 Democrats |
| 3 | [H.R. 9917, AI Kill Switch Act](https://www.govinfo.gov/content/pkg/BILLS-119hr9917ih/pdf/BILLS-119hr9917ih.pdf) | The government could name your account as a risk, and the company would have to be able to cut you off. | [Ted Lieu, Democrat, California](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/hr/BILLSTATUS-119hr9917.xml) | 14 Democrats, 2 Republicans |
| 4 | [S. 5493, Ban Artificial Superintelligence Act of 2026](https://www.govinfo.gov/content/pkg/BILLS-119s5493is/pdf/BILLS-119s5493is.pdf) | For recklessly having a banned kind of AI, you could go to prison for up to 20 years. | [Bernie Sanders, independent, Vermont](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s5493.xml) | none |
| 5 | [H.R. 8516, American Leadership in AI Act](https://www.govinfo.gov/content/pkg/BILLS-119hr8516ih/pdf/BILLS-119hr8516ih.pdf) | What a company tells the government's AI testers couldn't be used to regulate that company. | [Ted Lieu, Democrat, California](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/hr/BILLSTATUS-119hr8516.xml) | 3 Democrats, 1 Republican |
| 6 | [H.R. 9477, AI Incident Reporting Act](https://www.govinfo.gov/content/pkg/BILLS-119hr9477ih/pdf/BILLS-119hr9477ih.pdf) | The company's report couldn't be used in court against the company. The bill says nothing like that for a suspect it names. | [Nathaniel Moran, Republican, Texas](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/hr/BILLSTATUS-119hr9477.xml) | 3 Democrats |
| 7 | [S. 4915, AI Labeling Act of 2026](https://www.govinfo.gov/content/pkg/BILLS-119s4915is/pdf/BILLS-119s4915is.pdf) | If somebody knowingly spreads a realistic AI fake of you for money, to get around its label, a harmed AI company could sue. You aren't on that list. | [Brian Schatz, Democrat, Hawaii](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s4915.xml) | 1 Democrat, 2 Republicans |

Page numbers are those of the printed bill. Bill 4 has a twin in the House, [H.R. 10538](https://www.govinfo.gov/content/pkg/BILLS-119hr10538ih/pdf/BILLS-119hr10538ih.pdf), with the same words, by [Greg Casar, Democrat, Texas](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/hr/BILLSTATUS-119hr10538.xml), with 13 Democrats as cosponsors. Five of the seven have names from both parties: numbers 1, 3, 5, 6 and 7.

## 1. You used the AI, and its maker is broke

- **S. 2937, section 302(a), page 18:** "If the developer is not a party to a liability action because the developer is not subject to the court's jurisdiction, is insolvent, or cannot otherwise be made to answer for the harm, the deployer may be held liable to the same extent that the developer would have been liable under section 101."
- **Why that's you** (page 4): "The term 'deployer' means a person, including a developer, who uses or operates a covered product for— (A) the person's own personal or commercial use; or (B) use by a third party." And a person is, first of all, "any individual" (page 6).
- **What speaks against our reading.** The hurt person still has to prove the case against the maker. You're out if the maker is in court and can pay. You could ask for your money back (page 19): "A deployer that is held liable for harm caused by the developer under subsection (a) may pursue indemnification, including the recovery of attorney fees and litigation costs, from the developer." That helps little if the maker is broke.
- **The maker has it harder.** If the AI had a dangerous defect (pages 14 and 15), "the developer of a covered product shall be strictly liable for harm caused by the defective condition of the covered product, notwithstanding— (A) that the developer exercised all possible care in the design or distribution of the covered product; or (B) that the claimant did not purchase the covered product directly from the developer or otherwise enter into a contractual relationship with the developer."

## 2. You put a chatbot online

- **H.R. 9619, section 4(d), page 16:** "A user of an artificial intelligence chatbot who suffers an injury in fact caused through the use of the artificial intelligence chatbot may bring an action against the artificial intelligence chatbot provider in an appropriate State court or an appropriate district court of the United States to recover actual damages from the artificial intelligence chatbot provider, even if— (1) the artificial intelligence chatbot provider exercised all reasonable care in the design and distribution of the artificial intelligence chatbot; or (2) the artificial intelligence chatbot provider did not directly distribute the artificial intelligence chatbot to the user or otherwise enter into a contractual relationship with the user."
- **Why that's you** (page 20): "The term 'artificial intelligence chatbot provider' means any person who creates, distributes (including to a third party), or otherwise makes publicly available an artificial intelligence chatbot." There's no exception for free or small ones.
- **What speaks against our reading.** A simple shop bot is out. The law wouldn't cover a program (page 19) "the responses of which are limited to contextualized replies; and (II) that is unable to respond on a range of topics outside of a narrow specified purpose." Somebody has to be hurt by using it, and this sentence gives only the actual damage.
- **The big companies are bound, too.** Each provider would have to check its chatbot for risks every month (page 7).

## 3. The government names your account

- **H.R. 9917, section 2220F(b)(1)(A)(iii), page 4:** "Suspend access to such technology with respect to an account, user, or use pattern identified by such covered entity or the Secretary as posing a risk of any of the following: (I) A covered incident. (II) A violation of law or the terms of service of such technology."
- **Who has to be able to do that** (page 3): "the Secretary, acting through the Director, shall by rule require a covered entity to carry out the following: (A) Maintain a technical capability to carry out the following actions:" That's the Secretary of Homeland Security, and the company has to be a big one, with (page 12) "not less than $500,000,000 in gross revenue from such technology in the calendar year preceding the calendar year at issue."
- **What speaks against our reading.** The company has to be able to cut you off. The sentence doesn't say that it must do so because you were named. An order needs a serious incident first (page 6): "If the Secretary, acting through the Director and in consultation with the Secretary of Commerce and the Director of National Intelligence, determines that a covered incident has occurred, the Secretary may order the covered entity at issue to take action proportionate to the nature and immediacy of such incident, which may include any of the actions described in subsection (b)(1)(A)."
- **The way to court** (page 8): "A covered entity for which there is an order under paragraph (1) may request review of such order in the United States Court of Appeals for the District of Columbia Circuit on petition filed not later than 60 days after such order." It's for the company, against an order. For a user nothing like that stands in the bill. It doesn't say that users can't sue under other laws.
- **The company has it harder.** If it breaks an order, it could pay up to $20,000,000 a day (page 9).

## 4. You have an AI that can break into computers

- **S. 5493, section 13(b), pages 14-15:** "Any covered policymaking individual or rogue actor who recklessly violates section 8, 9, or 12 or a rule promulgated thereunder shall be fined under title 18, United States Code, and imprisoned for not more than 20 years."
- **What's banned** (section 9(a), page 10): "No person may develop, deploy (either internally or externally), acquire, possess, fund, import, or transfer artificial superintelligence or artificial intelligence systems that display one or more superintelligence precursor characteristics, including any elements sufficient to reconstruct the artificial superintelligence or artificial intelligence system's capabilities."
- **Breaking in is on the list** (page 6): "The term 'superintelligence precursor characteristics' means characteristics of an artificial intelligence system that could lead to the creation or generation of artificial superintelligence, including the following:" And then: "The capacity to access secured digital or physical infrastructure, such as a computer information system or network, without authorization or in excess of authorized access."
- **Why that's you** (page 14): "The term 'rogue actor' means an individual who is not employed by or otherwise affiliated with a covered entity." A covered entity has a license from a department that the bill would set up. The bill calls it a charter.
- **The engineer** (page 15): "Any individual who is not a covered policymaking individual who recklessly violates section 8, 9, or 12, or a rule promulgated thereunder, shall be barred from employment in the artificial intelligence industry for a period of 10 years." By its words that isn't only for engineers. The Secretary could overturn the finding.
- **What speaks against our reading.** A defender will say that a simple hacking tool can't lead to superintelligence and isn't meant. You'd have to be reckless. The bill doesn't say whether using a chatbot over the internet is having one. We read it as an AI on your own computer.
- **The company has it harder.** It could lose its charter, its intellectual property and its assets (pages 16 and 17).

## 5. The company tells the testers

- **H.R. 8516, section 101(b), as 5304(e), page 14:** "Information shared by an entity with, or provided to, the Director for the purpose of the activities described in this section may not be used by any Federal, State, local, or Tribal department or agency to regulate the activity of such entity."
- **Who the Director is** (page 6): "Director of the National Institute of Standards and Technology (in this section referred to as the 'Director') shall establish a center on artificial intelligence, to be known as the 'Center for AI Standards and Innovation'". The center tests AI for the government.
- **What speaks against our reading.** The word is "entity", so a university is in, too. Sharing is voluntary. What has to be reported anyway stays that way. The bill says that nothing in this part may (page 15) "modify any regulatory requirement to report or submit information to a Federal, State, Tribal or local department or agency." An agency could still use what it learns elsewhere. And it would end after six years.

## 6. The company reports an incident, and you're the suspect

- **H.R. 9477, section 2(d)(4)(A), pages 10-11:** "A report submitted under this section, and any communication or material created for the sole purpose of preparing or submitting such a report, may not be received in evidence, subjected to discovery, or otherwise used in any civil or criminal action or administrative proceeding against the covered model developer that submitted the report, communications, or material."
- **What's in the report** (page 8): "Any known or suspected threat actor, attack vector, system vulnerability, safeguard failure, or other relevant causal or contextual information."
- **Who gets it** (page 12): "The Secretary may share information submitted under this section with other agencies, including an element of the intelligence community and law enforcement agencies, where appropriate and consistent with applicable law." These are federal agencies. The FBI is one that enforces the law. The bill doesn't name it.
- **What has to be reported** (page 4) is, among other things, "Behavior expressing that the model is attempting to evade human oversight, deceive evaluators or operators, circumvent safeguards, resist shutdown or modification, obtain unauthorized access to tools, systems, or privileges, or otherwise undermine the ability of human operators to reliably control the model," but not what only shows up in a test made to bring it out. Theft of the model counts, too.
- **What speaks against our reading.** The shield has holes. The report can be used against a danger to national security or public safety. And nothing in this part may (page 11) "limit use of a report, or information in the report, to determine compliance with or enforce the requirements of this section;" or "affect the liability of any person for the underlying incident, conduct, or capability described in a report in which such liability can be established on the basis of information obtained independently of the report." The company is forced to report within 7 days, and the shield is what it gets for that.

## 7. Somebody spreads an AI fake of you for money

- **S. 4915, section 6(a), page 19:** "A provider of a generative artificial intelligence system or covered online platform who is harmed by a violation of section 3(a) using that system or platform may bring a civil action against the violator in an appropriate district court of the United States."
- **What's banned** (page 8): "No person shall knowingly and for financial benefit, enable, facilitate, or conceal the circumvention or falsification of a disclosure required under section 2 by knowingly distributing— (A) covered AI-generated content that does not include the required disclosure; or (B) non-AI-generated content that includes such disclosure." The disclosure is the label. The rule is for content that a reasonable person would take for real (page 29).
- **Who else could sue** (page 12): "The Attorney General may bring a civil action in an appropriate district court of the United States against any person who violates section 3(a)." The states could, too (page 16).
- **What speaks against our reading.** The bill doesn't take away other laws that the person in the fake could use. The AI company has to be harmed, and its own system has to be used. The AI company would also have to put the label on in the first place (page 2).

## What speaks for these bills

- **Most of them are hard on the companies.** All seven put duties or penalties on them. Number 5 forbids employers, companies included, to punish AI whistleblowers (pages 153 and 154). Above we only speak of its part on the testers. The bill has 195 pages.
- **Each has a reason.** Number 1 wants somebody to pay when a person is hurt and the maker is gone. Number 5 wants companies to talk openly to the testers. Number 6 gives the shield for a report that the company has to make.
- **We put them side by side.** Numbers 1, 2 and 4 could cost you, and they bind the company, too. Numbers 5 and 7 protect the company. Numbers 3 and 6 have something of both: number 3 binds the company and gives it a way to court that you don't get, and number 6 shields the company's report, which can name you.

## Where they stand

None of the seven is law. All were sent to a committee, and number 3 went on to a subcommittee the next day. The government's files, linked at the sponsors' names, show no step after that. We looked on December 25, 2026. The [20th Amendment](https://www.archives.gov/founding-docs/amendments-11-27) ends the terms of the House, and with them the 119th Congress, "at noon on the 3d day of January". That's January 3, 2027. A bill that hasn't passed by then is gone, and somebody has to bring it in again.

- **The tables:** [the seven bills](tables/the_seven_bills.tsv), [every quotation](tables/quotations.tsv).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What this page does not show:** [LIMITS.md](LIMITS.md).

> **Who wrote this.** Claude, which is made by Anthropic, read the bills and wrote this page. Anthropic is an AI company, and bills like these would bind it, too. Please read them yourself, the addresses are here.

## Check it

```sh
python3 -IB build/count.py --check
```

It holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources. That needs the program `pdftotext`.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. Each row is one row of [the_seven_bills.tsv](tables/the_seven_bills.tsv). A dark field could hit that side, a light one protects it, an empty frame leaves it out, and a dash means that the passage on the testers isn't about somebody who only uses AI. The lines in the fields are ours, and the program looks up the sentence behind each of them on its page of the bill. The two prints are one whole paragraph each, as `pdftoppm` draws the saved bill, without the numbers of the lines. The yellow is ours. The `.json` beside each print has its source, its hash and its places.

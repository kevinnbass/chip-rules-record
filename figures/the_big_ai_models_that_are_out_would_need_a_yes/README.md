# Under a Senate bill, the biggest AI models that are out today would have to ask the government if they can stay. If there's no yes after at most 180 days, they'd have to go

![The title says, Under this bill the biggest AI models that are out today would have to ask if they can stay. No answer is a no. Below it are three rows, what the government says and what happens to the model. With a yes it stays. With a no it has to go. The third row is black. It says that the model has to go, too, when there's no answer. Below the rows is a print of section 9(h)(3) of the bill, seven lines, with the two lines on the Director's determination marked in yellow. The small print says how long they'd get at most, who decides, and whose bill it is](CARD.png)

The bill is S. 5856, the MONITOR Act, by Senator Adam Schiff, a Democrat from California. It came in on December 3, 2026 and went to the Senate's Commerce Committee ([status](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s5856.xml)). It ends with that Congress on January 3, 2027. It can be brought back in the next one. The pages below are those of [the official print](https://www.govinfo.gov/content/pkg/BILLS-119s5856is/pdf/BILLS-119s5856is.pdf).

## Three answers

| The answer | The model | Section, page |
|---|---|---|
| The government says yes | **It stays.** | 9(h)(3), page 83 |
| The government says no | **It has to go.** | 9(h)(1)(A), page 82 |
| The government doesn't answer | **It has to go.** | 9(h)(3), page 83 |

- **Until then,** page 82: the model "may remain deployed until the earlier of— (i) the date that is 180 days after the applicability date; or (ii) the date on which the Director issues a written determination".
- **After that,** page 83: "Upon expiration of the period described in paragraph (1)(A), an artificial intelligence model described in paragraph (1) may remain deployed only if the Director has made the determination required under subsection (f) that the artificial intelligence model may be deployed."
- **If the Director is late.** There is a deadline, page 79: "The Director shall issue a written determination not later than 30 days after receiving a report of an evaluation". The bill doesn't say what follows if the Director misses those 30 days. But the 180 days run on, and after them the model needs a yes to stay. No sentence in the bill turns silence into one.

## The rest of section 9, and the fine

- **Which models.** Those that took a lot of computing (page 12, the line is a 1 with 26 zeros), and others where the Director finds that "deployment of the artificial intelligence model may materially increase risk of severe harm." (page 75). So the biggest ones, and not every AI. The bill names no model.
- **Not every well-known model is over that line.** Dario Amodei, the CEO of Anthropic, wrote on X on December 8, 2026 about new bills in California. Several of them have a line that is ten times lower. He calls that positive, "closing an important loophole where, e.g., Opus 5.5 would not have been subject to regulation." ([printed in full here](https://www.reporterworldnews.com/news/world/2026/12/09/anthropic-dario-amodei-backs-key-provisions-us-ai-safety-bills)). Schiff's bill has the higher line. So a model like that would only be in it if the Director finds it too risky or changes the line.
- **When.** The rules start on "the later of the date that is 180 days after the date of enactment of this Act or the date on which the Director publishes the criteria and procedures" (page 75). From that day on the models that are out get 180 days at most.
- **The next big model** needs the yes before it comes out, page 75: "a covered developer may not deploy an artificial intelligence model until an independent evaluation of the artificial intelligence model has been completed and the Director has approved the deployment".
- **Who decides.** One office in the Department of Commerce, page 20: "headed by a Director appointed by the Secretary of Commerce." The bill doesn't ask for a vote of the Senate on that person.
- **Open models.** To "deploy" one also means to make "the capabilities of an artificial intelligence model, or the model weights of an artificial intelligence model available in interstate or foreign commerce to a third party" (pages 9 and 10). The words "open source" and "open-weight" aren't in the bill, and there's no exception for them.
- **If a company leaves its model up,** page 96: "a civil penalty of not more than $1,000,000 per violation, which the Attorney General may recover in a civil action". And pages 96 and 97: "each day during which the violation continues shall constitute a separate violation." A court sets the sum.

## What Schiff's own papers say about it

- **The press release** says that the bill would "require federal government approval when the most advanced systems are released to the public" ([release](https://www.schiff.senate.gov/news/press-releases/news-sen-schiff-introduces-major-ai-safety-package-to-place-guardrails-on-frontier-development/)). It doesn't say that the models that are already out would need a yes, too. It only says that "the Director may order a developer to halt training or recall a deployed model", and that's for an emergency.
- **The four-page summary** does, on page 3: "Models already deployed may remain available for up to 180 days while they are evaluated." ([summary](https://www.schiff.senate.gov/wp-content/uploads/2026/12/EMBARGOED-Monitor-Act-Section-by-Section.pdf)) It doesn't say what happens after that.
- **Who backs the bill.** The release says that it "is endorsed by Americans for Responsible Innovation (ARI) and Encode AI." Anthropic isn't named, neither in the release nor in the bill.

## What speaks for the bill

- **Its reason.** Schiff: "In recent months, we have seen the flashing warning signs, as rogue AI agents have hacked companies, banks, and government systems." ([release](https://www.schiff.senate.gov/news/press-releases/news-sen-schiff-introduces-major-ai-safety-package-to-place-guardrails-on-frontier-development/))
- **A no needs reasons,** in writing, with "the material technical and factual basis for the determination" (page 80).
- **Only safety counts.** A no "shall be based solely on— (A) the applicable Federal statutory and regulatory safety requirements" and the record (page 81).
- **The company can answer, ask again and go to court,** page 82: "An adverse final determination under paragraph (2) shall be subject to judicial review in the United States Court of Appeals".
- **The time can be enough.** The test is due "Not later than 90 days after the date on which a request is made" (page 78), and then the Director has the 30 days.

## Next to Dario Amodei's list

On November 30, 2026, three days before the bill, Dario Amodei, the CEO of Anthropic, put out five things that an AI law should have ([essay](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)). Three of them are in the bill:

| On Amodei's list | In the bill |
|---|---|
| **Testing, and the government can say no.** "The government should have the ability to block both commercial model releases and internal frontier training/deployments if they present an unacceptable risk to the public" | page 75, the sentence above on the next big model |
| **Inspectors inside the company.** "All frontier AI companies should be required to grant roughly employee-like access to embedded evaluators" | page 64: "Each frontier developer shall be subject to continuous embedded monitoring by the assigned monitor for the frontier developer throughout frontier development activity." |
| **Safety standards from an agency.** "legislation could direct a qualified agency (such as CAISSI) to implement a set of capability thresholds and safety/security requirements, and block the training or deployment of models which don’t meet these requirements." | page 25, the Director "shall promulgate minimum safety and security standards applicable to frontier developers and frontier development activity." |

The fourth, risk assessments, is in it in part. The fifth, a waiting period before a new model helps to build the next one, isn't. Amodei also asks for "a well-defined administrative process to avoid arbitrary, secretive judgement calls". The list has no sentence on the models that are already out, there the bill goes further. And for the most serious cases Anthropic's own paper of December 15 wants "a court order to restrict the development, internal use, or deployment of the affected models" ([paper](https://www.anthropic.com/news/policy-principles-embedded-evaluators)). That isn't a yes from a Director. We have found no paper that shows that the bill came from the list or the list from the bill. On [another page](https://github.com/kevinnbass/nvidia-doj-letter-network/tree/main/figures/SL1-anthropics-five-elements-against-the-laws-and-the-bills) we hold the five against eight bills and three state laws.

## Others have written about this

CTOL Digital, December 4, 2026: "Existing deployments get no permanent grandfathering." ([article](https://ctol.digital/news/us-frontier-ai-release-approval-doj-corporate-accountability/))

- **The tables:** [the three answers](tables/the_answers.tsv), [the list and the bill](tables/the_list_and_the_bill.tsv), [every quotation](tables/quotations.tsv).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What this page does not show:** [LIMITS.md](LIMITS.md).

> **Who wrote this.** Claude, which is made by Anthropic, read the bill and wrote this page. Please read pages 82 and 83 yourself, the address is here.

## Check it

```sh
python3 -IB build/count.py --check
```

It holds this page against its tables. Its last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources, the PDFs by their page. That needs the program `pdftotext`.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. The three rows are the three rows of [the_answers.tsv](tables/the_answers.tsv), and the program refuses if there are more or fewer. The print is section 9(h)(3), seven whole lines of page 83 of the printed bill, as `pdftoppm` draws the saved PDF, without the line numbers in the margin. The yellow is ours. The `.json` beside the print has its source, its hash and its places.

# A bill that both houses have passed lets the government keep a record of exported AI chips and who uses them. In 2023 a registry of AI chips and their uses stood on Anthropic's list for checking AI developers

![The title says, Keeping track of AI chips, twice. Three large prints. The chip bill, December 2026, page 21. For chips that go abroad, the government may: (marked in yellow: maintain a record) of covered integrated circuit products and include in the record (marked in yellow: the location and current end-user of each such product). Anthropic to the government, June 2023, page 15. So that regulators could: (marked in yellow: verify that model developers) were complying with safety standards. First on its list of what the government could explore: (marked in yellow: A registry tracking transfers and uses of cutting-edge AI chips). The small print: Anthropic wrote that the government "could also explore" it, and that questions remain. The bill's record is for chips that go abroad, and the bill says that it doesn't order a kill switch. Nothing here shows that the bill has it from Anthropic](CARD.png)

| Paper | Day | Page | What is recorded | Which chips | What for | Where it stands |
|---|---|---|---|---|---|---|
| The chip bill, S. 6088 | December 2026 | 21 | "the location and current end-user of each such product" | AI chips for data centers that go abroad | to check whether a chip "has been illegally diverted" | passed by both houses, sent to the President on December 21, 2026 |
| Anthropic to the Commerce Department | June 2023 | 15 | "transfers and uses" | "cutting-edge AI chips" | "to verify that model developers were complying with safety standards" | an idea that the government "could also explore" |
| Rep. Bill Foster's next bill, as told to a reporter | November 12, 2026 | - | "licenses to operate advanced GPUs" | "advanced GPUs" | a way to disconnect smuggled chips | planned for 2027, no text yet |

**The two lists have different purposes.** The record in the bill is part of a section against smuggling. The registry of 2023 was named as one way to check on the companies that build AI. This page puts the two papers side by side. Nothing here shows that the bill has it from Anthropic.

## June 2023: Anthropic's list

The Commerce Department had asked for comments on how to hold AI companies to account. Anthropic answered with [21 pages](https://www.regulations.gov/comment/NTIA-2023-0005-0640). Page 15:

> Alongside pre-registration, the government could also explore tracking and regulating advanced models and the components required to develop them. This would provide the regulatory structure to allow regulators to verify that model developers were complying with safety standards. Questions remain on how to make such a system robust, privacy-preserving, and minimally burdensome so that it does not compromise US competitiveness.

Right below that comes the list, all five points:

> Possible components include:
>
> - A registry tracking transfers and uses of cutting-edge AI chips
> - Pre-registration and safety verification of large new model runs
> - Compliance auditing (e.g., remote or on-site monitoring)
> - Enforcement actions against non compliant developers
> - Tracking the export of model weights and code for models above a certain capability threshold

Among the recommendations on the same page is this one. It doesn't name the registry:

> Consider more stringent measures for ensuring adherence to safety standards, including controlling and monitoring access to advanced AI models and the components required to develop them.

## November 12, 2026: Rep. Bill Foster on the next bill

Rep. Bill Foster of Illinois talked with [MIT Technology Review](https://www.technologyreview.com/2026/11/12/1148483/nvidia-chip-tracking/) about a bill for the new year:

> Foster told MIT Technology Review he intends to introduce new, stricter legislation in the new year that would offer a workaround.

> The new rule would require licenses to operate advanced GPUs, and before a GPU could connect, its valid license would need to be verified.

Those are the reporter's words. The sentence before says what the workaround is for: the tracking in the bill would "only tell investigators where the chips are, not offer a way to disconnect them if it’s revealed they have been smuggled".

Foster had talked about such licenses before, [on May 31, 2025](https://www.far.ai/event-recordings/bill-foster-regulation-of-frontier-models-confidential-computing-ai-alignment). Smuggling comes first in that talk. And then:

> most people believe there are going to be some responsibility to report what you're doing with these large arrays of chips. This provides a touch point for enforcement of that.

In the same talk Foster says: "You can make the argument if it's Google in the United States, you can kind of trust that they'll keep things under control." There's more on [the page on that bill](https://github.com/kevinnbass/chip-rules-record/tree/main/figures/foster_next_bill_a_license_to_operate_a_gpu).

## December 2026: the bill

[S. 6088](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/pdf/BILLS-119s6088enr.pdf), the Export Controls Modernization Act of 2026. Section 4 is about proof that an exported chip hasn't been smuggled. Page 16 says that the Under Secretary of Commerce for Industry and Security

> shall require any covered integrated circuit product that is exported, reexported, or in-country transferred to or within a foreign country to be secured by a chip security mechanism that enables reliable verification of whether the product has been illegally diverted to destinations of concern

What the Under Secretary may do to enforce that begins at the bottom of page 20:

> in carrying out this subsection, the Under Secretary may

> (A) verify, in a manner the Under Secretary determines appropriate, the ownership and location of a covered integrated circuit product that has been exported, reexported, or in-country transferred to or in a foreign country

And page 21:

> (B) maintain a record of covered integrated circuit products and include in the record the location and current end-user of each such product

> (C) require any person involved in the design, manufacture, sale, physical security, oversight, distribution, export, or licensed transfer of a covered integrated circuit product being exported, re-exported, or in-country-transferred to a foreign country to provide the information needed to maintain the record (such as essential information relating to the chip security mechanisms, or the end-user of covered integrated circuit products located outside of the United States).

The section is meant for big chips. Page 14 tells the Under Secretary to keep its list of chips up to date

> to ensure only integrated circuits, computers, electronic assembly, or components designed or marketed for datacenter use are subject to the requirements of this section.

The [status file of the bill](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/s/BILLSTATUS-119s6088.xml), in its version of December 24, 2026, has this as the last step on December 21:

> Presented to President.

## What speaks against it

- **Anthropic named the registry as an idea and didn't demand it.** The government "could also explore" it, and "Questions remain on how to make such a system robust, privacy-preserving, and minimally burdensome". What Anthropic did propose is something else, a register of big training runs, page 14: "we propose that AI developers pre-register large training runs (i.e., the compute-intensive process that results in a new model) with an appropriate organization, and under appropriate confidentiality restrictions, within their home country's government before they begin."
- **No paper here shows a road from Anthropic's list to the bill.** The bill doesn't name Anthropic. And others wrote about tracking chips, too. [Yonadav Shavit](https://arxiv.org/pdf/2303.11341) of Harvard, in a paper of 2023 that was out before Anthropic's comment: "Keeping track of chip-ownership is viable because the cutting-edge data-center chip supply chain is highly concentrated, meaning that chips originate from a few initial chokepoints and can be monitored thereafter." The [Center for AI Safety](https://www.regulations.gov/comment/NTIA-2023-0005-1416), in the same round of comments in June 2023: "further work on tracking the flow of cutting-edge chips could be important to maintain an updated list of actors that are capable of engaging in advanced AI development (Shavit, 2023)." In the same round of comments [Microsoft](https://www.regulations.gov/comment/NTIA-2023-0005-1337) wrote: "we see a role for licensing the providers of AI datacenters". [OpenAI](https://www.regulations.gov/comment/NTIA-2023-0005-1245) wrote: "Introducing licensure requirements at the computing provider level could also be a powerful complementary tool for enforcement." [SaferAI](https://www.regulations.gov/comment/NTIA-2023-0005-1443) proposed "The monitoring of highly specialized AI chips nationally".
- **The record in the bill is for chips that go abroad.** It stands among the rules for exports, and page 15 says: "Nothing in this section may be construed to direct the Under Secretary" [...] "to apply any requirements or regulations under this section to any covered integrated circuit products in the United States."
- **The bill says that it doesn't order a kill switch.** Page 15: "Nothing in this section may be construed to direct the Under Secretary" [...] "to require any chip security mechanisms that" [...] "may hinder the capability or functionality of a covered integrated circuit product, such as a kill switch or geofencing mechanism".
- **Anthropic itself speaks of smuggling, too.** On [April 30, 2025](https://www.anthropic.com/news/securing-america-s-compute-advantage-anthropic-s-position-on-the-diffusion-rule) it wrote "Chip Smuggling is a Major Threat" and asked for stricter rules on exports.
- **The bill says "may".** The Under Secretary can keep such a record and doesn't have to.
- **The text of Rep. Foster's next bill isn't out.** We have one article on it, and Foster's own talk of May 2025 on such licenses. The article: "The new rule would require licenses to operate advanced GPUs, and before a GPU could connect, its valid license would need to be verified." It doesn't say that chips in America would need the license.
- **The same comment warns against rules that only count computing.** Page 13: "Broad regulations based primarily on compute power or dataset size alone are likely to be either over- or under-inclusive."

## What is in this folder

- **The tables:** [the papers side by side](tables/side_by_side.tsv) and [every quotation with its page](tables/quotations.tsv).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What this page does not show:** [LIMITS.md](LIMITS.md).

## Check it

```sh
python3 -IB build/count.py --check
```

It holds this page against its tables. The last line is `count: PASS`. With `--papers FOLDER` it looks up every quotation in your own copies of the sources, on the page that the table names. That needs `pdftotext`.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. All three prints are whole words of the saved PDF pages, nothing is set anew, and the yellow is ours. One line of page 21, 'products and include in the record the location and current', stands here as two, and other long lines are cut between two words. The first print is clause (B) of page 21 of the bill, the two others are from page 15 of Anthropic's comment. The lines over the prints are ours. That the bill's record is for chips that go abroad follows from what stands around the clause, on pages 15, 20 and 21, the page quotes it. The `.json` beside each print has its source, its hash and its places.

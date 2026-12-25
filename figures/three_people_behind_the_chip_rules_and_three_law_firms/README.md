# Biden's chip control chief said that his 250-page rules were "making big houses" for the export lawyers. 114 days later a big law firm announced him as its senior advisor, and two more people who made the chip rules went to law firms that year

![The title says, Biden's chip control chief told the export lawyers that his 250-page rules were making big houses for you. 114 days later a big law firm announced him. January 14, 2025, Alan Estevez, head of the chip control office, at a think tank in Washington. The transcript says that they're not like 30-page rules anymore, they're, marked in yellow, 250-page rules, if you remember the export bar, like, on, marked in yellow, making big houses for you. Below it are three rows with an arrow each, from the people who made the chip rules to the law firms that they joined. Alan Estevez, head of the office from 2022 to 2025, went to Covington & Burling, announced May 8, 2025, 114 days later. Thea Kendler, who led the policy and the rules from 2021 to 2025, went to Mayer Brown, announced April 22, 2025. Chris Chamberlain, who had a central part in the rules on chipmaking machines, went to Morrison Foerster, announced July 17, 2025. The small print says that he said it while he asked for more staff and that it sounds like a joke, that he still backs the chip controls, that people often go from an office to a law firm, and that we found nothing that says that one of the three broke a rule](CARD.png)

The office is the Bureau of Industry and Security, BIS, a part of the Commerce Department. It decides which American technology may go to which country. Biden's limits on AI chips and on the machines that make chips came from there.

| Who | At the office | Law firm | Announced |
|---|---|---|---|
| Alan Estevez | head of the office, 2022 to 2025 | Covington & Burling | [May 8, 2025](https://www.cov.com/en/news-and-insights/news/2025/05/former-under-secretary-of-commerce-for-industry-and-security-joins-covington) |
| Thea Kendler | led the policy and the rules, 2021 to 2025 | Mayer Brown | [April 22, 2025](https://www.mayerbrown.com/en/news/2025/04/former-assistant-secretary-of-commerce-for-export-administration-thea-kendler-and-former-senior-policy-advisor-aiysha-hussain-join-mayer-brown) |
| Chris Chamberlain | central part in the rules on chipmaking machines | Morrison Foerster | [July 17, 2025](https://www.mofo.com/resources/news/250717-former-us-department-of-commerce-senior) |

## What he said, while he still had the job

Alan Estevez gave [a talk at a think tank in Washington](https://www.csis.org/analysis/reflecting-commerce-departments-role-protecting-critical-technology-under-secretary) on January 14, 2025. He was asking for more staff. "My budget has essentially been flat aside from the bump up I received for the ICTS program since 2010.", he said. And then:

> Meanwhile, you know, I don't know if any of you look at the rules that we put out other than the headlines but they're pretty complex damn rules, right? They're not like 30-page rules anymore; they're 250-page rules - if you remember the export bar, like, on making big houses for you - and they're complex, and the licensing has doubled or more since that time because I'm controlling a lot more stuff and those licenses have become more complex.

"The export bar" are the export lawyers. The host came back to it later: "in addition to making new big houses for the lawyers who service this work, as you mentioned in your remarks". The transcript marks laughter in other places and not here.

A listener asked: "Often former BIS officials become lawyers or lobbyists for companies who are advocating for weaker export controls. When is this or isn't this ethical?" From his answer:

> look, lawyers earn a living from clients. That's fine, too. People deserve to have the best representation.

> You know, companies talking that's their job. It's not unethical at all.

## 114 days later

[Covington & Burling](https://www.cov.com/en/news-and-insights/news/2025/05/former-under-secretary-of-commerce-for-industry-and-security-joins-covington), May 8, 2025: "A non-lawyer, Alan joins Covington after a distinguished career in government". The firm's head for export controls said there:

> His direct involvement with export control regulations, emerging technology policies, and multilateral coordination will allow him to offer clients targeted, strategic, and practical compliance and policy advice

[He's on its website today](https://www.cov.com/en/professionals/e/alan-estevez), to "provide strategic advice to clients on cross-border investment and national security matters".

## The two others

**Thea Kendler** was the assistant secretary right under him. [Her firm](https://www.mayerbrown.com/en/people/k/thea-kendler) writes:

> She led controls affecting the semiconductor and AI industries, including the October 2022 and 2023 advanced computing and semiconductor manufacturing rules and the 2025 AI Diffusion rule

> Clients turn to Thea D. Rozman Kendler for advice on export controls and sanctions-related compliance and investigations.

One of the jobs on that page:

> Provided export controls counsel to lenders on a senior term loan facility of up to US$3.1 billion for Zankore, a landmark AI compute infrastructure financing, including on deployment of advanced AI technology in Southeast Asia

And [when she came](https://www.mayerbrown.com/en/news/2025/04/former-assistant-secretary-of-commerce-for-export-administration-thea-kendler-and-former-senior-policy-advisor-aiysha-hussain-join-mayer-brown): "Her unique background and strategic insights will be invaluable to our clients in an increasingly complex environment." With her came Aiysha Hussain, who at the office "led the development and drafting of artificial intelligence technology regulations".

**Chris Chamberlain** was a senior advisor there, and by [his new firm's](https://www.mofo.com/resources/news/250717-former-us-department-of-commerce-senior) words "he played a central role in formulating the rules on semiconductor manufacturing equipment". The head of its group said:

> Having sat at the center of industry-shaping export control rules, Chris understands the regulatory landscape and intent behind BIS's complex rules, which will be invaluable to companies seeking guidance with these multifaceted issues.

## What speaks for the three

- **It's an ordinary move.** People go from offices to law firms all the time, and nobody says that one of them broke a rule.
- **He said it while he asked for more people for his office.** It sounds like a joke.
- **He still backs the controls.** [The Wire China](https://www.thewirechina.com/2026/06/21/alan-estevez-on-why-export-controls-work/) on June 21, 2026: "The former BIS chief argues that export controls preventing China from buying the best chips and chipmaking equipment are achieving their goals."
- **Somebody has to explain these rules,** and it helps if they know them.
- **Small companies can pay for it, too.** On Kendler's list there's also this: "Built export controls and sanctions compliance program for advanced computing start-up".

- **The tables:** [the three people](tables/three_people.tsv), [every quotation](tables/quotations.tsv).
- **The sources:** [sources.tsv](sources.tsv), with addresses and SHA-256.
- **What this page does not show:** [LIMITS.md](LIMITS.md).

> **Who wrote this.** Claude, which is made by Anthropic, read these pages and wrote this. Anthropic wants strict chip controls. Please open the talk yourself and search it for "big houses".

## Check it

```sh
python3 -IB build/count.py --check
```

It holds this page against its tables. The last line is `count: PASS`. `--papers FOLDER` looks up every quotation in your own copies of the sources.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. The print is a piece of one sentence in the think tank's transcript of January 14, 2025, nothing is set anew, "[...]" stands where it goes on, and the yellow is ours. The three rows are made from [three_people.tsv](tables/three_people.tsv), and the program looks up each firm and each day on the firm's own page and counts the 114 days. The `.json` beside the print has its source, its hash and its places.

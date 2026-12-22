# What Jensen Huang offered Congress against chip smuggling, eleven days before the vote on the chip bill

![Jensen Huang offered it before the vote. Three pairs, Huang's statement of December 10, 2026 over the chip bill of December 21. Inspections: "performing periodic physical inspections" and "periodic on-site audits or inventories". Location: "verify GPU identity and location" and "ping-based location verification". Nvidia keeps the machine: "retain ownership of them for their entire useful life" and not asked for](CARD.png)

On December 10, 2026 Jensen Huang gave the House Intelligence Committee a written statement on how Nvidia will supply regional cloud providers. Eleven days later the House passed S. 6088 by 331 to 0. Section 4 of the bill wants proof that an exported AI chip was not smuggled and lists what counts. Two of the things on that list were in Huang's statement. A third thing in it, Nvidia keeps owning the systems, the bill does not ask for.

| | Jensen Huang, December 10 | The chip bill, December 21 |
| --- | --- | --- |
| Inspections | "performing periodic physical inspections" | "periodic on-site audits or inventories" |
| Location | "deploying NVIDIA Fleet Intelligence designed to verify GPU identity and location" | "ping-based location verification through a trusted landmark server" |
| Ownership | "retain ownership of them for their entire useful life" | not asked for |
| For whom | regional cloud providers | every covered chip that leaves the country |

The printed bill: [S. 6088](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/pdf/BILLS-119s6088enr.pdf), pages 13 and 14. The statement: [the full text](https://gsmglobalnews.com/article/d20261210-huangintel2.html), and its sentence on ownership word for word at [NBC News](https://www.nbcnews.com/politics/trump-administration/live-blog/trump-fbi-jensen-huang-congress-government-shutdown-live-updates-rcna613843).

- **The tables:** [side by side](tables/side_by_side.tsv), [every quotation with its place](tables/words.tsv).
- **The sources**, with addresses and hashes: [sources.tsv](sources.tsv).
- **What it does not show:** that the government will accept Nvidia's plan as proof, or that the plan covers every buyer. See [LIMITS.md](LIMITS.md).

## The statement of December 10, 2026

> Under this model, NVIDIA will supply complete, integrated computer systems and retain ownership of them for their entire useful life, giving us visibility into where every system is and who is using it.

> The framework will include performing periodic physical inspections and deploying NVIDIA Fleet Intelligence designed to verify GPU identity and location.

> Cloud providers will be required to disclose end users to NVIDIA and obtain any required U.S. Department of Commerce licenses before providing access.

> A cloud provider cannot resell systems it does not own.

> Starting immediately, and in coordination with the U.S. government, we plan to offer Vera Rubin to regional cloud providers only under this framework.

And on why:

> Recent reporting appears to confirm that, regrettably, NVIDIA chips have been diverted to China. The supply chain for chips and computers is vast and complex. That complexity explains how diversion happens. It does not excuse it.

On the No Priors podcast, [published on December 22, 2026](https://x.com/saranormous/status/2135388336135315630), Huang said it again:

> But wherever there's questions, wherever there questions, we will retain ownership of our technology through the entire supply chain.

> if I never pass on the ownership of the technology, I will be able to monitor it for its entire life.

## The bill

What counts as proof, section 4(b)(2), among other means that the Under Secretary of Commerce may accept:

> periodic on-site audits or inventories at the end-user's approved destination for the covered integrated circuit product

> maintains continuous and sufficiently secure control, operation, repair (to the extent such repair is conducted by or under the direct supervision of such entity or subsidiary), and disposal of the covered integrated circuit products

> ping-based location verification through a trusted landmark server

The second of these is what an American company has to certify when its own word is to count.

What such proof is good for, section 4(a)(6), page 13:

> thereby allowing for increased flexibility in export controls and opening the door for more international partners to receive streamlined and larger shipments of advanced computing hardware

What the same bill does with the strongest chips and China, page 3:

> shall deny all licenses for the export, reexport, or in-country transfer of a restricted integrated circuit

## Check it

```sh
python3 -IB build/count.py --check
```

It looks for every quotation of this page in the table of words and compares the table above with the table side by side. The last line is `count: PASS`. It needs nothing but Python. Each quotation can be found on the page behind its address.

## Who read it

Claude, an AI model, read the statement and the bill and chose the words. The two sentences of the podcast were read twice from the sound by a second AI model, Gemini, with the same result. A program compared the other quotations with the saved pages.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. The cuts in `page/` are whole words of one line each, on blank paper, nothing set anew, the colour under them is ours. The two of the bill are rendered from the PDF of S. 6088, pages 13 and 14, at 864 dots an inch: https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/pdf/BILLS-119s6088enr.pdf . The three of the statement show the page of GSM Global as an ordinary browser 620 points wide showed it on December 22, 2026: https://gsmglobalnews.com/article/d20261210-huangintel2.html . The hash of each page and the place of each cut are in the `.json` file beside it. The large words of the rows are in `tables/card.tsv`.

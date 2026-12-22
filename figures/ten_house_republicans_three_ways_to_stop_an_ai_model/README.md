# Ten House Republicans have put their names on a bill or a draft that would let Washington stop an AI model

![Three measures that would let a cabinet secretary stop an AI model, with the House Republicans on each: seven on the FRONTIER Act, two on the AI Kill Switch Act, one on the draft of the SAFE AI Act. Beside each a line cut from its text](CARD.png)

Two bills and one draft of 2026 would let a member of the cabinet order a company to stop an AI model. Ten House Republicans are on them, seven, two and one, and no name stands on more than one. The orders are for an emergency or an incident. This page has the ten names, what each text says, and what happens to somebody who breaks the order.

| Measure | Who gives the order | What the order can do | Who breaks it | Republicans |
| --- | --- | --- | --- | --- |
| FRONTIER Act, H.R. 9925 | the Secretary of Commerce | suspend or restrict the development, release or use of a model | up to $10 million per violation, each day a separate one. For a person who willfully violates it, up to 10 years in prison | 7 |
| AI Kill Switch Act, H.R. 9917 | the Secretary of Homeland Security | four actions, the last is to shut the model down | up to $20 million a day | 2 |
| SAFE AI Act, discussion draft | the Secretary of Commerce, when the government's AI testing center has recommended it in writing | temporarily halt the development or release of a model, or recall it | up to $10 million a day | 1 |

- **The tables:** [the ten Republicans](tables/republicans.tsv), [the three measures](tables/measures.tsv), [every quotation with its place](tables/words.tsv).
- **The sources**, with addresses and hashes: [sources.tsv](sources.tsv).
- **What it does not show:** that any of the ten wants to slow America down, or that one of the three will become law. See [LIMITS.md](LIMITS.md).

## The ten

| Date | House Republican | State | Measure |
| --- | --- | --- | --- |
| July 23, 2026 | Erin Houchin | IN | FRONTIER Act, H.R. 9925 |
| July 23, 2026 | Jay Obernolte | CA | FRONTIER Act, H.R. 9925 |
| July 23, 2026 | Nathaniel Moran | TX | AI Kill Switch Act, H.R. 9917 |
| July 23, 2026 | Scott Franklin | FL | FRONTIER Act, H.R. 9925 |
| September 15, 2026 | Anna Paulina Luna | FL | AI Kill Switch Act, H.R. 9917 |
| September 16, 2026 | Joe Wilson | SC | FRONTIER Act, H.R. 9925 |
| September 21, 2026 | Nicole Malliotakis | NY | FRONTIER Act, H.R. 9925 |
| October 1, 2026 | James Gallagher | CA | FRONTIER Act, H.R. 9925 |
| December 2, 2026 | Celeste Maloy | UT | SAFE AI Act, discussion draft |
| December 14, 2026 | Daniel Meuser | PA | FRONTIER Act, H.R. 9925 |

Jay Obernolte is the lead sponsor of the FRONTIER Act. Celeste Maloy released the draft of the SAFE AI Act together with Sara Jacobs and Don Beyer, both Democrats. The lead sponsor of the AI Kill Switch Act is Ted Lieu, a Democrat.

## What the texts say

**FRONTIER Act**, section 8:

> The Secretary may issue an emergency order suspending or restricting a frontier developer's development, deployment, or internal use of a frontier model upon finding that such development, deployment, or internal use of that model presents an imminent catastrophic risk.

> no court shall have jurisdiction to review, enjoin, set aside, suspend, limit, or stay a provisional order before a final order has been issued

The one exception is a claim that the law "violates the Constitution of the United States".

> A person that willfully violates, or willfully directs, induces, or procures a violation of, an emergency order shall be fined not more than $1,000,000 per violation, imprisoned not more than 10 years, or both.

**AI Kill Switch Act**. Every covered company would first have to build the switch:

> Maintain a technical capability to carry out the following actions:

The last of the four actions is:

> Shut down such technology.

Then the emergency authority:

> the Secretary may order the covered entity at issue to take action proportionate to the nature and immediacy of such incident

One of the incidents that allow an order is a loss of control, when a model "pursues outside of red-teaming or other structured testing a goal that is not a goal intended by the developer or operator of such technology". Nobody has to be hurt.

A company that breaks the order can be fined "a civil penalty of not more than $20,000,000 for each day on which such violation occurs".

**SAFE AI Act**, the draft of December 2, 2026, section 706:

> The Secretary may issue an emergency order with respect to a frontier model of a covered developer

The conditions are that "the Director has recommended the order in writing", and "a present or imminent risk of severe harm". The order may require the company to

> temporarily halt, in whole or in part, the development, internal deployment, or external deployment of the model

and it goes to a court soon:

> An emergency order lapses 72 hours after issuance unless, within that period, the Secretary, through the Attorney General, petitions the United States District Court for the District of Columbia for an extension.

## Check it

```sh
python3 -IB build/count.py --check
```

It counts the ten names by measure and looks for every quotation on this page in `tables/words.tsv`. The last line is `count: PASS`. It needs nothing but Python.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. The three cuts in `page/` are rendered from the PDFs of the three texts at 864 dots an inch, with blank paper around them, nothing set anew: the FRONTIER Act, page 70, https://www.govinfo.gov/content/pkg/BILLS-119hr9925ih/pdf/BILLS-119hr9925ih.pdf , the AI Kill Switch Act, page 4, https://www.govinfo.gov/content/pkg/BILLS-119hr9917ih/pdf/BILLS-119hr9917ih.pdf , and the draft of the SAFE AI Act, page 88, https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf . The numbers of the lines beside the FRONTIER Act are left off, and of the draft only a part of the line is shown. The colour under the words is ours. The hash of each page and the place of each cut are in the `.json` file beside it. The numbers and the words over the cuts come from `tables/measures.tsv`, the names from `tables/republicans.tsv`.

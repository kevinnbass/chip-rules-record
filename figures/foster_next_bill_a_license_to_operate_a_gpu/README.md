# Rep. Bill Foster's next bill: "licenses to operate advanced GPUs"

![Two cuts. The chip bill of December 21, 2026, page 15, does not ask for "a kill switch". MIT Technology Review on Rep. Bill Foster's next bill: "The new rule would require licenses to operate advanced GPUs, and before a GPU could connect, its valid license would need to be verified."](CARD.png)

On December 21, 2026 the House passed S. 6088 by 331 to 0. Its section on chip security wants proof that an exported AI chip was not smuggled, and says on page 15 that it does not ask for a kill switch. Rep. Bill Foster of Illinois, who calls it "my bill", told MIT Technology Review six weeks earlier what he wants to introduce in the new year: a license to operate, checked before the chip can connect.

| When | What | Tracks the chip | Switches it off |
| --- | --- | --- | --- |
| May 5, 2025 | the bill that Rep. Foster planned, as told to [Reuters](https://foster.house.gov/media/in-the-news/reuters-exclusive-us-lawmaker-targets-nvidia-chip-smuggling-china-new-bill) | yes | yes, no booting without a license |
| December 21, 2026 | [S. 6088](https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/pdf/BILLS-119s6088enr.pdf), passed 331 to 0 | yes | no, it does not ask for a kill switch |
| 2027 | the next bill, as told to [MIT Technology Review](https://www.technologyreview.com/2026/11/12/1148483/nvidia-chip-tracking/) | | yes, a license to operate, checked before the chip can connect |

- **The tables:** [the three papers](tables/steps.tsv), [every quotation with its place](tables/words.tsv).
- **The sources**, with addresses and hashes: [sources.tsv](sources.tsv).
- **What it does not show:** the text of the next bill, which is not out, or that chips in America would need the license. See [LIMITS.md](LIMITS.md).

## The words

**S. 6088**, section 4(c), page 15:

> Nothing in this section may be construed to direct the Under Secretary

> to require any chip security mechanisms that

> may hinder the capability or functionality of a covered integrated circuit product, such as a kill switch or geofencing mechanism

**Reuters**, May 5, 2025, reprinted on Rep. Foster's own website, on the two goals of the bill he was planning:

> Tracking chips to ensure they are where they are authorized to be under export control licenses, and preventing those chips from booting up if they are not properly licensed under export controls.

**MIT Technology Review**, November 12, 2026, on the bill then before the Senate and on the next one:

> the new tracking mechanisms would only tell investigators where the chips are, not offer a way to disconnect them if it’s revealed they have been smuggled

> Foster told MIT Technology Review he intends to introduce new, stricter legislation in the new year that would offer a workaround.

> The new rule would require licenses to operate advanced GPUs, and before a GPU could connect, its valid license would need to be verified.

**Rep. Bill Foster**, [on X](https://x.com/RepBillFoster/status/2135459315930538018), December 22, 2026:

> Now, after a 331-0 vote in the House, my bill to address that is headed to the president's desk to become law.

## Check it

```sh
python3 -IB build/count.py --check
```

It looks for every quotation of this page in the table of words and for every date and word of the table above in the table of the three papers. The last line is `count: PASS`. It needs nothing but Python. Each quotation can be found on the page behind its address.

## Who read it

Claude, an AI model, read the section on chip security in the printed bill and both articles, and chose the words. A program compared the quotations with the saved pages.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/draw_card.py
```

It checks every file against `MANIFEST.sha256`, takes the numbers from the tables, draws the card and compares it with this one. The last line is `card: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. `page/CUT_bill.png` is a cut from S. 6088 as passed by both houses, page 15, https://www.govinfo.gov/content/pkg/BILLS-119s6088enr/pdf/BILLS-119s6088enr.pdf , rendered from the PDF at 864 dots an inch. `page/CUT_article.png` is a cut from MIT Technology Review, November 12, 2026, https://www.technologyreview.com/2026/11/12/1148483/nvidia-chip-tracking/ , whole lines as an ordinary browser 332 points wide showed the page on December 22, 2026, after an advertisement and a cookie notice that lay over it had been closed. Nothing is set anew, the colour under the words is ours. The hashes of both pages and the places of the cuts are in the `.json` files beside them. The words over the cuts are in `tables/card.tsv`.

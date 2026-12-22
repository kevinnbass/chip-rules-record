# The rules behind the card

- 331 to 0: the members with Yea and with Nay in `tables/roll_call_382.tsv`, taken from the file of the Clerk of the House, one row a member.
- Both quotations stand word for word in `tables/record.tsv`. The sentence of the podcast is whole there and in the cut, repeated words and "um" are left out in the table.
- `page/imperative.png` is a cut from Testimony of Ben Buchanan, House Intelligence Committee, July 21, 2026, https://www.congress.gov/119/meeting/house/119472/witnesses/HHRG-119-IG00-Wstate-BuchananB-20260721.pdf. Whole words of page 2, rendered from the PDF at 432 dots an inch, with blank paper above and below, nothing set anew. The tint marks: "it is an imperative that the United States lead the world". The hash of the page and the place of the cut are in `page/imperative.json`.
- `page/slow.png` is a cut from The Cognitive Revolution, November 21, 2026, the show's own transcript, https://www.cognitiverevolution.ai/spend-the-lead-on-safety-biden-ai-advisors-ben-buchanan-tantum-collins-on-the-fate-of-the-world/. Whole lines, as an ordinary browser 430 points wide showed the page on December 22, 2026, with blank paper above and below, nothing set anew. The tint marks: "we've got to slow down the United States". The hash of the page and the place of the cut are in `page/slow.json`.

`build/count.py --check` counts the votes and looks the quotations up again with its own rules. `build/redraw.py` makes the card and the page again and compares.

# The rules behind the card

- "I read the Dario essay, The Big Blob of Compute, which certainly had an impact on me": `tables/record.tsv`, read against the sound at 7:04. A repeated "the" and an "uh" are left out.
- June 26, 2024 and 4:45 PM: the field TOA (time of arrival) of the row U02776 in the log of June 2024. "Group of 1" is the field Total People.
- October 7, 2022: the date in the title of the release of October 17, 2023, which updates the rules "Initially Released on October 7, 2022".
- `page/blob.png` is a cut from The Cognitive Revolution, November 21, 2026, the show's own transcript, https://www.cognitiverevolution.ai/spend-the-lead-on-safety-biden-ai-advisors-ben-buchanan-tantum-collins-on-the-fate-of-the-world/. Whole lines, as an ordinary browser 430 points wide showed the page on December 22, 2026, with blank paper above and below, nothing set anew. The tint marks: "certainly had an impact on me". The hash of the page and the place of the cut are in `page/blob.json`.
- `page/form.png` is a cut from Truth in Testimony form of Ben Buchanan, House Intelligence Committee, hearing of July 21, 2026, https://docs.house.gov/meetings/IG/IG00/20260721/119472/HHRG-119-IG00-TTF-BuchananB-20260721.pdf. Whole words of page 1, rendered from the PDF at 432 dots an inch, with blank paper above and below, nothing set anew. The tint marks: "I am an outside advisor to Anthropic". The hash of the page and the place of the cut are in `page/form.json`.

`build/count.py --check` looks the quotations and the row up again with its own rules. `build/redraw.py` makes the card and the page again and compares.

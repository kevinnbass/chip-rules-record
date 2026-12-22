# The rules behind the card

- Every quotation on the card stands word for word in `tables/record.tsv`. Repeated words and "um" are left out there, and `tables/read_against_the_sound.tsv` says which.
- The three steps are taken from the passage at 30:26, in its order. The sentence under "Now" is whole.
- `page/form.png` is a cut from Truth in Testimony form of Ben Buchanan, House Intelligence Committee, hearing of July 21, 2026, https://docs.house.gov/meetings/IG/IG00/20260721/119472/HHRG-119-IG00-TTF-BuchananB-20260721.pdf. Whole words of page 1, rendered from the PDF at 432 dots an inch, with blank paper above and below, nothing set anew. The tint marks: "I am an outside advisor to Anthropic". The hash of the page and the place of the cut are in `page/form.json`.
- `page/slowly.png` is a cut from The Cognitive Revolution, November 21, 2026, the show's own transcript, https://www.cognitiverevolution.ai/spend-the-lead-on-safety-biden-ai-advisors-ben-buchanan-tantum-collins-on-the-fate-of-the-world/. Whole lines, as an ordinary browser 640 points wide showed the page on December 22, 2026, with blank paper above and below, nothing set anew. The tint marks: "go slowly and appropriately" and "even before we showed up in the White House". The hash of the page and the place of the cut are in `page/slowly.json`.

`build/count.py --check` looks the quotations up again with its own rules. `build/redraw.py` makes the card and the page again and compares.

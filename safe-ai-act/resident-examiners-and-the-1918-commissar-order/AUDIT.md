# What was checked, and how

Every check below is made by a script in this folder; the line it prints is given.

1. `build/check_card.py` compares each of the 30 drawn strings in `elements.tsv` with its row of `record/quotations.tsv`. A quotation must equal its row's words. A title, heading or issuer must be found in its row (letter case aside). A date must name the same day as its row's date. A year must be its row's year. A source line must be found in the source's address. Each side of the card must carry a year, a date, an issuer, a title, two quotations and a source line, and a side that quotes a translation must say so and name its publisher. The table holds the one card, `card`; a row of any other card is an error. It prints `card check: 30 elements, 0 errors`.
2. `build/check_card.py --self-test <folder>` plants each of these faults in a copy of `elements.tsv` and runs the check on it; each must give an error the unchanged table does not give. It prints `self-test: all 9 faults caught`.
1. a changed word in the bill's quotation (element L.quote1 of card)
2. a changed word in the 1918 quotation (element R.quote1 of card)
3. a wrong date on the 1918 side (element R.date of card)
4. a wrong year on the bill's side (element L.year of card)
5. a missing source line on the 1918 side (element R.source of card)
6. a missing source line on the bill's side (element L.source of card)
7. a missing translation mark (element R.translation of card)
8. a changed word in the second 1918 quotation (element R.quote2 of card)
9. a row of a card this folder does not hold (element R.source of card)
3. `build/check_claims.py` checks that every number and every capitalised name in the 20 sentences of `claims.tsv` is found in the record rows the sentence names, and that the one computed difference (108 years) follows from its two dates. It prints `claims check: 20 claims, 0 errors`.
4. `build/find_in_page.py` finds each of the 143 quotations of the record again in text made from the saved copies whose sha256 `sources.tsv` lists. Run on those saved copies before this folder was written, it printed `find_in_page: 143 quotations, 143 found, 0 not found`.
5. `build/reproduce.py` rebuilds the card and `elements.tsv` in a new folder and compares their sha256 with `MANIFEST.sha256`. It prints `reproduce: byte for byte` with the build named in `build/requirements.txt`.
6. `build/word_test.py` scans every file of this folder, itself included and the images and fonts byte by byte, for local paths, names of the folders the work was made in, a person's first name and working words, and counts a compiled-Python cache folder or file as a hit. Its refused patterns are put together from pieces, so the script's own text holds none of them. It prints `word test: 27 files, 0 hits`. Its `--control` option plants four faults in copies (a local path in a text file, a refused word in a copy of the script itself, a local path inside a copy of an image, a cache folder) and prints `word test control: 4 of 4 planted faults caught`.
7. `build/manifest.py check` lists every file of the folder, a cache folder included, so a file the manifest does not list is a mismatch.

No check here was made by a person. The translations of the Russian rows marked "translated here" in `record/quotations.tsv` were made for this folder and are literal; the Russian original stands in the same row.

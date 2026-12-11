# Directions: rebuild and check the card

The card (`card.png`) sets two documents side by side: Sec. 402(d)(3)-(4) of the discussion draft of the SAFE AI Act (Dec. 2, 2026) and the order On Military Commissars and Members of Military Councils (Izvestiia, 6 April 1918; English translation published by Seventeen Moments in Soviet History).

## What is in the folder
- `record/quotations.tsv`: every quotation, date and name the card and `claims.tsv` rest on, one row each (id, doc_date, issuer, section, source_id, words, lang, translation). Plain tab-separated text with no quoting.
- `sources.tsv`: where each source_id was saved from, when, and the sha256 of the saved copy. Plain tab-separated text.
- `elements.tsv`: every string drawn on the card, with the record row it rests on and its place in pixels. Written by `build/build_card.py`. Plain tab-separated text.
- `claims.tsv`: the factual sentences said about the card, each with its record rows. Plain tab-separated text.
- `build/build_card.py` draws the card and writes `elements.tsv` from `record/quotations.tsv` and `sources.tsv`.
- `build/check_card.py` checks `elements.tsv` against the record; `--self-test` plants faults and shows each is caught.
- `build/check_claims.py` checks that every number and name in `claims.tsv` is in its record rows.
- `build/find_in_page.py` finds every quotation of the record again in the downloaded sources.
- `build/reproduce.py` rebuilds into a new folder and compares the bytes with `MANIFEST.sha256`.
- `build/manifest.py` writes or checks `MANIFEST.sha256`; every file counts, so a file it does not list (a cache folder, say) is a mismatch.
- `build/word_test.py` scans every file of the folder, itself included and the images and fonts byte by byte, for refused strings (local paths and working words), and counts a compiled-Python cache folder or file as a hit. Its patterns are put together from pieces, so its own text holds none of them; `--control` plants four faults in copies and shows each is caught.
- `build/requirements.txt` names the build the bytes were made with.
- `build/fonts/`: the seven font files the card is drawn with (Inter 4.1 and Liberation Serif 2.1.5, both under the SIL Open Font License; `LICENSE-Inter.txt` and `LICENSE-Liberation.txt` are their licence texts).

## Commands, from the entry folder, in order
Python 3 with matplotlib 3.11.1 (`pip install -r build/requirements.txt`). The fonts are in `build/fonts/`. Every command runs Python with `-I -B`: isolated, and writing no compiled-Python cache into the folder (a cache folder would carry the path of the computer it was made on, and the word test and the manifest check refuse it).

```sh
python3 -I -B build/check_card.py
python3 -I -B build/check_card.py --self-test ../work/selftest
python3 -I -B build/check_claims.py
python3 -I -B build/reproduce.py ../work/rebuild
python3 -I -B build/manifest.py check
python3 -I -B build/word_test.py
python3 -I -B build/word_test.py --control ../work/wordctl
```

The last line each command prints:
- `card check: 30 elements, 0 errors`
- `self-test: all 9 faults caught`
- `claims check: 20 claims, 0 errors`
- `reproduce: byte for byte`
- `manifest check: 25 files listed, 0 mismatches`
- `word test: 27 files, 0 hits`
- `word test control: 4 of 4 planted faults caught`

With another matplotlib version, `reproduce.py` may report that the PNG file differs; `elements.tsv` (the text of every drawn string) should still come out the same, because its text columns are written from the record; its pixel columns follow the measurements of the bundled fonts and may move by a pixel with another version.

## Finding the quotations again in the sources
Download each address in `sources.tsv`, compare its sha256 with the one listed (a page may have changed since it was saved), and make one text file per source in a folder `../pages/`, named `<source_id>.txt`: for the PDF, the output of `pdftotext <file> -` (poppler); for a web page, its visible text; for the post, the text field of its JSON. Then:

```sh
python3 -I -B build/find_in_page.py ../pages
```

It prints `find_in_page: 143 quotations, 143 found, 0 not found` when every quotation is found. Matching ignores the form of quotation marks and dashes and runs of white space; nothing else.

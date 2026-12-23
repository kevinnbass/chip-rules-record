# Reproduce: what Jacob Coxon said of the vote, beside the prospectus on Class E stock

**Corrected on Dec. 23, 2026: page numbers.** Every page of Anthropic's prospectus stood here one too high, on the card as well. The number is printed at the foot of a page, but in the file it stands before the page's words, and our reader had taken it for the end of the page. No amount, no share and no quotation changed. The names of two facts (`P-votes17`, `P-votes302`) keep the old number.

The card sets what Jacob Coxon said in a Jubilee video published on YouTube on December 4, 2026 (from its automatic captions) beside two quotations from Anthropic's prospectus (November 18, 2026) on its Class E common stock. These directions rebuild it and check every element from this folder alone. Run each command from this folder; nothing is written into it.

You need Python 3 with the library pinned in `build/requirements.txt` (the card was built with Python 3.14.4 and pillow 12.3.0) and the Inter fonts of the Debian and Ubuntu package fonts-inter, in the folder given to `--fonts`; `build/draw.py` checks each font's sha256. With the same versions the picture comes out byte for byte; with another font rasteriser `reproduce.py` says how far it differs and passes only within the tolerance it states.

Install the library with `python3 -m pip install -r build/requirements.txt`.

## 1. Check the statements

Each statement of `claims.tsv` against the facts it rests on.

```sh
python3 -I -B build/check_claims.py
```

It prints:

```text
check_claims: PASS (22 claims)
```

## 2. Check every element of the card

Each string and highlight of `elements.tsv` against `record/`, and the picture itself.

```sh
python3 -I -B build/check_figure.py
```

It prints:

```text
16 strings and 3 highlights on 39 facts; 9 stacked pairs with a clear row
check_figure: PASS
```

## 3. Rebuild the picture

Draws the card again into a new folder beside this one, `rebuilt`, and compares it with the one here.

```sh
python3 -I -B build/reproduce.py --out ../rebuilt --fonts /usr/share/fonts/opentype/inter
```

It prints:

```text
draw: right column ends at 2614 of 2830
draw: 19 elements, figure.png 3000 x 3000
elements.tsv: same bytes
figure.png: same bytes as the held figure
16 strings and 3 highlights on 39 facts; 9 stacked pairs with a clear row
check_figure: PASS
check_claims: PASS (22 claims)
reproduce: PASS
```

## 4. Find every quotation again in the sources

Needs the sources of `sources.tsv`, saved from the addresses there into a folder named `downloads` beside this one, under the names of the column `save_as`: the prospectus, the article and the video page as served; the captions as the timed-text file (XML) of the video's English automatic captions that YouTube serves with the video. Each fact is found at its line, cue time and printed page, and the same words with one changed are not found. A copy fetched later may differ (the sha256 check says so); the words are still looked for.

```sh
python3 -I -B build/requote.py --sources ../downloads
```

It prints:

```text
captions: sha256 as recorded
video: sha256 as recorded
ibtimes: sha256 as recorded
prospectus: sha256 as recorded
39 facts looked for, 39 altered controls looked for
requote: PASS
```

## 5. Plant faults

Writes each fault of the list in `build/selftest.py` into its own copy of this folder, under `selftest_out` beside it, and checks that it is caught.

```sh
python3 -I -B build/selftest.py --out ../selftest_out --sources ../downloads
```

It prints:

```text
plant 1 caught: elements.tsv headline: one Class E share -> two Class E shares
plant 2 caught: elements.tsv left-head: COXON SAID -> COXON PROVED
plant 3 caught: elements.tsv left-sub: Dec. 4 -> Dec. 5
plant 4 caught: elements.tsv left-who: four months -> six weeks
plant 5 caught: elements.tsv left-lead: at 19:18 -> at 19:28
plant 6 caught: elements.tsv left-quote: to charity -> to politics
plant 7 caught: elements.tsv left-quote-highlight-1: the more vote you have -> the more votes you have
plant 8 caught: elements.tsv right-head: PROSPECTUS -> CHARTER
plant 9 caught: elements.tsv right-sub: Nov. 18 -> Nov. 19
plant 10 caught: elements.tsv r1-lead: employees -> founders
plant 11 caught: elements.tsv r1-page: Page 258 -> Page 257
plant 12 caught: elements.tsv r1-quote: has pledged to donate -> has donated
plant 13 caught: elements.tsv r1-quote-highlight-1: pledged to donate -> pledged to give
plant 14 caught: elements.tsv r1-other: six months -> three months
plant 15 caught: elements.tsv r2-lead: covers -> excludes
plant 16 caught: elements.tsv r2-page: Page 257 -> Page 258
plant 17 caught: elements.tsv r2-quote: does not concur -> does concur
plant 18 caught: elements.tsv r2-quote-highlight-1: except on certain specified matters -> on all matters
plant 19 caught: elements.tsv foot: 34 -> 12
plant 20 caught: elements.tsv r2-quote: 68 -> 40
plant 21 caught: record/strings.tsv r1-quote: such employee -> each employee
plant 22 caught: record/strings.tsv r2-quote: will not have -> will have
plant 23 caught: record/strings.tsv r2-page: Page 257 -> Page 256
plant 24 caught: claims.tsv C04: six months -> three months
plant 25 caught: claims.tsv C03: four months -> five months
plant 26 caught: claims.tsv C05: P-matters -> P-nothing
plant 27 caught: claims.tsv C12: no shares of -> ten shares of
plant 28 caught: claims.tsv C17: 15 days -> 30 days
plant 29 caught: record/facts.tsv J-vote: to charity -> to politics
plant 30 caught: record/facts.tsv J-vote: cue 0:19:18 -> cue 0:19:07
plant 31 caught: record/facts.tsv P-pledged: 258 -> 259
plant 32 caught: record/facts.tsv P-matters: line 23312 -> line 23313
plant 33 caught: record/facts.tsv I-four: four months -> six weeks
plant 34 caught: record/facts.tsv P-timing: will be determined after -> was determined before
clean copy: every check passes
selftest: PASS (34 of 34 planted faults caught)
```

## 6. Check the files

```sh
sha256sum -c --quiet MANIFEST.sha256 && echo "manifest: every file as listed"
```

It prints:

```text
manifest: every file as listed
```

## What each file is

- `figure.png`: the card. `elements.tsv`: every string and highlight on it, the facts it rests on, its box, its lines and its type size.
- `claims.tsv`: the statements the card and the texts about it make, each with its facts.
- `record/facts.tsv`: every quotation: its source, the page the prospectus prints, the line, whose words they are, the altered words that must not be found, and the copy it was read from. `record/strings.tsv`: every string the card prints; `build/draw.py` prints these and nothing else.
- `passages/`: each quotation with the lines around it in the prospectus and the agreements; of the captions, the cues the words span with their times; of the article and the video page, the words alone.
- `sources.tsv`: the address, date, time saved, sha256 and size of each source. `LIMITS.md`: what the card does not show.
- The tables are plain tab-separated text; a quotation mark in them is an ordinary character.
- Matching (`build/fold.py`): lower case, letters and digits only, so spacing, line breaks, hyphens and the shape of quotation marks do not matter. A line is a line of the page with its tags removed (the video page is read whole, scripts and tags kept). A caption cue is one timed line of the caption file, named by its start time in the video. A page begins at its number in the file, though the number is printed at its foot; the cover has none.

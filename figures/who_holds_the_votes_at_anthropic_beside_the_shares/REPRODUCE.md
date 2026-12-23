# Reproduce: who holds the votes at Anthropic, beside who holds the shares

**Corrected on Dec. 23, 2026: page numbers.** Every page of Anthropic's prospectus stood here one too high, on the card as well. The number is printed at the foot of a page, but in the file it stands before the page's words, and our reader had taken it for the end of the page. No amount, no share and no quotation changed.

The card sets Anthropic's shares, class by class, beside its votes on matters submitted to stockholders generally, as Anthropic's prospectus (Form 424(b)(4), November 18, 2026) counts them after its offering, and names the classes and the one arrangement that stand outside that vote. These directions rebuild it and check every element from this folder alone. Run each command from this folder; nothing is written into it.

You need Python 3 with the library pinned in `build/requirements.txt` (the card was built with Python 3.14.4 and pillow 12.3.0) and the Inter fonts of the Debian and Ubuntu package fonts-inter, in the folder given to `--fonts`; `build/draw.py` checks each font's sha256. With the same versions the picture comes out byte for byte; with another font rasteriser `reproduce.py` says how far it differs and passes only within the tolerance it states.

Install the library with `python3 -m pip install -r build/requirements.txt`.

## 1. Check the statements

Each statement of `claims.tsv` against the facts it rests on.

```sh
python3 -I -B build/check_claims.py
```

It prints:

```text
check_claims: PASS (36 claims)
```

## 2. Check every element of the card

Each string, block and highlight of both views (`elements.tsv` with `figure.png`; `elements_b.tsv` with `figure_b.png`) against `record/`, and each picture itself: every number in its facts, every page the printed page of a fact, every block as high as its value makes it.

```sh
python3 -I -B build/check_figure.py
```

It prints:

```text
view a: 34 strings, 7 blocks and 1 highlights on 69 facts; 25 stacked pairs with a clear row
view a: check_figure: PASS
view b: 34 strings, 7 blocks and 1 highlights on 69 facts; 27 stacked pairs with a clear row
view b: check_figure: PASS
check_figure: PASS
```

## 3. Rebuild the picture

Draws both views of the card again into a new folder beside this one, `rebuilt`, and compares each with the one here.

```sh
python3 -I -B build/reproduce.py --out ../rebuilt --fonts /usr/share/fonts/opentype/inter
```

It prints:

```text
draw: view a, 42 elements, figure.png 3000 x 3000
draw: view b, 42 elements, figure_b.png 3000 x 3000
elements.tsv: same bytes
figure.png: same bytes as the held figure
view a: 34 strings, 7 blocks and 1 highlights on 69 facts; 25 stacked pairs with a clear row
view a: check_figure: PASS
elements_b.tsv: same bytes
figure_b.png: same bytes as the held figure
view b: 34 strings, 7 blocks and 1 highlights on 69 facts; 27 stacked pairs with a clear row
view b: check_figure: PASS
check_claims: PASS (36 claims)
reproduce: PASS
```

## 4. Find every quotation again in the sources

Needs the sources of `sources.tsv`, saved from the addresses there into a folder named `downloads` beside this one, under the names of the column `save_as`, as served. Each fact is found at its line and printed page, and the same words with one changed are not found. A copy fetched later may differ (the sha256 check says so); the words are still looked for.

```sh
python3 -I -B build/requote.py --sources ../downloads
```

It prints:

```text
prospectus: sha256 as recorded
proxy-daffy: sha256 as recorded
proxy-dechomai: sha256 as recorded
69 facts looked for, 69 altered controls looked for
requote: PASS
```

## 5. Plant faults

Writes each fault of the list in `build/selftest.py` into its own copy of this folder, under `selftest_out` beside it, and checks that it is caught.

```sh
python3 -I -B build/selftest.py --out ../selftest_out --sources ../downloads
```

It prints:

```text
plant 1 caught: elements.tsv headline: 50.1% -> 51.1%
plant 2 caught: elements.tsv sub: stockholders generally -> stockholders
plant 3 caught: elements.tsv sub: Nov. 18 -> Nov. 19
plant 4 caught: elements.tsv head-shares-sub: 13,219,642,276 -> 13,219,642,267
plant 5 caught: elements.tsv whose: one vote -> two votes
plant 6 caught: elements.tsv whose: Pages 112, 299 -> Pages 112, 300
plant 7 caught: elements.tsv sF-name: 1 share -> 2 shares
plant 8 caught: elements.tsv sF-gloss: Pages 20, 300 -> Pages 20, 299
plant 9 caught: elements.tsv sA-num: 7,583,103,996 -> 7,583,103,969
plant 10 caught: elements.tsv sN-num: 5,636,538,278 -> 5,636,538,287
plant 11 caught: elements.tsv sN-gloss: 42.6% -> 44.5%
plant 12 caught: elements.tsv vF-num: 50.1% -> 60.1%
plant 13 caught: elements.tsv vA-num: 49.9% -> 39.9%
plant 14 caught: elements.tsv vCo: 61.1% -> 62.1%
plant 15 caught: elements.tsv vCo: Page 113 -> Page 112
plant 16 caught: elements.tsv vN-gloss: Page 16 -> Page 17
plant 17 caught: elements.tsv T-text: a majority of our board -> the profits of our board
plant 18 caught: elements.tsv T-text: Pages 16, 264, 298 -> Pages 16, 265, 298
plant 19 caught: elements.tsv E-head: 0 shares -> 10 shares
plant 20 caught: elements.tsv vCo: , by beneficial ownership as of Sept. 30, 2026 -> 
plant 21 caught: elements.tsv vCo: Sept. 30 -> Sept. 29
plant 22 caught: elements.tsv vF-gloss: Covers the election of -> Elects
plant 23 caught: elements.tsv D-text: 297 to 299 -> 297 to 301
plant 24 caught: elements.tsv E-text: to be set after -> after
plant 25 caught: elements.tsv D-text: "has the right to vote" -> "votes"
plant 26 caught: elements.tsv D-text: Anthropic's chief executive -> He
plant 27 caught: elements.tsv D-sub: 4,621,120 -> 4,621,210
plant 28 caught: elements.tsv foot: 32 -> 12
plant 29 caught: elements.tsv D-text: 46 -> 40
plant 30 caught: elements.tsv b-sA: 770,890,1150,1544 -> 770,890,1150,1600
plant 31 caught: elements.tsv b-vF: 1760,890,2120,1461 -> 1760,890,2120,1500
plant 32 caught: elements.tsv b-vCo: 2130,890,2148,1587 -> 2130,890,2148,1461
plant 33 caught: elements.tsv b-vF: 50.1 -> 55.1
plant 34 caught: elements.tsv headline-highlight-1: 50.1% -> 50.1
plant 35 caught: record/strings.tsv vF-num: 50.1% -> 55.1%
plant 36 caught: record/strings.tsv E-text: six months -> three months
plant 37 caught: record/blocks.tsv b-vA: 49.9 -> 44.9
plant 38 caught: claims.tsv C02: fixed 50.1% -> fixed 51.1%
plant 39 caught: claims.tsv C08: 61.1% -> 63.1%
plant 40 caught: claims.tsv C12: has the right to vote -> votes
plant 41 caught: claims.tsv C33: will not be able -> will be able
plant 42 caught: claims.tsv C36: remaining three -> remaining four
plant 43 caught: claims.tsv C14: 4,621,120 -> 4,621,210
plant 44 caught: claims.tsv C01: P-count-N -> P-count-Z
plant 45 caught: record/facts.tsv P-count-A: 7,583,103,996 -> 7,583,103,969
plant 46 caught: record/facts.tsv P-fifty-whole: 298 -> 299
plant 47 caught: record/facts.tsv P-determine: 112 -> 311
plant 48 caught: record/facts.tsv P-flat: regardless of how -> depending on how
plant 49 caught: record/facts.tsv P-proxy: line 27165 -> line 27166
plant 50 caught: record/facts.tsv P-row: 4,621,120 -> 4,621,210
clean copy: every check passes
selftest: PASS (50 of 50 planted faults caught)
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

- `figure.png`: the card, headline "One share. 50.1% of the votes.". `figure_b.png`: the second view, the same bars and strip under another headline. `elements.tsv` and `elements_b.tsv`: every string, block and highlight on each, the facts it rests on, its box, its lines, its type size and, for a block, its value.
- `record/blocks.tsv`: every block of the two bars: its bar, its class, the value the prospectus prints and its fact. A block's height is its value over the bar's total (13,219,642,276 shares; 100% of the votes) times the bar's height; the one Class F share is drawn as a line.
- `claims.tsv`: the statements the card and the texts about it make, each with its facts.
- `record/facts.tsv`: every quotation: its source, the page the prospectus prints, the line, whose words they are, the altered words that must not be found, and the copy it was read from. `record/strings.tsv`: every string the card prints; `build/draw.py` prints these and nothing else.
- `passages/`: each quotation with the lines around it in the prospectus and the agreements.
- `sources.tsv`: the address, date, time saved, sha256 and size of each source. `LIMITS.md`: what the card does not show.
- The tables are plain tab-separated text; a quotation mark in them is an ordinary character.
- Matching (`build/fold.py`): lower case, letters and digits only, so spacing, line breaks, hyphens and the shape of quotation marks do not matter. A line is a line of the page with its tags removed. A page begins at its number in the file, though the number is printed at its foot; the cover has none.

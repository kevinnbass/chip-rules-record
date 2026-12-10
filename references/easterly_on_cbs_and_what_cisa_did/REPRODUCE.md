# Reproduce: Jen Easterly on CBS, and what CISA did

This entry is a posted text with its references; it has nothing to draw. To reproduce it is to find every reference again.

## The command

From this folder, with Python 3 (made with 3.14; no library is needed):

```sh
python3 -I -B build/requote.py
python3 -I -B build/selftest.py
```

The first prints:

```text
POST.txt: 29 sentences, 29 rows in references.tsv
  his own word in quotation marks (sentence 29), not a page's, not looked for: protected
  quotation found in cbs-post.txt: we cannot expect technology companies, AI companies, to prot
  quotation found in hill-team.txt: I am actually going to grow and strengthen my misinformation
  quotation found in hill-cognitive.txt: One could argue we're in the business of critical infrastruc
  quotation found in ca5-cisa.txt: CISA likely significantly encouraged the platforms' content-
  quotation found in usaid-email.txt: DHS, CISA, and NSF projects on misinformation correction are
passages/: 5 quotations of the post and 38 runs of page words looked for in 27 passages
requote: PASS
```

It checks that POST.txt is the text whose sha256 POST.meta.tsv records, that every sentence of it has exactly one row in references.tsv, and that every quotation of the post, every run of page words in references.tsv and every quotation in LIMITS.md stands in `passages/`. Exit code 0: all found. 1: something was not found, or a table is out of step with the post. 2: a wrong command. 3: nothing was not found, but a source file is absent (only with `--sources`).

The second plants faults in a copy held in memory and must catch each one (exit code 0). It prints:

```text
untouched entry: clean
fault 1 caught: one word of one quotation changed in the post and in its row
fault 2 caught: one word of the post changed
fault 3 caught: a sentence added to the post
fault 4 caught: a row taken out of references.tsv
fault 5 caught: one word of a row's page words changed
fault 6 caught: one word of a passage changed
fault 7 caught: a word of a quotation in LIMITS.md changed
fault 8 caught: a fact left without a reference
selftest: PASS
```

## How to check every reference

**By eye.** Open README.md. Each sentence of the post stands there with the address of the page it rests on, the place on the page and the page's own words. Open the address, go to the place, and compare. `passages/` gives the words with those around them.

**By script, against your own copies** (a person or an agent):

1. Make a folder `downloads` here and save each source in it under the name in this table (the table is sources.tsv's columns `save_as`, `what` and `address`).

| Save as | What | Address |
|---|---|---|
| `cbs-x-post.json` | CBS News, post on X of December 9, 2026, the post that POST.txt quotes | https://x.com/CBSNews/status/2130805865338802526 |
| `cbs-captions.vtt` | CBS News, "The Takeout", interview with Jen Easterly, December 9, 2026: the caption file of the video | https://prod.vodvideo.cbsnews.com/cbsnews/vr/hls/5032875_hls/subs_en.m3u8 |
| `cbs-video-page.html` | CBS News, the interview's video page, December 9, 2026 | https://www.cbsnews.com/video/former-cisa-director-on-new-alarms-about-ai-raised-by-tech-executives/ |
| `cisa-20210713.html` | CISA, "Statement from New CISA Director Jen Easterly", July 13, 2021 | https://www.cisa.gov/news/2021/07/13/statement-new-cisa-director-jen-easterly |
| `cisa-about.html` | CISA, news release "CISA, JCDC, Government and Industry Partners Publish AI Cybersecurity Collaboration Playbook"; its "About CISA" paragraph | https://www.cisa.gov/news-events/news/cisa-jcdc-government-and-industry-partners-publish-ai-cybersecurity-collaboration-playbook |
| `house-hearing-20230328.html` | House Appropriations Subcommittee on Homeland Security, hearing of March 28, 2023, in the volume "Department of Homeland Security Appropriations for 2024" (CHRG-118hhrg53030), which also holds other hearings (March 29, 2023, Secretary Mayorkas) | https://www.govinfo.gov/content/pkg/CHRG-118hhrg53030/html/CHRG-118hhrg53030.htm |
| `thehill-20211110.html` | The Hill, "Cyber agency beefing up disinformation, misinformation team", November 10, 2021 | https://digital-release.thehill.com/?p=580990 |
| `murthy-v-missouri.pdf` | Supreme Court of the United States, Murthy v. Missouri, No. 23-411, decided June 26, 2024 | https://www.supremecourt.gov/opinions/23pdf/23-411_3dq3.pdf |
| `missouri-v-biden-ca5.pdf` | U.S. Court of Appeals for the Fifth Circuit, Missouri v. Biden, No. 23-30445, October 3, 2023, on petition for rehearing (the opinion substituted for the panel's previous one) | https://www.ca5.uscourts.gov/opinions/pub/23/23-30445-CV1.pdf |
| `usaid-files-publication-038.txt` | USAID Files, document publication-038: title as listed "You May Be Interested", type "Email", 2 pages; the text of its pages in the public data release | https://github.com/kevinnbass/usaid-files-data/blob/4ff51c3ec4a80bb3b843967123325e883c994ea4/text/publication-038.txt |
| `usaid-files-batch-2-014.txt` | USAID Files, document batch-2-014: title as listed "Briefer: Administrator Power's Remarks for a Senior-Level IRC Meeting (Final)", type "Briefing", 7 pages; the text of its pages in the public data release | https://github.com/kevinnbass/usaid-files-data/blob/4ff51c3ec4a80bb3b843967123325e883c994ea4/text/batch-2-014.txt |
| `rsac-release-20260115.html` | RSAC, news release of January 15, 2026, naming Jen Easterly chief executive (PR Newswire) | https://www.prnewswire.com/news-releases/jen-easterly-named-ceo-of-rsac-the-worlds-leading-cybersecurity-community-platform-302661469.html |
| `crosspoint-team-page.html` | Crosspoint Capital, its page on Jen Easterly | https://crosspointcapital.com/team/jen-easterly/ |
| `crosspoint-release-20220315.html` | Crosspoint Capital Partners, news release of March 15, 2022 (PR Newswire) | https://www.prnewswire.com/news-releases/crosspoint-capital-partners-leads-acquisition-of-rsa-conference-301502683.html |
| `securityweek-20241121.html` | SecurityWeek, "RSA's Innovation Sandbox: Cybersecurity Startups Must Accept $5 Million Investment", November 21, 2024 | https://www.securityweek.com/rsa-conference-will-take-equity-in-innovation-sandbox-startup-finalists/amp/ |
| `dhs-oig-22-58.pdf` | DHS Office of Inspector General, "DHS Needs a Unified Strategy to Counter Disinformation Campaigns", report OIG-22-58, August 10, 2022 | https://www.oig.dhs.gov/sites/default/files/assets/2022-08/OIG-22-58-Aug22.pdf |
| `nextgov-20260115.html` | Nextgov/FCW, "Trump officials consider skipping premier cyber conference after Biden-era cyber leader named CEO", January 15, 2026 | https://www.nextgov.com/people/2026/01/trump-officials-consider-skipping-premier-cyber-conference-after-biden-era-cyber-leader-named-ceo/410744 |

   - HTML pages: save the page's source (in a browser, "Save page as, HTML only"). Some of these sites refuse automated fetches.
   - `cbs-x-post.json`: open the post in a browser and save its text as `cbs-x-post.txt` instead. A saved text never matches the recorded sha256, which is that of the JSON: for it the script says "sha256 differs", and looks for the words all the same.
   - `usaid-files-publication-038.txt` and `usaid-files-batch-2-014.txt`: use the page's Raw view.
   - `cbs-captions.vtt`: the address is a list of pieces; fetch each piece it names, in order, and join them into one file.
   - PDFs are read through the program `pdftotext` (poppler) if it is installed. If it is not, put its output, `<name>.txt`, beside each `<name>.pdf`.

2. Run:

```sh
python3 -I -B build/requote.py --sources downloads
python3 -I -B build/selftest.py --sources downloads
```

With the copies that were saved, the first prints:

```text
POST.txt: 29 sentences, 29 rows in references.tsv
  his own word in quotation marks (sentence 29), not a page's, not looked for: protected
  quotation found in cbs-post.txt: we cannot expect technology companies, AI companies, to prot
  quotation found in hill-team.txt: I am actually going to grow and strengthen my misinformation
  quotation found in hill-cognitive.txt: One could argue we're in the business of critical infrastruc
  quotation found in ca5-cisa.txt: CISA likely significantly encouraged the platforms' content-
  quotation found in usaid-email.txt: DHS, CISA, and NSF projects on misinformation correction are
passages/: 5 quotations of the post and 38 runs of page words looked for in 27 passages
  cbs-x-post: found (4 of 4); sha256 as recorded
  cbs-captions: found (6 of 6); sha256 as recorded
  cbs-video-page: found (3 of 3); sha256 as recorded
  cisa-20210713: found (4 of 4); sha256 as recorded
  cisa-about: found (2 of 2); sha256 as recorded
  house-hearing-20230328: found (4 of 4); sha256 as recorded
  thehill-20211110: found (7 of 7); sha256 as recorded
  murthy-v-missouri: found (16 of 16); sha256 as recorded
  missouri-v-biden-ca5: found (4 of 4); sha256 as recorded
  usaid-files-publication-038: found (6 of 6); sha256 as recorded
  usaid-files-batch-2-014: found (2 of 2); sha256 as recorded
  rsac-release-20260115: found (7 of 7); sha256 as recorded
  crosspoint-team-page: found (2 of 2); sha256 as recorded
  crosspoint-release-20220315: found (2 of 2); sha256 as recorded
  securityweek-20241121: found (3 of 3); sha256 as recorded
  dhs-oig-22-58: found (4 of 4); sha256 as recorded
  nextgov-20260115: found (1 of 1); sha256 as recorded
sources: 17 listed, 0 absent
requote: PASS
```

and the second:

```text
untouched entry: clean
fault 1 caught: one word of one quotation changed in the post and in its row
fault 2 caught: one word of the post changed
fault 3 caught: a sentence added to the post
fault 4 caught: a row taken out of references.tsv
fault 5 caught: one word of a row's page words changed
fault 6 caught: one word of a passage changed
fault 7 caught: a word of a quotation in LIMITS.md changed
fault 8 caught: a fact left without a reference
fault 9 caught: one word changed in a downloaded source
selftest: PASS
```

What each line means: `found (n of n)`, all the words that rest on that source are in your copy; `NOT FOUND`, some are not, and a PROBLEM line gives them; `file absent`, you have not saved that source; `sha256 as recorded`, your copy is byte for byte the one that was read; `sha256 differs: the page has changed since it was saved`, it is not, which is usual for a live web page, and the words are looked for all the same.

How texts are compared: curly quotation marks count as straight ones, dashes as hyphens; a hyphen and the space after it are dropped (a PDF's text layer breaks words at line ends); line breaks and runs of spaces count as one space; tags are removed. In the captions capitals count as small letters and the doubled lines are dropped. For example, the sentence of the USAID e-mail runs over lines 34 and 35 of `usaid-files-publication-038.txt`: a search for it on one line finds nothing, and the script, which folds line breaks, finds it. Nothing else is loosened. `build/pagetext.py` is the code.

## The files

- `POST.txt`, `POST.meta.tsv`: the text as the saved page of the post gives it, its paragraphs parted by one blank line, with one line end added at its close; its sha256, its count of characters (the closing line end not counted), the post it quotes and the post's own address.
- `README.md`: the references, for reading. `references.tsv`: the same, one row per sentence. Where a sentence rests on more than one page, its cells hold one entry per page, joined by " | "; " ... " joins two runs of words from one passage.
- A sentence ends at a full stop, question mark or exclamation mark, with its closing quotation mark, or at the end of its paragraph; a quotation and the sentence that brings it in are one row, also where the quotation opens the next paragraph after a colon. A word of his own in quotation marks, in a sentence of kind `his statement`, is not a page's and is not looked for.
- `sources.tsv`: each source, its public address, the date saved, the sha256 and size of the copy read.
- `passages/`: the words around each reference. A line that is only a bracket is not the page's: it marks a PDF page or words left out.
- `build/requote.py`, `build/selftest.py`, `build/pagetext.py`: the checks.
- `LIMITS.md`: what is not shown. `AUDIT.md`: how each page was read. `MANIFEST.sha256`: sha256 and size of every file here.

The tables are plain tab-separated text; no cell is quoted.

# How the 218 bills were chosen

**In short.** Claude looked for words like "AI" in the titles of the bills brought into this Congress (the 119th, 2025 and 2026), read 224 of them, and found that 218 are about AI. They are in [the_218_bills.tsv](the_218_bills.tsv), one line a bill. It isn't every bill about AI.

**The start.** The government's publishing office, govinfo.gov, has a file for every bill and resolution. The files were saved on December 8, 2026. They hold 20,371 bills and resolutions, the newest from December 4, 2026. Of these, 17,085 are bills: 11,235 in the House (H.R.) and 5,850 in the Senate (S.). Only these were searched, not the resolutions.

**The words.** The search was run once and its word list wasn't saved, so it was rebuilt from the bills it found. Only the main title in govinfo's file was looked at. These words find every bill on the list:

- AI or A.I. as a word of its own, artificial intelligence (also artificial general intelligence), chatbot, deepfake (also deep fake), algorithm, superintelligence;
- generative, companion, digital replica, autonomous weapon, autonomous system.

**The count.** Counted again, 235 bills have one of these words in the title. 218 are on the list. The other 17:

| Bills | Why they aren't on the list |
|---|---|
| H.R. 3166, H.R. 3729, H.R. 6852 | not about AI: food recycling, brakes and wound care, each with the word "regenerative" |
| H.R. 10522 | not about AI: tests with pets, "companion animals" |
| H.R. 8048, S. 4179 | not about AI: here "AI/AN" means American Indian and Alaska Native |
| S. 2938, S. 5051, S. 5061, S. 5576, H.R. 6875, H.R. 9965, H.R. 10981 | Claude had read these seven before, in other work |
| H.R. 10768 | no text at govinfo.gov yet when Claude looked |
| S. 2604, S. 5856, H.R. 11216 | the first search missed them. S. 5856 was looked at in other work. The other two weren't read for this list |

**What the list misses.** Bills whose main title has none of these words, even if they are about AI. H.R. 9925, the FRONTIER Act, is one. Bills brought in after December 4, 2026 are missing, too.

**What was read.** The text as it was brought in, from the address in the table. For 14 of the 218, govinfo also has a later version, and that one wasn't read for this list: S. 4199, S. 4407, S. 5171, H.R. 1736, H.R. 2152, H.R. 2385, H.R. 3679, H.R. 4801, H.R. 5584, H.R. 5764, H.R. 5784, H.R. 8747, H.R. 8881, H.R. 9501.

**Read to the end?** Claude read them. For each of them, Claude's notes say that the bill was read whole and name the number of the last line. A program compared that number with the text: it fits every time. That is Claude's own word plus a check of the last line, not proof that every line was understood. Bills with the same title in both chambers were read side by side. One of them, S. 5493, was compared with its twin, H.R. 10538, by a program that shows every difference.

**The sponsors.** 116 of the 218 have a Democrat as sponsor, 99 a Republican, and 3 an independent (Bernard Sanders).

**The table.** Cosponsors are counted as they stood in the files of December 8, 2026. The last two columns are fingerprints (sha256): one of the plain text that Claude read, one of govinfo's own file. With the second one you can check that you have the same file.

**Count it yourself.** The files are at `https://www.govinfo.gov/bulkdata/BILLSTATUS/119/`, one zip for each kind of bill. They change every day, so your numbers will be a little higher.

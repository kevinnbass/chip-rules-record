# An Anthropic trustee was at the White House the day the new chip rules came out

![October 17, 2023: a cut from the Commerce Department's release of a package of rules, beside 12:44 PM, when Jason Matheny arrives to see Tarun Chhabra by the White House visitor log, and a line with one dot for each of their 12 days in the log](CARD.png)

On October 17, 2023 the Commerce Department "released a package of rules designed to update export controls on advanced computing semiconductors". The same day at 12:44 PM Jason Matheny arrived to see Tarun Chhabra, by the White House's own visitor log, a group of one.

- **Jason Matheny** was then one of the first trustees of Anthropic's Long-Term Benefit Trust and the chief executive of RAND.
- **Tarun Chhabra** coordinated technology and national security at the National Security Council. The Hoover Institution's profile says that Chhabra "led the development of US policy on export controls".
- **Both came from CSET**, the Center for Security and Emerging Technology at Georgetown. Matheny was its founding director, Chhabra a senior fellow.
- **Chhabra later went to Anthropic.** By June 2025 the press had it, and the testimony to the Senate of December 2, 2025 gives the post as "Head of National Security, Anthropic".

## The visits in the log

| Day | To see | Booked for | Arrival in the log | Room | Booking made |
| --- | --- | --- | --- | --- | --- |
| March 9, 2023 | Chhabra | 08:00 | Mar 9 2023 7:56AM | OEOB 412A | 3/5/2023 14:35 |
| May 23, 2023 | Chhabra | 17:30 | May 23 2023 5:10PM | WH WW APNSA Office | 5/23/2023 14:36 |
| May 23, 2023 | Chhabra | 18:00 | none | OEOB 472 | 5/23/2023 6:56 |
| July 14, 2023 | Chhabra | 09:15 | Jul 14 2023 8:48AM | OEOB 412A | 7/13/2023 0:05 |
| October 17, 2023 | Chhabra | 13:00 | Oct 17 2023 12:44PM | OEOB 412A | 9/27/2023 15:18 |
| October 23, 2023 | Buchanan | 09:00 | Oct 23 2023 8:24AM | OEOB 412A | 10/22/2023 11:23 |
| November 17, 2023 | Chhabra | 09:30 | Nov 17 2023 9:09AM | OEOB 412A | 11/16/2023 12:35 |
| January 18, 2024 | Chhabra | 17:00 | none | OEOB 412A | 1/3/2024 10:53 |
| January 19, 2024 | Chhabra | 17:00 | none | OEOB 412A | 1/3/2024 10:53 |
| February 15, 2024 | Chhabra | 09:00 | Feb 15 2024 8:37AM | OEOB 412A | 1/18/2024 14:23 |
| February 15, 2024 | Chhabra | 09:00 | none | OEOB 412A | 2/1/2024 12:41 |
| February 16, 2024 | Chhabra | 07:00 | none | OEOB 412A | 2/15/2024 16:21 |
| February 16, 2024 | Chhabra | 07:00 | Feb 16 2024 6:34AM | WH Navy Mess | 2/15/2024 16:39 |
| February 27, 2024 | Chhabra | 09:00 | Feb 27 2024 9:46AM | OEOB 412A | 2/27/2024 6:10 |
| February 27, 2024 | Chhabra | 11:00 | none | OEOB 412A | 2/21/2024 15:43 |
| May 15, 2024 | Chhabra | 17:00 | May 15 2024 4:49PM | OEOB 412a | 5/15/2024 15:07 |
| August 26, 2024 | Chhabra | 08:00 | Aug 26 2024 7:49AM | WH Navy Mess | 8/25/2024 9:39 |

Matheny was booked with Chhabra on 12 days from March 2023 to August 2024, each time as a group of one. 10 of the 12 days have an arrival time. The bookings of January 18 and 19, 2024 have none.

- **The table behind the card:** [visits.tsv](tables/visits.tsv), one row a booking, with the address of the monthly file it stands in. The row of October 17, 2023 as the file prints it is in [row_as_published.csv](tables/row_as_published.csv).
- **The sources**, with addresses and hashes: [sources.tsv](sources.tsv).
- **What it does not show:** what the two talked about. The log gives no subject, and Matheny had other reasons to be there. See [LIMITS.md](LIMITS.md).

## Check it

```sh
python3 -IB build/count.py --check
```

It counts the days and the arrivals again from the table, apart from the program that drew the card, and looks whether this page gives the same. The last line is `count: PASS`. To see the row in the White House's own file:

```sh
curl -O https://bidenwhitehouse.archives.gov/wp-content/uploads/2024/01/2023.10_WAVES-ACCESS-RECORDS.csv
grep U51795 2023.10_WAVES-ACCESS-RECORDS.csv
```

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/redraw.py
```

It checks every file against `MANIFEST.sha256`, makes the card and this page again and compares them. The last line is `redraw: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. The rules behind the card are in [REPRODUCE.md](REPRODUCE.md).

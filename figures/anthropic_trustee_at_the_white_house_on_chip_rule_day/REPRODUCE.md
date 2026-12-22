# The rules behind the card

- October 17, 2023 and 12:44 PM: the field TOA (time of arrival) of the row U51795 in the log of October 2023.
- 12 days: the different days in `tables/visits.tsv` on which Matheny is booked with Chhabra. A day with two bookings counts once.
- A full dot is a day with an arrival time in at least one booking, 10 days. A hollow dot is a day with none, 2 days. The dots stand on one time line at their true days, and days too close together stand one over the other.
- Booked on September 27: the field Appointment Made Date of the same row.
- `page/CUT.png` is a cut from Bureau of Industry and Security, release of October 17, 2023, https://www.bis.gov/press-release/commerce-strengthens-restrictions-advanced-computing-semiconductors-semiconductor-manufacturing-equipment. Whole lines, as an ordinary browser 360 points wide showed the page on December 22, 2026, with blank paper above and below, nothing set anew. The tint marks: "released a package of rules". The hash of the page and the place of the cut are in `page/CUT.json`.

`build/count.py --check` counts the table with its own rules. `build/redraw.py` makes the card and the page again and compares.

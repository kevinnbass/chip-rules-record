"""Draw the figure: SPEC and GROUPS below -> build/render_rows.py -> <out>/figure.png and <out>/figure.html.

Every number, date and name rests on a row of record/rows.tsv (build/element_rows.tsv names it; build/check.py
checks it). The tuples of numbers in each Case are the row numbers of the original evidence table, kept for
reference; the record rows are the ones to use. Run from the entry's folder: python3 -I -B build/draw.py --out <folder>
"""
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
from render_rows import Case, Group, run


SPEC = {
    "title_size": 62,
    "title": ("China can <em>squeeze American manufacturers</em>",
              "faster than we can build new factories."),
    "columns": ("What happened", "Who it reached", "What the records show"),
    "foot": "I haven’t found a site payroll count for either Benson or Northlake.",
    "foot_ref": 32,
    "credit": "Syrah, China’s Ministry of Commerce, AXT and MP Materials filings, MP Materials, eVAC, USA Rare Earth filing.",
}

GROUPS = (
    Group("2022", "", "U.S. commits to a\nloan for Vidalia", (
        Case("Syrah", "92", "Direct employees", "End of the first quarter of 2026", (30, 44),
             place="Vidalia, Louisiana", by="Syrah records",
             note="The loan commitment predates China’s graphite permit rules."),
    )),
    Group("2025", "February 4", "China adds curbs on\nindium phosphide", (
        Case("AXT", "$5.873M", "Drop in North American sales", "$7.581M → $1.708M\n2024 to 2025", (4, 5, 6, 7),
             place="Fremont, California", by="AXT filing",
             note="Sales fell “primarily due to export permit requirements”. AXT also cited U.S. tariffs.",
             amount_size="compact", difference=("$7.581M", "$1.708M"), source_thousands=True,
             extra_places=("North American",)),
    )),
    Group("2025", "July", "Pentagon backs\nMP Materials", (
        Case("MP Materials", "$68M", "Reported price-floor income", "First nine months of 2026", (13, 14, 15, 16, 19),
             by="MP filing", note="Expected the price floor to cushion the cash-flow hit from halted China shipments."),
        Case("MP’s new magnet plant", "1,500", "Direct jobs projected", "MP projection · February 2026", (16, 18, 21, 22, 32),
             place="Northlake, Texas", by="MP filing", note="Construction underway. Expects to start commissioning in 2028.",
             prefix="More than", ghost=True),
    )),
    Group("2025", "December", "eVAC ships\nmagnets", (
        Case("eVAC", "130", "Employed full-time in\nmanufacturing", "eVAC count · July 2026", (28, 35),
             place="Sumter, South Carolina", amount_size="compact"),
    )),
    Group("2026", "June 22", "China puts firm on\nexport blacklist", (
        Case("USA Rare Earth", "Sourcing hit", "Access to materials from China", "November 12 filing", (36, 37, 38, 42),
             place="Stillwater, Oklahoma", by="Company filing",
             note="Magnets went on sale in the third quarter of 2026.",
             amount_size="words", extra_places=("China",)),
    )),
)

if __name__ == "__main__":
    run(SPEC, GROUPS)

"""Draw the figure: the chart spec below -> build/render_rows.py -> <out>/figure.png and <out>/figure.html.

Every number, date and name in the spec rests on a row of record/rows.tsv (build/element_rows.tsv names it;
build/check.py checks it). Run from the entry's folder: python3 -I -B build/draw.py --out <folder>
"""
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from render_rows import main  # noqa: E402

CHART = dict(
    head_black="Defense suppliers warned they couldn't deliver missiles, ammunition and engines using only domestic "
               "and allied supplies, Bloomberg's sources say.",
    head_red="Beijing still decides whether a covered shipment gets out.",
    cols=("WHAT HAPPENED", "WHAT THE RECORD SAYS", "THE DATE OR NUMBER"),
    groups=[
        dict(mon="2018 to", yr="2023", did="Congress restricts, then reaches back to the mine", cases=[
            dict(who="Magnets and tungsten", by="2021 LAW", said="“mined, refined, separated, melted,”",
                 num="Jan. 1, 2027", size="words", unit="start of the reach back to the mine", sub="moved from January 1, 2026")]),
        dict(mon="July", yr="2026", did="Trump's order on waivers", cases=[
            dict(who="Unavailable material", by="THE ORDER", said="“cease to issue waivers”, except under an approved plan",
                 num="Approved plan", size="words", unit="needed for a waiver", sub="from January 1, 2027")]),
        dict(mon="December 4", yr="2026", did="Bloomberg reports", cases=[
            dict(who="Defense suppliers", by="WARNED", said="they couldn't deliver missiles, ammunition and engines using only domestic and allied supplies",
                 num="Waivers", size="words", unit="in urgent cases", sub="the Pentagon told major contractors")]),
        dict(mon="February", yr="2026", did="MP projects jobs", cases=[
            dict(who="MP's 10X magnet plant", places=["Northlake, Texas"], by="IN SUMTER",
                 said="eVAC's magnet plant employed 130 people",
                 pre="MORE THAN", num="1,500", ghost=True, unit="projected direct jobs", sub="commissioning expected in 2028")]),
        dict(mon="2021 to", yr="2024", did="U.S. Geological Survey", cases=[
            dict(who="Rare earth imports", by="USGS", said="compounds and metals, 2021 to 2024",
                 num="71%", unit="China's share of U.S. imports", sub="across the U.S. economy")]),
    ],
    close=dict(mon="April", yr="2025", did="Beijing licenses rare earths and magnets",
               who="The Pentagon can give an American buyer a waiver.",
               by="STILL IN FORCE", said="the April licenses. The wider controls are paused through January 10, 2027.",
               num="Beijing", size="words", unit="still decides whether a covered shipment gets out", sub=""),
    foot=["The report relies on unnamed sources."],
    credit="Sources: Public laws · Federal Register · executive order · Bloomberg · MP Materials · eVAC · U.S. Geological Survey · Beijing's notices",
    layout=dict(h1=47, left=290, right=440, num=90, words=56),
)

if __name__ == "__main__":
    main(CHART)

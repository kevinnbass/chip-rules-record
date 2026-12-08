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
    head_black="The day after Washington's December 2024 chip rules, Beijing said it would generally deny export "
               "permits to the United States for gallium, germanium and antimony.",
    head_red="The China hawks' chip rules came with a minerals bill.",
    cols=("WHAT HAPPENED", "WHERE IT LANDED", "THE NUMBER"),
    groups=[dict(mon="December 3", yr="2024", did="Beijing generally denies export permits to the United States for gallium, germanium and antimony", cases=[
        dict(who="Germanium metal imports", places=["United States"], by="USGS",
             said="attributes the drop to China's cutoff. Imports of germanium dioxide went up.",
             num="21,000 → 7,000", size="range", unit="kilograms imported", sub="2024 to 2025 · USGS estimate"),
        dict(who="Germanium metal price", by="USGS", said="annual average European price",
             num="$1,991 → $4,100", size="range", unit="per kilogram", sub="2024 to 2025 (estimated)"),
        dict(who="United States Antimony", by="THE COMPANY", said="cites scarce supply and strong demand",
             num="$11.1M → $35.4M", size="range", unit="antimony segment revenue", sub="2024 to 2025"),
        dict(who="LightPath", places=["Orlando"], detail="214 U.S. employees in June 2026",
             by="LIGHTPATH SAID", said="under the 2023 licenses costs went up and it canceled orders",
             pre="UP TO", num="Two years", size="words", unit="to qualify a redesign", sub="for some complex defense systems"),
    ])],
    close=dict(mon="December 2", yr="2024", did="Washington tightens chip-tool and memory rules",
               who="Beijing answered the December 2024 rules within a day.",
               by="CHINA'S COMMERCE MINISTRY", said="blamed American export controls and the blacklisting of Chinese companies",
               num="One day", size="words", unit="from the chip rules to the cutoff", sub="December 2 to December 3"),
    foot=["I think Beijing would have tightened its grip on minerals anyway. The April magnet restrictions don't belong on the chip rules' bill."],
    credit="Sources: Federal Register · MOFCOM · USGS · United States Antimony and LightPath filings",
    layout=dict(h1=50, left=290, num=96, words=62, range=50, right=480),
)

if __name__ == "__main__":
    main(CHART)

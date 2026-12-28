"""Reproduce the paper's numeric comparisons with Python 3 and the nearby TSV.

This is arithmetic for the stated records. There is no classification, transaction
authorization, extrapolation from applications to deliveries, or casualty forecast.
"""
import csv
from collections import Counter
from decimal import Decimal as D
from pathlib import Path


def applications():
    with Path(__file__).with_name('applications.tsv').open(encoding='utf-8', newline='') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    locators = {(int(r['page']), int(r['row_on_page'])) for r in rows}
    expected = {(p, i) for p, num in enumerate([10,16,18,10], 1) for i in range(1, num + 1)}
    assert len(rows) == len(locators) and locators == expected
    for r in rows:
        r['chip_count'] = int(r['chip_count'])
    def groups(a, key):
        counts = Counter(r[key] for r in a)
        totals = Counter()
        for r in a:
            totals[r[key]] += r['chip_count']
        for name in counts:
            print(f'{key:26} {name:24} {counts[name]:2} rows   {totals[name]:9,} chips')
        return totals
    totals = groups(rows, 'status')
    assert sum(totals.values()) == 3444160
    assert groups(rows, 'ultimate_chip_location')['China'] == 2325660
    approved = [r for r in rows if r['status'] == 'Approved, not shipped']
    assert len(approved) == 21 and sum(r['chip_count'] for r in approved) == 879868
    assert all(r['ultimate_chip_location'] == 'China' for r in approved)
    assert groups(approved, 'exporter') == {'Nvidia':579868, 'AMD':300000}
    groups(approved, 'page')
    # Match the House committee's grouping using physical row numbers in its PDF.
    company_rows = {'Alibaba': {(1,1)}, 'Tencent': {(1,5),(1,8)}, 'Baidu': {(2,9)}, 'BYD': {(2,6)}}
    four = {k: sum(r['chip_count'] for r in approved if
                   (int(r['page']), int(r['row_on_page'])) in locs)
            for k, locs in company_rows.items()}
    assert four == {'Alibaba':75000, 'Tencent':150000, 'Baidu':43000, 'BYD':4000}
    n = sum(four.values())
    print('House grouping', four, f'{n:,} of 879,868 = {100*n/879868:.1f}%')
    print('Outside China on the table', f"{sum(r['chip_count'] for r in rows if r['ultimate_chip_location']!='China'):,}")
    # The legal premises are stated separately, never inferred from a customer name.
    # BIS identifies H200 and MI325X as below BOTH high thresholds. Apply those
    # two facts to the product set in the committee's footnote i.
    models = {'Nvidia': 'H200', 'AMD': 'MI325X'}
    named_below_by_commerce = {'H200','MI325X'}
    assert set(models.values()) == named_below_by_commerce
    # Cross-check each disclosed product against the published dense modes used
    # in the article and per-processor GB/s, without treating these modes as
    # complete classification data. Lenovo Table 2 and AMD product specifications.
    selected = {'H200': ([1979*8,990*16],4800), 'MI325X': ([2610*8],6000)}
    copies = Counter()
    for r in approved:
        copies[models[r['exporter']]] += r['chip_count']
    reaching = 0
    for product,units in sorted(copies.items()):
        modes,dram = selected[product]
        reaches = max(modes) >= 21000 or dram >= 6500
        print(product,units,'dense modes',modes,'DRAM',dram,'crosses on these values',reaches)
        assert product in named_below_by_commerce and not reaches
        reaching += units * reaches
    print('Chips reaching the upper tier on the stated premises',reaching)


def numeric_tests(t, area, dram, interconnect):
    """Test section 2's numerical arms alone, for a hypothetical qualifying IC.
    Cross multiply to avoid rounding performance density next to a cutoff.
    Assumes design, product type and jurisdiction. No ECCN or equivalence test here.
    """
    t, area, dram, interconnect = map(D, (t,area,dram,interconnect))
    assert t >= 0 and area > 0 and dram >= 0 and interconnect >= 0
    lower = (t >= 4800 or (t >= 2400 and t >= D('1.6') * area)
             or (t >= 1600 and t >= D('3.2') * area)
             or dram >= 1400 or interconnect >= 1100 or dram+interconnect >= 1700)
    higher = lower and (t >= 21000 or dram >= 6500)
    return lower, higher


def chips():
    # Dense multiply-add peaks where an operation and its add are counted separately.
    print('Orin selected dense INT8 engines if concurrent', (D('85')+D('52.5'))*8)
    print('Thor dense FP4, FP8, then incorrect sparse calculation',1035*4,517*8,2070*4)
    print('4090 dense INT8 tensor rate',D('660.6')*8)
    print('MI325X rounded dense FP8, margin',D('2.61')*1000*8,21000-D('2.61')*1000*8)
    print('H20, Institute for Progress assumed dense mode, then bandwidth in GB/s',296*8,4000)
    print('H200 incorrect sparse calculation for comparison only',3958*8)
    print('A100 dense INT8, FP16', 624*8, 312*16)
    print('L4 INT8 mode alone, then limiting die areas for the two density tests',
          485/2*8, (485/2*8)/5.92, (485/2*8)/3.2)
    print('H200 SXM per GPU and 8-GPU node, GB/s',4800,8*4800)
    print('B200 SXM advertised top bandwidth minus the threshold, GB/s',8000-6500)
    print('Cloud scale if TPP = 4,992 per chip', 2403*4992, 2404*4992)
    print('Illustrative share of cloud threshold at 16 × 4,992', D(16*4992)*100 / 12000000)
    for args in [(1000,800,1200,499),(1000,800,1200,500),(21000,800,0,0),
                 (1000,800,6500,0),(2400,1500,0,0),(1600,500,0,0)]:
        print('Arithmetic only', args, 'covered, restricted',numeric_tests(*args))


def evidence():
    print('V3 training hours',2664000+119000+5000)
    print('Officer floor minus September count and year-end projection', 30-17, 30-25)
    print('NUDT DroneVehicle device-hours if both devices were reserved', 2*D('1.7'))
    print('Radar Table 4, difference in mAP@50 points', D('69.8')-D('66.6'))
    print('CGEarthEye availability if dedicated, hours', 150*24*16)
    # Differences in fractions of images correctly classified, converted to points.
    for dataset, full, fixed in [('fMoW','0.9298','0.8980'),('AID','0.9769','0.9760')]:
        print(dataset, 'fully updated minus frozen, percentage points', (D(full)-D(fixed))*100)


def losses():
    # Dated views of the two published series. See the accompanying case histories.
    def tsv(name):
        with Path(__file__).with_name(name).open(encoding='utf-8',newline='') as f:
            return list(csv.DictReader(f,delimiter='\t'))
    rows, names = tsv('casualties.tsv'), tsv('incidents.tsv')
    keys=set()
    expected=Counter()
    total=Counter()
    for r in rows:
        pair = r['category'], r['month']
        assert pair not in keys and r['report_as_of']=='2026-12-21'
        keys.add(pair)
        h, other, all_deaths, w = [int(r[k]) for k in ('hostile_deaths','non_hostile_or_pending_deaths','total_deaths','wounded_in_action')]
        assert h==int(r['army_hostile_deaths']) and h+other==all_deaths
        if h:
            expected[pair] = h
        total.update(hostile=h, other=other, deaths=all_deaths, wounded=w)
    assert total=={'hostile':11,'other':14,'deaths':25,'wounded':888}
    print('Sums of the two published series, 21 December 2026',dict(total))
    assert len(names)==len({r['dcas_name'] for r in names})==total['hostile']
    assert all(r['service']=='ARMY' and r['report_as_of']=='2026-12-21' for r in names)
    checks=Counter((r['category'],r['dcas_death_date'][:7].replace('/','-')) for r in names)
    assert checks==expected=={('Operation Epic Fury','2026-03'):7, ('Overseas Operations','2026-07'):4}
    sites=Counter(r['place'] for r in names)
    assert sites=={'PORT SHUAIBA':6,'PRINCE SULTAN AIR BASE':1,'MUWAFFAQ SALTI AIR BASE':3,'ERBIL AIR BASE':1}
    print('Deaths in the matched notices',dict(sites))
    print('To save one life on average when only one six-fatality incident can change, prevent it in',
          f"{100/sites['PORT SHUAIBA']:.1f}% of like episodes, assuming full prevention or no change.")


def conditional(baseline,group,percent_reduction):
    """Signed change in expected deaths averted and new total in one fixed scenario."""
    base,group,pct=map(D,(baseline,group,percent_reduction))
    assert 0 <= group <= base and -100 <= pct <= 100
    delta=group*pct/100
    return delta,base-delta


def lives():
    # An inverse calculation using the CSIS base scenario, no assigned effect size.
    baseline = D(3200)
    for change in [1,10,100]:
        print('Deaths averted', change, 'would require net percent reduction',
              D(change) * 100 / baseline, 'or within an illustrative exposed tenth',
              D(change) * 100 / (baseline/10))
    for size,pct in [(32,10),(320,10),(320,-10),(320,0)]:
        averted,total=conditional(baseline,size,pct)
        print('Assumed group, signed % reduction',size,pct,'deaths averted, new total',averted,total)


if __name__ == '__main__':
    applications()
    chips()
    evidence()
    losses()
    lives()

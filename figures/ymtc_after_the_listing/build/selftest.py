#!/usr/bin/env python3
"""Self-test of the rebuild: plant faults, each a number the figure prints changed in the record table draw.py reads,
and require build/reproduce.py to catch each one by its comparison with the held files.

  python3 -I -B build/selftest.py --out <new folder> [the draw options of REPRODUCE.md: --fonts <folder> | --browser <path>]
For each planted fault in PLANTS below: copy this entry into <out>/plant_<n>/, change the cells named (each old text
must occur exactly once in its table, and the number changed must be printed on the figure: it is looked up in the
held elements.tsv), run build/reproduce.py in the copy, and count the fault as caught only when reproduce.py exits 1
with its comparison reporting a difference ("DIFFERS" or a figure outside the pixel tolerance). A run in which a step
stops before the comparison (draw.py refusing or crashing) is reported as NOT CAUGHT. Then the clean entry is rebuilt
the same way and must pass. Last line: "selftest: PASS (<n> of <n> planted faults caught by comparison)" or
"selftest: FAIL (...)". It also runs build/check_claims.py --plant, which must fail. Writes only into <out>; removes
nothing.
"""
import shutil
import subprocess
import sys
from pathlib import Path

ENTRY = Path(__file__).resolve().parent.parent
PLANTS = [("Gartner's 2022 share for Yangtze Memory, 3.61, changed to 3.68 (the table and the string it rests on)", '3.61%', [('record/shares.tsv', '\t3.61\t3.61%\t', '\t3.68\t3.68%\t'), ('record/element_facts.tsv', 'text val|3.61%\t', 'text val|3.68%\t')])]


def run_reproduce(folder, out, draw_args):
    r = subprocess.run([sys.executable, "-I", "-B", str(folder / "build/reproduce.py"), "--out", str(out), *draw_args],
                       cwd=folder, capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


def main():
    args = sys.argv[1:]
    out = Path(args[args.index("--out") + 1]).resolve()
    draw_args = [a for i, a in enumerate(args) if a != "--out" and (i == 0 or args[i - 1] != "--out")]
    out.mkdir(parents=True, exist_ok=False)
    inside = out.relative_to(ENTRY).parts[0] if out.is_relative_to(ENTRY) else None

    def skip(folder, names):
        return [x for x in names if Path(folder) == ENTRY and x in (inside, "rebuilt", ".venv")]

    printed = (ENTRY / "elements.tsv").read_text(encoding="utf-8")
    caught = 0
    for n, (what, printed_as, edits) in enumerate(PLANTS, 1):
        copy = out / f"plant_{n}"
        shutil.copytree(ENTRY, copy, ignore=skip)
        applied = printed_as in printed
        for table, old, new in edits:
            p = copy / table
            text = p.read_text(encoding="utf-8")
            applied = applied and text.count(old) == 1
            p.write_text(text.replace(old, new, 1), encoding="utf-8")
        if not applied:
            print(f"plant {n} NOT APPLIED: {what} (a changed cell does not occur exactly once, or {printed_as!r} is not printed)")
            continue
        rc, log = run_reproduce(copy, out / f"plant_{n}_rebuilt", draw_args)
        last = log.strip().splitlines()[-1] if log.strip() else ""
        compared = "DIFFERS" in log or "OUTSIDE tolerance" in log
        stopped = "Traceback" in log or "draw.py exit" in log
        if rc == 1 and last.startswith("reproduce: FAIL") and compared and not stopped:
            caught += 1
            print(f"plant {n} caught by comparison: {what} ({last})")
        else:
            print(f"plant {n} NOT CAUGHT: {what} (exit {rc}; {last}{'; a step stopped before the comparison' if stopped else ''})")
    c = subprocess.run([sys.executable, "-I", "-B", str(ENTRY / "build/check_claims.py"), "--plant"], cwd=ENTRY,
                       capture_output=True, text=True)
    clog = (c.stdout + c.stderr).strip().splitlines()
    planted = [x for x in clog if x.startswith("planted: ")]
    if c.returncode == 1 and clog and clog[-1].startswith("claims: FAIL") and planted and "Traceback" not in c.stderr:
        caught += 1
        print(f"plant {len(PLANTS) + 1} caught by comparison: {planted[0][9:]} ({clog[-1]})")
    else:
        print(f"plant {len(PLANTS) + 1} NOT CAUGHT: check_claims.py --plant (exit {c.returncode})")
    rc, log = run_reproduce(ENTRY, out / "clean_rebuilt", draw_args)
    clean = rc == 0 and log.strip().splitlines()[-1] == "reproduce: PASS"
    print("clean entry: " + ("reproduce: PASS" if clean else f"FAILED (exit {rc})"))
    ok = clean and caught == len(PLANTS) + 1
    print(f"selftest: {'PASS' if ok else 'FAIL'} ({caught} of {len(PLANTS) + 1} planted faults caught by comparison)")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    main()

"""Rebuild the figure, its elements table and its numbers table from this entry's files, and compare.

  python3 -I -B build/reproduce.py --out <new folder>
Runs, in order:
  1. build/draw.py --out <out>                      -> <out>/figure.png, <out>/figure.html
  2. build/elements.py --html <out>/figure.html      -> <out>/elements.tsv
  3. build/drawn_numbers.py --elements <out>/elements.tsv  -> <out>/numbers.tsv
  4. where the entry has build/derive.py: build/derive.py --out <out>/derived.tsv (totals of record/cells.tsv),
     compared to the byte with the held record/derived.tsv
then compares with build/EXPECTED.tsv and the held files:
  elements.tsv and numbers.tsv must equal the held elements.tsv and record/numbers.tsv to the byte;
  figure.png must equal the held figure.png to the byte, or, on a machine that draws text differently, be within
  the pixel tolerance of build/pixeldiff.py (reported as "within tolerance", never as identical).
Last line: "reproduce: PASS (...)" or "reproduce: FAIL (...)". Exit 0 or 1.
"""
import argparse
import csv
import hashlib
import subprocess
import sys
from pathlib import Path

ENTRY = Path(__file__).resolve().parent.parent
B = ENTRY / "build"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def run(args):
    r = subprocess.run([sys.executable, "-I", "-B", *map(str, args)], cwd=ENTRY, capture_output=True, text=True)
    sys.stdout.write(r.stdout)
    sys.stderr.write(r.stderr)
    if r.returncode:
        print(f"reproduce: FAIL (step {args[0]} exited {r.returncode})")
        sys.exit(1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    out = Path(ap.parse_args().out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    run([B / "draw.py", "--out", out])
    run([B / "elements.py", "--html", out / "figure.html", "--out", out / "elements.tsv"])
    run([B / "drawn_numbers.py", "--elements", out / "elements.tsv", "--out", out / "numbers.tsv"])
    if (B / "derive.py").exists():
        run([B / "derive.py", "--out", out / "derived.tsv"])
    with open(B / "EXPECTED.tsv", encoding="utf-8") as f:
        expected = {r["output"]: r for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)}
    held = {"elements.tsv": ENTRY / "elements.tsv", "numbers.tsv": ENTRY / "record/numbers.tsv",
            "figure.png": ENTRY / "figure.png"}
    if (B / "derive.py").exists():
        held["derived.tsv"] = ENTRY / "record/derived.tsv"
    bad, same, near = [], 0, 0
    for name, ref in held.items():
        got = out / name
        if sha(got) == sha(ref) == expected[name]["sha256"]:
            same += 1
            print(f"{name}: identical to the byte ({sha(got)[:16]})")
        elif name == "figure.png":
            r = subprocess.run([sys.executable, "-I", "-B", str(B / "pixeldiff.py"), str(got), str(ref)],
                               capture_output=True, text=True)
            print(f"figure.png: not identical; {r.stdout.strip()}")
            if r.returncode:
                bad.append(name)
            else:
                near += 1
        else:
            bad.append(name)
            print(f"{name}: DIFFERS from the held file (got {sha(got)[:16]}, held {sha(ref)[:16]}, "
                  f"expected {expected[name]['sha256'][:16]})")
    if bad:
        print(f"reproduce: FAIL ({', '.join(bad)} differ)")
        return 1
    print(f"reproduce: PASS ({same} of {len(held)} files identical to the byte"
          + (f", {near} within the pixel tolerance" if near else "") + ")")
    return 0


if __name__ == "__main__":
    sys.exit(main())

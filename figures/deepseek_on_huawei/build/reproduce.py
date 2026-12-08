#!/usr/bin/env python3
"""Rebuild this entry's figure, elements table and computed tables from its own files, and compare.

  python3 -I -B build/reproduce.py --out <empty folder> [the draw options of REPRODUCE.md: --fonts <folder> | --browser <path>]
Runs build/draw.py into <out>, then checks:
  1. <out>/elements.tsv equals elements.tsv byte for byte;
  2. every table draw.py computes (<out>/record/*.tsv) equals the table of the same name in record/ byte for byte;
  3. <out>/figure.png against figure.png with build/pixeldiff.py (byte-identical is reported as such);
  4. build/check_claims.py passes.
Last line: "reproduce: PASS" or "reproduce: FAIL (...)". Writes only into <out>; removes nothing.
"""
import hashlib
import subprocess
import sys
from pathlib import Path

ENTRY = Path(__file__).resolve().parent.parent
BUILD = ENTRY / "build"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main():
    args = sys.argv[1:]
    out = Path(args[args.index("--out") + 1]).resolve()
    fails = []
    r = subprocess.run([sys.executable, "-I", "-B", str(BUILD / "draw.py"), *args])
    if r.returncode:
        print(f"reproduce: FAIL (draw.py exit {r.returncode})", flush=True)
        sys.exit(1)
    if (out / "elements.tsv").read_bytes() == (ENTRY / "elements.tsv").read_bytes():
        print("elements.tsv: same bytes", flush=True)
    else:
        fails.append("elements.tsv differs")
        print("elements.tsv: DIFFERS", flush=True)
    for t in sorted((out / "record").glob("*.tsv")) if (out / "record").is_dir() else []:
        ref = ENTRY / "record" / t.name
        same = ref.is_file() and ref.read_bytes() == t.read_bytes()
        print(f"record/{t.name}: " + ("same bytes" if same else "DIFFERS"), flush=True)
        if not same:
            fails.append(f"record/{t.name} differs")
    if sha(out / "figure.png") == sha(ENTRY / "figure.png"):
        print("figure.png: same bytes as the held figure", flush=True)
    else:
        p = subprocess.run([sys.executable, "-I", "-B", str(BUILD / "pixeldiff.py"), str(out / "figure.png"), str(ENTRY / "figure.png")])
        if p.returncode:
            fails.append("figure outside tolerance")
    c = subprocess.run([sys.executable, "-I", "-B", str(BUILD / "check_claims.py")])
    if c.returncode:
        fails.append("claims")
    print("reproduce: " + ("PASS" if not fails else f"FAIL ({'; '.join(fails)})"), flush=True)
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    main()

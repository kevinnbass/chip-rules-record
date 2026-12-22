#!/usr/bin/env python3
"""Make the card and the page of this folder again and compare each with this folder's file.

    python3 -IB build/redraw.py [--out NEW_FOLDER]"""
import argparse
from hashlib import sha256
import importlib
from io import BytesIO
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
FOLDER = HERE.parent


def outputs(card, tables, pictures, fonts=HERE / "fonts"):
    said = card.card(tables, pictures)
    image, record = importlib.import_module(card.ART).draw(said, fonts, pictures)
    png = BytesIO()
    image.save(png, format="PNG")
    return {"CARD.png": png.getvalue(), "card.json": (json.dumps(dict(card=said, **record), ensure_ascii=False, sort_keys=True, indent=1) + "\n").encode(), "ALT.txt": card.alt(said).encode(),
            **{n: t.encode() for n, t in card.page(tables, pictures).items()}}


def main():
    import card
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--out", type=Path)
    a = cli.parse_args()
    for line in (FOLDER / "MANIFEST.sha256").read_text().splitlines():
        digest, name = line.split("  ", 1)
        if sha256((FOLDER / name).read_bytes()).hexdigest() != digest:
            raise SystemExit("changed file: " + name)
    pictures = {p.name: p.read_bytes() for p in sorted((FOLDER / "page").glob("*"))}
    made, wrong = outputs(card, {n: (FOLDER / f"tables/{n}.tsv").read_bytes() for n in card.TABLES}, pictures), []
    for name, data in sorted(made.items()):
        same = (FOLDER / name).read_bytes() == data
        print("SAME " if same else "OTHER", name)
        wrong += [] if same else [name]
    if a.out:
        if a.out.resolve().is_relative_to(FOLDER):
            raise SystemExit("use a new folder outside this one")
        a.out.mkdir(parents=True, exist_ok=True)
        for name, data in made.items():
            (a.out / name).write_bytes(data)
    if wrong:
        raise SystemExit("redraw: DIFFERENT " + ", ".join(wrong))
    print("redraw: PASS")


if __name__ == "__main__":
    main()

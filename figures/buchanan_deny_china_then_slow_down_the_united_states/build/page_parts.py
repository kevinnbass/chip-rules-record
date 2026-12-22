"""What the cards of words and cuts share: the items of a card, its text for the blind, and the closing part of the page."""
import json

from words import need

AGAIN = """
## Check it

```sh
python3 -IB build/count.py --check
```

It looks for every quotation of the card in the tables and in the cuts and counts the numbers again, apart from the program that drew the card. The last line is `count: PASS`. It needs nothing but Python.

## Draw the card again

```sh
python3 -m pip install -r build/requirements.txt
python3 -IB build/redraw.py
```

It checks every file against `MANIFEST.sha256`, makes the card and this page again and compares them. The last line is `redraw: PASS`. It needs no other folder and no network. The card was drawn with Python 3.14.4 and pillow 12.1.1. With another version of pillow the picture may differ by a few pixels. The rules behind the card are in [REPRODUCE.md](REPRODUCE.md).
"""


def words(text, size, after, **more):
    return dict(kind="words", text=text, size=size, after=after, **more)


def step(mark, text, size, after):
    return dict(kind="step", mark=mark, text=text, size=size, after=after)


def rule(after):
    return dict(kind="rule", after=after)


def cut(pictures, name, marked, after):
    info = json.loads(pictures[name + ".json"])
    need(info["marked_words"] == marked, "another cut: " + name)
    return dict(kind="cut", file=name + ".png", marks=info["marks"], words=info["words"], marked=marked, document=info["document"], after=after)


def alt(card):
    out = []
    for i in card["items"]:
        if i["kind"] == "cut":
            out.append(f"A cut from {i['document']}, with these words marked: {' and '.join('“' + m + '”' for m in i['marked'].split(' ... '))}. The cut reads: {i['words']}")
        elif i["kind"] == "step":
            out.append(f"{i['mark']}. {i['text']}")
        elif i["kind"] == "words":
            out.append(i["text"])
    return "\n".join(out) + "\n"


def cuts_told(pictures):
    out = ""
    for n in sorted(n for n in pictures if n.endswith(".json")):
        c = json.loads(pictures[n])
        out += f"- `page/{n[:-5]}.png` is a cut from {c['document']}, {c['address']}. {c['how']} The tint marks: {' and '.join(chr(34) + m + chr(34) for m in c['marked_words'].split(' ... '))}. The hash of the page and the place of the cut are in `page/{n}`.\n"
    return out


def only(rows, **want):
    [r] = [r for r in rows if all(r[k] == v for k, v in want.items())]
    return r

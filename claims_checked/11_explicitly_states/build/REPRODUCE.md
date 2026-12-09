# Make the card again

1. The page. Fetch the Justice Department's PDF and check it:

```
curl -fL -o shao_indictment.pdf https://www.justice.gov/sites/default/files/2026-12/shao_indictment.pdf
sha256sum shao_indictment.pdf
# b37f1cbdc3ec58c767f6163ccfa9693b0eaceb7101d607b6392216b90dca8d5f
```

The document opens with a cover sheet, so printed page 7 is page 8 of the PDF. To see that page alone:

```
pdftoppm -r 600 -png -f 8 -l 8 shao_indictment.pdf page
```

The crop is the box 500,1056 to 4520,3108 (pixels, left, top, right, bottom) of that 5100 x 6600 picture: paragraph 12(a) whole. It is kept here unmarked as `page_7_paragraph_12a.png`. The yellow band on the card is added by the script; nothing else on the page is changed.

2. The card. Python 3 with Pillow 12.1.1 and numpy 2.3.5, pdftoppm (poppler 26.01.0), and the Inter fonts (SIL Open Font License, https://rsms.me/inter/):

```
python3 -I -B draw_card.py --pdf shao_indictment.pdf --fonts FONTDIR --out out
sha256sum out/card.png
# bd303330c7954c8cdcbe5aa3d6ae06c6a7e4669904b1628b8d7933fde8556b4d
```

Every string on the card is in `card_strings.tsv`. Another version of poppler, Pillow or Inter gives the same card with different bytes.

Fonts used (sha256): Inter-Bold.otf 9fc6261e817d0b1b2bf1953d8799bb1c837d11aeebbf83ae352e7b4d6de6425d; Inter-Regular.otf d4f2b9e148059a15f014cb0f0b8fea8cd11bfa447dd483bedf1b0adc0e2ba799; Inter-SemiBold.otf 0a4d30778fa2dc239368d90fd854b88b27e7ede737450da72686a90eca66f02c

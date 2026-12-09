# Fonts

The cards use four files of the Inter typeface and no other font. Inter is licensed under the SIL Open Font License 1.1 (the Debian and Ubuntu package `fonts-inter` installs them in `/usr/share/fonts/opentype/inter` and gives the licence in its `copyright` file). They are not copied here; install the package, or download Inter and give its folder to `--fonts`. `draw_cards.py` checks each file's sha256 and stops if one differs:

| File | sha256 |
|---|---|
| `Inter-Regular.otf` | `d4f2b9e148059a15f014cb0f0b8fea8cd11bfa447dd483bedf1b0adc0e2ba799` |
| `Inter-SemiBold.otf` | `0a4d30778fa2dc239368d90fd854b88b27e7ede737450da72686a90eca66f02c` |
| `Inter-Bold.otf` | `9fc6261e817d0b1b2bf1953d8799bb1c837d11aeebbf83ae352e7b4d6de6425d` |
| `Inter-ExtraBold.otf` | `db2643a54b9c2492e99cd70f73702906d1677aedde969f63bffd4cbc3789ad6d` |

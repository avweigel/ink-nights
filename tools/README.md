# How the pictures are made

Every picture is drawn by a script, no image files to start from. Run them from inside this folder:

```
pip install numpy scipy shapely pillow playwright && playwright install chromium
python3 art.py      # nights 1 to 7 (its night 5 is an old version)
python3 hamsa2.py   # night 5, run after art.py
python3 b1.py       # nights 8 to 14
python3 b2.py       # nights 15 to 21
python3 b3.py       # nights 22 to 31
python3 bits3.py    # all 224 story pictures, one sheet (uses bits.py and bits2.py)
```

They write straight into `../art`. Afterward, shrink the `b` and `c` pictures to 360 px into `../t`, and raise `VERSION` in `../sw.js`.

`lib2.py` holds the shared brushes: hair, ribbon, moon, sky, grass.

A new story needs a picture function at the end of `bits3.py` and a line in `BITS` in `../data.js`. The first number in that line is the picture's position on the sheet. If the sheet grows past 28 rows, change the 27 in `spr` in `../app.js`, and save the sheet under a new file name.

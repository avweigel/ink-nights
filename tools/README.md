# How the pictures are made

Every picture is drawn by a script, no image files to start from. Run them from inside this folder:

```
pip install numpy scipy shapely pillow opencv-python playwright && playwright install chromium
python3 art.py      # nights 1 to 7 (its night 5 is an old version)
python3 hamsa2.py   # night 5, run after art.py
python3 b1.py       # nights 8 to 14
python3 b2.py       # nights 15 to 21
python3 b3.py       # nights 22 to 31
python3 bits3.py    # all 224 story pictures, one sheet (uses bits.py and bits2.py)
python3 plates.py    # the old plates, p1 to p21
python3 cabinet.py   # nights 32 to 37
python3 geometry.py  # nights 38 to 43
python3 redraw.py    # nights 2, 4, 13, 17, 18 and 20 in the looser hand cut style (run after art, b1, b2 and b3)
python3 redraw2.py   # nights 1, 11, 12, 14, 26, 27 and 28 in the same style
python3 bits4.py     # second story sheet, 86 pictures (run last, it crops the others)
python3 tarot.py     # nights 44 to 49, the tarot cards
python3 bits5.py     # third story sheet, tarot close-ups
python3 flame.py     # nights 50 to 55, the brush pen chapter
python3 scenes.py    # nights 8, 29 and 50 as one whole drawing each (run after flame.py)
python3 cut.py       # nights 4, 17, 26, 44, 45, 47, traced from the engravings in old/ (public domain)
python3 border.py    # night 56, the border page (step 2 keeps the middle empty)
python3 bits6.py     # fourth story sheet, close-ups of 50 to 56
```

They write straight into `../art`. Afterward, shrink the `b`, `c` and `p` pictures to 360 px into `../t`, and raise `VERSION` in `../sw.js`.

`lib2.py` holds the shared brushes: hair, ribbon, moon, sky, grass.

`meadow.py` holds the hand cut style: plants that turn white where they cross the dark, wobbly block edges, knife marks for fur. The step 2 outline comes from the same drawing.

`pen.py` holds the plate style: fine pen, dots, figure letters. Geometry stories have no picture file, `../geo.js` draws them.

A new story needs a picture function at the end of `bits3.py` and a line in `BITS` in `../data.js`. The first number in that line is the picture's position on the sheet. If the sheet grows past 28 rows, change the 27 in `spr` in `../app.js`, and save the sheet under a new file name.

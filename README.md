# 31 nights of ink

**Open the app: https://ink-nights.vercel.app**

A drawing challenge that lives on your phone. 31 prompts in a witchy, Norse, linocut style, for getting back into ink drawing before buying a lino kit, plus 25 extra nights of old science, alchemy, sacred geometry, tarot and folk style brush drawing. Nothing is dated, so skip as many nights as you like.

![A print, an old plate, Metatron’s cube, the wall and the story cards](docs/screens.webp)

## Put it on your phone

Open the link in Safari, tap Share, then Add to Home Screen. Open it once online so the pictures save. After that it works offline.

## What's in it

- **Tonight:** one print in three steps (shapes, outline, finished print), with a grid, a mirror flip, a short version, stories to borrow and ideas to work in
- **One drawing a night:** every prompt is one whole picture, with ideas for flowing lines, solid black, and what goes over the edge
- **Geometry that fits:** where sacred geometry belongs in a drawing, the figure and how to use it. Everywhere else it stays in the stories.
- **Lino cut:** fourteen nights are traced from engravings from 1800 to 1895, and thirteen of them also come as a rougher lino cut
- **Old plate:** eleven nights also come as a scientific plate in fine line and dots, after old botany and anatomy books
- **Start drawing:** full screen with zoom, an idea button and a candle timer from 1 minute to 2 hours
- **Prints:** a wall that fills up as you draw, with room for photos of your own pages
- **Stories:** 429 bits of myth, folklore, nature, science history, alchemy, zodiac, tarot and geometry, each with its own picture
- **Carve:** a small lino block to cut with a finger, with symmetry and geometry guides, then print
- **More:** ink colors, backup, and riddles for nine hidden things. Don't read `app.js` if you want to find them yourself.

## The nights

| Chapter | Nights |
| --- | --- |
| Line | 1 Crescent moon; 2 Fern frond; 3 Dagger; 4 Mushrooms; 5 Hamsa; 6 Key with thorns; 7 Moth, wings open |
| Texture | 8 Patterned hills; 9 Single feather; 10 Raven head; 11 Gnarled branch; 12 Snake; 13 Sleeping fox; 14 Beetle |
| Black and white | 15 Night window; 16 One leaf, twice; 17 Raven and moon; 18 Moonlit forest; 19 Candle and smoke; 20 Poison garden; 21 Skull and flowers |
| Norse and knotwork | 22 Two strand twist; 23 Ring chain; 24 Ribbon beast; 25 Your initials in runes; 26 Two ravens; 27 World tree; 28 Wolf in a frame |
| Make a print design | 29 The big shapes; 30 Add the lines; 31 Final, mirrored |
| Extra: The cabinet | 32 Nerve cell; 33 Glass sea creature; 34 Zodiac wheel; 35 Alchemist's flask; 36 Sun and moon; 37 The great comet |
| Extra: Sacred geometry | 38 Flower moon; 39 Metatron's cube; 40 The pore; 41 Ammonite; 42 Eye between circles; 43 Five solids |
| Extra: Tarot | 44 The Moon; 45 The Hermit; 46 Death; 47 The Star; 48 The Magician; 49 The Tower |
| Extra: Flame and root | 50 Flame wreath; 51 Flower with roots; 52 Three hares; 53 Two foxes; 54 Curled swan; 55 Moth and candle; 56 The border page |

Old plates: nights 1, 2, 4, 5, 7, 9, 12, 14, 16, 20 and 21.

## Saving

Everything is saved on the phone first. Signing in with Google under More also keeps a copy in Supabase: drawings done, photos, the carved block, kept stories and settings. See [supabase](supabase/README.md).

## What's where

Plain HTML, CSS and JavaScript, no build step. Vercel puts every push to `main` online by itself.

- `index.html`, `app.css`, `app.js`: the app
- `geo.js`: the geometry figures, and the nights they belong to
- `data.js`: prompts, captions, stories with sources, ideas
- `sync.js`: sign-in and backup
- `sw.js`: offline copy. Raise `VERSION` when a picture or font changes.
- `art/`: step pictures (`1a` shapes, `1b` outline, `1c` print, `1p` plate) and the four story picture sheets
- `t/`: small versions for the wall
- `supabase/`: database setup
- `tools/`: the scripts that draw every picture
- `fonts/`, `vendor/`: Almendra, Alegreya Sans and IM Fell (used in the plates), and the Supabase library, with their licenses

## About the stories

Stories with a link were checked against that page. Old texts are named without a link. The rest are general knowledge and weren't looked up one by one.

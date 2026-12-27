# 31 nights of ink

A drawing challenge that lives on the phone: 31 prompts, three step pictures each, stories to borrow, and a block to carve.

Plain HTML, CSS and JavaScript. No build step, no login. Vercel serves the folder as it is.

- `index.html`, `app.css`, `app.js`: the app
- `data.js`: prompts, captions, stories, sources
- `art/`: step pictures (`1a` shapes, `1b` outline, `1c` print) and the story picture sheet (`bits2.webp`)
- `t/`: small versions for the wall
- `sw.js`: offline copy. Raise `VERSION` when a picture or font changes.

Everything is stored on the phone first. Signing in under More adds a backup in Supabase (`sync.js`): table `ink_items`, function `ink_sync` and the private bucket `ink-pages` in the data-hub project. The key in `sync.js` is the public one.

There are nine hidden things. Don't read `app.js` if you want to find them yourself.

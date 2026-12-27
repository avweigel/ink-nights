# 31 nights of ink

A small web app with 31 ink drawing prompts: witchy, nature, tattoo and Norse. Each has three steps to copy and a few stories to borrow.

- No build step. `index.html` is the whole app, and `art/` holds the pictures.
- Progress is kept in the browser on each device. There is no login or database.
- Works offline after the first visit. When you change a picture, raise `VERSION` in `sw.js`.

To deploy on Vercel, import the repo and choose "Other" as the framework.

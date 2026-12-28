# Backup

Lives in the Supabase project **data-hub**, next to LiftKit and Skafferi. It has its own table and photo folder and doesn't touch theirs.

- `setup.sql`: the exact setup, applied December 27, 2026 as migration `ink_nights_backup`, then widened on December 28 to allow night numbers up to 99 (`ink_nights_extra_chapter`, `ink_nights_more_nights`)
- Sign-in is Google. The app's address has to be in Authentication, URL Configuration, Redirect URLs: `https://ink-nights.vercel.app/**`
- Each account can only reach its own rows and photos
- The key in `sync.js` is the publishable one, made to be public

# Ad pages

One landing page per final expense ad, served at `startafamilylegacy.com/<page>`. Each page looks like its ad and tells the same story. All of them share one quiz, and every lead goes to the Back Office marked with the ad it came from.

**This repository is public.** Never put lead details, passwords, private notes or prices that aren't public in it.

## Change a page

1. Edit that page's file in `ads/`. For example, `ads/255-check.json` is startafamilylegacy.com/255-check.
2. Run `python3 tools/build.py`. It writes the `.html` files. Never edit those by hand.
3. Open a pull request. Vercel adds a preview link to it. Previews never save a lead, so you can fill out the form.
4. The page goes live after the pull request is approved and merged.

| To change | Edit |
|---|---|
| One page's words, colors or questions | `ads/<page>.json` |
| Words every page shares | `ads/_shared.json` |
| The quiz, the form or the layout | `tools/page.template.html` (this changes every page) |
| Pictures | `assets/ads/<tag>.webp`, `-sm`, `-after`, `-after-sm` and `-og.jpg` |

Picture sizes: `<tag>.webp` 1400x1045, `-sm` 800x597, `-after` 1200x896, `-after-sm` 800x597, `-og.jpg` 1200x630. Keep faces in the upper half, because phones crop the bottom.

## Leave these alone

- **`tag`, `name` and `path`.** The Back Office matches leads and results to an ad by its tag, and the ads link to the path.
- **The quiz step names and their order:** guess, reveal, who, funeral, set_aside, bill, age, name, contact. The Back Office reports on them.
- **`assets/ads/track.js` and the `hyros-ignore` class on every form field.** Without that class, Hyros reads what people type before they agree to anything. Give it to any new field too.
- **The consent wording** next to the checkbox, and "Ad for life insurance" at the top.

## Visitors from YouTube

The Shorts show `startafamilylegacy.com/yt/<page>`. The main site sends that to `/<page>?ad=yt-<page>`, and the Back Office counts those visits and leads as `yt-<page>` instead of the page's Meta ad. The page ignores any other `ad` value.

## Rules for the words

- Say it is life insurance. Don't suggest it is a government benefit, and don't use government seals.
- The bill uses national medians from the National Funeral Directors Association, 2023: $8,300 with a viewing and burial, $6,280 with cremation, before the cemetery.
- Anywhere that says a plan has no health questions, also say it often won't pay the full amount in the first two years.
- Don't promise approval, a price or full coverage. No made-up reviews, countdowns or "spots left".
- When a page is about a parent, the parent has to know and agree.
- Keep the "Cartoon, not a real customer" label on the pictures.
- Every fact needs a source in the page's `sources`.

## Add a page

Copy a file in `ads/`, give it a new `path`, `tag`, `name` and `order`, add its five pictures and build. The main site also has to send the new address here, so ask for that in the pull request.

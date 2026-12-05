---
name: pocket-zine-build
description: Use to draw, lay out, check, print or publish a pocket zine once its story is agreed (see pocket-zine-story). Covers the exact sheet format, drawing style, the render-and-check script, and updating the pocket-zines site.
---

# pocket zine: building, checking, publishing

start only after the 8-page beat sheet is agreed with jerry (pocket-zine-story). keep the agreed text exactly as written.

## where things live

- `sources/<name>.dc.html` holds every sheet's source. **start a new zine by copying an existing source** (`little-packet.dc.html` and `genie-in-the-light-switch.dc.html` are the cleanest) and replacing the content. every format value below is already right in them.
- `pdfs/<name>.pdf` holds the print files, `covers/<name>.png` the site covers, `index.html` is the site.
- the sheets also show on **one Design canvas, "pocket zines"**: https://claude.ai/artifact/Y47d5Q9ptmnnJbERjy5igk. one row per shelf, titled with the shelf name, zines in shelf order (`Main.dc.html` is the first zine on the site). **the canvas is a viewer, never the master copy.** `sources/` is. rebuild the whole canvas from `sources/` and `index.html` every time anything ships:
  - `python3 .claude/skills/pocket-zine-build/scripts/build_canvas.py OUT_DIR`, then `publish_files` (mode patch) every file in `OUT_DIR/project/` to the canvas, and remove any `project/*.dc.html` on the canvas that the script didn't write.
  - before rebuilding, compare each artboard on the canvas with its source (`list_files` sha256 vs `sha256sum sources/*`). if one differs and isn't an older copy, jerry edited it in Design: copy that edit into `sources/` first, or ask.
  - a zine under review isn't on the site yet, so it isn't on the canvas: review it from the pdf and `pages.png`.
  - the old per-collection canvases and the "devcon hopewell mini-zines" canvas are retired and out of date. never update them. (the devcon one still holds the only copies of two unshelved sheets: tiny habits and rapunzel.)
- `.claude/skills/pocket-zine-build/scripts/zine.py` renders and checks a sheet. its fonts are bundled.

## the sheet format

- one sheet: 1056×816 px (11×8.5 in at 96 dpi) as a 4×2 css grid of 264×408 panels. the root style includes `text-wrap: pretty`.
- panel order in the file: the top row is pages **5, 4, 3, 2** from left to right, each with `transform: rotate(180deg)` (it prints upside down on purpose). the bottom row is pages **6, 7, 8 (back), cover**.
- panel padding (top right bottom left). the outer paper edges get 30px so a default print clears the printer margin and the folds land on the paper's own halves. fold-side edges get 24px.
  - top row: `22 30 30 24`, `22 24 30 24`, `22 24 30 24`, `22 24 30 30`
  - bottom row: `22 24 30 30`, `22 24 30 24`, `22 24 30 24`, cover `26 30 30 24`
- no panel borders. the only printed guide is the cut line: a dashed rule at y=407 from x=264 to x=792, with a tiny "cut along the dashes" label. both are driven by the `showGuides` tweak.
- type:
  - headings: `Gochi Hand` 28px, line-height 1, `text-wrap: balance`
  - body: `Patrick Hand` 15px, line-height about 1.22
  - punch lines: Gochi Hand about 20px
  - page numbers: `— N —`, 13px, `#555`, pushed down with `margin: auto 0 0`
  - cover title: Gochi Hand 52 to 56px, in caps
- drawings: `<svg style="flex-shrink: 0; max-width: 100%" width="224" height="~100" role="img" aria-label="…">`, about 224 wide and 80 to 110 tall.
- back-page callout box: 2px solid ink border, 6px radius, filled with `{{accentSoft}}` (the accent at 20%).
- the `data-props` script block declares `accent` (default = the zine's color) and `showGuides`.

## drawing style

- hand-inked look: every drawing's shapes sit inside `<g filter="url(#ink)">`, using the wobble filter defined once per sheet. stroke `#1b1b1b`, width about 3 (finer details 1.5 to 2.4), round caps and joins, white or accent-tint fills.
- one accent color per zine, used as fills at partial opacity (0.25 to 0.6). colors in use:

  | zine | accent |
  |---|---|
  | genie | gold `#f2a93b` |
  | golem | clay `#d98b5f` |
  | mirror | blue `#5aa9e6` |
  | library | purple `#b48ce0` |
  | frankenstein | green `#8fcf6a` |
  | packet | blue `#5aa9e6` |
  | from the very beginning | pink `#e88a9f` |
  | tuesday ghost | tan `#c98c5a` |
  | wild bugs | gold `#f2a93b` |
  | wild errors | coral `#e4572e` |
  | twelfth cronling | dusty rose `#d78e8d` |
  | millpond | sea-glass teal `#57b6b6` |
  | lantern road | lantern amber `#c99b65` |
  | old uptime | moss `#92b074` |

  pick something distinct for a new zine, but a shared color within a collection is fine.
- **every drawing must read without its caption.** draw whole, recognizable things. a lone cat paw read as a three-eyed face; a whole cat on its back legs pawing the switch read instantly.
- **a recurring character looks the same on every page.** design it once and reuse it (a helper function is fine).
- **don't hide the subject.** the genie floats beside its switch on an angled smoke trail, because rising straight out of it covered the switch.
- keep drawings simple: the page is pocket-sized when printed.
- text inside drawings uses the same fonts, 11 to 17px, `stroke="none"`.

## render and check

```
pip install playwright pillow --break-system-packages   # if missing; chromium must be available
python3 .claude/skills/pocket-zine-build/scripts/zine.py check  sources/<name>.dc.html            # must print PASS
python3 .claude/skills/pocket-zine-build/scripts/zine.py pages  sources/<name>.dc.html pages.png   # all 8 pages upright, in reading order
python3 .claude/skills/pocket-zine-build/scripts/zine.py pdf    sources/<name>.dc.html pdfs/<name>.pdf
python3 .claude/skills/pocket-zine-build/scripts/zine.py cover  sources/<name>.dc.html covers/<name>.png
```

`check` tests three things:
- **fit:** no panel's content overflows its box. fix by trimming words or reducing a drawing's height, never by shrinking body type.
- **widows:** no paragraph or heading ends on a lone word. reword, or keep the last two words together with `<span style="white-space: nowrap">`.
- **folds:** simulates a default "fit to printable area" print on US letter (about 94%, centered) and confirms no ink lands on any fold line. US letter only; A4 is not supported yet.

then **look at `pages.png` yourself**: clipped text, collisions, drawings that don't read, anything off-model. a script pass is not a review.

## spirits of the hollow: two-sided sheets

the hollow's zines print on both sides: the story sheet on the front, a map of the hollow on the back (flip on the short edge). the maps live in `sources/hollow-map/map-N.html` (nos. 1–3 share the "what's there" map, no. 4 has her finished "who's there" map; only the "you are here" circle changes). the back cover of each hollow sheet has a small turned-up corner showing a sliver of the map: the hint to turn it over.

- build the pdfs with `python3 .claude/skills/pocket-zine-build/scripts/hollow_pdfs.py`: it writes `pdfs/<name>.pdf` (2 pages each) and `pdfs/spirits-of-the-hollow.pdf` (all four). don't use plain `zine.py pdf` for these four, or the map is lost.
- they are not on the main shelves and not in `pocket-zines-all.pdf` (that packet is single-sided). they live on their own page, `hollow/index.html`, reached by the tiny painted door at the end of the last shelf and the footer link. a new hollow zine gets a card there, not in `index.html`.
- the reading room includes them: `scripts/build-backroom.py` reads `hollow/index.html` as one more shelf. each hollow reader gets the map as one more page after p8 (from `sources/hollow-map/map-N.html`, N = the zine's number), pannable and opening on its "you are here"; the shelf links to the reading guide, `hollow/guide.html`.

## review, then publish

1. send jerry the pdf (and `pages.png`) for review. iterate. **publish nothing until he says the review is done.**
2. put the final sheet in `sources/`.
3. `pdf` and `cover` into `pdfs/` and `covers/`.
4. rebuild the all-in-one packet in `pdfs/` (every zine's pdf appended, in shelf order). it is always `pdfs/pocket-zines-all.pdf`. the site never states how many zines there are (no count in the lede, meta description or button), so a new zine never means renaming anything.
5. in `index.html`, add a card to the right shelf, copying its neighbors' markup: cover image, series line (`<collection> · no. N`), title, a one-sentence blurb that sets up the story without spoiling it, and a download button. a new collection gets a new shelf section. add the source to the footer's "after …" credits.
6. rebuild the unlisted reading room in `backroom/` (a phone-friendly web view of every zine on the site, built from `index.html` and `sources/`): every `zine.py` command does this on its own, so after editing `index.html` just run `zine.py backroom`. never link to it from the public site.
7. serve locally (`python3 -m http.server`) and check that every link and image returns 200 and there's no horizontal scroll at 390px wide.
8. commit and push to `main`. GitHub Pages redeploys on its own. confirm on the live site.
9. rebuild the "pocket zines" canvas from `sources/` (see where things live).

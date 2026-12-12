# AI guide: finishing the Dismal Studio comics

This file is for ChatGPT (or any other AI) making art for the comics in this repo. Read it all before you make a picture. Every episode still to be drawn has a finished script and a prompt pack in `studio/`. Your job is the pictures. Claude places the words and publishes the episode afterwards.

## What this repo is

Dismal Studio is a wordless-comic reader at https://woeman.github.io/dismal-studio/. Each live episode is a folder in `comics/<slug>/` with a `comic.json` (the script: panels, shapes, captions and speech) and its panel images. The words are drawn by the reader on top of the art, which is why every picture must have **no text in it** and must leave the calm empty area the prompt asks for.

Full public-domain source texts are in `texts/` (see `texts/README.md` for where each came from). Every caption and speech balloon in the scripts is quoted from those texts.

## The one rule about saving

Every picture has exactly one place to go:

| What | Where | File name |
|---|---|---|
| Panel art | `source-art/<slug>/` | the panel's `file` name from the prompt pack, e.g. `dante14-p03.png` |
| New reference sheet | `source-art/refs/` | the name in the sheet's heading, e.g. `pylos-ref-nestor.png` |

1. Work on a branch called `chatgpt/<slug>` made from `main`. One branch per episode.
2. Save only PNG files, and only in the folders above.
3. When the episode's panels are all there, open one pull request into `main` titled `Art: <episode title> (<slug>)`. Say in its description which panels you redrew or left out. **Do not merge it.** Will or Claude checks and merges.
4. If you can't push to GitHub, zip the PNGs as `<slug>.zip` and save the zip in Google Drive under **Dismal Comics › <series> › <slug>** (series is Inferno, The Odyssey, The War of the Worlds or The Call of Cthulhu). Will moves it across.

**Never edit** `comic.json`, anything in `comics/`, `assets/`, `index.html`, `app.js`, `sw.js`, `manifest.webmanifest`, `texts/` or the scripts in `studio/`. If a script looks wrong, say so in the pull request instead of changing it.

## Image sizes

| Shape in the prompt | Make it at |
|---|---|
| Landscape 16:9 (Inferno) | 1536x1024, keeping the important things away from the top and bottom edges so it can be cropped to 16:9 |
| Landscape 4:3 (Inferno) | 1536x1024, same cropping room at the sides |
| Landscape 3:2 | 1536x1024 |
| Square 1:1 | 1024x1024 |
| Portrait 2:3 | 1024x1536 |

Bigger is fine if the shape is the same. Claude converts to the reader's webp sizes later.

## How to work through an episode

1. Open the episode's prompt pack (the "Start with" column below). The top of the pack repeats where to save.
2. Start a fresh chat with **Prompt 0**, the house style, and wait until you've replied "Ready".
3. Make the reference sheets the pack lists as new, before any panel, and save them in `source-art/refs/`.
4. Attach the reference sheets each box names, then make the panels in that box one at a time.
5. Start a new chat for each new group of panels (sevens for The Odyssey, War of the Worlds and Cthulhu; fours for Inferno), pasting Prompt 0 again, because long chats drift.
6. Check each picture against its prompt: right characters, right shape, no text, the empty area really empty.

## Style by series

- **Inferno** (12 panels a canto): fine wood engraving like Gustave Doré's Inferno plates, black ink on warm paper lit only by ember orange and red, or a cold grey-blue glow in the ice of Cantos XXXII to XXXIV. Dante is lean and hollow-cheeked in a dark red-brown gown and close red hood; Virgil is older, with a short grey beard and a dark grey cloak draped like a toga. Attach `comics/dante-thorns/panels/p04-1600.webp` and `comics/dante-blood/panels/p09-1600.webp` as the look of the two poets. No nudity, gore or text.
- **The Odyssey** (28 panels an episode): ancient Greek red-figure vase painting, terracotta figures on a black ground, side-on, nothing glowing, visions in thin cream outline.
- **The War of the Worlds** (28 panels): fine Victorian book engraving, 1890s Surrey and London. Each prompt says DAY or DARK for the light.
- **The Call of Cthulhu** (28 panels): fine monochrome sepia engraving, 1920s.

The full rules are in each pack's Prompt 0. Follow the pack when it and this list differ.

## Reference sheets from earlier episodes

The Odyssey, War of the Worlds and Cthulhu packs reuse reference sheets made for earlier episodes (R1 Odysseus, R1 the narrator, R1 Thurston and so on). Those PNGs are on Will's Mac, not in the repo yet. **Will: upload them once to `source-art/refs/` with the file names the packs give**, so every later chat can attach them. Until then, a pack's "Reference sheets you already have" list says which ones to attach by hand.

## Episodes still to draw (in this order)

Inferno first, because each canto is only 12 panels and it finishes the series. Then The Odyssey in book order, The War of the Worlds in book order (episodes 0a and 0b come before the live "The Storm"), and the last chapter of Cthulhu. 45 episodes, 892 panels.

| # | Folder | Episode | Panels | Files to make | Start with |
|---|---|---|---|---|---|
| 1 | `studio/dante-dark-wood/` | Inferno, Canto I: The Dark Wood | 12 | `dante1-p01.png` to `dante1-p12.png` | `prompts.md` |
| 2 | `studio/dante-beatrice/` | Inferno, Canto II: The Lady from Heaven | 12 | `dante2-p01.png` to `dante2-p12.png` | `prompts.md` |
| 3 | `studio/dante-burning-sand/` | Inferno, Canto XIV: The Burning Sand | 12 | `dante14-p01.png` to `dante14-p12.png` | `prompts.md` |
| 4 | `studio/dante-brunetto/` | Inferno, Canto XV: The Old Teacher | 12 | `dante15-p01.png` to `dante15-p12.png` | `prompts.md` |
| 5 | `studio/dante-three-florentines/` | Inferno, Canto XVI: The Three Florentines | 12 | `dante16-p01.png` to `dante16-p12.png` | `prompts.md` |
| 6 | `studio/dante-geryon/` | Inferno, Canto XVII: Geryon | 12 | `dante17-p01.png` to `dante17-p12.png` | `prompts.md` |
| 7 | `studio/dante-malebolge/` | Inferno, Canto XVIII: Malebolge | 12 | `dante18-p01.png` to `dante18-p12.png` | `prompts.md` |
| 8 | `studio/dante-simoniacs/` | Inferno, Canto XIX: Feet of Fire | 12 | `dante19-p01.png` to `dante19-p12.png` | `prompts.md` |
| 9 | `studio/dante-diviners/` | Inferno, Canto XX: The Backward Walkers | 12 | `dante20-p01.png` to `dante20-p12.png` | `prompts.md` |
| 10 | `studio/dante-malebranche/` | Inferno, Canto XXI: The Boiling Pitch | 12 | `dante21-p01.png` to `dante21-p12.png` | `prompts.md` |
| 11 | `studio/dante-barrators/` | Inferno, Canto XXII: The Trickster in the Pitch | 12 | `dante22-p01.png` to `dante22-p12.png` | `prompts.md` |
| 12 | `studio/dante-hypocrites/` | Inferno, Canto XXIII: The Cloaks of Lead | 12 | `dante23-p01.png` to `dante23-p12.png` | `prompts.md` |
| 13 | `studio/dante-thieves/` | Inferno, Canto XXIV: The Pit of Serpents | 12 | `dante24-p01.png` to `dante24-p12.png` | `prompts.md` |
| 14 | `studio/dante-serpents/` | Inferno, Canto XXV: The Changing of Shapes | 12 | `dante25-p01.png` to `dante25-p12.png` | `prompts.md` |
| 15 | `studio/dante-ulysses/` | Inferno, Canto XXVI: The Last Voyage of Ulysses | 12 | `dante26-p01.png` to `dante26-p12.png` | `prompts.md` |
| 16 | `studio/dante-guido/` | Inferno, Canto XXVII: The Fox's Counsel | 12 | `dante27-p01.png` to `dante27-p12.png` | `prompts.md` |
| 17 | `studio/dante-discord/` | Inferno, Canto XXVIII: The Sowers of Discord | 12 | `dante28-p01.png` to `dante28-p12.png` | `prompts.md` |
| 18 | `studio/dante-falsifiers/` | Inferno, Canto XXIX: The Alchemists | 12 | `dante29-p01.png` to `dante29-p12.png` | `prompts.md` |
| 19 | `studio/dante-master-adam/` | Inferno, Canto XXX: The Counterfeiter's Thirst | 12 | `dante30-p01.png` to `dante30-p12.png` | `prompts.md` |
| 20 | `studio/dante-giants/` | Inferno, Canto XXXI: The Ring of Giants | 12 | `dante31-p01.png` to `dante31-p12.png` | `prompts.md` |
| 21 | `studio/dante-ice/` | Inferno, Canto XXXII: The Frozen Lake | 12 | `dante32-p01.png` to `dante32-p12.png` | `prompts.md` |
| 22 | `studio/dante-ugolino/` | Inferno, Canto XXXIII: The Tower of Hunger | 12 | `dante33-p01.png` to `dante33-p12.png` | `prompts.md` |
| 23 | `studio/dante-lucifer/` | Inferno, Canto XXXIV: The Emperor of the Ice | 12 | `dante34-p01.png` to `dante34-p12.png` | `prompts.md` |
| 24 | `studio/odyssey-lotus/` | The Odyssey, Book IX: The Lotus-Eaters | 28 | `lotus-p01.png` to `lotus-p28.png` | `prompts-in-sevens.md` |
| 25 | `studio/odyssey-telemachus/` | The Odyssey, Books I and II: Telemachus | 28 | `tele-p01.png` to `tele-p28.png` | `prompts-in-sevens.md` |
| 26 | `studio/odyssey-pylos/` | The Odyssey, Books III and IV: Nestor and Menelaus | 28 | `pylos-p01.png` to `pylos-p28.png` | `prompts-in-sevens.md` |
| 27 | `studio/odyssey-calypso/` | The Odyssey, Book V: Calypso | 28 | `calypso-p01.png` to `calypso-p28.png` | `prompts-in-sevens.md` |
| 28 | `studio/odyssey-nausicaa/` | The Odyssey, Books VI to VIII: Nausicaa | 28 | `nausicaa-p01.png` to `nausicaa-p28.png` | `prompts-in-sevens.md` |
| 29 | `studio/odyssey-beggar/` | The Odyssey, Books XIII to XVI: The Beggar | 28 | `beggar-p01.png` to `beggar-p28.png` | `prompts-in-sevens.md` |
| 30 | `studio/odyssey-stranger/` | The Odyssey, Books XVII to XX: The Stranger | 28 | `stranger-p01.png` to `stranger-p28.png` | `prompts-in-sevens.md` |
| 31 | `studio/odyssey-bow/` | The Odyssey, Books XXI and XXII: The Bow | 28 | `bow-p01.png` to `bow-p28.png` | `prompts-in-sevens.md` |
| 32 | `studio/odyssey-olive/` | The Odyssey, Books XXIII and XXIV: The Olive Tree | 28 | `olive-p01.png` to `olive-p28.png` | `prompts-in-sevens.md` |
| 33 | `studio/wotw-falling-star/` | The War of the Worlds, Book One, Chapters I to IV: The Falling Star | 28 | `wotw0a-p01.png` to `wotw0a-p28.png` | `wotw0a-setup-and-sheets.md` then `wotw0a-prompts-groups.md` |
| 34 | `studio/wotw-heat-ray/` | The War of the Worlds, Book One, Chapters V to IX: The Heat-Ray | 28 | `wotw0b-p01.png` to `wotw0b-p28.png` | `wotw0b-setup-and-sheets.md` then `wotw0b-prompts-groups.md` |
| 35 | `studio/wotw-shepperton/` | The War of the Worlds, Book One, Chapters XII and XIII: Against the Lightning | 28 | `wotw2-p01.png` to `wotw2-p28.png` | `wotw2-setup-and-sheets.md` then `wotw2-prompts-groups.md` |
| 36 | `studio/wotw-black-smoke/` | The War of the Worlds, Book One, Chapters XIII and XV: The Black Smoke | 28 | `wotw3-p01.png` to `wotw3-p28.png` | `wotw3-setup-and-sheets.md` then `wotw3-prompts-groups.md` |
| 37 | `studio/wotw-london/` | The War of the Worlds, Book One, Chapter XIV: In London | 28 | `wotw4-p01.png` to `wotw4-p28.png` | `wotw4-setup-and-sheets.md` then `wotw4-prompts-groups.md` |
| 38 | `studio/wotw-exodus/` | The War of the Worlds, Book One, Chapter XVI: The Exodus from London | 28 | `wotw5-p01.png` to `wotw5-p28.png` | `wotw5-setup-and-sheets.md` then `wotw5-prompts-groups.md` |
| 39 | `studio/wotw-thunder-child/` | The War of the Worlds, Book One, Chapter XVII: The Thunder Child | 28 | `wotw6-p01.png` to `wotw6-p28.png` | `wotw6-setup-and-sheets.md` then `wotw6-prompts-groups.md` |
| 40 | `studio/wotw-under-foot/` | The War of the Worlds, Book Two, Chapters I and II: Under Foot | 28 | `wotw7-p01.png` to `wotw7-p28.png` | `wotw7-setup-and-sheets.md` then `wotw7-prompts-groups.md` |
| 41 | `studio/wotw-curate/` | The War of the Worlds, Book Two, Chapters III to V: The Death of the Curate | 28 | `wotw8-p01.png` to `wotw8-p28.png` | `wotw8-setup-and-sheets.md` then `wotw8-prompts-groups.md` |
| 42 | `studio/wotw-putney-hill/` | The War of the Worlds, Book Two, Chapters VI and VII: The Man on Putney Hill | 28 | `wotw9-p01.png` to `wotw9-p28.png` | `wotw9-setup-and-sheets.md` then `wotw9-prompts-groups.md` |
| 43 | `studio/wotw-dead-london/` | The War of the Worlds, Book Two, Chapter VIII: Dead London | 28 | `wotw10-p01.png` to `wotw10-p28.png` | `wotw10-setup-and-sheets.md` then `wotw10-prompts-groups.md` |
| 44 | `studio/wotw-wreckage/` | The War of the Worlds, Book Two, Chapter IX and the Epilogue: Wreckage | 28 | `wotw11-p01.png` to `wotw11-p28.png` | `wotw11-setup-and-sheets.md` then `wotw11-prompts-groups.md` |
| 45 | `studio/cthulhu-sea/` | The Call of Cthulhu, Chapter III: The Madness from the Sea | 28 | `cthulhu3-p01.png` to `cthulhu3-p28.png` | `cthulhu3-setup-and-sheets.md` then `cthulhu3-prompts-groups.md` |

Already live and complete: The Rime of the Ancient Mariner (Parts I to VII). Live and not to be redrawn: Odyssey Books IX to XII, Inferno Cantos III to XIII, War of the Worlds Chapters X and XI, Cthulhu Chapters I and II.

## Notes for checkers

- `tools/check_script.py <studio folder or comic.json>` checks that every quote in a script is in the source text in `texts/`. A handful of older scripts flag spelling differences between editions (Eurycleia/Euryclea, waggons, half tone, seers, logged). Those are known and fine.
- `tools/make_dante_prompts.py` rebuilds the Inferno prompt packs from their `comic.json`; `tools/add_save_notes.py` rebuilds the save block at the top of the other packs. The Odyssey, War of the Worlds and Cthulhu packs are generated by the `source.py` / `episode-source.py` file in each folder.

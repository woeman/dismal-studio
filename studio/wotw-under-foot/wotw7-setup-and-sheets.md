# War of the Worlds episode 7, "Under Foot": Prompt 0 and the reference sheets

<!-- save-notes -->
> **Where every picture goes** (read this before you start)
>
> - **Repo:** `woeman/dismal-studio`. Make a branch called `chatgpt/wotw-under-foot` from `main`.
> - **Panels:** save in `source-art/wotw-under-foot/` as PNG, named exactly `wotw7-p01.png` to `wotw7-p28.png` (the panel number is in each prompt).
> - **New reference sheets:** save in `source-art/refs/` under the file name the sheet's heading gives (for example `pylos-ref-nestor.png`). Sheets from earlier episodes should already be there; if one is missing, say so in the PR.
> - When the batch is done, open one pull request titled `Art: Under Foot (wotw-under-foot)` into `main`. Do not merge it.
> - If you can't push to GitHub, put the PNGs in a zip called `wotw-under-foot.zip` and save it in Google Drive under **Dismal Comics › The War of the Worlds › wotw-under-foot**.
> - Never edit `comic.json`, `comics/`, `assets/`, `app.js` or `sw.js`. Full rules: `AI-GUIDE.md` at the top of the repo.
<!-- /save-notes -->

## Prompt 0: the house style

```
You are illustrating a wordless comic adapted from H. G. Wells's The War of the Worlds (1898), set in the south-western suburbs of London in June 1898. I will ask for one image at a time. Follow these rules for every image in this chat:

1. One image per message. I will give the shape: landscape 3:2, square 1:1 or portrait 2:3.
2. Style: a fine late-Victorian wood engraving or etching, like the full-page plates in an 1890s illustrated magazine. Everything is built from fine engraved lines: close parallel hatching, cross-hatching, stippling, and white lines cut out of solid black. Crisp, confident contours; realistic anatomy and proportions; careful perspective. Printed in black ink on warm off-white paper.
3. It must never look cartoonish or like a modern comic: no bold outlines, no exaggerated faces or big eyes, no flat digital colour, no soft airbrush glow, no painterly brushwork, no grey wash, no 3D render.
4. Light: I will give each panel one light key.
   SMOKE: the Black Smoke: a dense, inky, heavy vapour that pours along the ground like a liquid and fills the hollows. Draw it as solid engraved black with a hard rolling edge, quite unlike ordinary pale smoke or cloud. No colour at all.
   DAY: clear summer daylight; the sky left as open paper, fine light hatching, short soft shadows. No colour at all.
   STEAM: scalding white steam fills the air; near things are sharp and black, and everything beyond a few yards is a pale grey silhouette drawn in light broken lines. No colour at all.
   DUSK: the last grey light after sunset; soft, dim, shapes losing their edges. No colour at all.
   DARK: night; dense engraved black, shapes barely seen by faint lamplight or starlight. No colour at all.
   GLOOM: indoors in a ruined, shuttered house; near-darkness with one thin shaft or chink of daylight. No colour at all.
   SUNSET: low warm evening light, long shadows, with a thin rose tint in the sky.
   If a key says "with FIRE", add a thin red-orange tint in the flames only. If it says "with GREEN", add a thin vivid green tint in the Martian smoke or flash only. If it says "with RED", add a thin crimson tint in the Red Weed only.
5. Colour: black ink and paper tone only, EXCEPT the colour named in the light key, laid on thinly like a single printed tint over the engraving. Never full colour.
6. Daylight is drawn the engraver's way: bright things are bare paper, and shade is made of lines. Do not darken a daytime scene into dusk.
7. Period: England in 1898. Suburban villas with walled gardens, gas lamps, horse-drawn carts, a kitchen with an iron range and a dresser. No modern objects.
8. The Martian fighting machine always matches its reference sheet: three legs, a turning hood with no face, hanging steel tentacles. Never a robot with arms or a face. It is colossal: many times taller than a house, so people beside it are tiny.
9. The Black Smoke is never ordinary smoke. It is ink-black, opaque and heavy, and when it has settled it lies as a thick black dust over everything.
10. The Martians themselves always match their reference sheet: a huge leathery head with two great dark eyes, a beak and two bunches of thin tentacles. Never a humanoid, never a little green man.
11. The handling-machine is a five-legged metal spider or crab with many thin tentacles. It has no wheels and no face.
12. Violence is shown with Victorian restraint: no blood, no gore, no wounds. Shock is shown in poses and faces.
13. Absolutely no text of any kind: no letters, numbers, signatures, captions, speech bubbles, borders or panel frames. Signs, newspapers and placards are shown blank or as illegible engraved lines.
14. Every panel needs a calm, empty area where I will add words later. I will say where. Keep that area plain sky, plain wall, plain water, plain smoke or plain ground, with nothing important in it.
15. When I attach reference sheets, keep those characters, the machine and the places exactly as they look there.

Reply "Ready" and wait for my first request.
```

## Sheets to reuse

- R2 The fighting machine: `wotw-ref-machine.png` (made for the pilot)
- R10 The curate: `wotw2-ref-curate.png` (made for episode 2)
- R12 The black tube and the Black Smoke: `wotw3-ref-smoke.png` (made for episode 3)

## New reference sheets

**R18. The narrator in Book Two.** Attach: R1 The narrator

```
Reference sheet for the narrator as he looks in the second half of the story. I have attached his first reference sheet; keep the same man: about 35, slim, dark hair, neat dark moustache. Now he is a fugitive: several days unshaven, thinner in the face, with fading scald marks on his cheeks and hands. He wears a collarless grey flannel shirt that is a little too big for him, dark trousers, worn boots and a soft, shapeless felt hat, all borrowed and all dusty. Show him three times on one sheet, spaced apart: standing, front view, hat on; crouching low and listening, hat off; and a head-and-shoulders portrait, wary and exhausted. No blood or wounds. Realistic proportions. Landscape 3:2, plain paper background.
```

**R19. The ruined kitchen.**

```
Reference sheet for one room: the kitchen of an English suburban villa of 1898, wrecked and half buried. One large study of the whole room. The window on the left wall has been burst in by a great mass of dark garden earth that has poured over the kitchen table and across the floor; the window itself is solid black. Slabs of ceiling plaster have fallen. The floor is littered with smashed crockery and pans. Against the right wall a neat painted dresser still stands, with copper and tin vessels on its lower shelf, beside an iron kitchen range; the wallpaper imitates tiles. In the back wall, high up above a heap of broken bricks and under a fallen beam, is a small triangular hole through which a thin shaft of daylight enters: the only light. Beside it, a low dark doorway leads to a tiny scullery. No people. Landscape 3:2.
```

**R20. The Martians.**

```
Reference sheet for the Martian creature of H. G. Wells's The War of the Worlds. Three studies on one sheet, spaced well apart: front, side and one lying heavily on the ground. A single huge rounded body which is all head, about four feet across, the size of a bear, with no limbs, no neck and no body below it. Grey-brown, oily, leathery skin that glistens like wet leather and sags under its own weight. In front, a face: two very large, dark, luminous eyes; no nose or nostrils; below the eyes a fleshy, lipless beak like a V. Round the beak, two bunches of eight slender, whip-like tentacles, sixteen in all, lying on the ground. At the back of the head a single round, tight drum of skin. It is not a little green man, not an octopus with long arms, not an insect: it is a brain in a bag of skin, slow, heavy and intelligent. Engraved like a plate in a Victorian natural history book. Landscape 3:2, plain paper background.
```

**R21. The pit and the handling-machine.** Attach: R2 The fighting machine

```
Reference sheet with two studies. Left: a Martian handling-machine: a glittering metal machine like a giant spider or crab, about the size of a carriage, with a low rounded body carried on five long, jointed, agile legs, and round the body a great number of jointed levers, bars and thin steel tentacles for reaching and clutching. A grey-brown leathery Martian sits in the body like the brain of the crab. No wheels anywhere, no human shape, no face. Right: the Martian pit seen from its rim: an enormous circular crater in a London suburb, its edges heaped high with thrown-up earth that half buries the wrecked houses round it; in the centre the open end of a huge buried metal cylinder; a handling-machine at work beside it; a tall three-legged fighting machine standing on the far rim. Landscape 3:2, plain paper background.
```

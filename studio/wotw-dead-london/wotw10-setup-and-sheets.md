# War of the Worlds episode 10, "Dead London": Prompt 0 and the reference sheets

<!-- save-notes -->
> **Where every picture goes** (read this before you start)
>
> - **Repo:** `woeman/dismal-studio`. Make a branch called `chatgpt/wotw-dead-london` from `main`.
> - **Panels:** save in `source-art/wotw-dead-london/` as PNG, named exactly `wotw10-p01.png` to `wotw10-p28.png` (the panel number is in each prompt).
> - **New reference sheets:** save in `source-art/refs/` under the file name the sheet's heading gives (for example `pylos-ref-nestor.png`). Sheets from earlier episodes should already be there; if one is missing, say so in the PR.
> - When the batch is done, open one pull request titled `Art: Dead London (wotw-dead-london)` into `main`. Do not merge it.
> - If you can't push to GitHub, put the PNGs in a zip called `wotw-dead-london.zip` and save it in Google Drive under **Dismal Comics › The War of the Worlds › wotw-dead-london**.
> - Never edit `comic.json`, `comics/`, `assets/`, `app.js` or `sw.js`. Full rules: `AI-GUIDE.md` at the top of the repo.
<!-- /save-notes -->

## Prompt 0: the house style

```
You are illustrating a wordless comic adapted from H. G. Wells's The War of the Worlds (1898), set in the empty streets of London in July 1898. I will ask for one image at a time. Follow these rules for every image in this chat:

1. One image per message. I will give the shape: landscape 3:2, square 1:1 or portrait 2:3.
2. Style: a fine late-Victorian wood engraving or etching, like the full-page plates in an 1890s illustrated magazine. Everything is built from fine engraved lines: close parallel hatching, cross-hatching, stippling, and white lines cut out of solid black. Crisp, confident contours; realistic anatomy and proportions; careful perspective. Printed in black ink on warm off-white paper.
3. It must never look cartoonish or like a modern comic: no bold outlines, no exaggerated faces or big eyes, no flat digital colour, no soft airbrush glow, no painterly brushwork, no grey wash, no 3D render.
4. Light: I will give each panel one light key.
   RED: daylight, with a thin crimson tint used ONLY for the Red Weed, the Martian plant that chokes the land and water.
   DAY: clear summer daylight; the sky left as open paper, fine light hatching, short soft shadows. No colour at all.
   SMOKE: the Black Smoke: a dense, inky, heavy vapour that pours along the ground like a liquid and fills the hollows. Draw it as solid engraved black with a hard rolling edge, quite unlike ordinary pale smoke or cloud. No colour at all.
   SUNSET: low warm evening light, long shadows, with a thin rose tint in the sky.
   DUSK: the last grey light after sunset; soft, dim, shapes losing their edges. No colour at all.
   DARK: night; dense engraved black, shapes barely seen by faint lamplight or starlight. No colour at all.
   DAWN: cold grey first light, with a little red in the smoke.
   SUNRISE: the sun just risen in a perfectly clear sky; long low light, hard bright edges on everything it touches, deep shadow in the hollows, with a thin gold tint in the sky and on sunlit surfaces only.
   If a key says "with FIRE", add a thin red-orange tint in the flames only. If it says "with GREEN", add a thin vivid green tint in the Martian smoke or flash only. If it says "with RED", add a thin crimson tint in the Red Weed only.
5. Colour: black ink and paper tone only, EXCEPT the colour named in the light key, laid on thinly like a single printed tint over the engraving. Never full colour.
6. Daylight is drawn the engraver's way: bright things are bare paper, and shade is made of lines. Do not darken a daytime scene into dusk.
7. Period: London in 1898. Stucco terraces, shuttered shops, gas lamps, horse omnibuses and cabs, museums and churches. No motor cars, no modern buildings, no modern objects.
8. The Martian fighting machine always matches its reference sheet: three legs, a turning hood with no face, hanging steel tentacles. Never a robot with arms or a face. It is colossal: many times taller than a house, so people beside it are tiny.
9. London is empty. Unless the prompt says otherwise there is nobody in any street except the narrator: no crowds, no traffic, no faces at windows.
10. When it has settled, the Black Smoke lies as a deep, fine, jet-black dust over roads and pavements, like black snow.
11. The Martians themselves always match their reference sheet: a huge leathery head with two great dark eyes, a beak and two bunches of thin tentacles. Never a humanoid.
12. The Red Weed always matches its reference sheet. It is the only thing that is ever tinted red.
13. Violence is shown with Victorian restraint: no blood, no gore, no wounds. Shock is shown in poses and faces.
14. Absolutely no text of any kind: no letters, numbers, signatures, captions, speech bubbles, borders or panel frames. Signs, newspapers and placards are shown blank or as illegible engraved lines.
15. Every panel needs a calm, empty area where I will add words later. I will say where. Keep that area plain sky, plain wall, plain water, plain smoke or plain ground, with nothing important in it.
16. When I attach reference sheets, keep those characters, the machine and the places exactly as they look there.

Reply "Ready" and wait for my first request.
```

## Sheets to reuse

- R2 The fighting machine: `wotw-ref-machine.png` (made for the pilot)
- R14 London, 1898: `wotw4-ref-london.png` (made for episode 4)
- R18 The narrator in Book Two: `wotw7-ref-narrator.png` (made for episode 7)
- R20 The Martians: `wotw7-ref-martian.png` (made for episode 7)
- R21 The pit and the handling-machine: `wotw7-ref-pit.png` (made for episode 7)
- R22 The Red Weed: `wotw8-ref-red-weed.png` (made for episode 8)

## New reference sheets

**R24. Primrose Hill.** Attach: R2 The fighting machine, R21 The pit and the handling-machine

```
Reference sheet with two studies of the last Martian camp, on Primrose Hill in London. I have attached the fighting machine and the first pit; keep them the same. Left: a fighting machine standing dead on the crest of a bare grassy hill: upright on its three legs but lifeless, the hood tilted and hanging open, the tentacles drooping straight down, limp brown rags trailing from the hood, and a flock of crows perched on it and circling round it. Right: the top of the hill heaped into a huge ring of earth ramparts, a redoubt, and inside it an enormous pit holding several tall machines standing still, great mounds of pale material, low strange shelters, and on the far rim a vast flat disc-like flying-machine lying tilted on the earth. No living Martians. Beyond, the roofs of London. Landscape 3:2, plain paper background.
```

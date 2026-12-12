# War of the Worlds episode 6, "The Thunder Child": Prompt 0 and the reference sheets

<!-- save-notes -->
> **Where every picture goes** (read this before you start)
>
> - **Repo:** `woeman/dismal-studio`. Make a branch called `chatgpt/wotw-thunder-child` from `main`.
> - **Panels:** save in `source-art/wotw-thunder-child/` as PNG, named exactly `wotw6-p01.png` to `wotw6-p28.png` (the panel number is in each prompt).
> - **New reference sheets:** save in `source-art/refs/` under the file name the sheet's heading gives (for example `pylos-ref-nestor.png`). Sheets from earlier episodes should already be there; if one is missing, say so in the PR.
> - When the batch is done, open one pull request titled `Art: The Thunder Child (wotw-thunder-child)` into `main`. Do not merge it.
> - If you can't push to GitHub, put the PNGs in a zip called `wotw-thunder-child.zip` and save it in Google Drive under **Dismal Comics › The War of the Worlds › wotw-thunder-child**.
> - Never edit `comic.json`, `comics/`, `assets/`, `app.js` or `sw.js`. Full rules: `AI-GUIDE.md` at the top of the repo.
<!-- /save-notes -->

## Prompt 0: the house style

```
You are illustrating a wordless comic adapted from H. G. Wells's The War of the Worlds (1898), set in London and on the Essex coast in June 1898. I will ask for one image at a time. Follow these rules for every image in this chat:

1. One image per message. I will give the shape: landscape 3:2, square 1:1 or portrait 2:3.
2. Style: a fine late-Victorian wood engraving or etching, like the full-page plates in an 1890s illustrated magazine. Everything is built from fine engraved lines: close parallel hatching, cross-hatching, stippling, and white lines cut out of solid black. Crisp, confident contours; realistic anatomy and proportions; careful perspective. Printed in black ink on warm off-white paper.
3. It must never look cartoonish or like a modern comic: no bold outlines, no exaggerated faces or big eyes, no flat digital colour, no soft airbrush glow, no painterly brushwork, no grey wash, no 3D render.
4. Light: I will give each panel one light key.
   DAY: clear summer daylight; the sky left as open paper, fine light hatching, short soft shadows. No colour at all.
   SMOKE: the Black Smoke: a dense, inky, heavy vapour that pours along the ground like a liquid and fills the hollows. Draw it as solid engraved black with a hard rolling edge, quite unlike ordinary pale smoke or cloud. No colour at all.
   DARK: night; dense engraved black, shapes barely seen by faint lamplight or starlight. No colour at all.
   HAZE: hot, hazy daylight at sea; the horizon soft, the water bright. A thin pale blue tint in the sea and sky, and nothing else.
   STEAM: scalding white steam fills the air; near things are sharp and black, and everything beyond a few yards is a pale grey silhouette drawn in light broken lines. No colour at all.
   DUSK: the last grey light after sunset; soft, dim, shapes losing their edges. No colour at all.
   If a key says "with FIRE", add a thin red-orange tint in the flames only. If it says "with GREEN", add a thin vivid green tint in the Martian smoke or flash only. If it says "with RED", add a thin crimson tint in the Red Weed only.
5. Colour: black ink and paper tone only, EXCEPT the colour named in the light key, laid on thinly like a single printed tint over the engraving. Never full colour.
6. Daylight is drawn the engraver's way: bright things are bare paper, and shade is made of lines. Do not darken a daytime scene into dusk.
7. Period: England in 1898. Steamships, paddle steamers, sailing smacks, an ironclad warship, horse-drawn vehicles, top hats, bowlers, bonnets and long skirts. No modern ships, no aircraft, no modern objects.
8. The Martian fighting machine always matches its reference sheet: three legs, a turning hood with no face, hanging steel tentacles. Never a robot with arms or a face. It is colossal: many times taller than a house, so people beside it are tiny.
9. The Black Smoke is never ordinary smoke. It is ink-black, opaque and heavy, with a hard rolling edge, and it lies and flows along the ground or the water like dark liquid.
10. The Heat-Ray is invisible. Never draw a beam. Show only what it does: sudden steam, flame and things bursting.
11. The ironclad Thunder Child and the paddle steamer always match their reference sheets.
12. Violence is shown with Victorian restraint: no blood, no gore, no wounds. Shock is shown in poses and faces.
13. Absolutely no text of any kind: no letters, numbers, signatures, captions, speech bubbles, borders or panel frames. Signs, newspapers and placards are shown blank or as illegible engraved lines.
14. Every panel needs a calm, empty area where I will add words later. I will say where. Keep that area plain sky, plain wall, plain water, plain smoke or plain ground, with nothing important in it.
15. When I attach reference sheets, keep those characters, the machine and the places exactly as they look there.

Reply "Ready" and wait for my first request.
```

## Sheets to reuse

- R2 The fighting machine: `wotw-ref-machine.png` (made for the pilot)
- R9 The machine in battle: `wotw2-ref-battle.png` (made for episode 2)
- R12 The black tube and the Black Smoke: `wotw3-ref-smoke.png` (made for episode 3)
- R13 The brother: `wotw4-ref-brother.png` (made for episode 4)
- R14 London, 1898: `wotw4-ref-london.png` (made for episode 4)
- R15 The two ladies and the pony-chaise: `wotw5-ref-ladies.png` (made for episode 5)

## New reference sheets

**R16. The Thunder Child.**

```
Reference sheet for a Royal Navy ironclad torpedo ram of the 1890s, HMS Thunder Child. Two studies on one sheet. Top: the ship at rest, seen from the side: a long, low, black iron hull lying so deep in the water that its curved deck is almost awash, like a half-sunk ship; a heavy pointed ram at the bow just under the waterline; amidships a squat armoured superstructure with two tall funnels standing side by side, a small open bridge, one short signal mast, cowl ventilators and a few small guns behind shields. No sails, no big gun turrets. Bottom: the same ship charging at full speed, seen from the front quarter, a huge white wave thrown up on both sides of the ram, both funnels blasting out black smoke. She must look heavy, blunt and brutal, a machine made for one job. Landscape 3:2, plain paper background.
```

**R17. The paddle steamer.**

```
Reference sheet for a small Thames excursion paddle steamer of the 1890s. Two studies on one sheet. Top: the whole vessel from the side: a long, narrow, low hull with a big round paddle box amidships, one tall thin funnel, an open bridge standing across between the paddle boxes, a single light mast, and open decks fore and aft filled with rows of slatted wooden seats behind a low rail. Bottom: her deck seen from on board, looking forward, the seats and rails crowded with refugees of every class sitting on their bundles, the bridge and funnel above them, a stout captain in a peaked cap at the bridge rail. Realistic proportions. Landscape 3:2, plain paper background.
```

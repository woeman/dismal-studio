# War of the Worlds episode 0a, "The Falling Star": Prompt 0 and the reference sheets

<!-- save-notes -->
> **Where every picture goes** (read this before you start)
>
> - **Repo:** `woeman/dismal-studio`. Make a branch called `chatgpt/wotw-falling-star` from `main`.
> - **Panels:** save in `source-art/wotw-falling-star/` as PNG, named exactly `wotw0a-p01.png` to `wotw0a-p28.png` (the panel number is in each prompt).
> - **New reference sheets:** save in `source-art/refs/` under the file name the sheet's heading gives (for example `pylos-ref-nestor.png`). Sheets from earlier episodes should already be there; if one is missing, say so in the PR.
> - When the batch is done, open one pull request titled `Art: The Falling Star (wotw-falling-star)` into `main`. Do not merge it.
> - If you can't push to GitHub, put the PNGs in a zip called `wotw-falling-star.zip` and save it in Google Drive under **Dismal Comics › The War of the Worlds › wotw-falling-star**.
> - Never edit `comic.json`, `comics/`, `assets/`, `app.js` or `sw.js`. Full rules: `AI-GUIDE.md` at the top of the repo.
<!-- /save-notes -->

## Prompt 0: the house style

```
You are illustrating a wordless comic adapted from H. G. Wells's The War of the Worlds (1898), set in and around Woking, Surrey, England, in the summer of 1898, with one look at the planet Mars. I will ask for one image at a time. Follow these rules for every image in this chat:

1. One image per message. I will give the shape: landscape 3:2, square 1:1 or portrait 2:3.
2. Style: a fine late-Victorian wood engraving or etching, like the full-page plates in an 1890s illustrated magazine. Everything is built from fine engraved lines: close parallel hatching, cross-hatching, stippling, and white lines cut out of solid black. Crisp, confident contours; realistic anatomy and proportions; careful perspective. Printed in black ink on warm off-white paper.
3. It must never look cartoonish or like a modern comic: no bold outlines, no exaggerated faces or big eyes, no flat digital colour, no soft airbrush glow, no painterly brushwork, no grey wash, no 3D render.
4. Light: I will give each panel one light key.
   DAY: clear summer daylight; the sky left as open paper, fine light hatching, short soft shadows. No colour at all.
   DARK: night; dense engraved black, shapes barely seen by faint lamplight or starlight. No colour at all.
   LAMP: indoors at night by one oil lamp; a small pool of light on faces and hands, deep black all round it, with a thin yellow tint in the lamp and its glow only.
   SUNRISE: the sun just risen in a perfectly clear sky; long low light, hard bright edges on everything it touches, deep shadow in the hollows, with a thin gold tint in the sky and on sunlit surfaces only.
   NOON: hot, bright midday; strong small shadows, glitter on water and metal. A thin pale gold tint in the sky and on sunlit water, and nothing else.
   SUNSET: low warm evening light, long shadows, with a thin rose tint in the sky.
   If a key says "with FIRE", add a thin red-orange tint in the flames only. If it says "with GREEN", add a thin vivid green tint in the Martian smoke or flash only. If it says "with RED", add a thin crimson tint in the Red Weed only.
5. Colour: black ink and paper tone only, EXCEPT the colour named in the light key, laid on thinly like a single printed tint over the engraving. Never full colour.
6. Daylight is drawn the engraver's way: bright things are bare paper, and shade is made of lines. Do not darken a daytime scene into dusk.
7. Period: England in 1898. Steam trains, horse cabs and carriages, bicycles, oil lamps, brass telescopes, straw boaters and parasols. Open heath of heather, sand and pine trees. No modern objects.
8. The Martian fighting machine always matches its reference sheet: three legs, a turning hood with no face, hanging steel tentacles. Never a robot with arms or a face. It is colossal: many times taller than a house, so people beside it are tiny.
9. No fighting machines appear in this episode. The Martian cylinder always matches its reference sheet: a huge plain metal cylinder, half buried in a sand pit, with a scaly ash-grey crust.
10. The Martians themselves are shown with restraint: half hidden in shadow, partly blocked by a figure or the rim of the pit, never in close, sharp detail. Show the horror in the faces and poses of the people watching.
11. Violence is shown with Victorian restraint: no blood, no gore, no wounds. Shock is shown in poses and faces.
12. Absolutely no text of any kind: no letters, numbers, signatures, captions, speech bubbles, borders or panel frames. Signs, newspapers and placards are shown blank or as illegible engraved lines.
13. Every panel needs a calm, empty area where I will add words later. I will say where. Keep that area plain sky, plain wall, plain water, plain smoke or plain ground, with nothing important in it.
14. When I attach reference sheets, keep those characters, the machine and the places exactly as they look there.

Reply "Ready" and wait for my first request.
```

## Sheets to reuse

- R1 The narrator: `wotw-ref-narrator.png` (made for the pilot)
- R5 The narrator's house: `wotw-ref-house.png` (made for the pilot)
- R20 The Martians: `wotw7-ref-martian.png` (made for episode 7)
- R25 The narrator's wife and his cousin: `wotw11-ref-wife.png` (made for episode 11)

## New reference sheets

**R26. Ogilvy, Henderson and Stent.**

```
Reference sheet for three Englishmen of 1898. Left: Ogilvy, a well-known astronomer of about 45, lean and energetic, with a close-cropped greying beard, spectacles and a quick, eager, talkative face; a rumpled tweed suit and soft collar. Centre: Henderson, a London journalist of about 40, stocky and red-faced with a heavy moustache, in shirt sleeves and waistcoat, holding a garden spade. Right: Stent, the Astronomer Royal, a tall, fair-haired, clean-shaven man of about 50, upright and impatient, in a dark frock coat. Show each man standing, front view, spaced well apart, and below each a small head-and-shoulders portrait. Realistic proportions. Landscape 3:2, plain paper background.
```

**R27. Ogilvy's observatory.**

```
Reference sheet for a small private observatory of the 1890s near Ottershaw, Surrey. Two studies on one sheet. Left: the outside at night: a small round brick building with a white-painted wooden dome, a narrow shutter slit open from the base of the dome to its top, standing alone on a grassy hilltop among dark trees. Right: the inside: a long brass refracting telescope on a heavy iron clockwork mounting, pointing up through the open slit; a wooden step-ladder and an observing chair; a small table with a soda siphon and a glass; a shuttered lantern on the floor. Engraved like a plate in a Victorian scientific magazine. No people. Landscape 3:2, plain paper background.
```

**R28. The cylinder on Horsell Common.**

```
Reference sheet for the Martian cylinder in its pit on Horsell Common, Surrey. Three studies on one sheet, spaced well apart. Left: the whole heath: open heather and sand with scattered pine trees, low sand pits, a sandy road, and in the middle a great crater blasted in the sand, ringed with heaps of flung sand and gravel. Middle: the cylinder in the crater, half buried, lying at a slant: a huge plain metal cylinder about thirty yards across, as big as a gasometer, its round flat end facing up the slope, its whole surface caked with a thick, scaly, ash-grey crust like clinker; a splintered fir tree beside it. Right: close on the round end: the lid half unscrewed, a thick band of bright yellowish-white metal showing between the lid and the body, a long bright screw thread. No creatures. Landscape 3:2, plain paper background.
```

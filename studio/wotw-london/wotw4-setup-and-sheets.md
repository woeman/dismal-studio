# War of the Worlds episode 4, "In London": Prompt 0 and the reference sheets

<!-- save-notes -->
> **Where every picture goes** (read this before you start)
>
> - **Repo:** `woeman/dismal-studio`. Make a branch called `chatgpt/wotw-london` from `main`.
> - **Panels:** save in `source-art/wotw-london/` as PNG, named exactly `wotw4-p01.png` to `wotw4-p28.png` (the panel number is in each prompt).
> - **New reference sheets:** save in `source-art/refs/` under the file name the sheet's heading gives (for example `pylos-ref-nestor.png`). Sheets from earlier episodes should already be there; if one is missing, say so in the PR.
> - When the batch is done, open one pull request titled `Art: In London (wotw-london)` into `main`. Do not merge it.
> - If you can't push to GitHub, put the PNGs in a zip called `wotw-london.zip` and save it in Google Drive under **Dismal Comics › The War of the Worlds › wotw-london**.
> - Never edit `comic.json`, `comics/`, `assets/`, `app.js` or `sw.js`. Full rules: `AI-GUIDE.md` at the top of the repo.
<!-- /save-notes -->

## Prompt 0: the house style

```
You are illustrating a wordless comic adapted from H. G. Wells's The War of the Worlds (1898), set in London, England, over a weekend in June 1898. I will ask for one image at a time. Follow these rules for every image in this chat:

1. One image per message. I will give the shape: landscape 3:2, square 1:1 or portrait 2:3.
2. Style: a fine late-Victorian wood engraving or etching, like the full-page plates in an 1890s illustrated magazine. Everything is built from fine engraved lines: close parallel hatching, cross-hatching, stippling, and white lines cut out of solid black. Crisp, confident contours; realistic anatomy and proportions; careful perspective. Printed in black ink on warm off-white paper.
3. It must never look cartoonish or like a modern comic: no bold outlines, no exaggerated faces or big eyes, no flat digital colour, no soft airbrush glow, no painterly brushwork, no grey wash, no 3D render.
4. Light: I will give each panel one light key.
   DAY: clear summer daylight; the sky left as open paper, fine light hatching, short soft shadows. No colour at all.
   SUNSET: low warm evening light, long shadows, with a thin rose tint in the sky.
   GAS: night in a town street under gas lamps; pools of pale light on dense black, with a thin yellow tint in the lamps only.
   FIRE: night lit by distant fires; red-orange glow on black.
   DAWN: cold grey first light, with a little red in the smoke.
   If a key says "with FIRE", add a thin red-orange tint in the flames only. If it says "with GREEN", add a thin vivid green tint in the Martian smoke or flash only. If it says "with RED", add a thin crimson tint in the Red Weed only.
5. Colour: black ink and paper tone only, EXCEPT the colour named in the light key, laid on thinly like a single printed tint over the engraving. Never full colour.
6. Daylight is drawn the engraver's way: bright things are bare paper, and shade is made of lines. Do not darken a daytime scene into dusk.
7. Period: London in 1898. Horse omnibuses, hansom cabs, bicycles, steam trains, gas lamps, top hats, bowlers, straw boaters, bonnets and long skirts. No motor cars, no electric signs, no modern objects.
8. The Martian fighting machine always matches its reference sheet: three legs, a turning hood with no face, hanging steel tentacles. Never a robot with arms or a face. It is colossal: many times taller than a house, so people beside it are tiny.
9. This episode has no Martians in it. It is about a great city and its crowds. Draw faces and clothes with care; every crowd is made of particular people.
10. Violence is shown with Victorian restraint: no blood, no gore, no wounds. Shock is shown in poses and faces.
11. Absolutely no text of any kind: no letters, numbers, signatures, captions, speech bubbles, borders or panel frames. Signs, newspapers and placards are shown blank or as illegible engraved lines.
12. Every panel needs a calm, empty area where I will add words later. I will say where. Keep that area plain sky, plain wall, plain water, plain smoke or plain ground, with nothing important in it.
13. When I attach reference sheets, keep those characters, the machine and the places exactly as they look there.

Reply "Ready" and wait for my first request.
```

## Sheets to reuse

- R7 The soldiers and the guns: `wotw2-ref-army.png` (made for episode 2)

## New reference sheets

**R13. The brother.**

```
Reference sheet for the narrator's younger brother. A London medical student of about 24 in 1898: tall, slim, clean-shaven, with dark hair parted at the side and a quick, intelligent, good-humoured face; he looks like a younger relation of a thoughtful man with a moustache. Dark lounge suit, waistcoat, high white collar and tie, a bowler hat. Show him four times on one sheet, spaced apart: standing, front view, hat in hand; walking, in profile, hat on, a folded newspaper under his arm; reading a newspaper held open in both hands; and half dressed in shirt and trousers, leaning forward as if out of a window. Realistic proportions. Landscape 3:2, plain paper background.
```

**R14. London, 1898.**

```
Reference sheet for London in June 1898. Three views on one sheet. Left: a busy main street by day, with horse omnibuses carrying passengers on top, hansom cabs, cyclists, gas lamps and tall shop fronts. Middle: the inside of a great railway terminus, long platforms under an iron and glass roof, a steam locomotive, porters. Right: a quiet street of tall, narrow terraced houses with iron railings, sash windows and attic windows in the roofs, a gas lamp, and a church steeple at the end. Crowds in the dress of the time: top hats, bowlers, straw boaters, bonnets, long skirts. No motor cars. No lettering on any sign. Landscape 3:2.
```

#!/usr/bin/env python3
"""Write prompts.md (ChatGPT prompt pack) next to each Inferno script in studio/.

usage: python3 tools/make_dante_prompts.py            (all studio/dante-*/comic.json)
       python3 tools/make_dante_prompts.py studio/dante-geryon/comic.json
"""
import glob, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
REPO = "https://github.com/woeman/dismal-studio/blob/main"

PROMPT0 = """You are illustrating a wordless comic adapted from Dante's {series}, in Longfellow's translation. I will ask for one image at a time. Follow these rules for every image in this chat:

1. One image per message, landscape, as wide as you can make it (16:9 if you can, otherwise 3:2). Keep everything important away from the very top and bottom edges, because I may trim it to 16:9.
2. Style: a fine nineteenth-century wood engraving, like Gustave Doré's plates for the Inferno. Built from fine engraved lines: close hatching, cross-hatching and white lines cut out of solid black. Realistic anatomy, dramatic scale, deep shadow, vast rock and cavern spaces.
3. Colour: black ink on warm off-white paper, lit by fire. The only colour is a glow of ember orange and red from flames, lava, burning sand or the light of Hell. In the ice of the last cantos, use a cold grey-blue glow instead of fire.
4. It must never look cartoonish or like a modern comic: no bold outlines, no exaggerated faces, no flat digital colour, no airbrush glow, no 3D render.
5. Dante is a lean Florentine poet with a sharp, hollow-cheeked profile, in a long dark red-brown gown and a close red hood with a cloth hanging at the side. Virgil is an older Roman poet with a short grey beard and a calm face, in a long dark grey cloak draped like a toga, sometimes with a laurel wreath. Keep them the same in every image.
6. The souls of the damned wear ragged grey shrouds or loincloths. Never draw nudity.
7. Horror by suggestion: no blood spray, no open wounds, no gore. Show torment through pose, faces, fire, ice, darkness and scale. Anything grim is kept in shadow, far off, or turned away.
8. Absolutely no text of any kind: no letters, numbers, signatures, captions, speech bubbles, borders or panel frames.
9. Every panel needs a calm, empty area where I will add words later. I will say where. Keep that area plain dark rock, plain smoke or plain sky, with nothing important in it.
10. When I attach earlier pictures from this comic, keep Dante, Virgil and the look of Hell exactly as they look there.

Reply "Ready" and wait for my first request."""

ZONE = {"top": "the top quarter", "bottom": "the bottom quarter", "middle": "a band across the middle"}

def build(path):
    c = json.load(open(path))
    slug, panels = c["slug"], c["panels"]
    folder = c["artFolder"]
    lines = [f"# {c['title']} ({c['series']}): ChatGPT prompts", "",
             f"Script: [`studio/{slug}/comic.json`]({REPO}/studio/{slug}/comic.json). Read the master guide first: [`AI-GUIDE.md`]({REPO}/AI-GUIDE.md).", "",
             "## Where every picture goes", "",
             f"- Repo `woeman/dismal-studio`, branch `chatgpt/{slug}` (make it from `main`).",
             f"- Folder `{folder}/`.",
             "- File names, one per panel: " + ", ".join(f"`{p['file']}`" for p in panels) + ".",
             f"- Then open a pull request into `main` titled `Art: {c['title']} ({slug})`. Don't merge it.",
             f"- If you can't write to GitHub: give Will a single zip called `{slug}.zip` with those file names inside, for his Google Drive folder **Dismal Comics › Inferno › {slug}**.", "",
             "## How to run it", "",
             "Start a new chat for each group of four panels. Paste Prompt 0 first and wait for \"Ready\". To keep Dante and Virgil looking the same, attach one or two finished pictures from earlier cantos, for example "
             "`comics/dante-thorns/panels/p04-1600.webp` and `comics/dante-blood/panels/p09-1600.webp`, or the first picture you made for this canto.", "",
             "**Prompt 0. House style**", "", "```", PROMPT0.format(series=c["series"]), "```", ""]
    for g in range(0, len(panels), 4):
        lines += [f"**Panels {g+1} to {min(g+4, len(panels))}** (one box per message, new chat for this group)", ""]
        for i, p in enumerate(panels[g:g+4], start=g + 1):
            lines += ["```",
                      f"Panel {i} of {len(panels)}. Landscape, 16:9 if you can. Light: {p.get('light','')} "
                      f"{p['see']} {p.get('shot','')} Keep {ZONE.get(p.get('quietZone','top'), 'the top quarter')} plain and empty for words. "
                      f"Doré-style engraving lit by fire, no text. (Save as {p['file']}.)",
                      "```", ""]
    open(os.path.join(os.path.dirname(path), "prompts.md"), "w").write("\n".join(lines))

if __name__ == "__main__":
    paths = sys.argv[1:] or sorted(glob.glob(os.path.join(ROOT, "studio", "dante-*", "comic.json")))
    for p in paths:
        build(p); print("wrote", os.path.relpath(os.path.join(os.path.dirname(p), "prompts.md"), ROOT))

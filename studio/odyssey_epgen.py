# Shared builder for Odyssey episodes after the Noman pilot.
# An episode's source.py defines the data (see odyssey-winds/source.py) and calls build(EP, here).
# Writes next to the source: script.md, prompts.md, prompts-in-sevens.md, comic.json
import json, os, copy


def C(text, voice="narrator"): return {"type": "caption", "voice": voice, "text": text}
def S(speaker, text, **k): d = {"type": "speech", "speaker": speaker, "text": text}; d.update(k); return d
def X(text): return {"type": "sfx", "text": text}


SHAPE_ASK = {"wide": "Landscape 3:2", "square": "Square 1:1", "tall": "Portrait 2:3"}
ZONE = {"top": "the top quarter", "middle": "a band across the middle", "bottom": "the bottom quarter"}
STYLE_TAG = "Greek red-figure vase style, no text."
SEP = "\n\n\n&\n\n\n"

THEME = {
    "atmosphere": "meander", "placeholder": "vase",
    "colours": {"bg": "#100906", "bg2": "#24130b", "ink": "#f0dcc0", "muted": "#a8876a", "accent": "#d2692b",
                "captionBg": "#14100d", "captionInk": "#f2dfc4", "captionEdge": "#d2692b",
                "bubbleBg": "#f6ead6", "bubbleInk": "#160f0a", "bubbleEdge": "#160f0a", "panelBg": "#b9541f"},
    "fonts": {"title": "Cinzel", "caption": "Cardo", "speech": "Marcellus", "inscription": "Cinzel",
              "sfx": "Cinzel Decorative"},
    "tagline": "The red and black of Greek vases", "motif": "ram",
}


def prompt(num, p):
    pid, shape, refs, zone, see, shot, words = p
    return (f"Panel {num}. {SHAPE_ASK[shape]}. {see} {shot} "
            f"Keep {ZONE[zone]} plain and empty for words. {STYLE_TAG}")


def build(EP, here):
    PANELS, REFS, PARTS = EP["panels"], EP["refs"], EP["parts"]
    refname = {r[0]: r[1] for r in REFS}
    attach = lambda ids: ", ".join(f"{r} {refname[r]}" for r in ids)
    assert len({p[0] for p in PANELS}) == len(PANELS)
    for p in PANELS:
        assert p[1] in SHAPE_ASK and p[3] in ZONE, p[0]
        for r in p[2]: assert r in refname, (p[0], r)
        for w in p[6]:
            if w["type"] == "speech": assert w["speaker"] in EP["speakers"], (p[0], w["speaker"])

    # --- prompts, one box per panel
    md = []
    for i, p in enumerate(PANELS, 1):
        part = next((t for t, s in PARTS if s == p[0]), None)
        if part: md.append(f"### {part}\n")
        md.append(f"**{i}.** Attach: {attach(p[2])}\n\n```\n{prompt(i, p)}\n```\n")
    open(os.path.join(here, "prompts.md"), "w").write("\n".join(md))

    # --- script table
    rows = ["| # | Shape | We see | Words |", "| --- | --- | --- | --- |"]
    for i, p in enumerate(PANELS, 1):
        ws = []
        for w in p[6]:
            if w["type"] == "caption": ws.append(f"*Caption:* {w['text']}")
            elif w["type"] == "sfx": ws.append(f"*Sound:* {w['text']}")
            else: ws.append(f"**{EP['speakers'][w['speaker']]}:** {w['text']}")
        part = next((t for t, s in PARTS if s == p[0]), None)
        if part: rows.append(f"| | | **{part}** | |")
        rows.append(f"| {i} | {p[1].capitalize()} | {p[4]} | {' · '.join(ws)} |")
    open(os.path.join(here, "script.md"), "w").write("\n".join(rows) + "\n")

    # --- everything in copy boxes, panels grouped in sevens
    out = [f"# {EP['title']}: all the prompts, panels in sevens\n",
           "Paste one box at a time into ChatGPT. Start a new chat for each group of seven panels: "
           "paste Prompt 0 first, wait for \"Ready\", attach the reference sheets listed above the box, "
           "then paste the box. If a chat starts mixing the characters up, attach only the sheets named for that one panel (they are listed panel by panel in the prompt pack doc).\n",
           "**Prompt 0. House style** (first message of every new chat)\n", f"```\n{EP['setup']}\n```"]
    new_refs = [r for r in REFS if not r[3]]
    old_refs = [r for r in REFS if r[3]]
    if old_refs:
        out.append(SEP + "**Reference sheets you already have** (from earlier episodes, no need to remake): " +
                   ", ".join(f"{r[0]} {r[1]} (`{r[2]}.png`)" for r in old_refs))
    for r in new_refs:
        out.append(SEP + f"**{r[0]}. {r[1]}** (new reference sheet, save as `{r[2]}.png`)\n\n```\n{r[4]}\n```")
    for g in range(0, len(PANELS), 7):
        chunk = PANELS[g:g + 7]
        ids = []
        for p in chunk:
            for r in p[2]:
                if r not in ids: ids.append(r)
        ids.sort(key=lambda r: int(r[1:]))
        body = "\n\n".join(prompt(g + j + 1, p) for j, p in enumerate(chunk))
        out.append(SEP + f"**Panels {g + 1} to {g + len(chunk)}.** Attach: {attach(ids)}\n\n```\n"
                   f"Make the following {len(chunk)} panels as separate images, one at a time, in order.\n\n{body}\n```")
    open(os.path.join(here, "prompts-in-sevens.md"), "w").write("\n".join(out[:4]) + "".join(out[4:]) + "\n")

    # --- comic.json for the reader (first-pass word boxes; tuned once art is in)
    c = {"slug": EP["slug"], "title": EP["title"], "series": EP["series"], "author": "Homer",
         "source": "Translated by Samuel Butler, 1900 (Greek names restored)", "style": "Greek vase painting",
         "speakers": EP["speakers"], "voices": EP.get("voices", {"narrator": "Odysseus, telling the tale"}), "formatVersion": 1,
         "artFolder": f"source-art/{EP['slug']}", "blurb": EP["blurb"], "work": "The Odyssey",
         "order": EP.get("order", 100), "theme": copy.deepcopy(THEME),
         "parts": [{"title": t, "start": s} for t, s in PARTS], "ambient": None,
         "refs": [{"id": r[0], "name": r[1], "file": r[2] + ".png"} for r in REFS]}
    SPOTS = [((5, 4, 46), (23, 31)), ((49, 21, 46), (77, 48)), ((5, 38, 46), (23, 65))]
    panels = []
    for p in PANELS:
        pid, shape, refs, zone, see, shot, words = p
        ws, n = [], 0
        for w in copy.deepcopy(words):
            if w["type"] == "caption":
                w["box"] = {"band": "bottom" if zone == "bottom" else "top", "x": 3, "w": 67}
            elif w["type"] == "sfx":
                w["box"] = {"x": 56, "y": 26, "w": 40, "rotate": -7}
            else:
                (bx, by, bw), (tx, ty) = SPOTS[min(n, 2)]
                if zone == "middle": by += 30; ty += 30
                w["box"] = {"x": bx, "y": by, "w": bw}
                w["tail"] = {"x": tx, "y": ty}
                n += 1
            ws.append(w)
        panels.append({"id": pid, "file": f"{EP['prefix']}-{pid}.png", "shape": shape,
                       "aspect": {"wide": "3:2", "square": "1:1", "tall": "2:3"}[shape], "refs": refs,
                       "see": see, "shot": shot, "light": "Flat vase colours.", "quietZone": zone,
                       "words": ws, "media": None})
    c["panels"] = panels
    json.dump(c, open(os.path.join(here, "comic.json"), "w"), indent=2, ensure_ascii=False)
    nwords = sum(len(w["text"].split()) for p in PANELS for w in p[6])
    print(len(PANELS), "panels,", nwords, "words;",
          {s: sum(1 for p in PANELS if p[1] == s) for s in SHAPE_ASK})
    return c

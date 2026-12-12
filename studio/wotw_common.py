# Shared generator for the War of the Worlds episodes (episode 3 onwards).
# Each episode folder has an episode-source.py that defines EP (a dict) and calls wotw_common.run(EP, __file__).
# It writes, next to the episode source:
#   comic.json, episode-script.md, episode-prompts.md, <prefix>-prompts-groups.md, <prefix>-setup-and-sheets.md
# and checks every caption and speech line against Wells's 1898 text.
import json, os, re, copy

SOURCE_TEXT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "texts", "war-of-the-worlds-wells.txt")
BASE_COMIC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comics", "wotw-storm", "comic.json")

def C(text, voice="narrator", band=None):
    d = {"type": "caption", "voice": voice, "text": text}
    if band: d["band"] = band
    return d
def S(speaker, text, **k): d = {"type": "speech", "speaker": speaker, "text": text}; d.update(k); return d
def X(text): return {"type": "sfx", "text": text}
def I(text): return {"type": "inscription", "text": text}

SHAPE_ASK = {"wide": "Landscape 3:2", "square": "Square 1:1", "tall": "Portrait 2:3"}
ZONE = {"top": "the top quarter", "middle": "a band across the middle", "bottom": "the bottom quarter"}

# Light keys every episode can draw on. An episode lists the ones it uses, in order.
LIGHTS = {
 "DARK": "DARK: night; dense engraved black, shapes barely seen by faint lamplight or starlight. No colour at all.",
 "MOON": "MOON: clear moonlight; black shapes with cold white edges, the sky a fine dark hatching. No colour at all.",
 "DAWN": "DAWN: cold grey first light, with a little red in the smoke.",
 "SUNRISE": "SUNRISE: the sun just risen in a perfectly clear sky; long low light, hard bright edges on everything it touches, deep shadow in the hollows, with a thin gold tint in the sky and on sunlit surfaces only.",
 "DAY": "DAY: clear summer daylight; the sky left as open paper, fine light hatching, short soft shadows. No colour at all.",
 "NOON": "NOON: hot, bright midday; strong small shadows, glitter on water and metal. A thin pale gold tint in the sky and on sunlit water, and nothing else.",
 "STEAM": "STEAM: scalding white steam fills the air; near things are sharp and black, and everything beyond a few yards is a pale grey silhouette drawn in light broken lines. No colour at all.",
 "SUNSET": "SUNSET: low warm evening light, long shadows, with a thin rose tint in the sky.",
 "DUSK": "DUSK: the last grey light after sunset; soft, dim, shapes losing their edges. No colour at all.",
 "FIRE": "FIRE: night lit by distant fires; red-orange glow on black.",
 "GAS": "GAS: night in a town street under gas lamps; pools of pale light on dense black, with a thin yellow tint in the lamps only.",
 "SMOKE": "SMOKE: the Black Smoke: a dense, inky, heavy vapour that pours along the ground like a liquid and fills the hollows. Draw it as solid engraved black with a hard rolling edge, quite unlike ordinary pale smoke or cloud. No colour at all.",
 "LAMP": "LAMP: indoors at night by one oil lamp; a small pool of light on faces and hands, deep black all round it, with a thin yellow tint in the lamp and its glow only.",
 "GLOOM": "GLOOM: indoors in a ruined, shuttered house; near-darkness with one thin shaft or chink of daylight. No colour at all.",
 "GREEN": "GREEN: as DARK or GLOOM, plus a glare or flicker of vivid green light from Martian fire or vapour.",
 "RED": "RED: daylight, with a thin crimson tint used ONLY for the Red Weed, the Martian plant that chokes the land and water.",
 "DUST": "DUST: hot midday on a crowded road; a bank of white dust hangs twenty feet deep over everything, so that near figures are sharp and black and everything beyond them is grey, pale and indistinct. Dust is bare paper and light stipple, never dark. No colour at all.",
 "HAZE": "HAZE: hot, hazy daylight at sea; the horizon soft, the water bright. A thin pale blue tint in the sea and sky, and nothing else.",
}
WITH = 'If a key says "with FIRE", add a thin red-orange tint in the flames only. If it says "with GREEN", add a thin vivid green tint in the Martian smoke or flash only. If it says "with RED", add a thin crimson tint in the Red Weed only.'

def setup(ep):
    rules = [
     "One image per message. I will give the shape: landscape 3:2, square 1:1 or portrait 2:3.",
     "Style: a fine late-Victorian wood engraving or etching, like the full-page plates in an 1890s illustrated magazine. Everything is built from fine engraved lines: close parallel hatching, cross-hatching, stippling, and white lines cut out of solid black. Crisp, confident contours; realistic anatomy and proportions; careful perspective. Printed in black ink on warm off-white paper.",
     "It must never look cartoonish or like a modern comic: no bold outlines, no exaggerated faces or big eyes, no flat digital colour, no soft airbrush glow, no painterly brushwork, no grey wash, no 3D render.",
     "Light: I will give each panel one light key.\n" + "\n".join("   " + LIGHTS[k] for k in ep["lights"]) + "\n   " + WITH,
     "Colour: black ink and paper tone only, EXCEPT the colour named in the light key, laid on thinly like a single printed tint over the engraving. Never full colour.",
     "Daylight is drawn the engraver's way: bright things are bare paper, and shade is made of lines. Do not darken a daytime scene into dusk.",
     ep["period"],
     "The Martian fighting machine always matches its reference sheet: three legs, a turning hood with no face, hanging steel tentacles. Never a robot with arms or a face. It is colossal: many times taller than a house, so people beside it are tiny.",
    ] + ep.get("rules", []) + [
     "Violence is shown with Victorian restraint: no blood, no gore, no wounds. Shock is shown in poses and faces.",
     "Absolutely no text of any kind: no letters, numbers, signatures, captions, speech bubbles, borders or panel frames. Signs, newspapers and placards are shown blank or as illegible engraved lines.",
     "Every panel needs a calm, empty area where I will add words later. I will say where. Keep that area plain sky, plain wall, plain water, plain smoke or plain ground, with nothing important in it.",
     "When I attach reference sheets, keep those characters, the machine and the places exactly as they look there.",
    ]
    return (f"You are illustrating a wordless comic adapted from H. G. Wells's The War of the Worlds (1898), {ep['setting']} "
            "I will ask for one image at a time. Follow these rules for every image in this chat:\n\n"
            + "\n".join(f"{i}. {r}" for i, r in enumerate(rules, 1))
            + '\n\nReply "Ready" and wait for my first request.')

def prompt(num, p):
    pid, beat, shape, refs, zone, light, see, shot, words = p
    return (f"Panel {num}. {SHAPE_ASK[shape]}. Light: {light}. {see} {shot} "
            f"Keep {ZONE[zone]} plain and empty for words. Victorian engraving style, no text.")

def check_words(ep):
    src = open(SOURCE_TEXT).read()
    norm = lambda s: re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()
    N = norm(src); out = []
    for p in ep["panels"]:
        for w in p[8]:
            if w["type"] in ("sfx",): continue
            words = norm(w["text"]).split(); i = 0; frags = []
            while i < len(words):
                j = len(words)
                while j > i and " ".join(words[i:j]) not in N: j -= 1
                if j == i: frags.append("??" + words[i]); i += 1
                else: frags.append(" ".join(words[i:j])); i = j
            bad = [f for f in frags if f.startswith("??") or (len(f.split()) < 2 and len(frags) > 1 and len(words) > 3)]
            if len(frags) > 3 or any(f.startswith("??") for f in frags):
                out.append(f"{p[0]}: {len(frags)} pieces: " + " | ".join(frags))
    return out

def run(ep, source_file):
    here = os.path.dirname(os.path.abspath(source_file))
    P, R, parts, prefix = ep["panels"], ep["refs"], ep["parts"], ep["prefix"]
    refname = {r[0]: r[1] for r in R}
    speakers = ep["speakers"]
    attach = lambda refs: ", ".join(f"{r} {refname[r]}" for r in refs) or "nothing"
    def word_line(w):
        if w["type"] == "caption": return f"*Caption:* {w['text']}"
        if w["type"] == "sfx": return f"*Sound:* {w['text']}"
        if w["type"] == "inscription": return f"*Lettering:* {w['text']}"
        return f"**{speakers[w['speaker']]}:** {w['text']}"
    w = lambda name, text: open(os.path.join(here, name), "w").write(text)
    assert len(P) == 28, len(P)
    ids = [p[0] for p in P]; assert ids == [f"p{i:02d}" for i in range(1, 29)], ids
    for p in P:
        for r in p[3]: assert r in refname, (p[0], r)
        for x in p[8]:
            if x["type"] == "speech": assert x["speaker"] in speakers, (p[0], x["speaker"])
        base = p[5].split(",")[0].strip(); assert base in ep["lights"], (p[0], p[5])
    # 1. panel prompts, one box each
    md = []
    for i, p in enumerate(P, 1):
        part = next((t for t, s in parts if s == p[0]), None)
        if part: md.append(f"### {part}\n")
        if i in ep["fresh"]: md.append("*Fresh chat here: paste Prompt 0, then the sheets each panel lists.*\n")
        dot = "" if p[1][-1] in "?!" else "."
        md.append(f"**{i}. {p[1]}{dot}** Attach: {attach(p[3])}\n\n```\n{prompt(i, p)}\n```\n")
    w("episode-prompts.md", "\n".join(md))
    # 2. script table
    rows = ["| # | Shape | Light | Beat | Words |", "| --- | --- | --- | --- | --- |"]
    for i, p in enumerate(P, 1):
        part = next((t for t, s in parts if s == p[0]), None)
        if part: rows.append(f"|  |  |  | **{part}** |  |")
        rows.append(f"| {i} | {p[2].capitalize()} | {p[5]} | {p[1]} | {' · '.join(word_line(x) for x in p[8])} |")
    w("episode-script.md", "\n".join(rows) + "\n")
    # 3. groups of seven, one copy box per group
    g = [f"# War of the Worlds episode {ep['num']}, \"{ep['title']}\": panel prompts in groups of seven\n",
         "Start each group in a fresh chat: paste Prompt 0 first, then attach the sheets listed for that group, then paste the box.\n"]
    chunks = [P[i:i + 7] for i in range(0, 28, 7)]
    for n, ch in enumerate(chunks):
        a = n * 7 + 1
        used = [r[0] for r in R if any(r[0] in p[3] for p in ch)]
        g.append(f"## Panels {a} to {a + len(ch) - 1}\n")
        g.append(f"Attach: {attach(used)}\n")
        g.append("```\n" + "\n\n".join(prompt(a + k, p) for k, p in enumerate(ch)) + "\n```\n")
        if n < len(chunks) - 1: g.append("\n&\n\n")
    w(f"{prefix}-prompts-groups.md", "\n".join(g))
    # 4. setup prompt and the new reference sheets
    s = [f"# War of the Worlds episode {ep['num']}, \"{ep['title']}\": Prompt 0 and the reference sheets\n",
         "## Prompt 0: the house style\n", "```\n" + setup(ep) + "\n```\n", "## Sheets to reuse\n"]
    for r in R:
        if r[3] != "new": s.append(f"- {r[0]} {r[1]}: `{r[2]}.png` (made for {r[3]})")
    s.append("\n## New reference sheets\n")
    for r in R:
        if r[3] == "new":
            extra = f" Attach: {r[5]}" if len(r) > 5 and r[5] else ""
            s.append(f"**{r[0]}. {r[1]}.**{extra}\n\n```\n{r[4]}\n```\n")
    w(f"{prefix}-setup-and-sheets.md", "\n".join(s))
    # 5. comic.json for the reader (look borrowed from episode 1; word boxes are first-pass defaults)
    old = json.load(open(BASE_COMIC))
    c = {"slug": ep["slug"], "title": ep["title"], "series": ep["series"]}
    for k in ("author", "source", "work", "formatVersion", "theme", "ambient"): c[k] = copy.deepcopy(old.get(k))
    c["style"] = ep["style"]; c["artFolder"] = f"source-art/{ep['slug']}"; c["episode"] = ep["num"]
    c["theme"]["atmosphere"] = ep.get("atmosphere", "fog"); c["theme"]["tagline"] = ep["tagline"]
    c["parts"] = [{"title": t, "start": s_} for t, s_ in parts]
    c["blurb"] = ep["blurb"]; c["speakers"] = speakers
    c["voices"] = ep.get("voices", {"narrator": "The narrator, remembering"})
    c["refs"] = [{"id": r[0], "name": r[1], "file": r[2] + ".png"} for r in R]
    SPOTS = [((5, 4, 46), (23, 31)), ((49, 21, 46), (77, 48)), ((5, 38, 46), (23, 65)), ((49, 55, 46), (77, 82))]
    panels = []
    for p in P:
        pid, beat, shape, refs, zone, light, see, shot, words = p
        ws, n = [], 0
        for x in copy.deepcopy(words):
            if x["type"] == "caption":
                x["box"] = {"band": x.pop("band", "bottom" if zone == "bottom" else "top"), "x": 3, "w": 67}
            elif x["type"] == "sfx":
                x["box"] = {"x": 52, "y": 30, "w": 44, "rotate": -6}
            elif x["type"] == "inscription":
                x["box"] = {"x": 20, "y": 40, "w": 60}
            else:
                (bx, by, bw), (tx, ty) = SPOTS[min(n, 3)]
                x["box"] = {"x": bx, "y": by, "w": bw}; x["tail"] = {"x": tx, "y": ty}; n += 1
            ws.append(x)
        panels.append({"id": pid, "beat": beat, "file": f"{prefix}-{pid}.png", "shape": shape,
                       "aspect": {"wide": "3:2", "square": "1:1", "tall": "2:3"}[shape],
                       "refs": refs, "see": see, "shot": shot, "light": light,
                       "quietZone": zone, "words": ws, "media": None})
    c["panels"] = panels
    with open(os.path.join(here, "comic.json"), "w") as f:
        json.dump(c, f, indent=2, ensure_ascii=False); f.write("\n")
    # report
    from collections import Counter
    print(ep["slug"], len(P), "panels", dict(Counter(p[2] for p in P)))
    for r in R: print("  ", r[0], r[3][:5], [i for i, p in enumerate(P, 1) if r[0] in p[3]])
    for line in check_words(ep): print("  CHECK", line)

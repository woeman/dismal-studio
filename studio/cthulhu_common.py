# Shared generator for The Call of Cthulhu episodes (copy of wotw_common, Lovecraft text, sepia engraving, own light keys).
# Each episode folder has an episode-source.py that defines EP (a dict) and calls cthulhu_common.run(EP, __file__).
# It writes, next to the episode source:
#   comic.json, episode-script.md, episode-prompts.md, <prefix>-prompts-groups.md, <prefix>-setup-and-sheets.md
# and checks every caption and speech line against Lovecraft's 1928 text (if source-text/lovecraft-call-of-cthulhu-1928.txt exists).
import json, os, re, copy

SOURCE_TEXT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "texts", "call-of-cthulhu-lovecraft.txt")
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
 "DARK": "DARK: night; deep sepia-black, shapes barely seen by faint lamplight, starlight or a rim of light.",
 "MOON": "MOON: clear moonlight; dark shapes with cold pale edges, the sky a fine dark hatching.",
 "LAMP": "LAMP: indoors at night by one oil or desk lamp; a warm pool of light on faces, hands and papers, deep shadow all round it.",
 "GAS": "GAS: a city street at night under street lamps; pools of pale light on wet dark stone.",
 "RAIN": "RAIN: a wet, grey day; soft flat light, streaming windows, shining wet roads, no hard shadows.",
 "DAY": "DAY: plain daylight indoors or out; soft, clear, ordinary light.",
 "DUSK": "DUSK: the last grey light after sunset; soft, dim, shapes losing their edges.",
 "STORM": "STORM: a night sea storm; heaving black water, spray, a ship lit only by flashes of lightning.",
 "SWAMP": "SWAMP: a swamp forest at night; black water and twisted trees, lit only by distant torches and a bonfire glimpsed through the trees.",
 "SEA": "SEA: hard noon glare on an empty ocean; white sky, glittering water, small black shadows.",
 "DREAM": "DREAM: the drowned city of dreams; fog, smoky grey-black with a faint grey-green gloom, wet stone, no clear light source.",
}
WITH = ""

def setup(ep):
    rules = [
     "One image per message. I will give the shape: landscape 3:2, square 1:1 or portrait 2:3.",
     "Style: a fine monochrome engraving or etching in warm sepia and grey, like a plate in an old illustrated book. Built from fine lines: close hatching, cross-hatching and stippling. Realistic anatomy and proportions, careful perspective, deep fog and atmosphere. People and rooms on aged warm paper; the dream city in smoky grey-black.",
     "It must never look cartoonish or like a modern comic: no bold outlines, no exaggerated faces, no flat digital colour, no airbrush glow, no 3D render. No bright colour at all.",
     "Light: I will give each panel one light key.\n" + "\n".join("   " + LIGHTS[k] for k in ep["lights"]),
     ep["period"],
    ] + ep.get("rules", []) + [
     "Horror by suggestion: no blood, no gore. Fear is shown in poses, faces, scale and darkness.",
     "Absolutely no text of any kind: no letters, numbers, signatures, captions, speech bubbles, borders or panel frames. Papers, cuttings, notebooks and carvings show only blank or illegible marks.",
     "Every panel needs a calm, empty area where I will add words later. I will say where. Keep that area plain dark, plain fog, plain wall or plain water, with nothing important in it.",
     "When I attach reference sheets, keep those characters, objects and places exactly as they look there.",
    ]
    return (f"You are illustrating a wordless comic adapted from H. P. Lovecraft's The Call of Cthulhu (1928), {ep['setting']} "
            "I will ask for one image at a time. Follow these rules for every image in this chat:\n\n"
            + "\n".join(f"{i}. {r}" for i, r in enumerate(rules, 1))
            + '\n\nReply "Ready" and wait for my first request.')

def prompt(num, p):
    pid, beat, shape, refs, zone, light, see, shot, words = p
    return (f"Panel {num}. {SHAPE_ASK[shape]}. Light: {light}. {see} {shot} "
            f"Keep {ZONE[zone]} plain and empty for words. Fine monochrome sepia engraving, no text.")

def check_words(ep):
    if not os.path.exists(SOURCE_TEXT): return ["(word check skipped: " + SOURCE_TEXT + " is missing)"]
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
    g = [f"# The Call of Cthulhu episode {ep['num']}, \"{ep['title']}\": panel prompts in groups of seven\n",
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
    s = [f"# The Call of Cthulhu episode {ep['num']}, \"{ep['title']}\": Prompt 0 and the reference sheets\n",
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
    for k in ("formatVersion", "theme", "ambient"): c[k] = copy.deepcopy(old.get(k))
    c["author"] = "H. P. Lovecraft"; c["source"] = "Weird Tales, February 1928"; c["work"] = "The Call of Cthulhu"
    c["style"] = ep["style"]; c["artFolder"] = f"source-art/{ep['slug']}"; c["episode"] = ep["num"]
    c["theme"]["atmosphere"] = ep.get("atmosphere", "fog"); c["theme"]["tagline"] = ep["tagline"]
    c["parts"] = [{"title": t, "start": s_} for t, s_ in parts]
    c["blurb"] = ep["blurb"]; c["speakers"] = speakers
    c["voices"] = ep.get("voices", {"narrator": "Thurston, from his papers"})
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

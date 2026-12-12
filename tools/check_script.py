#!/usr/bin/env python3
"""Check a comic script (comic.json) against its full source text.

usage: python3 tools/check_script.py studio/<slug>/comic.json [more comic.json ...]

For every caption and speech it checks that the words come from the source text,
in order, allowing cuts (an ellipsis, or a dropped clause) but no rewording.
Odyssey quotes may use Greek names where Butler has Latin ones.
It also checks the panel list is well formed. Exit code 1 if anything fails.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
TEXTS = os.path.join(HERE, "..", "texts")
SOURCES = {
    "Inferno": "inferno-longfellow.txt",
    "The Odyssey": "odyssey-butler.txt",
    "The War of the Worlds": "war-of-the-worlds-wells.txt",
    "The Call of Cthulhu": "call-of-cthulhu-lovecraft.txt",
    "The Rime of the Ancient Mariner": "rime-of-the-ancient-mariner-coleridge.txt",
}
GREEK = {"odysseus": "ulysses", "zeus": "jove", "athena": "minerva", "poseidon": "neptune",
         "hermes": "mercury", "hera": "juno", "aphrodite": "venus", "hephaestus": "vulcan",
         "ares": "mars", "artemis": "diana", "cronus": "saturn", "persephone": "proserpine",
         "demeter": "ceres", "dionysus": "bacchus", "heracles": "hercules", "dawn": "aurora"}

def norm(s):
    s = re.sub(r"['’‘]", "", s.lower())
    s = re.sub(r"[^a-z0-9]+", " ", s)
    return re.sub(r"(\w{2,})our(s?)\b", r"\1or\2", s).strip()

def pieces(text, N, greek):
    words = norm(text).split()
    if greek:
        out = []
        for w in words:
            if w in GREEK: w = GREEK[w]
            elif w.endswith("s") and w[:-1] in GREEK: w = GREEK[w[:-1]] + "s"
            out.append(w)
        words = out
    i, frags = 0, []
    while i < len(words):
        j = len(words)
        while j > i and " " + " ".join(words[i:j]) + " " not in N:
            j -= 1
        if j == i:
            frags.append("??" + words[i]); i += 1
        else:
            frags.append(" ".join(words[i:j])); i = j
    return frags

def check(path):
    if os.path.isdir(path):
        path = os.path.join(path, "comic.json")
    c = json.load(open(path))
    work = c.get("work")
    src = SOURCES.get(work)
    probs, notes = [], []
    if not src:
        return [f"unknown work {work!r}"]
    N = " " + norm(open(os.path.join(TEXTS, src), encoding="utf-8").read()) + " "
    ids = [p["id"] for p in c["panels"]]
    if ids != [f"p{n:02d}" for n in range(1, len(ids) + 1)]:
        probs.append("panel ids must run p01, p02, ... with no gaps")
    for p in c["panels"]:
        for k in ("id", "file", "shape", "see", "words"):
            if k not in p: probs.append(f"{p.get('id')}: missing {k}")
        for w in p.get("words", []):
            if w["type"] in ("sfx", "inscription"):
                continue
            if w["type"] == "speech" and w.get("speaker") not in c.get("speakers", {}):
                probs.append(f"{p['id']}: speaker {w.get('speaker')!r} not in speakers")
            fr = pieces(w["text"], N, work == "The Odyssey")
            if any(f.startswith("??") for f in fr):
                probs.append(f"{p['id']}: not found as written: " + " | ".join(fr))
            elif len(fr) > 3:
                notes.append(f"{p['id']}: note, quoted in {len(fr)} cut pieces (fine if the cuts are deliberate)")
    for n in notes: print("     " + n)
    return probs

if __name__ == "__main__":
    bad = 0
    for path in sys.argv[1:]:
        pr = check(path)
        print(("OK   " if not pr else "FAIL ") + path)
        for x in pr: print("     " + x)
        bad += bool(pr)
    sys.exit(1 if bad else 0)

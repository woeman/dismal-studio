"""Put a 'Where every picture goes' block at the top of every non-Dante
prompt pack in studio/. Safe to re-run: it replaces its own block.
The Dante packs get the same block from make_dante_prompts.py."""
import json, glob, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START, END = "<!-- save-notes -->", "<!-- /save-notes -->"
PACKS = ("prompts.md", "prompts-in-sevens.md", "episode-prompts.md")

def block(c):
    slug, files = c["slug"], [p["file"] for p in c["panels"]]
    return f"""{START}
> **Where every picture goes** (read this before you start)
>
> - **Repo:** `woeman/dismal-studio`. Make a branch called `chatgpt/{slug}` from `main`.
> - **Panels:** save in `source-art/{slug}/` as PNG, named exactly `{files[0]}` to `{files[-1]}` (the panel number is in each prompt).
> - **New reference sheets:** save in `source-art/refs/` under the file name the sheet's heading gives (for example `pylos-ref-nestor.png`). Sheets from earlier episodes should already be there; if one is missing, say so in the PR.
> - When the batch is done, open one pull request titled `Art: {c['title']} ({slug})` into `main`. Do not merge it.
> - If you can't push to GitHub, put the PNGs in a zip called `{slug}.zip` and save it in Google Drive under **Dismal Comics › {c['series'].split(',')[0]} › {slug}**.
> - Never edit `comic.json`, `comics/`, `assets/`, `app.js` or `sw.js`. Full rules: `AI-GUIDE.md` at the top of the repo.
{END}

"""

n = 0
for cj in sorted(glob.glob(os.path.join(ROOT, "studio/*/comic.json"))):
    d = os.path.dirname(cj)
    if os.path.basename(d).startswith("dante-"):
        continue
    c = json.load(open(cj))
    for f in sorted(os.listdir(d)):
        if not (f in PACKS or f.endswith("-prompts-groups.md") or f.endswith("-setup-and-sheets.md")):
            continue
        p = os.path.join(d, f)
        t = open(p).read()
        t = re.sub(re.escape(START) + ".*?" + re.escape(END) + "\n\n", "", t, flags=re.S)
        lines = t.split("\n", 1)
        t = lines[0] + "\n\n" + block(c) + (lines[1].lstrip("\n") if len(lines) > 1 else "")
        open(p, "w").write(t); n += 1
print("updated", n, "packs")

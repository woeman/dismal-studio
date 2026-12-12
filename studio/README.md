# Studio: scripts and prompt packs for episodes not yet drawn

Each folder here is one episode with a finished script (`comic.json`, quoting the source text in `../texts/`) and a ChatGPT prompt pack. When its art arrives in `source-art/<slug>/`, the episode moves to `comics/<slug>/` and goes live.

- **How to make the art, and where to save it:** [`../AI-GUIDE.md`](../AI-GUIDE.md)
- **One ready-to-paste ChatGPT prompt per episode:** [`CHATGPT-PROMPTS.md`](CHATGPT-PROMPTS.md)

| Series | Folders | Pack to open |
|---|---|---|
| Inferno, Cantos I, II and XIV to XXXIV | `dante-*` (23) | `prompts.md` |
| The Odyssey, Books I to VIII, the Lotus-Eaters from Book IX, and Books XIII to XXIV | `odyssey-*` (9) | `prompts-in-sevens.md` (the full pack with notes is `prompts.md`, the script is `script.md`) |
| The War of the Worlds, all but Chapters X and XI | `wotw-*` (12) | `<prefix>-setup-and-sheets.md`, then `<prefix>-prompts-groups.md` |
| The Call of Cthulhu, Chapter III | `cthulhu-sea` | `cthulhu3-setup-and-sheets.md`, then `cthulhu3-prompts-groups.md` |

## Rebuilding

- Odyssey: `python3 studio/odyssey-<name>/source.py` (uses `odyssey_epgen.py`).
- War of the Worlds and Cthulhu: `python3 studio/<slug>/episode-source.py` (uses `wotw_common.py` or `cthulhu_common.py`).
- Inferno: `python3 tools/make_dante_prompts.py` rebuilds every Inferno pack from its `comic.json`.
- After rebuilding any non-Inferno pack, run `python3 tools/add_save_notes.py` to put the save instructions back at the top.
- Check quotes with `python3 tools/check_script.py studio/<slug>`.

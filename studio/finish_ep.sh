#!/bin/sh
# usage: finish_ep.sh <slug> <prefix>  -> regenerate and stage files for the Mac
cd /mnt/project-files/comics/$1 && python3 source.py && cp prompts-in-sevens.md $2-prompts-in-sevens.md && mkdir -p ../../reader/comics/$1 && cp comic.json ../../reader/comics/$1/ && rm -rf ../__pycache__ && grep "^\*\*Panels" prompts-in-sevens.md

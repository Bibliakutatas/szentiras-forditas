#!/bin/bash
python3 fix_names.py
python3 linkify_md.py
export NO_MKDOCS_2_WARNING=1
python3 audit.py
python3 build_lexicon.py
python3 build_llms.py
git add -A
git commit -m "Beta audit javitasok es szotar frissitese"
git push
mkdocs gh-deploy

#!/usr/bin/env python3
"""Put the songs in songs/ into index.html, for Edit set list -> + Ready-made songs.

    python3 tools/ready_songs.py

They are inside the page because Chrome doesn't let a page opened from a file (file://) fetch other files.
Run it after adding or changing a song. The menu lists them by file name. Standard library only.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
songs = {}
for f in sorted(os.listdir(os.path.join(ROOT, "songs")), reverse=True):
    if f.endswith(".progression"):
        songs[f[:-len(".progression")]] = json.load(open(os.path.join(ROOT, "songs", f), encoding="utf8"))
line = "const READY_SONGS = " + json.dumps(songs, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/") + ";"
page = os.path.join(ROOT, "index.html")
text = open(page, encoding="utf8").read()
text, n = re.subn(r"^const READY_SONGS = .*$", lambda m: line, text, flags=re.M)
if n != 1:
    raise SystemExit("index.html needs exactly one 'const READY_SONGS = ' line, found %d" % n)
open(page, "w", encoding="utf8").write(text)
print("in the page:", ", ".join(songs))

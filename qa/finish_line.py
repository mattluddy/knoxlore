#!/usr/bin/env python3
"""Count finished stories for the goal tracker, and list the unfinished ones.

A story is finished when it has 850 words or more, a real picture (not a drawing) and two or more sources.
Run from anywhere after a build:
    python3 qa/finish_line.py                 prints three lines for "Progress bars" on the Notion page "Updates and fixes"
    python3 qa/finish_line.py unfinished.csv  also writes the list that the tracker shows
"""
import csv
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ED = ROOT / "editorial"
GOAL, FILE_LIMIT, WORDS = 1500, 10000, 850
# A new story is an article, a page and up to three picture files. A picture alone is up to three files.
PER_STORY, PER_PICTURE = 5, 3

rows = [l.split("|") for l in (ED / "topics.tsv").read_text().split("\n") if "|" in l and not l.startswith("slug|")]
unfinished, no_picture = [], 0
for r in rows:
    slug, title = r[0], r[4]
    words = len((ED / "articles" / f"{slug}.txt").read_text().split())
    figure = re.search(r"<figure.*?</figure>", (ROOT / "site/stories" / slug / "index.html").read_text(), re.S)
    caption = figure and re.search(r"<figcaption.*?</figcaption>", figure.group(0), re.S)
    picture = bool(caption) and "Illustration · KnoxLore" not in re.sub("<[^>]+>", " ", caption.group(0))
    no_picture += not picture
    needs = [n for n, missing in (("length", words < WORDS), ("picture", not picture),
                                  ("second source", len(r[6].split(";")) < 2)) if missing]
    if needs:
        unfinished.append((title, words, ", ".join(needs), f"https://knoxlore.com/stories/{slug}/"))

live, done = len(rows), len(rows) - len(unfinished)
files = len(subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.splitlines())
end = files + max(GOAL - live, 0) * PER_STORY + no_picture * PER_PICTURE
print(f"- Finished stories: {done:,} of {GOAL:,} (started at 630 of 1,500). "
      f"Finished means {WORDS} words or more, a real picture and two or more sources.")
print(f"- Stories live: {live:,} of {GOAL:,} (started at 1,058 of 1,500).")
print(f"- Project files: {files:,} of {FILE_LIMIT:,}. A hard limit, not a goal. About {end:,} at {GOAL:,} finished stories.")

if len(sys.argv) > 1:
    unfinished.sort(key=lambda u: (u[2].count(","), u[2], u[0]))
    with open(sys.argv[1], "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["story", "words", "needs", "address"])
        w.writerows(unfinished)

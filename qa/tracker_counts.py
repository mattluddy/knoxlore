#!/usr/bin/env python3
"""Print the progress-bar lines for the goal tracker.

The tracker chart reads them from the Notion page "Updates and fixes".
Run from the repository root after a build. Format: `- Name: N of T (started at S of ST).`
"""
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
ED = ROOT / "editorial"
GOAL = 1500
FILE_LIMIT = 10000


def table(name):
    return [l.split("|") for l in (ED / name).read_text().split("\n") if "|" in l]


rows = [r for r in table("topics.tsv") if r[0] != "slug"]
slugs = [r[0] for r in rows]
total = len(rows)
words = [len((ED / "articles" / f"{s}.txt").read_text().split()) for s in slugs]
full = sum(w >= 850 for w in words)


def band(low, high):
    return sum(low <= w < high for w in words)


pinned = {r[0] for r in table("places.tsv")}
placey = [r[0] for r in rows if r[1] in ("Places", "Lost Knoxville", "Haunted Knox")]
days = {r[0] for r in table("anniversaries.tsv") if r[3] in set(slugs)}
sourced = sum(len(r[6].split(";")) > 1 for r in rows)

no_picture = drawings = other = 0
for slug in slugs:
    page = (ROOT / "site" / "stories" / slug / "index.html").read_text()
    figure = re.search(r"<figure.*?</figure>", page, re.S)
    caption = figure and re.search(r"<figcaption.*?</figcaption>", figure.group(0), re.S)
    if not caption:
        no_picture += 1
        continue
    text = re.sub("<[^>]+>", " ", caption.group(0))
    if "Illustration · KnoxLore" in text:
        drawings += 1
    elif re.search(r"aerial|from the air|\bmaps?\b|sanborn|quadrangle|topographic|newspaper|clipping|title page|\bpage \d|printed|notice|advertisement",
                   text.split("·")[0].lower()):
        other += 1

files = len(subprocess.run(["git", "ls-files"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.splitlines())

print(f"- Fleshed-out stories toward the {GOAL:,} goal: {full:,} of {GOAL:,} (started at 898 of 1,500). "
      f"Counts stories of 850 words or more. Needs {max(GOAL - total, 0):,} new stories and {total - full:,} existing ones lengthened, "
      f"with the project kept under {FILE_LIMIT:,} files ({files:,} now).")
print(f"- Stories of 850 words or more: {full:,} of {total:,} (started at 660 of 1,058). "
      f"Still short: {band(0, 600)} under 600 words, {band(600, 750)} at 600 to 749, {band(750, 850)} at 750 to 849.")
print(f"- Place stories with a map pin: {sum(s in pinned for s in placey)} of {len(placey)} (started at 233 of 417). "
      "Private homes, graves and wild caves are left off on purpose.")
print(f"- Stories led by something other than a map, aerial or printed page: {total - no_picture - other:,} of {total:,} "
      "(started at 869 of 1,058). An estimate from caption wording. In some stories a map or page is the right picture.")
print(f"- Calendar days with a This Day entry: {len(days)} of 366 (started at 322 of 366).")
print(f"- Stories with two or more sources: {sourced:,} of {total:,} (started at 991 of 1,058).")
print(f"- Stories with a real picture, not a drawing: {total - no_picture - drawings:,} of {total:,} (started at 1,037 of 1,058). "
      f"{no_picture} newest stories have no picture yet; {drawings} still use a drawing.")

#!/usr/bin/env bash
# Box only: refresh this repo's snapshot from the working folder. Read-only on the source side.
set -euo pipefail
SRC="${SRC:-/home/ubuntu/work/prompthack-viran/hackathon}"
DST="$(cd "$(dirname "$0")/.." && pwd)"
r() { rsync -a --delete "$@"; }
mkdir -p "$DST"/{lab,signals/proof,submission/v3,deck,film/assets/fonts}
cp "$SRC"/{BRIEF.md,VIRAN-ANSWERS.md,SIGNALS.md} "$DST"/
r --include='*.md' --exclude='*' "$SRC/signals/" "$DST/signals/"
r --include='*.md' --exclude='*' "$SRC/signals/proof/" "$DST/signals/proof/"
r --exclude='WRITEUP.html' "$SRC/submission/v3/" "$DST/submission/v3/"
cp "$SRC/submission/AUDIT.md" "$DST/submission/"
cp "$SRC"/deck/{NOTES.md,QA.md,deck.pdf} "$DST/deck/"
r "$SRC/film/assets/fonts/" "$DST/film/assets/fonts/"
# the lab: code, signal files, cards, notes. Not the tender index (lab/corpus, lab/corpus_extra: release download), not scratch.
# signals/team and signals/tested belong to this repo, so --delete must not touch them.
# lab/signals is a symlink on the box (the data lives on the bulk disk), so it is copied in its own step below.
r --exclude='corpus' --exclude='corpus_extra' --exclude='/signals' --exclude='tmp' --exclude='shots' --exclude='shotwork' --exclude='__pycache__' --exclude='BENCH_READY' \
  --filter='P signals/' --filter='P candidates/' --filter='P cards/' --filter='P tmp/' "$SRC/lab/" "$DST/lab/"
# signals/w4 (the fourth wave, 19 GB of raw extracts) is too big for git and stays on the box.
r --exclude='__pycache__' --exclude='/w4' --filter='P team/' --filter='P tested/' --filter='P candidates/' "$SRC/lab/signals/" "$DST/lab/signals/"
mkdir -p "$DST/lab/tmp" "$DST/lab/signals/team"
# team copy: drop the notes about the box and other projects from the brief; organisations only, so no e-mail addresses in the text files
sed -i '/^## What we already have that fits/,$d' "$DST/BRIEF.md"
grep -rIlE '[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,}' "$DST" --include='*.md' --include='*.json' --include='*.csv' --include='*.txt' --exclude-dir=.git --exclude-dir=team | xargs -r sed -i -E 's/[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[A-Za-z]{2,}/[e-mail removed]/g'
# rebuild the two views so they also hold what was scored in this repo
( cd "$DST" && python3 lab/build_site.py >/dev/null && python3 team/results_table.py )
date -u '+%-d %b %Y %H:%M UTC' > "$DST/team/SNAPSHOT"

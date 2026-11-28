#!/bin/bash
# Signal Lab: score every signal file. Usage: bash lab/run_all.sh [parallel jobs, default 2; each uses LAB_THREADS, default 8]
# Only files whose card is older than the bench or the signal file are run again; FORCE=1 runs everything.
cd "$(dirname "$0")/.."
mkdir -p lab/tmp lab/cards
for f in lab/signals/fresh/*.json lab/signals/existing/*.json; do   # finder candidates (lab/signals/candidates/) are scored by lab/find.py itself
  [ -e "$f" ] || continue
  c=lab/cards/$(basename "$f")
  if [ -n "$FORCE" ] || [ ! -e "$c" ] || [ lab/bench.py -nt "$c" ] || [ "$f" -nt "$c" ]; then echo "$f"; fi
done | LAB_THREADS=${LAB_THREADS:-8} xargs -r -P ${1:-2} -I{} sh -c 'nice -n 10 python3 lab/bench.py {} --quiet 2>lab/tmp/err-$(basename {} .json).log || echo "FAILED {}"' > lab/tmp/_last_run.txt
python3 - <<'E'
import glob, json
rows = []
for p in sorted(glob.glob("lab/cards/*.json")):
    c = json.load(open(p))
    if "verdict" not in c: continue
    b = c["baseline"]; l = b.get("lift_vs_random_days") or {}
    rows.append("%-8s %-48s n=%-6s hit=%-7s random=%-7s lift=%-5s lead=%-6s caught=%s" % (c["verdict"], c["id"][:48], c["hit_rate"]["of"], c["hit_rate"]["rate"], b.get("same_orgs_random_days"), l.get("lift"), c["lead_days"].get("median"), c["coverage"].get("share_caught")))
open("lab/cards/_summary.txt", "w").write("\n".join(sorted(rows)) + "\n")
E
grep FAILED lab/tmp/_last_run.txt; wc -l < lab/cards/_summary.txt

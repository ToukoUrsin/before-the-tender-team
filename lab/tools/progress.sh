#!/bin/bash
# Signal Lab: what the running batch has left, and the cards written since marker file $1
cd "$(dirname "$0")/../.."
date -u +%H:%M
n=0; for f in lab/signals/fresh/*.json lab/signals/existing/*.json; do c=lab/cards/$(basename $f); if [ ! -e $c ] || [ lab/bench.py -nt $c ] || [ $f -nt $c ]; then n=$((n+1)); fi; done; echo stale $n
ps -eo etimes,args | grep "[b]ench.py lab/signals" | grep -v "sh -c" | awk '{print $1"s", $(NF-1)}'
[ -n "$1" ] && python3 - "$1" <<'E'
import json, sys, os, glob
t = os.path.getmtime(sys.argv[1])
rows = []
for p in glob.glob('lab/cards/*.json'):
    if os.path.getmtime(p) < t: continue
    c = json.load(open(p))
    if 'verdict' not in c: continue
    b = c['baseline']; l = b.get('lift_vs_random_days') or {}
    rows.append('%-8s %-44s n=%-5s hit=%-6s rnd=%-6s lift=%-5s lead=%-6s | %s' % (c['verdict'], c['id'][:44], c['hit_rate']['of'], c['hit_rate']['rate'], b.get('same_orgs_random_days'), l.get('lift'), c['lead_days'].get('median'), '; '.join(w.replace('fails: ','').split(' (')[0][:34] for w in c['why'])[:110]))
print('\n'.join(sorted(rows)))
E

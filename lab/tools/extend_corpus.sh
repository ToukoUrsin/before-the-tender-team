#!/bin/bash
# Extend the tender corpus back to 2021-01 (TED monthly packages, same source and parser as the 2023-2026 mirror).
# Written to its own root so the shared mirror (3,296,399 notices) stays as other lanes cite it.
R=/bulk2/runs/prompthack-viran/work/w3-lab/ted_ext
mkdir -p $R/dl
cd /tmp
fetch() { m=$1; f=$R/dl/$m.tar.gz; [ -s $f ] || { curl -sf --retry 3 -o $f.part https://ted.europa.eu/packages/monthly/$m && mv $f.part $f; }; [ -e $R/done-$m ] || { nice -n 10 /bulk2/runs/prompthack-viran/venv/bin/python -I /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/ted-mirror/parse.py $f monthly $R && touch $R/done-$m && rm -rf $R/text; }; }
export -f fetch; export R
for y in 2021 2022; do for m in 01 02 03 04 05 06 07 08 09 10 11 12; do echo $y-$m; done; done | xargs -P 6 -I{} bash -c 'fetch {}'
echo ALLDONE

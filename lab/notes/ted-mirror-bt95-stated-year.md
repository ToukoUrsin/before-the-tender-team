# ted-mirror-bt95-stated-year
- Events: rerun of signals/proof/ted-mirror/bt95_year.py's cohort query on /bulk2/runs/prompthack-viran/ted (the earlier run saved only the medtech pairs, work/ted-mirror/bt95_medtech_pairs.csv).
- 2055 notices; 1072 name 2025 (earlier file said 1,072), the rest name 2026.
- Date = TED publication date. The year is the smallest 20xx in the text that is later than the publication year: a plain regex, so a contract end year is read as a next-call year too.
- Earlier claim: stated 2025: 466/1,072 (43%) had their NEXT same-buyer same-CPV4 competition in 2025; 163 came earlier. The earlier measure looked only at the first follow-up more than 90 days after the signal; the bench counts any matching call in the stated year, so its rate can be higher.
- Skeptic: overlaps with recurrence-bt95-any-dated-text (kind=year). The recurring flag alone showed no lift (31.0% vs 34.2%).
- Bench (card written 16:47 UTC on 2026-11-28): DEAD. 1072 of 2055 signals scoreable; a matching tender followed 71% (757/1072); same organisations on random days 74%; lift 0.96 (0.91 to 1.01); median lead 330.0 days. Difference from the earlier claim: earlier 43% (466/1,072) called a working forecast; bench 71% (757/1072) on the same count of signals but 74% on random days: a year-wide window in the same CPV group is filled by routine, no lift.

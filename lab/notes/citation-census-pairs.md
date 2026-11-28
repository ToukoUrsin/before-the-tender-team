# citation-census-pairs
- Events: the citation-census rows of /home/ubuntu/work/prompthack-viran/hackathon/submission/proof_table.csv (11 pairs, 11 distinct signals). Matched pairs only: events_complete=false, no hit rate.
- Date = date of the cited document as read from the tender text by regex; found by reading backwards from tenders, so by construction every event is a hit.
- The census output (hits.parquet, ranked.md under /bulk2/runs/prompthack-viran/work/citation-census/) lists citing TENDERS, not source registers: no complete event list exists. This is a method for finding sources, not a signal.
- The rule has no object filter beyond what is stated (pairs were matched by hand or by text citation), so the bench can check dates and whether the tenders exist in the TED copy, not predictive power.
- 9 of 11 events have no web link for the cited document; their url field is the path of the earlier write-up.
- Bench (card written 16:51 UTC on 2026-11-28): PARTIAL. 3 of 11 signals scoreable; a matching tender followed 100% (3/3); same organisations on random days 79%; lift 1.22 (0.60 to 2.52); median lead 45.0 days. Difference from the earlier claim: hits-only list (events_complete=false), so the bench cannot give a hit rate; it only shows that these organisations publish such tenders anyway on 79% of random days. No test of the idea.

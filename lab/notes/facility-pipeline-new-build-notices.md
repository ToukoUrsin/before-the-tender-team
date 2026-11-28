# facility-pipeline-new-build-notices
- Events: rebuilt from /bulk2/runs/prompthack-viran/work/facility-pipeline/ted/works.parquet (9,809 notices, step1_extract.py) with the NEWT/MED title filter of step3_calendar.py; first notice per buyer.
- 437 buyers; 248 with the first notice from 2024-07 (the earlier forward list had 345 buyers, same filter, that period only).
- Date = TED publication date. event.id = TED number of the works/design notice; the equipment tender must be another notice.
- Earlier claim: no hit rate. 57 facility x class links by a shared rare two-word phrase plus a 'new' word; leads short and censored (imaging median 244 days).
- Difference here: the bench cannot require the shared building phrase, so the rule asks only for equipment CPV plus a new-build word in the tender text. That is looser than the earlier link and will count unrelated purchases of big hospital groups.
- Skeptic: one event per buyer, not per building; a hospital group with three new buildings is one event. Some first notices are result notices of works contracts.
- Bench (card written 16:54 UTC on 2026-11-28): PARTIAL. 239 of 437 signals scoreable; a matching tender followed 24% (57/239); same organisations on random days 19%; lift 1.23 (0.87 to 1.73); median lead 235.0 days. Difference from the earlier claim: earlier no rate (57 hand links); bench 24% (57/239) vs 19% on random days (lift 1.23, interval includes 1) and below matched organisations without the signal: the loose equipment rule does not separate new-building purchases.

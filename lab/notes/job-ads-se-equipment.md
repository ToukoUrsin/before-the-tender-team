# job-ads-se-equipment
- Events: /bulk2/runs/prompthack-viran/work/job-ads/full_sig_u.json (output of signals/proof/job-ads/scan_full.py over the full JobTech dumps; 61 adverts de-duplicated to distinct sentences).
- 39 adverts. The split into procurement vs installation verbs is my regex on the sentence (the earlier file counted 8 procurement-verb adverts about equipment after dropping noise by hand; this file keeps the noise).
- Date = publication_date in the archive. org_id = Swedish organisation number of the employer.
- Earlier claim: 3 of 5 checkable procurement-verb adverts led the tender (160, 338, 492 days). Tiny sample.
- Skeptic: the employer is the whole region (e.g. Region Stockholm), which tenders medical equipment constantly, so a same-org match without the object regex is meaningless; the object regex is a term list I wrote, not the hand match of the earlier run.
- Bench (card written 16:56 UTC on 2026-11-28): PARTIAL. 5 of 39 signals scoreable; a matching tender followed 80% (4/5); same organisations on random days 89%; lift 0.91 (0.50 to 1.64); median lead 36.0 days. Difference from the earlier claim: earlier '3 of 5'; bench 80% (4/5) of the 5 with a closed window, 89% on random days: big regions buy equipment and software constantly, no lift.

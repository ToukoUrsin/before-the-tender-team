# vn-contractor-selection-plans-medical-equipment
- Family plans-latam-asia, Vietnam part. Events: /bulk2/runs/prompthack-viran/work/plans-latam-asia/vn/plans_all.json (993 plan records from the portal search) restricted to the 89 plans whose number was looked up in res6.json and answered.
- Date: the portal's publicDate of the plan (latest version; a first version may be older).
- Tender side is the same portal, not TED: lab/corpus_extra/vn-tender-notices-matched-plans.jsonl (122 notices returned by the plan-number lookups, matched only, corpus_extra_complete=false).
- Join: the plan number (PL26...) is a field of the notice record: exact shared identifier.
- Earlier claim: PROVEN for Vietnam, 83 of 89 (93%), median 3 days.
- Not converted: Brazil (the earlier run kept only matched plan-line and tender pairs, br_pairs_eq.csv; the join is buyer unit plus catalogue code, there is no shared number, and the full plan and tender downloads are 300 MB of raw pages that could not be re-joined in the time available).
- Window is 27 days because the plans are dated 26 to 31 October 2026 and the notice lookups end 27 November 2026; a longer window would not be closed.
- Skeptic: a days-ahead alarm; the plan is the first step of the same procedure, so the link is bookkeeping; the cohort is the 90 most recent plans of one month, not all 211.
- Bench verdict (card of 28 Nov, read 17:20 UTC): PARTIAL. 89 of 89 signals scoreable; 69 of 89 followed (77.5%), median lead 5 days. Earlier claim: PROVEN (Vietnam), PARTIAL (Brazil). Main difference: a days-ahead signal: the plan is followed almost always but the median lead is a few days, under the 30 days a PROVEN verdict needs; the notice file holds matched notices only, and some plan numbers were already in a notice on or before the date of the plan version kept.

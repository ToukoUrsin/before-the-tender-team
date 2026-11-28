# co-annual-purchase-plan-equipment-2026
- Family global-plans (Colombia; Paraguay has no plan publication date, Brazil and China were blocked, so no files for them).
- Events: /bulk2/runs/prompthack-viran/work/global-plans/co_paa_medlab.csv (192,863 plan lines with UNSPSC 41/42), cohort = year 2026, equipment filter, COP 100m+: 2560 lines.
- Date: fecha_version of the latest plan version (a line may be older than that; a plan re-issued after the tender gets a date after the tender).
- Tender side is SECOP II, not TED: lab/corpus_extra/co-secop2-medlab-processes.jsonl (78500 processes), with the linked plan line ids from co_joined.csv.
- Earlier claim: 63% of such lines linked to a process, median lead at least 104 days.
- Skeptic: the link is written into the plan record by the buyer when the process is created, so it is bookkeeping, not an outside match; most linked processes are direct contracts, competitive ones are few (77 dateable); the version-date problem makes many pairs look like "tender before signal".
- Count check: the earlier write-up counted 3,951 such lines; this file has 2,560 distinct line ids from the same extract with the filter as written above (the extract repeats a line once per UNSPSC code, 6,099 rows), 1,247 of them linked to a medical or lab process in co_joined.csv.
- Bench verdict (card of 28 Nov, read 17:20 UTC): DEAD. 66 of 2560 signals scoreable; 20 of 66 followed (30.3%), median lead 44 days. Earlier claim: PROVEN (Colombia). Main difference: 84% of linked lines have the process on or before the plan date, because the open data keeps only the date of the latest plan version; the 63% link rate claimed is bookkeeping and cannot be shown to be ahead of the tender.

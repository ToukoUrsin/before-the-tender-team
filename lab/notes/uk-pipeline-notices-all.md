# uk-pipeline-notices-all
- Events: proof/anglo-pipelines/fts_ocids.csv (one row per OCID, built by proof/anglo-pipelines/build.py from the OCDS files in /bulk2/runs/prompthack-viran/work/anglo-pipelines/odr/2025.jsonl.gz and 2026.jsonl.gz). 8526 events = every procurement with a UK1 notice; 1314 of them have a UK4 dated after the UK1 in the same file.
- Date: datePublished of the first UK1 notice (register date, exact).
- Tender side is Find a Tender, not TED: lab/corpus_extra/uk-fts-notices.jsonl holds the first UK2/UK3/UK4/UK5/UK6 notice of every procurement in the same files (complete for Procurement Act notices since 2025-02-24).
- Join: identifier = OCID, which the register itself assigns to both notices. This is a bookkeeping link, so "hit" means the buyer went on to tender, not that an outsider matched text.
- Earlier claim: 108 of 484 med/lab lines followed by UK4, median 185 days; NHS Supply Chain 61%.
- Skeptic: the regime started Feb 2025, so most lines are right-censored; framework call-offs never get a UK4; title/CPV are from the latest compiled record, not the UK1 text; several UK1s were filed the day before the UK4 (window starts at day 1, such same-week pairs still count).
- Bench verdict (card of 28 Nov, read 17:20 UTC): PROVEN. 5210 of 8526 signals scoreable; 739 of 5210 followed (14.2%), median lead 142 days. Earlier claim: PROVEN. Main difference: no earlier number for all sectors; 14% followed, median lead 142 days; passes every fixed threshold of the tightened bench.

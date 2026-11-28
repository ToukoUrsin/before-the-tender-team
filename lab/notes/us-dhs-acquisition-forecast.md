# us-dhs-acquisition-forecast
- Events: /bulk2/runs/prompthack-viran/work/us-forecasts/apfs_title_matches.json (one row per forecast record, from the archived copies in us-forecasts/apfs/). 6479 records with a publish date.
- Date: the register's publish_date; an archive copy exists for each record.
- Tender side is SAM.gov: lab/corpus_extra/us-sam-notices-matched-apfs.jsonl (536 matched notices only, corpus_extra_complete=false).
- Join: exact forecast number quoted in the notice. Only a handful of notices quote it, so the identifier rule will show a very low hit rate; the 552 title matches of the earlier run are in the corpus without an id and do not count under this rule.
- Earlier claim: PARTIAL, 18 exact pairs and 552 title pairs of 6,644 records.
- Skeptic: not medical (DHS buys IT, services, security equipment); the VA imaging-room part of this family (the medtech one) was hand-read from budget volumes and is not converted.
- Bench verdict (card of 28 Nov, read 17:20 UTC): PARTIAL. 4570 of 6479 signals scoreable; 17 of 4570 followed (0.4%), median lead 115 days. Earlier claim: PARTIAL. Main difference: 17 of 4,570 scoreable forecast records (0.4%) are followed by a notice quoting the forecast number, in line with the 18 exact pairs claimed; the 552 title matches of the earlier run do not count under an exact-identifier rule.

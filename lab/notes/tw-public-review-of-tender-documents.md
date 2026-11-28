# tw-public-review-of-tender-documents
- Events: /bulk2/runs/prompthack-viran/work/east-asia-prespec/tw_read.json (1,263 search rows, 168 distinct buyer + case number from 2023 on). Date = first day of the review period (the register prints it).
- Tender side is Taiwan's PCC, not TED: lab/corpus_extra/tw-pcc-tenders-matched.jsonl = 632 tender notices from tw_read_matched.json, found by case-number lookup (matched only, corpus_extra_complete=false).
- Join: the case number is kept by the register from review to tender (exact shared identifier).
- Earlier claim: 89 of 98 medical/lab reviews followed (91%), median 18 days; this file keeps all keyword hits including non-medical buyers (earlier: 130 of 152).
- Skeptic: short lead (2 to 5 weeks); the review is itself a procurement step, so the link is close to bookkeeping; reviews started after mid-October 2026 are right-censored.
- Bench verdict (card of 28 Nov, read 17:20 UTC): PARTIAL. 125 of 168 signals scoreable; 102 of 125 followed (81.6%), median lead 17.5 days. Earlier claim: PROVEN. Main difference: 82% against 86 to 91% claimed, same lead (about 18 days), which is under the 30 days needed; tender file is matched-only, so no baseline.

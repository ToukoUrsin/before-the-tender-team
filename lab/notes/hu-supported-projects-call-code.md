# hu-supported-projects-call-code
- Events: /bulk2/runs/prompthack-viran/work/cee-fund-registers/hu/szt_plusz.json (21,152 rows downloaded 28 Nov 2026 from the register's public JSON backend). All rows with a decision date are kept.
- Date: support decision date; publication day of old rows is not proven (no archive checked) -> "estimated".
- Join: organisation (beneficiary name as printed, usually upper case) + per-event regex = the call code. TED notices quote CALL-YYYY-NNNNN; the register has no serial, so several projects of one beneficiary in one call are indistinguishable.
- If the bench regex only reads title and description, notices that give the code only in the EU-funds field will be missed.
- Earlier claim: 213 backward pairs, median 308 days (177 ambiguous); 36 unique pairs median 447 days. No forward rate existed before.
- Skeptic: most rows are firms and small grants that never tender on TED; expect a very low hit rate. Recovery-plan (RRF) codes are not in this register.
- Bench verdict (card of 28 Nov, read 17:20 UTC): DEAD. 1680 of 21152 signals scoreable; 18 of 1680 followed (1.1%), median lead 537.5 days. Earlier claim: PARTIAL. Main difference: few beneficiaries are TED buyers and 1.1% of the 1,680 scoreable grants are followed by a tender naming the call code; the earlier PARTIAL rested on matched pairs only.

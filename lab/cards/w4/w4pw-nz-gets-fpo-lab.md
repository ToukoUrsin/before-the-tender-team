# PARTIAL: New Zealand: future procurement opportunities on GETS, lab

**Idea.** New Zealand agencies publish a "Future Procurement Opportunity" (FPO) on GETS to warn the market of a tender to come; when the tender is published the agency links it on the FPO page as a related tender.
**Rule.** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** GETS (New Zealand Government Electronic Tenders Service), future procurement opportunities

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: enough signals (9 scoreable signals (need 30)); fails: hit rate (22%, 95% interval 6.3% to 55% (lower end must reach 10%)); fails: lead time (median 10.5 days (need 30)); fails: holds after the cut date (cut 2022-08-10: before 0% (0 of 6), after 67% (2 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 12 in the file, 9 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 2 of 9 (95% interval 6.3% to 55%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 0 of 3 codes ever seen in a notice |
| Lead time (signal to tender) | median 10.5 days; middle half 7.8 to 13.2; 0% at least 30 days ahead (n=2) |
| Real tenders in scope | 14; caught 3 (21%); missed 11 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 9 | 22% (2) | 21% (3 of 14) | n/a |
| balanced | 365 | 9 | 22% (2) | 21% (3 of 14) | n/a |
| wide | 730 | 8 | 12% (1) | 21% (3 of 14) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- FAIL **enough signals**: 9 scoreable signals (need 30)
- FAIL **hit rate**: 22%, 95% interval 6.3% to 55% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 3 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 8 of 12 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 10.5 days (need 30)
- FAIL **holds after the cut date**: cut 2022-08-10: before 0% (0 of 6), after 67% (2 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 3. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (50%). Signals dated by an archive copy or an estimate: 12. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 3; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-08-10: before 0% (0 of 6), after 67% (2 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 6 organisations in the signals, 5 found as buyers in the corpus (4 exact name, 0 by name inside name, 1 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-06: Ministry of Defence, Future Procurement Opportunity - Ministry of Defence - ASMP Training Device Qualification Solution | 41000000 - Laboratory and Measuring and Observing and Testing Equipment 46200000 | open Q2 2024 | indicative release Q2 2024 | value - | Awaiting approval (29315887). [source](https://web.archive.org/web/20240506020215/https://www.gets.govt.nz/FutureProcurementOpportunitiesIndex.htm)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2025-05-06.  
  **Happened** 2024-05-22, 16 days later: Ministry of Defence, Ministry of Defence - ASMP Training Device Qualification Solution. [gets-nz:29448983](https://www.gets.govt.nz/MD/ExternalTenderDetails.htm?id=29448983)
- **Saw** 2025-08-14: New Zealand Transport Agency (Waka Kotahi) - HISTORIC, Cadastral Survey | 41000000 - Laboratory and Measuring and Observing and Testing Equipment 72000000 | open Q3 2025 | indicative release Q3 2025 | value $250K - $500K | Awaiting approval (32229493). [source](https://web.archive.org/web/20250814050906/https://www.gets.govt.nz/FutureProcurementOpportunitiesIndex.htm)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2026-08-14.  
  **Happened** 2025-08-19, 5 days later: New Zealand Transport Agency (Waka Kotahi) - HISTORIC, Measuring Distances Point2Point for Average Speed Systems. [gets-nz:32302248](https://www.gets.govt.nz/NZTAHNO/ExternalTenderDetails.htm?id=32302248)

Signals with no tender (false alarms): 2020-10-20 HealthSource New Zealand Limited (23444012); 2021-03-03 University of Auckland (23996221); 2021-08-29 University of Auckland (24733336).
Tenders with no signal (misses): [gets-nz:35390174](https://www.gets.govt.nz/NZTAHNO/ExternalTenderDetails.htm?id=35390174) 2026-11-02; [gets-nz:35310469](https://www.gets.govt.nz/NZTAHNO/ExternalTenderDetails.htm?id=35310469) 2026-10-23; [gets-nz:34183463](https://www.gets.govt.nz/MPI/ExternalTenderDetails.htm?id=34183463) 2026-05-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-05 to 2026-11-27; plus lab/corpus_extra/w4pw-nz-gets-related-tenders.jsonl (119 tenders). Thresholds: lab/bench.py, top of file.

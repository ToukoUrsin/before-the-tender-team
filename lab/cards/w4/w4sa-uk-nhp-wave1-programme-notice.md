# PARTIAL: England: hospital scheme placed in wave 1 of the New Hospital Programme plan (20 Jan 2025) -> notice from that trust naming the new hospital or the programme

**Idea.** The January 2025 plan put every remaining New Hospital Programme scheme into a dated wave. Wave 1 (construction start 2025 to 2030, including the seven RAAC hospitals) should start buying first; waves 2 and 3 (2030 onwards) are the comparison.
**Rule.** If the New Hospital Programme plan places a scheme in wave 1, expect a notice (open call, planning notice or award) from the trust whose title names the new hospital, the New Hospital Programme or the Hospital 2.0 Alliance within 540 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Department of Health and Social Care: New Hospital Programme: plan for implementation (gov.uk)

**Verdict: PARTIAL.** fails: enough signals (16 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 2.14 (95% interval 0.48 to 9.53) over a baseline of 10%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.53 (95% interval 0.21 to 1.33) over a baseline of 50%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2025-01-20: before 25% (4 of 16), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 16 in the file, 16 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 4 of 16 (95% interval 10% to 50%) |
| Baseline 1: same organisations, random days away from the signal's own window | 10% (organisation level; after the signal: 25%; n=16) |
| Baseline 2: matched organisations without the signal | 50% (4 control organisations) |
| Same organisations, same length of time just before the signal | 19% |
| Lift over random days | 2.14 (95% interval 0.48 to 9.53) |
| Lift over matched organisations | 0.53 (95% interval 0.21 to 1.33) |
| Lead time (signal to tender) | median 398.0 days; middle half 316.5 to 401.2; 100% at least 30 days ahead (n=4) |
| Real tenders in scope | 23; caught 7 (30%); missed 16 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 16 | 6.2% (1) | 8.7% (2 of 23) | 0.93 |
| balanced | 540 | 16 | 25% (4) | 30% (7 of 23) | 2.14 |
| wide | 677 | 0 | n/a (0) | 100% (23 of 23) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 16 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 10% to 50% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.14 (95% interval 0.48 to 9.53) over a baseline of 10%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.53 (95% interval 0.21 to 1.33) over a baseline of 50%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 398.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-01-20: before 25% (4 of 16), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 10. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-20: before 25% (4 of 16), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 16 organisations in the signals, 16 found as buyers in the corpus (16 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-20: James Paget University Hospitals NHS Foundation Trust, New Hospital Programme plan for implementation: James Paget Hospital, Great Yarmouth (RAAC) is a wave 1 scheme, construction expected to start 2027 to 2028 (NHP-W1-12). [source](https://www.gov.uk/government/publications/new-hospital-programme-review-outcome/new-hospital-programme-plan-for-implementation)  
  **Predicted** If the New Hospital Programme plan places a scheme in wave 1, expect a notice (open call, planning notice or award) from the trust whose title names the new hospital, the New Hospital Programme or the Hospital 2.0 Alliance within 540 days. Window closes 2026-07-14.  
  **Happened** 2026-02-19, 395 days later: James Paget University Hospitals NHS Foundation Trust, Future Paget Programme - New Hospital Electrical Connection Works. [fts:ocds-h6vhtk-065797](https://www.find-tender.service.gov.uk/Notice/015010-2026)
- **Saw** 2025-01-20: Mid Cheshire Hospitals NHS Foundation Trust, New Hospital Programme plan for implementation: Leighton Hospital (RAAC) is a wave 1 scheme, construction expected to start 2027 to 2028 (NHP-W1-14). [source](https://www.gov.uk/government/publications/new-hospital-programme-review-outcome/new-hospital-programme-plan-for-implementation)  
  **Predicted** If the New Hospital Programme plan places a scheme in wave 1, expect a notice (open call, planning notice or award) from the trust whose title names the new hospital, the New Hospital Programme or the Hospital 2.0 Alliance within 540 days. Window closes 2026-07-14.  
  **Happened** 2025-04-11, 81 days later: Mid Cheshire Hospitals NHS Foundation Trust, Provision of Legal Services for the New Leighton Hospital. [cf:ocds-b5fd17-68d00e8e-4862-42cf-9541-369b852f6162](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-68d00e8e-4862-42cf-9541-369b852f6162)
- **Saw** 2025-01-20: Airedale NHS Foundation Trust, New Hospital Programme plan for implementation: Airedale General Hospital (RAAC) is a wave 1 scheme, construction expected to start 2027 to 2028 (NHP-W1-15). [source](https://www.gov.uk/government/publications/new-hospital-programme-review-outcome/new-hospital-programme-plan-for-implementation)  
  **Predicted** If the New Hospital Programme plan places a scheme in wave 1, expect a notice (open call, planning notice or award) from the trust whose title names the new hospital, the New Hospital Programme or the Hospital 2.0 Alliance within 540 days. Window closes 2026-07-14.  
  **Happened** 2026-02-25, 401 days later: Airedale NHS Foundation Trust, Airedale General Hospital - New Hospital Build - 33kV Contestable Connection Works. [fts:ocds-h6vhtk-065ba0](https://www.find-tender.service.gov.uk/Notice/016715-2026)
- **Saw** 2025-01-20: Frimley Health NHS Foundation Trust, New Hospital Programme plan for implementation: Frimley Park Hospital (RAAC) is a wave 1 scheme, construction expected to start 2028 to 2029 (NHP-W1-16). [source](https://www.gov.uk/government/publications/new-hospital-programme-review-outcome/new-hospital-programme-plan-for-implementation)  
  **Predicted** If the New Hospital Programme plan places a scheme in wave 1, expect a notice (open call, planning notice or award) from the trust whose title names the new hospital, the New Hospital Programme or the Hospital 2.0 Alliance within 540 days. Window closes 2026-07-14.  
  **Happened** 2026-02-26, 402 days later: Frimley Health NHS Foundation Trust, FHFT- NHP- Trust CDE. [fts:ocds-h6vhtk-065cd5](https://www.find-tender.service.gov.uk/Notice/017230-2026)

Signals with no tender (false alarms): 2025-01-20 University Hospitals Dorset NHS Foundation Trust (NHP-W1-01); 2025-01-20 University Hospitals Sussex NHS Foundation Trust (NHP-W1-05); 2025-01-20 Manchester University NHS Foundation Trust (NHP-W1-09).
Tenders with no signal (misses): [fts:ocds-h6vhtk-07bb8c](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-07bb8c) 2026-11-13; [v:uk_contracts_finder:GB:4dd1f0fc-718a-4c1b-a050-41d1fad898ae-919428](None) 2026-10-29; [cf:ocds-b5fd17-419efa63-9a9d-4568-b0cf-88c1f9cff6f2](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-419efa63-9a9d-4568-b0cf-88c1f9cff6f2) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2018-03-28 to 2026-11-26; plus lab/corpus_extra/w4sa-uk-nhp-trust-notices.jsonl (9653 tenders). Thresholds: lab/bench.py, top of file.

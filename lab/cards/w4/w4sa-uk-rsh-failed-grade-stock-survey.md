# PARTIAL: England: social landlord graded C3 or C4 by the Regulator of Social Housing -> stock condition survey or housing improvement consultancy notice

**Idea.** When the housing regulator publishes a failing consumer grade (C3 or C4) for a council or housing association, that landlord soon buys stock condition or HHSRS surveys, or housing improvement, compliance or regulatory consultancy.
**Rule.** If the Regulator of Social Housing publishes a C3 or C4 consumer grade for a landlord, expect a notice (open call, planning notice or award) from that landlord whose title names stock condition or HHSRS surveys, asset inspections, decent homes, or housing improvement, transformation, compliance or regulatory consultancy within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Regulator of Social Housing: regulatory judgements and notices (gov.uk spreadsheet, edition 25 Nov 2026) and the per-landlord judgement pages

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 3.02 (95% interval 0.85 to 10.79) over a baseline of 6.1%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 17.00 (95% interval 1.02 to 284.49) over a baseline of 0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 55 in the file, 38 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 8 of 38 (95% interval 11% to 36%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.1% (organisation level; after the signal: 21%; n=38) |
| Baseline 2: matched organisations without the signal | 0% (9 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 3.02 (95% interval 0.85 to 10.79) |
| Lift over matched organisations | 17.00 (95% interval 1.02 to 284.49) |
| Lead time (signal to tender) | median 230.5 days; middle half 53.8 to 255.8; 88% at least 30 days ahead (n=8) |
| Real tenders in scope | 31; caught 14 (45%); missed 17 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 47 | 11% (5) | 23% (7 of 31) | 2.41 |
| balanced | 365 | 38 | 21% (8) | 45% (14 of 31) | 3.02 |
| wide | 540 | 26 | 23% (6) | 61% (19 of 31) | 2.98 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 38 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 11% to 36% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 3.02 (95% interval 0.85 to 10.79) over a baseline of 6.1%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 17.00 (95% interval 1.02 to 284.49) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 230.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-28: before 15% (4 of 26), after 33% (4 of 12)

## Leakage
- Signals with any linked tender: 12. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-05-28: before 15% (4 of 26), after 33% (4 of 12). Holds.

## Organisations
- 55 organisations in the signals, 55 found as buyers in the corpus (55 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-10-16: London Borough of Newham, Regulator of Social Housing consumer grade C4 (Local Authority; First grading; Inspection) (RSH-00BB). [source](https://www.gov.uk/government/publications/london-borough-of-newham)  
  **Predicted** If the Regulator of Social Housing publishes a C3 or C4 consumer grade for a landlord, expect a notice (open call, planning notice or award) from that landlord whose title names stock condition or HHSRS surveys, asset inspections, decent homes, or housing improvement, transformation, compliance or regulatory consultancy within 365 days. Window closes 2025-10-16.  
  **Happened** 2025-05-22, 218 days later: London Borough of Newham, Decent Homes' Works' for Tenants;. [fts:ocds-h6vhtk-051d36](https://www.find-tender.service.gov.uk/Notice/024675-2025)
- **Saw** 2024-10-30: Sandwell Metropolitan Borough Council, Regulator of Social Housing consumer grade C3 (Local Authority; First grading; Responsive Engagement) (RSH-00CS). [source](https://www.gov.uk/government/publications/sandwell-metropolitan-borough-council)  
  **Predicted** If the Regulator of Social Housing publishes a C3 or C4 consumer grade for a landlord, expect a notice (open call, planning notice or award) from that landlord whose title names stock condition or HHSRS surveys, asset inspections, decent homes, or housing improvement, transformation, compliance or regulatory consultancy within 365 days. Window closes 2025-10-30.  
  **Happened** 2024-12-13, 44 days later: Sandwell Metropolitan Borough Council, Housing Transformation Consultancy. [cf:ocds-b5fd17-978b8437-8b54-4dee-a843-cf3d0231a0c1](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-978b8437-8b54-4dee-a843-cf3d0231a0c1)
- **Saw** 2025-07-30: East Suffolk Council, Regulator of Social Housing consumer grade C3 (Local Authority; First grading; Responsive Engagement) (RSH-5070). [source](https://www.gov.uk/government/publications/east-suffolk-council)  
  **Predicted** If the Regulator of Social Housing publishes a C3 or C4 consumer grade for a landlord, expect a notice (open call, planning notice or award) from that landlord whose title names stock condition or HHSRS surveys, asset inspections, decent homes, or housing improvement, transformation, compliance or regulatory consultancy within 365 days. Window closes 2026-07-30.  
  **Happened** 2026-04-01, 245 days later: East Suffolk Council, Stock Condition Validation. [fts:ocds-h6vhtk-067a7d](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-067a7d)
- **Saw** 2025-07-30: Leicester City Council, Regulator of Social Housing consumer grade C3 (Local Authority; First grading; Inspection) (RSH-00FN). [source](https://www.gov.uk/government/publications/leicester-city-council)  
  **Predicted** If the Regulator of Social Housing publishes a C3 or C4 consumer grade for a landlord, expect a notice (open call, planning notice or award) from that landlord whose title names stock condition or HHSRS surveys, asset inspections, decent homes, or housing improvement, transformation, compliance or regulatory consultancy within 365 days. Window closes 2026-07-30.  
  **Happened** 2026-05-14, 288 days later: Leicester City Council, PAN3576 - Provision of Asset inspections at Leicester City. [fts:ocds-h6vhtk-0698ec](https://www.find-tender.service.gov.uk/Notice/044441-2026)
- **Saw** 2025-09-24: Southend on Sea City Council, Regulator of Social Housing consumer grade C3 (Local Authority; First grading; Inspection) (RSH-00KF). [source](https://www.gov.uk/government/publications/southend-on-sea-city-council)  
  **Predicted** If the Regulator of Social Housing publishes a C3 or C4 consumer grade for a landlord, expect a notice (open call, planning notice or award) from that landlord whose title names stock condition or HHSRS surveys, asset inspections, decent homes, or housing improvement, transformation, compliance or regulatory consultancy within 365 days. Window closes 2026-09-24.  
  **Happened** 2025-10-20, 26 days later: Southend on Sea City Council, Better Queensway Regeneration Scheme: Housing Consultant. [fts:ocds-h6vhtk-05d021](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-05d021)

Signals with no tender (false alarms): 2025-02-26 Anchor Hanover Group (RSH-LH4095); 2025-04-30 London Borough of Tower Hamlets (RSH-00BG); 2024-07-09 Sheffield City Council (RSH-00CG).
Tenders with no signal (misses): [fts:ocds-h6vhtk-07b3e8](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-07b3e8) 2026-11-05; [fts:ocds-h6vhtk-07b562](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-07b562) 2026-11-05; [fts:ocds-h6vhtk-077efc](https://www.find-tender.service.gov.uk/Notice/093000-2026) 2026-10-01.

Corpus: 4,720,359 notices (2,120,847 calls), 2018-03-16 to 2026-11-26; plus lab/corpus_extra/w4sa-uk-rsh-landlord-housing-notices.jsonl (8432 tenders). Thresholds: lab/bench.py, top of file.

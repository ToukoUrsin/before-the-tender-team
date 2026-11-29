# DEAD: England: two NHS trusts merge -> calls of the merged trust in the year after

**Idea.** A merged hospital trust inherits two sets of contracts and may re-tender them jointly after the merger day.
**Rule.** If two NHS trusts in England merge, expect an open call in the name of the merged trust (or of one of the merging trusts) within 365 days of the merger day.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** NHS Organisation Data Service (ODS) ORD API, role RO197 NHS trust: successor records of dissolved trusts

**Verdict: DEAD.** these organisations publish such a tender anyway: 75% of random days are followed by one inside the window, so the best possible lift is 1.34 and the measured one is 1.20

| | |
|---|---|
| Signals | 15 in the file, 11 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 91%: 10 of 11 (95% interval 62% to 98%) |
| Baseline 1: same organisations, random days away from the signal's own window | 75% (organisation level; after the signal: 91%; n=11) |
| Baseline 2: matched organisations without the signal | 64% (75 control organisations) |
| Same organisations, same length of time just before the signal | 91% |
| Lift over random days | 1.20 (95% interval 0.80 to 1.81) |
| Lift over matched organisations | 1.40 (95% interval 0.86 to 2.28) |
| Lead time (signal to tender) | median 45.5 days; middle half 15.8 to 131.8; 50% at least 30 days ahead (n=10) |
| Real tenders in scope | 542; caught 108 (20%); missed 434 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long after the merger day we wait for a call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 182 | 14 | 71% (10) | 11% (60 of 542) | 1.25 |
| balanced | 365 | 11 | 91% (10) | 20% (108 of 542) | 1.20 |
| wide | 730 | 10 | 90% (9) | 39% (214 of 542) | 1.17 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 11 scoreable signals (need 30)
- PASS **hit rate**: 91%, 95% interval 62% to 98% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.20 (95% interval 0.80 to 1.81) over a baseline of 75%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.40 (95% interval 0.86 to 2.28) over a baseline of 64%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 45.5 days (need 30)
- FAIL **holds after the cut date**: cut 2024-10-01: before 100% (8 of 8), after 67% (2 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 10. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (20%). Signals dated by an archive copy or an estimate: 15. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-01: before 100% (8 of 8), after 67% (2 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 15 organisations in the signals, 15 found as buyers in the corpus (15 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-01: Guy's and St Thomas' NHS Foundation Trust, NHS trust merger: Royal Brompton and Harefield into Guy's and St Thomas' (ODS-RT3-2021-02-01). [source](https://directory.spineservices.nhs.uk/ORD/2-0-0/organisations/RT3)  
  **Predicted** If two NHS trusts in England merge, expect an open call in the name of the merged trust (or of one of the merging trusts) within 365 days of the merger day. Window closes 2022-02-01.  
  **Happened** 2021-02-02, 1 days later: Guy's and St Thomas' NHS Foundation Trust, ST20-P190 Chiller Replacement at York Road. [CF-24b02bb6-a87a-439e-bf6d-b0402a9ea774](https://www.contractsfinder.service.gov.uk/Notice/24b02bb6-a87a-439e-bf6d-b0402a9ea774)
- **Saw** 2021-04-01: University Hospitals Sussex NHS Foundation Trust, NHS trust merger: Brighton and Sussex UH + Western Sussex -> University Hospitals Sussex (ODS-RXH-2021-04-01). [source](https://directory.spineservices.nhs.uk/ORD/2-0-0/organisations/RXH)  
  **Predicted** If two NHS trusts in England merge, expect an open call in the name of the merged trust (or of one of the merging trusts) within 365 days of the merger day. Window closes 2022-04-01.  
  **Happened** 2021-04-22, 21 days later: University Hospitals Sussex NHS Foundation Trust, BS02945 Provision of Security Officers, Traffic Officers and Mini-Bus Drivers. [CF-031cefff-d651-4dde-b439-718227dc8d90](https://www.contractsfinder.service.gov.uk/Notice/031cefff-d651-4dde-b439-718227dc8d90)
- **Saw** 2021-10-01: Northern Care Alliance NHS Foundation Trust, NHS trust merger: Pennine Acute into Northern Care Alliance / Manchester University (ODS-RW6-2021-10-01). [source](https://directory.spineservices.nhs.uk/ORD/2-0-0/organisations/RW6)  
  **Predicted** If two NHS trusts in England merge, expect an open call in the name of the merged trust (or of one of the merging trusts) within 365 days of the merger day. Window closes 2022-10-01.  
  **Happened** 2022-02-22, 144 days later: Northern Care Alliance, Refrigeration, Air Conditioning & Water Chiller Service and Maintenance. [CF-c3b29a0e-f1c4-47af-92ce-90222d8eddfd](https://www.contractsfinder.service.gov.uk/Notice/c3b29a0e-f1c4-47af-92ce-90222d8eddfd)
- **Saw** 2024-10-01: Hampshire and Isle of Wight Healthcare NHS Foundation Trust, NHS trust merger: Solent + Southern Health -> Hampshire and Isle of Wight Healthcare (ODS-R1C-2024-10-01). [source](https://directory.spineservices.nhs.uk/ORD/2-0-0/organisations/R1C)  
  **Predicted** If two NHS trusts in England merge, expect an open call in the name of the merged trust (or of one of the merging trusts) within 365 days of the merger day. Window closes 2025-10-01.  
  **Happened** 2024-10-16, 15 days later: Hampshire and Isle of Wight Healthcare NHS Foundation Trust, Nurse Call and panic Alarm Systems. [FTS-ocds-h6vhtk-04af52](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-04af52)
- **Saw** 2025-01-01: Royal Free London NHS Foundation Trust, NHS trust merger: North Middlesex into Royal Free London (ODS-RAP-2025-01-01). [source](https://directory.spineservices.nhs.uk/ORD/2-0-0/organisations/RAP)  
  **Predicted** If two NHS trusts in England merge, expect an open call in the name of the merged trust (or of one of the merging trusts) within 365 days of the merger day. Window closes 2026-01-01.  
  **Happened** 2025-05-06, 125 days later: Middlesex University, Travel Management Services 2025. [FTS-018999-2025](https://www.find-tender.service.gov.uk/Notice/018999-2025)

Signals with no tender (false alarms): 2024-11-01 Kingston and Richmond NHS Foundation Trust (ODS-RY9-2024-11-01).
Tenders with no signal (misses): [FTS-111565-2026](https://www.find-tender.service.gov.uk/Notice/111565-2026) 2026-11-25; [v:uk_find_a_tender:GB:110032-2026](None) 2026-11-20; [FTS-110032-2026](https://www.find-tender.service.gov.uk/Notice/110032-2026) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2014-12-17 to 2026-11-26; plus lab/corpus_extra/w4oc-uk-calls-r4.jsonl (262817 tenders). Thresholds: lab/bench.py, top of file.

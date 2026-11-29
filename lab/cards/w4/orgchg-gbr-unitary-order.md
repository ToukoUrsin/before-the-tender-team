# PROVEN: England: a Structural Changes Order founds a new unitary council -> its calls by category

**Idea.** When county and district councils are merged into a new unitary council, the new council must re-tender the merged contracts, so calls in each main category should follow vesting day.
**Rule.** If a Structural Changes Order founds a new unitary council, expect a call for competition in the new council's own name in each main CPV division within 730 days of its vesting day.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** legislation.gov.uk: Structural Changes Orders (statutory instruments), title search feed

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 143 in the file, 117 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 84%: 98 of 117 (95% interval 76% to 89%) |
| Baseline 1: same organisations, random days away from the signal's own window | 31% (organisation level; after the signal: 84%; n=117) |
| Baseline 2: matched organisations without the signal | 54% (40 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 2.67 (95% interval 2.02 to 3.52) |
| Lift over matched organisations | 1.55 (95% interval 1.29 to 1.86) |
| Lead time (signal to tender) | median 541.0 days; middle half 436.0 to 715.5; 100% at least 30 days ahead (n=98) |
| Real tenders in scope | 2349; caught 761 (32%); missed 1588 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long after vesting day we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 117 | 66% (77) | 14% (338 of 2349) | 2.06 |
| balanced | 730 | 117 | 84% (98) | 32% (761 of 2349) | 2.67 |
| wide | 1095 | 117 | 86% (101) | 46% (1090 of 2349) | 3.61 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 117 scoreable signals (need 30)
- PASS **hit rate**: 84%, 95% interval 76% to 89% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.67 (95% interval 2.02 to 3.52) over a baseline of 31%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.55 (95% interval 1.29 to 1.86) over a baseline of 54%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 541.0 days (need 30)
- PASS **holds after the cut date**: cut 2020-02-13: before 80% (52 of 65), after 88% (46 of 52)

## Leakage
- Signals with any linked tender: 107. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2020-02-13: before 80% (52 of 65), after 88% (46 of 52). Holds.

## Organisations
- 11 organisations in the signals, 9 found as buyers in the corpus (9 exact name, 0 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-05-25: Bournemouth, Christchurch and Poole Council, New unitary council founded by The Bournemouth, Dorset and Poole (Structural Changes) Order 2018; vesting day 2019-04-01. Predicted: first IT services call (CPV 72). [source](https://www.legislation.gov.uk/uksi/2018/648/made)  
  **Predicted** If a Structural Changes Order founds a new unitary council, expect a call for competition in the new council's own name in each main CPV division within 730 days of its vesting day. Window closes 2021-03-31.  
  **Happened** 2020-10-07, 866 days later: Bournemouth Christchurch and Poole Council, Strategic Implementation Partner for the Implementation of Organisational Design at BCP Council. [CF-b861e1f8-41c8-44f1-ae9e-d54b8ad0f6c0](https://www.contractsfinder.service.gov.uk/Notice/b861e1f8-41c8-44f1-ae9e-d54b8ad0f6c0)
- **Saw** 2019-05-22: Buckinghamshire Council, New unitary council founded by The Buckinghamshire (Structural Changes) Order 2019; vesting day 2020-04-01. Predicted: first health and social care services call (CPV 85). [source](https://www.legislation.gov.uk/uksi/2019/957/made)  
  **Predicted** If a Structural Changes Order founds a new unitary council, expect a call for competition in the new council's own name in each main CPV division within 730 days of its vesting day. Window closes 2022-04-01.  
  **Happened** 2020-11-11, 539 days later: Buckinghamshire Council, Provision of Advocacy Services in Buckinghamshire. [CF-47f3b43b-8848-493b-8d32-4dce4b39e099](https://www.contractsfinder.service.gov.uk/Notice/47f3b43b-8848-493b-8d32-4dce4b39e099)
- **Saw** 2020-02-13: West Northamptonshire Council, New unitary council founded by The Northamptonshire (Structural Changes) Order 2020; vesting day 2021-04-01. Predicted: first software packages and information systems call (CPV 48). [source](https://www.legislation.gov.uk/uksi/2020/156/made)  
  **Predicted** If a Structural Changes Order founds a new unitary council, expect a call for competition in the new council's own name in each main CPV division within 730 days of its vesting day. Window closes 2023-04-01.  
  **Happened** 2022-01-21, 708 days later: West Northamptonshire Council, WELCOME BACK FUND HIGH STREET, TOWNS AND LOCAL AREA APP. [CF-795b5fae-5bca-42f9-9241-13b7f6240a4a](https://www.contractsfinder.service.gov.uk/Notice/795b5fae-5bca-42f9-9241-13b7f6240a4a)
- **Saw** 2022-03-17: Cumberland Council, New unitary council founded by The Cumbria (Structural Changes) Order 2022; vesting day 2023-04-01. Predicted: first business services (agency staff, HR, consultancy, security) call (CPV 79). [source](https://www.legislation.gov.uk/uksi/2022/331/made)  
  **Predicted** If a Structural Changes Order founds a new unitary council, expect a call for competition in the new council's own name in each main CPV division within 730 days of its vesting day. Window closes 2025-03-31.  
  **Happened** 2023-05-25, 434 days later: Cumberland Council, Property Decorating and Furnishing Packages. [CF-413836cc-63f7-45b3-b4d4-7473342e2f4c](https://www.contractsfinder.service.gov.uk/Notice/413836cc-63f7-45b3-b4d4-7473342e2f4c)
- **Saw** 2022-03-17: North Yorkshire Council, New unitary council founded by The North Yorkshire (Structural Changes) Order 2022; vesting day 2023-04-01. Predicted: first health and social care services call (CPV 85). [source](https://www.legislation.gov.uk/uksi/2022/328/made)  
  **Predicted** If a Structural Changes Order founds a new unitary council, expect a call for competition in the new council's own name in each main CPV division within 730 days of its vesting day. Window closes 2025-03-31.  
  **Happened** 2023-04-04, 383 days later: North Yorkshire Council, Market Engagement Questionnaire for Independent Adoption Support Services. [CF-fd9e2d19-bd55-493c-83e2-ab9838c359b4](https://www.contractsfinder.service.gov.uk/Notice/fd9e2d19-bd55-493c-83e2-ab9838c359b4)

Signals with no tender (false alarms): 2018-05-25 Dorset Council; 2020-02-13 North Northamptonshire Council; 2020-02-13 West Northamptonshire Council.
Tenders with no signal (misses): [FTS-112244-2026](https://www.find-tender.service.gov.uk/Notice/112244-2026) 2026-11-26; [FTS-111438-2026](https://www.find-tender.service.gov.uk/Notice/111438-2026) 2026-11-25; [FTS-111821-2026](https://www.find-tender.service.gov.uk/Notice/111821-2026) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2014-12-17 to 2026-11-26; plus lab/corpus_extra/w4oc-uk-calls.jsonl (222664 tenders). Thresholds: lab/bench.py, top of file.

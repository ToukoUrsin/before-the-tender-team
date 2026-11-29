# PROVEN: Australia: planned procurements whose planned quarter has not passed yet

**Idea.** Every Australian Government entity must publish an Annual Procurement Plan on AusTender listing its planned procurements with the planned quarter; when the approach to market is published, its page quotes the plan reference.
**Rule.** If an agency lists a planned procurement whose planned quarter has not ended yet, expect the approach to market quoting the plan reference within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** AusTender, Annual Procurement Plans (planned procurements per agency)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1098 in the file, 862 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 273 of 862 (95% interval 29% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 97% (organisation level; after the signal: 99%; n=859) |
| Baseline 2: matched organisations without the signal | 99% (38 control organisations) |
| Same organisations, same length of time just before the signal | 98% |
| Lift over random days | 1.02 (95% interval 1.00 to 1.03) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.01 (95% interval 0.99 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1 of 302 codes ever seen in a notice |
| Lead time (signal to tender) | median 113.0 days; middle half 38.0 to 197.0; 81% at least 30 days ahead (n=273) |
| Real tenders in scope | 4287; caught 290 (6.8%); missed 3997 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the approach to market
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 869 | 21% (186) | 4.4% (188 of 4287) | 1.04 |
| balanced | 365 | 862 | 32% (273) | 6.8% (290 of 4287) | 1.02 |
| wide | 730 | 850 | 34% (287) | 7.3% (313 of 4287) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 862 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 29% to 35% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 302 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.02 (95% interval 1.00 to 1.03) over a baseline of 97%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 113.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-10-27: before 33% (200 of 605), after 28% (73 of 257)

## Leakage
- Signals with any linked tender: 302. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0.3%.
- Hits inside 7 days: 12 (4.4%). Signals dated by an archive copy or an estimate: 1098. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 302; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-10-27: before 33% (200 of 605), after 28% (73 of 257). Holds.

## Organisations
- 59 organisations in the signals, 56 found as buyers in the corpus (55 exact name, 1 by name inside name, 0 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-14: Department of Defence, EST08073 GAL BKS Water Infrastructure Equipments | 83101500 - Water and sewer utilities | As Published | planned Quarter 1 2022/2023 | ref SEG-EWP-FY2022/23-013 (037D3792-5A3B-4099-AA06-17F3FCD5180C). [source](https://web.archive.org/web/20220314030320/https://www.tenders.gov.au/App/Show/78970c4e-b2f1-cbf8-8b0f-e51af0df6fdc?page=8)  
  **Predicted** If an agency lists a planned procurement whose planned quarter has not ended yet, expect the approach to market quoting the plan reference within 365 days. Window closes 2023-03-14.  
  **Happened** 2022-07-05, 113 days later: Department of Defence - DSRG, Gallipoli Barracks Water Infrastructure Upgrade, QLD. [austender:2403e54c-3982-4ebc-bb7c-563b999bd946](https://www.tenders.gov.au/Atm/Show/2403e54c-3982-4ebc-bb7c-563b999bd946)
- **Saw** 2022-10-25: Department of Defence, EST08523-Randwick Bks LIA Block A Refurbishment | 72100000 - Building construction and support and maintenance and repair services | As Published | planned Quarter 3 2022/2023 | ref SEG-EWP-FY2022/23-210 (D508C47E-D01F-4FBF-912F-DF9F8F10D3DA). [source](https://web.archive.org/web/20221025010643/https://www.tenders.gov.au/App/Show/78970c4e-b2f1-cbf8-8b0f-e51af0df6fdc?page=18)  
  **Predicted** If an agency lists a planned procurement whose planned quarter has not ended yet, expect the approach to market quoting the plan reference within 365 days. Window closes 2023-10-25.  
  **Happened** 2022-12-02, 38 days later: Department of Defence - DSRG, Randwick Barracks Living In Accommodation Block A Refurbishment, NSW. [austender:8182994a-01da-421a-acf3-9b5114a4b619](https://www.tenders.gov.au/Atm/Show/8182994a-01da-421a-acf3-9b5114a4b619)
- **Saw** 2022-10-25: Department of Defence, EST08536 - Lavarack Base Road Refurbishments | 30120000 - Roads and landscape | Amended | planned Quarter 2 2022/2023 | ref SEG-EWP-FY2022/23-114 (67735315-3618-4303-9B7E-C1A38EF59ED9). [source](https://web.archive.org/web/20221025010610/https://www.tenders.gov.au/App/Show/78970c4e-b2f1-cbf8-8b0f-e51af0df6fdc?page=12)  
  **Predicted** If an agency lists a planned procurement whose planned quarter has not ended yet, expect the approach to market quoting the plan reference within 365 days. Window closes 2023-10-25.  
  **Happened** 2022-11-07, 13 days later: Department of Defence - DSRG, Lavarack Base Road Refurbishments, QLD. [austender:2016942f-a9cf-479d-b10b-2cbe619f5bda](https://www.tenders.gov.au/Atm/Show/2016942f-a9cf-479d-b10b-2cbe619f5bda)
- **Saw** 2022-10-25: Department of Defence, Army Aviation Omnibus Program of Works (consisting of ESTL4503PH1 ARH Facilities, ESTL4507PH1 Blackhawk and EST09098 HQ | 72100000 - Building construction and support and maintenance and repair services | As Published | planned Quarter 3 2022/2023 | ref SEG-CFI-ESTL4503PH1 (6C93F0E0-D40D-44DD-A086-1F9EEDE3F520). [source](https://web.archive.org/web/20221025011041/https://www.tenders.gov.au/App/Show/78970c4e-b2f1-cbf8-8b0f-e51af0df6fdc?page=14)  
  **Predicted** If an agency lists a planned procurement whose planned quarter has not ended yet, expect the approach to market quoting the plan reference within 365 days. Window closes 2023-10-25.  
  **Happened** 2023-07-03, 251 days later: Department of Defence - DSRG, Army Aviation Program of Works (Townsville) - Request for Tender - Managing Contractor (MCC-1 2021). [austender:3cae6bb1-739b-400b-9f04-38dcc0d52309](https://www.tenders.gov.au/Atm/Show/3cae6bb1-739b-400b-9f04-38dcc0d52309)
- **Saw** 2023-11-09: Department of Employment and Workplace Relations, Skills for Education and Employment Program - Quality Assurance Provider(s) | 86000000 - Education and Training Services | As Published | planned Quarter 3 2023/2024 | ref SEE Quality Assurance 2024 (4747F11D-4BD8-44DC-96F8-201AD77EC06E). [source](https://web.archive.org/web/20231109144325/https://www.tenders.gov.au/App/Show/0698d0d0-1552-45f0-a697-3210f817318b)  
  **Predicted** If an agency lists a planned procurement whose planned quarter has not ended yet, expect the approach to market quoting the plan reference within 365 days. Window closes 2024-11-08.  
  **Happened** 2024-05-24, 197 days later: Department of Employment and Workplace Relations, THE PROVISION OF QUALITY ASSURANCE SERVICES FOR THE SKILLS FOR EDUCATION AND EMPLOYMENT (SEE) PROGRAM 2024-2027. [austender:13635e3b-2159-496a-95bf-f4b54c375a85](https://www.tenders.gov.au/Atm/Show/13635e3b-2159-496a-95bf-f4b54c375a85)

Signals with no tender (false alarms): 2021-03-11 Australian Bureau of Statistics (8789358F-3FAB-4D2F-B353-BA3BCE6F8FAE); 2022-03-16 Department of Parliamentary Services (8689DCEA-D360-48C7-A8C1-CB91B728AFF7); 2022-10-25 Office of the Commonwealth Ombudsman (25A553F9-E4F0-4D0F-913A-E932EC7B1559).
Tenders with no signal (misses): [austender:96205ca2-0cae-4dfe-bc31-893d498aa5d1](https://www.tenders.gov.au/Atm/Show/96205ca2-0cae-4dfe-bc31-893d498aa5d1) 2026-11-27; [austender:47fa91f6-0ab5-4e84-aeb5-3e9f2b2be08d](https://www.tenders.gov.au/Atm/Show/47fa91f6-0ab5-4e84-aeb5-3e9f2b2be08d) 2026-11-27; [austender:bff6a12b-20fe-4a23-a2f3-f23a27e4fc63](https://www.tenders.gov.au/Atm/Show/bff6a12b-20fe-4a23-a2f3-f23a27e4fc63) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-07-01 to 2026-11-27; plus lab/corpus_extra/w4pw-au-austender-atms.jsonl (5705 tenders). Thresholds: lab/bench.py, top of file.

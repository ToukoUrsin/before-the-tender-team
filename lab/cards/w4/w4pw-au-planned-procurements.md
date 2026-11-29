# PROVEN: Australia: planned procurements in AusTender annual procurement plans (all sectors)

**Idea.** Every Australian Government entity must publish an Annual Procurement Plan on AusTender listing its planned procurements with the planned quarter; when the approach to market is published, its page quotes the plan reference.
**Rule.** If an Australian Government agency lists a planned procurement in its annual procurement plan, expect the approach to market on AusTender quoting that plan reference within 365 days of the day we saw the line.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** AusTender, Annual Procurement Plans (planned procurements per agency)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1402 in the file, 1029 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 28%: 292 of 1029 (95% interval 26% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 97% (organisation level; after the signal: 98%; n=1026) |
| Baseline 2: matched organisations without the signal | 98% (38 control organisations) |
| Same organisations, same length of time just before the signal | 98% |
| Lift over random days | 1.01 (95% interval 1.00 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 0.99 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1 of 323 codes ever seen in a notice |
| Lead time (signal to tender) | median 113.0 days; middle half 38.0 to 198.2; 81% at least 30 days ahead (n=292) |
| Real tenders in scope | 4463; caught 312 (7.0%); missed 4151 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the approach to market
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1047 | 19% (200) | 4.5% (203 of 4463) | 1.03 |
| balanced | 365 | 1029 | 28% (292) | 7.0% (312 of 4463) | 1.01 |
| wide | 730 | 1007 | 30% (303) | 7.5% (336 of 4463) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1029 scoreable signals (need 30)
- PASS **hit rate**: 28%, 95% interval 26% to 31% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 323 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 1.00 to 1.02) over a baseline of 97%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 113.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-10-26: before 28% (205 of 725), after 29% (87 of 304)

## Leakage
- Signals with any linked tender: 323. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0.3%.
- Hits inside 7 days: 12 (4.1%). Signals dated by an archive copy or an estimate: 1402. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 323; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-10-26: before 28% (205 of 725), after 29% (87 of 304). Holds.

## Organisations
- 69 organisations in the signals, 66 found as buyers in the corpus (65 exact name, 1 by name inside name, 0 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-14: Department of Defence, EST08073 GAL BKS Water Infrastructure Equipments | 83101500 - Water and sewer utilities | As Published | planned Quarter 1 2022/2023 | ref SEG-EWP-FY2022/23-013 (037D3792-5A3B-4099-AA06-17F3FCD5180C). [source](https://web.archive.org/web/20220314030320/https://www.tenders.gov.au/App/Show/78970c4e-b2f1-cbf8-8b0f-e51af0df6fdc?page=8)  
  **Predicted** If an Australian Government agency lists a planned procurement in its annual procurement plan, expect the approach to market on AusTender quoting that plan reference within 365 days of the day we saw the line. Window closes 2023-03-14.  
  **Happened** 2022-07-05, 113 days later: Department of Defence - DSRG, Gallipoli Barracks Water Infrastructure Upgrade, QLD. [austender:2403e54c-3982-4ebc-bb7c-563b999bd946](https://www.tenders.gov.au/Atm/Show/2403e54c-3982-4ebc-bb7c-563b999bd946)
- **Saw** 2022-03-14: Department of Defence, EST06276 - Eden Wharf Works | 72100000 - Building construction and support and maintenance and repair services | As Published | planned Quarter 1 2022/2023 | ref SEG-EWP-FY2022/23-047 (DD251CEF-DBD2-4447-9853-39E5EC3277D1). [source](https://web.archive.org/web/20220314152832/https://www.tenders.gov.au/App/Show/78970c4e-b2f1-cbf8-8b0f-e51af0df6fdc?page=7)  
  **Predicted** If an Australian Government agency lists a planned procurement in its annual procurement plan, expect the approach to market on AusTender quoting that plan reference within 365 days of the day we saw the line. Window closes 2023-03-14.  
  **Happened** 2022-09-28, 198 days later: Department of Defence - DSRG, Eden Wharf Works, NSW. [austender:586d6857-f4d0-4671-9bf4-57aef8ae1904](https://www.tenders.gov.au/Atm/Show/586d6857-f4d0-4671-9bf4-57aef8ae1904)
- **Saw** 2022-03-14: Department of Defence, EST06996 Kapooka Electrical Infrastructure Works | 72102200 - Electrical services | As Published | planned Quarter 4 2021/2022 | ref SEG-EWP-FY2021/22-018 (41A0813A-0581-4005-B196-4A0D449CDF33). [source](https://web.archive.org/web/20220314152302/https://www.tenders.gov.au/App/Show/78970c4e-b2f1-cbf8-8b0f-e51af0df6fdc?page=4)  
  **Predicted** If an Australian Government agency lists a planned procurement in its annual procurement plan, expect the approach to market on AusTender quoting that plan reference within 365 days of the day we saw the line. Window closes 2023-03-14.  
  **Happened** 2022-11-16, 247 days later: Department of Defence - DSRG, Kapooka Electrical Infrastructure Works, NSW. [austender:461f59de-4db1-4e76-b080-2a595497f7b0](https://www.tenders.gov.au/Atm/Show/461f59de-4db1-4e76-b080-2a595497f7b0)
- **Saw** 2022-10-25: Department of Defence, EST08523-Randwick Bks LIA Block A Refurbishment | 72100000 - Building construction and support and maintenance and repair services | As Published | planned Quarter 3 2022/2023 | ref SEG-EWP-FY2022/23-210 (D508C47E-D01F-4FBF-912F-DF9F8F10D3DA). [source](https://web.archive.org/web/20221025010643/https://www.tenders.gov.au/App/Show/78970c4e-b2f1-cbf8-8b0f-e51af0df6fdc?page=18)  
  **Predicted** If an Australian Government agency lists a planned procurement in its annual procurement plan, expect the approach to market on AusTender quoting that plan reference within 365 days of the day we saw the line. Window closes 2023-10-25.  
  **Happened** 2022-12-02, 38 days later: Department of Defence - DSRG, Randwick Barracks Living In Accommodation Block A Refurbishment, NSW. [austender:8182994a-01da-421a-acf3-9b5114a4b619](https://www.tenders.gov.au/Atm/Show/8182994a-01da-421a-acf3-9b5114a4b619)
- **Saw** 2022-10-25: Department of Infrastructure, Transport, Regional Development, Communications, Sport and the Arts, Norfolk Island Health and Residential Aged Care Service Multi-Purpose Services Facility Project | 72130000 - General building construction | As Published | planned Quarter 2 2022/2023 | ref 2022/23-03 (E2243B28-FBC5-4BAC-9268-DF980E433E54). [source](https://web.archive.org/web/20221025013442/https://www.tenders.gov.au/App/Show/57a2a143-9082-d237-2e07-322ec0a21e23)  
  **Predicted** If an Australian Government agency lists a planned procurement in its annual procurement plan, expect the approach to market on AusTender quoting that plan reference within 365 days of the day we saw the line. Window closes 2023-10-25.  
  **Happened** 2022-11-08, 14 days later: Department of Infrastructure, Transport, Regional Development, Communications, Sport and the Arts, Norfolk Island Health and Residential Aged Care Service Multi-Purpose Services Facility. [austender:05e6ec93-e35b-42db-9194-51dd9b9a432c](https://www.tenders.gov.au/Atm/Show/05e6ec93-e35b-42db-9194-51dd9b9a432c)

Signals with no tender (false alarms): 2021-03-11 Australian Bureau of Statistics (8789358F-3FAB-4D2F-B353-BA3BCE6F8FAE); 2022-03-14 Department of Defence (4488742F-CD63-4EE6-BD4F-F09216276551); 2022-10-25 Office of Parliamentary Counsel (A6C45710-AF0F-4ECA-8474-E50595F473C2).
Tenders with no signal (misses): [austender:96205ca2-0cae-4dfe-bc31-893d498aa5d1](https://www.tenders.gov.au/Atm/Show/96205ca2-0cae-4dfe-bc31-893d498aa5d1) 2026-11-27; [austender:47fa91f6-0ab5-4e84-aeb5-3e9f2b2be08d](https://www.tenders.gov.au/Atm/Show/47fa91f6-0ab5-4e84-aeb5-3e9f2b2be08d) 2026-11-27; [austender:bff6a12b-20fe-4a23-a2f3-f23a27e4fc63](https://www.tenders.gov.au/Atm/Show/bff6a12b-20fe-4a23-a2f3-f23a27e4fc63) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-07-01 to 2026-11-27; plus lab/corpus_extra/w4pw-au-austender-atms.jsonl (5705 tenders). Thresholds: lab/bench.py, top of file.

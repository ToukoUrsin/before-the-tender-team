# PROVEN: Australia: planned procurements in annual procurement plans, energy

**Idea.** Every Australian Government entity must publish an Annual Procurement Plan on AusTender listing its planned procurements with the planned quarter; when the approach to market is published, its page quotes the plan reference.
**Rule.** If an Australian Government agency lists a planned energy procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** AusTender, Annual Procurement Plans (planned procurements per agency)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 35 in the file, 30 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 23%: 7 of 30 (95% interval 12% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=30) |
| Baseline 2: matched organisations without the signal | 100% (20 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.94 to 1.07) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 0.94 to 1.07) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 8 codes ever seen in a notice |
| Lead time (signal to tender) | median 178.0 days; middle half 131.5 to 233.5; 100% at least 30 days ahead (n=7) |
| Real tenders in scope | 1903; caught 8 (0.4%); missed 1895 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the approach to market
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 31 | 16% (5) | 0.3% (5 of 1903) | 1.01 |
| balanced | 365 | 30 | 23% (7) | 0.4% (8 of 1903) | 1.00 |
| wide | 730 | 30 | 23% (7) | 0.4% (8 of 1903) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 30 scoreable signals (need 30)
- PASS **hit rate**: 23%, 95% interval 12% to 41% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 8 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.94 to 1.07) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 178.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-03-14: before 19% (3 of 16), after 29% (4 of 14)

## Leakage
- Signals with any linked tender: 8. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 35. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 8; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-03-14: before 19% (3 of 16), after 29% (4 of 14). Holds.

## Organisations
- 6 organisations in the signals, 6 found as buyers in the corpus (5 exact name, 1 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-14: Department of Defence, EST08073 GAL BKS Water Infrastructure Equipments | 83101500 - Water and sewer utilities | As Published | planned Quarter 1 2022/2023 | ref SEG-EWP-FY2022/23-013 (037D3792-5A3B-4099-AA06-17F3FCD5180C). [source](https://web.archive.org/web/20220314030320/https://www.tenders.gov.au/App/Show/78970c4e-b2f1-cbf8-8b0f-e51af0df6fdc?page=8)  
  **Predicted** If an Australian Government agency lists a planned energy procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2023-03-14.  
  **Happened** 2022-07-05, 113 days later: Department of Defence - DSRG, Gallipoli Barracks Water Infrastructure Upgrade, QLD. [austender:2403e54c-3982-4ebc-bb7c-563b999bd946](https://www.tenders.gov.au/Atm/Show/2403e54c-3982-4ebc-bb7c-563b999bd946)
- **Saw** 2022-03-14: Department of Defence, EST08429 - SMA Freshwater Reticulation Works | 83101500 - Water and sewer utilities | As Published | planned Quarter 1 2022/2023 | ref SEG-EWP-FY2022/23-062 (B6BDBA26-B270-4DF8-9E21-9F14B231D0A7). [source](https://web.archive.org/web/20220314151958/https://www.tenders.gov.au/App/Show/78970c4e-b2f1-cbf8-8b0f-e51af0df6fdc?page=10)  
  **Predicted** If an Australian Government agency lists a planned energy procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2023-03-14.  
  **Happened** 2022-11-09, 240 days later: Department of Defence - DSRG, Singleton Military Area Freshwater Reticulation Works, NSW. [austender:94a52eff-cd69-41a4-b966-4a607c9e2a20](https://www.tenders.gov.au/Atm/Show/94a52eff-cd69-41a4-b966-4a607c9e2a20)
- **Saw** 2022-10-25: Department of Defence, Procurement for Electricity for Defence Sites in NSW | 83101800 - Electric utilities | As Published | planned Quarter 3 2022/2023 | ref SEG-SDD-DSCS FY2022/23 E-NSW (8FA40610-6D90-42A4-96B4-00BB9EBA1B11). [source](https://web.archive.org/web/20221025012236/https://www.tenders.gov.au/App/Show/78970c4e-b2f1-cbf8-8b0f-e51af0df6fdc?page=20)  
  **Predicted** If an Australian Government agency lists a planned energy procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2023-10-25.  
  **Happened** 2023-04-21, 178 days later: Department of Defence - DSRG, Procurement of Electricity for Contestable Defence Sites in NSW. [austender:5ccaefec-803e-455c-b3d9-f49b5d5da5ad](https://www.tenders.gov.au/Atm/Show/5ccaefec-803e-455c-b3d9-f49b5d5da5ad)
- **Saw** 2022-10-25: Department of Defence, Procurement for Electricity for Defence Sites in Northern Territory | 83101800 - Electric utilities | As Published | planned Quarter 4 2022/2023 | ref SEG-SDD-DSCS FY2022/23 E-NT (B3A5D4BF-88F0-416E-8F8C-7E4CC6CAB0F4). [source](https://web.archive.org/web/20221025010340/https://www.tenders.gov.au/App/Show/78970c4e-b2f1-cbf8-8b0f-e51af0df6fdc?page=22)  
  **Predicted** If an Australian Government agency lists a planned energy procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2023-10-25.  
  **Happened** 2023-06-09, 227 days later: Department of Defence - DSRG, Procurement of Electricity for Contestable Defence Sites in the NT. [austender:fe7b5364-ef77-4d5d-a7b8-c7b5e103f41b](https://www.tenders.gov.au/Atm/Show/fe7b5364-ef77-4d5d-a7b8-c7b5e103f41b)
- **Saw** 2023-11-05: Reserve Bank of Australia, Electricity supply to RBA Properties | 83101800 - Electric utilities | As Published | planned Quarter 2 2023/2024 | ref RBA-WP-Electricity Supply (6868595F-BD37-4CA8-AB64-884C58212F14). [source](https://web.archive.org/web/20231105222032/https://www.tenders.gov.au/App/Show/9e3b2da4-921a-2b1f-55b9-1706fe9b80c9)  
  **Predicted** If an Australian Government agency lists a planned energy procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2024-11-04.  
  **Happened** 2024-03-11, 127 days later: Reserve Bank of Australia, Reserve Bank of Australia Retail Electricity Supply Services. [austender:df5a8b7e-3561-4afa-8fde-3dfc1d5a4876](https://www.tenders.gov.au/Atm/Show/df5a8b7e-3561-4afa-8fde-3dfc1d5a4876)

Signals with no tender (false alarms): 2021-03-25 Department of Defence (379A1E11-15EE-41F4-B85C-BDD49B2EB04D); 2021-04-05 Director of National Parks (16E46AB3-8D23-4354-B577-3ACD89710F56); 2022-10-25 Department of Defence (6BF1CB6F-65F1-4ED7-AC69-75697BDC76CD).
Tenders with no signal (misses): [austender:96205ca2-0cae-4dfe-bc31-893d498aa5d1](https://www.tenders.gov.au/Atm/Show/96205ca2-0cae-4dfe-bc31-893d498aa5d1) 2026-11-27; [austender:524a6959-3645-44c8-8271-93fe3fd08dab](https://www.tenders.gov.au/Atm/Show/524a6959-3645-44c8-8271-93fe3fd08dab) 2026-11-26; [austender:db530f3b-1a79-4f02-8880-13462d7f46a0](https://www.tenders.gov.au/Atm/Show/db530f3b-1a79-4f02-8880-13462d7f46a0) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-07-01 to 2026-11-27; plus lab/corpus_extra/w4pw-au-austender-atms.jsonl (5705 tenders). Thresholds: lab/bench.py, top of file.

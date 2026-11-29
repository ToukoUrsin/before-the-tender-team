# PROVEN: Australia: planned procurements in annual procurement plans, it

**Idea.** Every Australian Government entity must publish an Annual Procurement Plan on AusTender listing its planned procurements with the planned quarter; when the approach to market is published, its page quotes the plan reference.
**Rule.** If an Australian Government agency lists a planned it procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** AusTender, Annual Procurement Plans (planned procurements per agency)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 133 in the file, 94 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 39%: 37 of 94 (95% interval 30% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 98% (organisation level; after the signal: 98%; n=93) |
| Baseline 2: matched organisations without the signal | 98% (35 control organisations) |
| Same organisations, same length of time just before the signal | 96% |
| Lift over random days | 1.00 (95% interval 0.95 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 0.95 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 39 codes ever seen in a notice |
| Lead time (signal to tender) | median 70.0 days; middle half 22.0 to 127.0; 70% at least 30 days ahead (n=37) |
| Real tenders in scope | 3624; caught 38 (1.1%); missed 3586 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the approach to market
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 97 | 33% (32) | 0.9% (33 of 3624) | 1.03 |
| balanced | 365 | 94 | 39% (37) | 1.1% (38 of 3624) | 1.00 |
| wide | 730 | 87 | 39% (34) | 1.1% (41 of 3624) | 0.99 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 94 scoreable signals (need 30)
- PASS **hit rate**: 39%, 95% interval 30% to 49% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 39 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.95 to 1.05) over a baseline of 98%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 70.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-19: before 39% (27 of 70), after 42% (10 of 24)

## Leakage
- Signals with any linked tender: 39. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (11%). Signals dated by an archive copy or an estimate: 133. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 39; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-03-19: before 39% (27 of 70), after 42% (10 of 24). Holds.

## Organisations
- 30 organisations in the signals, 29 found as buyers in the corpus (28 exact name, 1 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-24: Australian Taxation Office, Cyber Augmentation Services to provide flexibility and industry knowledge to supplement ATO resources | 81110000 - Computer services | As Published | planned Quarter 3 2021/2022 | ref SPC-7664 (6B66E32D-A0AC-4CC4-BA0F-CD003D20D8FD). [source](https://web.archive.org/web/20220324225555/https://www.tenders.gov.au/App/Show/88df89aa-eda4-ed41-15c0-50c6bca430b1)  
  **Predicted** If an Australian Government agency lists a planned it procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2023-03-24.  
  **Happened** 2022-03-29, 5 days later: Australian Taxation Office, Cyber Augmentation Services. [austender:cfbe997b-de2a-4a66-b359-9af93e9b086e](https://www.tenders.gov.au/Atm/Show/cfbe997b-de2a-4a66-b359-9af93e9b086e)
- **Saw** 2022-10-25: Digital Transformation Agency, Hardware Marketplace Annual Refresh | 43200000 - Components for information technology or broadcasting or telecommunications | Amended | planned Quarter 4 2022/2023 | ref DTA-APP2223-001 (EE636CB1-648A-4D04-B923-3D3EEF05CEF2). [source](https://web.archive.org/web/20221025010446/https://www.tenders.gov.au/App/Show/cdb00a26-f579-1309-1c0c-b7be0cfdcee9)  
  **Predicted** If an Australian Government agency lists a planned it procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2023-10-25.  
  **Happened** 2023-03-01, 127 days later: Digital Transformation Agency, Hardware Marketplace Panel Refresh. [austender:5514a73d-9123-42f2-85fc-a0d535098024](https://www.tenders.gov.au/Atm/Show/5514a73d-9123-42f2-85fc-a0d535098024)
- **Saw** 2023-11-14: Department of Industry, Science and Resources, Commercial SSA Services | 81112000 - Data services | Amended | planned Quarter 2 2023/2024 | ref 2022/23 - ASA - 021 (22E1F553-BE96-4120-8F32-91776213DF5A). [source](https://web.archive.org/web/20231114165808/https://www.tenders.gov.au/App/Show/7f39c34f-cf31-3216-4b91-e11d54f157a3)  
  **Predicted** If an Australian Government agency lists a planned it procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2024-11-13.  
  **Happened** 2024-05-15, 183 days later: Department of Industry, Science and Resources, Procurement of Commercial Space Situational Awareness (SSA) Data Services. [austender:8bed1a3a-91ff-4f0b-ae4a-8d3d60d6f331](https://www.tenders.gov.au/Atm/Show/8bed1a3a-91ff-4f0b-ae4a-8d3d60d6f331)
- **Saw** 2024-06-27: Department of Foreign Affairs and Trade, Provision of Communications Program at the Australian Pavilion at World Expo, Osaka Japan | 81112201 - Maintenance or support fees | As Published | planned Quarter 1 2023/2024 | ref DFAT-371 (5E074832-6C56-4CE3-A0B9-07734ED89891). [source](https://web.archive.org/web/20240627234615/https://www.tenders.gov.au/App/Show/83394f7c-f573-36cf-38e8-b1d9f143682d)  
  **Predicted** If an Australian Government agency lists a planned it procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2025-06-27.  
  **Happened** 2024-07-19, 22 days later: Department of Foreign Affairs and Trade, Media and Communication Services for Australia Pavilion - World Expo Osaka. [austender:3c23f11b-0859-40e2-a42a-54a962069ec5](https://www.tenders.gov.au/Atm/Show/3c23f11b-0859-40e2-a42a-54a962069ec5)
- **Saw** 2025-04-24: Attorney-General's Department, Replacemement of AGS Mattersphere software | 81112200 - Software maintenance and support | Amended | planned Quarter 3 2024/2025 | ref AGD APP 2023-24-005 (4D0F6F37-1D9C-451B-A579-8F137633697C). [source](https://web.archive.org/web/20250424075955/https://www.tenders.gov.au/App/Show/78ee285a-927b-eea3-4de3-feb442a4eedd)  
  **Predicted** If an Australian Government agency lists a planned it procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2026-04-24.  
  **Happened** 2025-07-03, 70 days later: Attorney-General's Department, Request for Tender in relation to the design, implementation and operation of a legal case and matter management system. [austender:90463eb9-11bc-4e37-afc3-6e328ebfb587](https://www.tenders.gov.au/Atm/Show/90463eb9-11bc-4e37-afc3-6e328ebfb587)

Signals with no tender (false alarms): 2021-03-11 Australian Electoral Commission (BF8AD42A-83A0-4FA6-81CD-05176ADA08D2); 2021-03-30 Department of Health, Disability and Ageing (4BE6F358-A59E-4411-8062-F8DE7D3880B9); 2022-10-25 Reserve Bank of Australia (554D44FD-EBCD-42FC-B9F2-6E15681B4C5E).
Tenders with no signal (misses): [austender:96205ca2-0cae-4dfe-bc31-893d498aa5d1](https://www.tenders.gov.au/Atm/Show/96205ca2-0cae-4dfe-bc31-893d498aa5d1) 2026-11-27; [austender:47fa91f6-0ab5-4e84-aeb5-3e9f2b2be08d](https://www.tenders.gov.au/Atm/Show/47fa91f6-0ab5-4e84-aeb5-3e9f2b2be08d) 2026-11-27; [austender:bff6a12b-20fe-4a23-a2f3-f23a27e4fc63](https://www.tenders.gov.au/Atm/Show/bff6a12b-20fe-4a23-a2f3-f23a27e4fc63) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-07-01 to 2026-11-27; plus lab/corpus_extra/w4pw-au-austender-atms.jsonl (5705 tenders). Thresholds: lab/bench.py, top of file.

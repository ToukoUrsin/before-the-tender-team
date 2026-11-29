# PARTIAL: Australia: planned procurements in annual procurement plans, medical

**Idea.** Every Australian Government entity must publish an Annual Procurement Plan on AusTender listing its planned procurements with the planned quarter; when the approach to market is published, its page quotes the plan reference.
**Rule.** If an Australian Government agency lists a planned medical procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** AusTender, Annual Procurement Plans (planned procurements per agency)

**Verdict: PARTIAL.** fails: enough signals (21 scoreable signals (need 30))

| | |
|---|---|
| Signals | 29 in the file, 21 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 38%: 8 of 21 (95% interval 21% to 59%) |
| Baseline 1: same organisations, random days away from the signal's own window | 96% (organisation level; after the signal: 95%; n=21) |
| Baseline 2: matched organisations without the signal | 90% (36 control organisations) |
| Same organisations, same length of time just before the signal | 86% |
| Lift over random days | 0.99 (95% interval 0.85 to 1.15) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.05 (95% interval 0.87 to 1.27) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 9 codes ever seen in a notice |
| Lead time (signal to tender) | median 103.5 days; middle half 18.2 to 144.2; 62% at least 30 days ahead (n=8) |
| Real tenders in scope | 2251; caught 8 (0.4%); missed 2243 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the approach to market
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 21 | 33% (7) | 0.3% (7 of 2251) | 1.02 |
| balanced | 365 | 21 | 38% (8) | 0.4% (8 of 2251) | 0.99 |
| wide | 730 | 21 | 43% (9) | 0.4% (9 of 2251) | 1.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 21 scoreable signals (need 30)
- PASS **hit rate**: 38%, 95% interval 21% to 59% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 9 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.99 (95% interval 0.85 to 1.15) over a baseline of 96%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 103.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-07-13: before 40% (4 of 10), after 36% (4 of 11)

## Leakage
- Signals with any linked tender: 9. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 29. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 9; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-07-13: before 40% (4 of 10), after 36% (4 of 11). Holds.

## Organisations
- 11 organisations in the signals, 11 found as buyers in the corpus (10 exact name, 1 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-03-27: Department of Home Affairs, Provision of Marine Medical Services | 85100000 - Comprehensive health services | Amended | planned Quarter 3 2020/2021 | ref HOMEAFFAIRS/2046/APP (046F6273-E640-404D-B94D-AEE080B6098E). [source](https://web.archive.org/web/20210327205759/https://www.tenders.gov.au/App/Show/79d264ea-05cb-fe57-f31e-53ba79a954f0?page=2)  
  **Predicted** If an Australian Government agency lists a planned medical procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2022-03-27.  
  **Happened** 2021-06-23, 88 days later: Department of Home Affairs, Provision of Marine Medical Services. [austender:1c80b10d-7063-45c7-b7e2-6f48a370b08a](https://www.tenders.gov.au/Atm/Show/1c80b10d-7063-45c7-b7e2-6f48a370b08a)
- **Saw** 2021-03-27: Department of Home Affairs, Panel of providers delivering a range of job role suitability assessment services and related program management | 85122200 - Individual health screening and assessment services | Amended | planned Quarter 3 2020/2021 | ref HOMEAFFAIRS/2007/APP (80A86D7D-4B86-4915-ADB3-284C117897FA). [source](https://web.archive.org/web/20210327205759/https://www.tenders.gov.au/App/Show/79d264ea-05cb-fe57-f31e-53ba79a954f0?page=2)  
  **Predicted** If an Australian Government agency lists a planned medical procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2022-03-27.  
  **Happened** 2021-08-17, 143 days later: Department of Home Affairs, Establish the Job Role Assessment and Support Services Panel. [austender:85695bda-e454-499e-a552-cd283d92103e](https://www.tenders.gov.au/Atm/Show/85695bda-e454-499e-a552-cd283d92103e)
- **Saw** 2022-07-13: Department of Home Affairs, Provision of clinical advice, assurance and support service | 85100000 - Comprehensive health services | As Published | planned Quarter 4 2021/2022 | ref HOMEAFFAIRS/2089/APP (671EEE91-4C91-4C98-82A0-C1516A1EE041). [source](https://web.archive.org/web/20220713211816/https://www.tenders.gov.au/App/Show/79d264ea-05cb-fe57-f31e-53ba79a954f0)  
  **Predicted** If an Australian Government agency lists a planned medical procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2023-07-13.  
  **Happened** 2022-12-08, 148 days later: Department of Home Affairs, Procurement of Clinical Advice and Support Services. [austender:21dfe093-b3c2-48b2-b011-78acdf90d6bb](https://www.tenders.gov.au/Atm/Show/21dfe093-b3c2-48b2-b011-78acdf90d6bb)
- **Saw** 2022-10-25: Department of Veterans' Affairs, Rehabilitation Providers | 85122100 - Rehabilitation services | Amended | planned Quarter 2 2022/2023 | ref DVA-GEN 2022-23/039 (269F0DEB-9EB9-4F2F-80CA-87552A975507). [source](https://web.archive.org/web/20221025120602/https://www.tenders.gov.au/App/Show/7da84eb2-0781-a735-f036-0d8c5e1b329f)  
  **Predicted** If an Australian Government agency lists a planned medical procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2023-10-25.  
  **Happened** 2022-11-01, 7 days later: Department of Veterans' Affairs, Provision of Rehabilitation Services to the Department of Veterans' Affairs. [austender:6e0f4610-fb62-40ef-939a-bf5d235d3df6](https://www.tenders.gov.au/Atm/Show/6e0f4610-fb62-40ef-939a-bf5d235d3df6)
- **Saw** 2023-03-27: Department of Home Affairs, National Detector Dog Program Veterinary Pathology Services | 42120000 - Veterinary equipment and supplies | As Published | planned Quarter 3 2022/2023 | ref HOMEAFFAIRS/2123/APP (FCFF5D2E-2F52-4A41-AE3C-7B097D3159BA). [source](https://web.archive.org/web/20230327010915/https://www.tenders.gov.au/App/Show/79d264ea-05cb-fe57-f31e-53ba79a954f0)  
  **Predicted** If an Australian Government agency lists a planned medical procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2024-03-26.  
  **Happened** 2023-04-03, 7 days later: Department of Home Affairs, To Establish Contract for Detector Dog Program Pathology Services. [austender:6b45481f-fadb-4e64-90fc-f821eaa7bd51](https://www.tenders.gov.au/Atm/Show/6b45481f-fadb-4e64-90fc-f821eaa7bd51)

Signals with no tender (false alarms): 2021-03-19 Department of Health, Disability and Ageing (DC45AD02-4781-423F-8F38-0B2CA6C92088); 2022-03-13 Department of Health, Disability and Ageing (30B137FA-9785-437D-B435-71A1F45E2E8C); 2022-10-25 Department of Veterans' Affairs (B55B644C-F986-4161-BD76-D3A05612BACD).
Tenders with no signal (misses): [austender:79b3ee80-5df7-432b-bf4c-7bf8a9c10352](https://www.tenders.gov.au/Atm/Show/79b3ee80-5df7-432b-bf4c-7bf8a9c10352) 2026-11-26; [austender:524a6959-3645-44c8-8271-93fe3fd08dab](https://www.tenders.gov.au/Atm/Show/524a6959-3645-44c8-8271-93fe3fd08dab) 2026-11-26; [austender:db530f3b-1a79-4f02-8880-13462d7f46a0](https://www.tenders.gov.au/Atm/Show/db530f3b-1a79-4f02-8880-13462d7f46a0) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-07-01 to 2026-11-27; plus lab/corpus_extra/w4pw-au-austender-atms.jsonl (5705 tenders). Thresholds: lab/bench.py, top of file.

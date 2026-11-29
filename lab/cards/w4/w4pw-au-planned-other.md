# PROVEN: Australia: planned procurements in annual procurement plans, other

**Idea.** Every Australian Government entity must publish an Annual Procurement Plan on AusTender listing its planned procurements with the planned quarter; when the approach to market is published, its page quotes the plan reference.
**Rule.** If an Australian Government agency lists a planned other procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** AusTender, Annual Procurement Plans (planned procurements per agency)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 572 in the file, 394 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 27%: 105 of 394 (95% interval 23% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 94% (organisation level; after the signal: 97%; n=392) |
| Baseline 2: matched organisations without the signal | 94% (40 control organisations) |
| Same organisations, same length of time just before the signal | 96% |
| Lift over random days | 1.03 (95% interval 1.00 to 1.07) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.03 (95% interval 1.00 to 1.06) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 119 codes ever seen in a notice |
| Lead time (signal to tender) | median 105.0 days; middle half 36.0 to 206.0; 79% at least 30 days ahead (n=105) |
| Real tenders in scope | 4200; caught 119 (2.8%); missed 4081 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the approach to market
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 404 | 18% (73) | 1.7% (73 of 4200) | 1.07 |
| balanced | 365 | 394 | 27% (105) | 2.8% (119 of 4200) | 1.03 |
| wide | 730 | 380 | 29% (109) | 3.1% (130 of 4200) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 394 scoreable signals (need 30)
- PASS **hit rate**: 27%, 95% interval 23% to 31% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 119 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.03 (95% interval 1.00 to 1.07) over a baseline of 94%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 105.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-10-31: before 23% (65 of 278), after 34% (40 of 116)

## Leakage
- Signals with any linked tender: 119. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (3.8%). Signals dated by an archive copy or an estimate: 572. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 119; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-10-31: before 23% (65 of 278), after 34% (40 of 116). Holds.

## Organisations
- 62 organisations in the signals, 59 found as buyers in the corpus (58 exact name, 1 by name inside name, 0 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-02: National Indigenous Australians Agency, Delivery of the Work Exposure in Government (WEX) Program. | 86000000 - Education and Training Services | As Published | planned Quarter 3 2020/2021 | ref WEX (E91B0A7A-A0BE-432E-B3C0-6519B035C762). [source](https://web.archive.org/web/20210402195837/https://www.tenders.gov.au/App/Show/791a3347-9753-40f5-bfc2-5f4772daccfe)  
  **Predicted** If an Australian Government agency lists a planned other procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2022-04-02.  
  **Happened** 2021-10-25, 206 days later: National Indigenous Australians Agency, Work Exposure in Government (WEX) Program. [austender:a7c70b80-5fef-4b9d-9db6-8b41688a49bc](https://www.tenders.gov.au/Atm/Show/a7c70b80-5fef-4b9d-9db6-8b41688a49bc)
- **Saw** 2022-03-21: Department of Industry, Science and Resources, Condensation Mitigation (Stage 3) - Technical research / specialist consultation | 80100000 - Management advisory services | As Published | planned Quarter 3 2021/2022 | ref 2021/22 - ABCB - 016 (73BC4745-CE79-4A6B-9FEE-9EA1C696440F). [source](https://web.archive.org/web/20220321080545/https://www.tenders.gov.au/App/Show/7f39c34f-cf31-3216-4b91-e11d54f157a3)  
  **Predicted** If an Australian Government agency lists a planned other procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2023-03-21.  
  **Happened** 2022-11-29, 253 days later: Department of Industry, Science and Resources, Technical recommendations on condensation mitigation measures for NCC 2025. [austender:77618852-0575-4cd3-94c3-5b6406945908](https://www.tenders.gov.au/Atm/Show/77618852-0575-4cd3-94c3-5b6406945908)
- **Saw** 2023-03-15: Australian Bureau of Statistics, 2026 Census Digital Service | 81100000 - Professional engineering services | As Published | planned Quarter 3 2022/2023 | ref ABS2023.001 (75EF105B-D051-4AAC-AA64-EA96965CEA98). [source](https://web.archive.org/web/20230315022807/https://www.tenders.gov.au/App/Show/89219217-f4ef-286f-d849-7ba7e0ce977b)  
  **Predicted** If an Australian Government agency lists a planned other procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2024-03-14.  
  **Happened** 2023-06-28, 105 days later: Australian Bureau of Statistics, 2026 Census Digital Service. [austender:811ffb34-3364-42c5-9655-b84b56faba46](https://www.tenders.gov.au/Atm/Show/811ffb34-3364-42c5-9655-b84b56faba46)
- **Saw** 2023-03-15: Austrade, Sustainability framework and toolkit for tourism businesses | 86000000 - Education and Training Services | As Published | planned Quarter 2 2023/2024 | ref AUSSUS1 (C192D2B0-B7F4-4903-8C19-2C70B801FAE9). [source](https://web.archive.org/web/20230315022739/https://www.tenders.gov.au/App/Show/884eae22-c427-1a42-b9b1-8a1bf38be6ec)  
  **Predicted** If an Australian Government agency lists a planned other procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2024-03-14.  
  **Happened** 2023-04-20, 36 days later: Austrade, Sustainable Tourism Framework and Toolkit. [austender:e7273e88-6f9a-4834-9829-c1c2bb6dedd8](https://www.tenders.gov.au/Atm/Show/e7273e88-6f9a-4834-9829-c1c2bb6dedd8)
- **Saw** 2025-10-03: Australian Fisheries Management Authority, Supply of Electronic Monitoring Systems, Hardware, installation and Associated Support | 31160000 - Hardware | As Published | planned Quarter 2 2025/2026 | ref AFMA25-26-1 (2AC5D87F-D336-433F-8B75-394F56921B65). [source](https://web.archive.org/web/20251003221522/https://www.tenders.gov.au/App/Show/88809c4e-d87b-1550-158e-28acc503b981)  
  **Predicted** If an Australian Government agency lists a planned other procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2026-10-03.  
  **Happened** 2025-10-14, 11 days later: Australian Fisheries Management Authority, Request for Tender to establish a Panel Arrangement for the supply of Electronic Monitoring equipment on fishing vessels. [austender:3a3d1c11-a481-4764-9444-afe9943937c9](https://www.tenders.gov.au/Atm/Show/3a3d1c11-a481-4764-9444-afe9943937c9)

Signals with no tender (false alarms): 2021-03-11 Australian Bureau of Statistics (8789358F-3FAB-4D2F-B353-BA3BCE6F8FAE); 2022-03-13 Department of Foreign Affairs and Trade (1BCB2000-1737-47F8-9535-E00CDE38135F); 2022-10-25 Office of Parliamentary Counsel (51FF04E2-A17B-469D-827B-B5C789A41447).
Tenders with no signal (misses): [austender:96205ca2-0cae-4dfe-bc31-893d498aa5d1](https://www.tenders.gov.au/Atm/Show/96205ca2-0cae-4dfe-bc31-893d498aa5d1) 2026-11-27; [austender:47fa91f6-0ab5-4e84-aeb5-3e9f2b2be08d](https://www.tenders.gov.au/Atm/Show/47fa91f6-0ab5-4e84-aeb5-3e9f2b2be08d) 2026-11-27; [austender:bff6a12b-20fe-4a23-a2f3-f23a27e4fc63](https://www.tenders.gov.au/Atm/Show/bff6a12b-20fe-4a23-a2f3-f23a27e4fc63) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-07-01 to 2026-11-27; plus lab/corpus_extra/w4pw-au-austender-atms.jsonl (5705 tenders). Thresholds: lab/bench.py, top of file.

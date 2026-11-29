# PROVEN: Australia: planned procurements, counted from the planned quarter

**Idea.** Every Australian Government entity must publish an Annual Procurement Plan on AusTender listing its planned procurements with the planned quarter; when the approach to market is published, its page quotes the plan reference.
**Rule.** If an agency lists a planned procurement with a planned quarter, expect the approach to market quoting the plan reference between 90 days before and 270 days after the first day of that quarter.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** AusTender, Annual Procurement Plans (planned procurements per agency)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1402 in the file, 1105 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 260 of 1105 (95% interval 21% to 26%) |
| Baseline 1: same organisations, random days away from the signal's own window | 83% (organisation level; after the signal: 86%; n=1102) |
| Baseline 2: matched organisations without the signal | 83% (38 control organisations) |
| Same organisations, same length of time just before the signal | 96% |
| Lift over random days | 1.03 (95% interval 0.99 to 1.07) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.03 (95% interval 0.99 to 1.07) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1 of 323 codes ever seen in a notice |
| Lead time (signal to tender) | median 101.0 days; middle half 37.8 to 188.0; 80% at least 30 days ahead (n=260) |
| Real tenders in scope | 4463; caught 274 (6.1%); missed 4189 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the start of the planned quarter we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 1173 | 12% (137) | 3.2% (143 of 4463) | 1.07 |
| balanced | 270 | 1105 | 24% (260) | 6.1% (274 of 4463) | 1.03 |
| wide | 540 | 1033 | 28% (292) | 7.1% (318 of 4463) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1105 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 21% to 26% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 323 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.03 (95% interval 0.99 to 1.07) over a baseline of 83%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 101.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-15: before 25% (191 of 776), after 21% (69 of 329)

## Leakage
- Signals with any linked tender: 323. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0.3%.
- Hits inside 7 days: 12 (4.6%). Signals dated by an archive copy or an estimate: 1402. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 323; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-03-15: before 25% (191 of 776), after 21% (69 of 329). Holds.

## Organisations
- 69 organisations in the signals, 66 found as buyers in the corpus (65 exact name, 1 by name inside name, 0 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-14: Department of Defence, EST08429 - SMA Freshwater Reticulation Works | 83101500 - Water and sewer utilities | As Published | planned Quarter 1 2022/2023 | ref SEG-EWP-FY2022/23-062 (B6BDBA26-B270-4DF8-9E21-9F14B231D0A7). [source](https://web.archive.org/web/20220314151958/https://www.tenders.gov.au/App/Show/78970c4e-b2f1-cbf8-8b0f-e51af0df6fdc?page=10)  
  **Predicted** If an agency lists a planned procurement with a planned quarter, expect the approach to market quoting the plan reference between 90 days before and 270 days after the first day of that quarter. Window closes 2023-03-28.  
  **Happened** 2022-11-09, 240 days later: Department of Defence - DSRG, Singleton Military Area Freshwater Reticulation Works, NSW. [austender:94a52eff-cd69-41a4-b966-4a607c9e2a20](https://www.tenders.gov.au/Atm/Show/94a52eff-cd69-41a4-b966-4a607c9e2a20)
- **Saw** 2022-03-23: CSIRO, Provision of Freight and Courier Services | 78141501 - Freight forwarders services | Amended | planned Quarter 3 2021/2022 | ref CSIRORFT2022001 (2DDC88F1-C2A1-4560-8F29-1CF357EC6051). [source](https://web.archive.org/web/20220323091816/https://www.tenders.gov.au/App/Show/4fdc9ea2-9dd7-b623-2ce6-67947907f0f0)  
  **Predicted** If an agency lists a planned procurement with a planned quarter, expect the approach to market quoting the plan reference between 90 days before and 270 days after the first day of that quarter. Window closes 2022-09-28.  
  **Happened** 2022-07-01, 100 days later: CSIRO, Provision of Freight and Courier Services. [austender:6a9a0f3d-715d-4306-8141-650a2996263e](https://www.tenders.gov.au/Atm/Show/6a9a0f3d-715d-4306-8141-650a2996263e)
- **Saw** 2023-03-19: Department of Defence, EST08620 - RAAF Wagga 0436, 0437,0438, 0440 Refurb | 72100000 - Building construction and support and maintenance and repair services | As Published | planned Quarter 2 2023/2024 | ref SEG-EWP-FY2022/23-227 (F7B11353-55A1-4B82-8C68-47D0AEF64F94). [source](https://web.archive.org/web/20230319230722/https://www.tenders.gov.au/App/Show/78970c4e-b2f1-cbf8-8b0f-e51af0df6fdc?page=21)  
  **Predicted** If an agency lists a planned procurement with a planned quarter, expect the approach to market quoting the plan reference between 90 days before and 270 days after the first day of that quarter. Window closes 2024-06-27.  
  **Happened** 2023-09-22, 187 days later: Department of Defence - DSRG, RAAF Wagga 0435, 0436, 0437, 0438, 0440 Refurbishment, NSW. [austender:6e9a5c59-db5d-447b-a6ab-b89e501edb6d](https://www.tenders.gov.au/Atm/Show/6e9a5c59-db5d-447b-a6ab-b89e501edb6d)
- **Saw** 2023-11-14: Department of Industry, Science and Resources, MALDI-TOF analyser for microbiological identification | 41100000 - Laboratory and scientific equipment | As Published | planned Quarter 2 2023/2024 | ref 015 - NMI - 2023/24 (9E992E87-D9E5-4C55-BA50-D95FB7F57861). [source](https://web.archive.org/web/20231114165859/https://www.tenders.gov.au/App/Show/7f39c34f-cf31-3216-4b91-e11d54f157a3?page=2)  
  **Predicted** If an agency lists a planned procurement with a planned quarter, expect the approach to market quoting the plan reference between 90 days before and 270 days after the first day of that quarter. Window closes 2024-06-27.  
  **Happened** 2023-12-21, 37 days later: Department of Industry, Science and Resources, Procurement of a MALDI-TOF system.. [austender:b081cc5c-5bb9-488d-a802-bc1d2d34fc47](https://www.tenders.gov.au/Atm/Show/b081cc5c-5bb9-488d-a802-bc1d2d34fc47)
- **Saw** 2025-12-11: Department of Climate Change, Energy, the Environment and Water, Training services by RTOs for the Nationwide House Energy Rating Scheme (NatHERS) for existing homes assessors Original: Training services for the Nationwide Ho | 86000000 - Education and Training Services | Amended | planned Quarter 3 2025/2026 | ref ATM_2025_5389 (98F06726-3B3D-4922-813B-2653D83D35D1). [source](https://web.archive.org/web/20251211144323/https://www.tenders.gov.au/App/Show/056e8df9-013c-48c5-b73f-dcc5924f23ec?page=2)  
  **Predicted** If an agency lists a planned procurement with a planned quarter, expect the approach to market quoting the plan reference between 90 days before and 270 days after the first day of that quarter. Window closes 2026-09-28.  
  **Happened** 2025-12-23, 12 days later: Department of Climate Change, Energy, the Environment and Water, Training services by RTOs for Nationwide House Energy Rating Scheme (NatHERS) for existing homes assessors. [austender:b176b98e-2f16-43ce-8b98-fbff56bcb2ee](https://www.tenders.gov.au/Atm/Show/b176b98e-2f16-43ce-8b98-fbff56bcb2ee)

Signals with no tender (false alarms): 2021-03-11 Australian Bureau of Statistics (8789358F-3FAB-4D2F-B353-BA3BCE6F8FAE); 2022-03-14 Department of Defence (07BA41E3-71AB-4E3D-9AD5-8BD6F0D418EB); 2022-10-31 Department of Defence (ABF952D0-44AA-4D22-8E1F-F59069391A0B).
Tenders with no signal (misses): [austender:96205ca2-0cae-4dfe-bc31-893d498aa5d1](https://www.tenders.gov.au/Atm/Show/96205ca2-0cae-4dfe-bc31-893d498aa5d1) 2026-11-27; [austender:47fa91f6-0ab5-4e84-aeb5-3e9f2b2be08d](https://www.tenders.gov.au/Atm/Show/47fa91f6-0ab5-4e84-aeb5-3e9f2b2be08d) 2026-11-27; [austender:bff6a12b-20fe-4a23-a2f3-f23a27e4fc63](https://www.tenders.gov.au/Atm/Show/bff6a12b-20fe-4a23-a2f3-f23a27e4fc63) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-07-01 to 2026-11-27; plus lab/corpus_extra/w4pw-au-austender-atms.jsonl (5705 tenders). Thresholds: lab/bench.py, top of file.

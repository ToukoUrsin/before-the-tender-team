# PROVEN: Australia: planned procurements in annual procurement plans, transport

**Idea.** Every Australian Government entity must publish an Annual Procurement Plan on AusTender listing its planned procurements with the planned quarter; when the approach to market is published, its page quotes the plan reference.
**Rule.** If an Australian Government agency lists a planned transport procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** AusTender, Annual Procurement Plans (planned procurements per agency)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 50 in the file, 34 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 41%: 14 of 34 (95% interval 26% to 58%) |
| Baseline 1: same organisations, random days away from the signal's own window | 97% (organisation level; after the signal: 97%; n=34) |
| Baseline 2: matched organisations without the signal | 98% (32 control organisations) |
| Same organisations, same length of time just before the signal | 97% |
| Lift over random days | 1.00 (95% interval 0.91 to 1.10) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 0.99 (95% interval 0.90 to 1.09) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 16 codes ever seen in a notice |
| Lead time (signal to tender) | median 159.0 days; middle half 90.0 to 191.2; 93% at least 30 days ahead (n=14) |
| Real tenders in scope | 3056; caught 16 (0.5%); missed 3040 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the approach to market
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 38 | 29% (11) | 0.4% (11 of 3056) | 1.06 |
| balanced | 365 | 34 | 41% (14) | 0.5% (16 of 3056) | 1.00 |
| wide | 730 | 34 | 44% (15) | 0.6% (17 of 3056) | 0.97 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 34 scoreable signals (need 30)
- PASS **hit rate**: 41%, 95% interval 26% to 58% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 16 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.91 to 1.10) over a baseline of 97%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 159.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-10-26: before 35% (8 of 23), after 55% (6 of 11)

## Leakage
- Signals with any linked tender: 16. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 50. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 16; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-10-26: before 35% (8 of 23), after 55% (6 of 11). Holds.

## Organisations
- 17 organisations in the signals, 17 found as buyers in the corpus (16 exact name, 1 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-12: Department of Home Affairs, Mail Services | 78102203 - Mailing or mail pick up or delivery services | Amended | planned Quarter 1 2021/2022 | ref HOMEAFFAIRS/2078/APP (0EFC04AB-A204-44E9-BF9F-58CE1D079C20). [source](https://web.archive.org/web/20220512135248/https://www.tenders.gov.au/App/Show/79d264ea-05cb-fe57-f31e-53ba79a954f0)  
  **Predicted** If an Australian Government agency lists a planned transport procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2023-05-12.  
  **Happened** 2022-10-12, 153 days later: Department of Home Affairs, REQUEST FOR TENDER (RFT) FOR THE PROVISION OF MAIL SERVICES. [austender:e244ea74-c651-4165-9ae4-2eb767fd9ae5](https://www.tenders.gov.au/Atm/Show/e244ea74-c651-4165-9ae4-2eb767fd9ae5)
- **Saw** 2022-05-12: Department of Home Affairs, Cargo transport services from port facilities | 78100000 - Mail and cargo transport | As Published | planned Quarter 3 2021/2022 | ref HOMEAFFAIRS/2081/APP (56B92E92-CB98-467B-A186-E272218D98DA). [source](https://web.archive.org/web/20220512135248/https://www.tenders.gov.au/App/Show/79d264ea-05cb-fe57-f31e-53ba79a954f0)  
  **Predicted** If an Australian Government agency lists a planned transport procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2023-05-12.  
  **Happened** 2022-11-30, 202 days later: Department of Home Affairs, Provision of Transport Services. [austender:f6bcd3e1-3300-44fc-9341-3de990f864cf](https://www.tenders.gov.au/Atm/Show/f6bcd3e1-3300-44fc-9341-3de990f864cf)
- **Saw** 2023-03-18: Department of Climate Change, Energy, the Environment and Water, Ice Core Cold Storage | 78131800 - Specialised warehousing and storage | As Published | planned Quarter 4 2022/2023 | ref 23/135 (67192019-CB7F-42CD-945C-561A16BF3205). [source](https://web.archive.org/web/20230318232622/https://www.tenders.gov.au/App/Show/056e8df9-013c-48c5-b73f-dcc5924f23ec)  
  **Predicted** If an Australian Government agency lists a planned transport procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2024-03-17.  
  **Happened** 2023-04-24, 37 days later: Department of Climate Change, Energy, the Environment and Water, Ice Core Cold Storage and Transport. [austender:30aa5c6e-b9f7-4cb2-b82d-9b94115af85a](https://www.tenders.gov.au/Atm/Show/30aa5c6e-b9f7-4cb2-b82d-9b94115af85a)
- **Saw** 2023-06-07: Department of Home Affairs, Provision of In-Service Support for the Australian Border Force's Littoral Vessel Fleet | 78180000 - Transportation repair or maintenance services | Amended | planned Quarter 4 2022/2023 | ref HOMEAFFAIRS/2129/APP (02FD4568-20C1-4421-B155-AAC260B52239). [source](https://web.archive.org/web/20230607122118/https://www.tenders.gov.au/App/Show/79d264ea-05cb-fe57-f31e-53ba79a954f0)  
  **Predicted** If an Australian Government agency lists a planned transport procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2024-06-06.  
  **Happened** 2023-12-04, 180 days later: Department of Home Affairs, Small Vessels In Service Support (ISS). [austender:147951e6-e397-4077-aa95-6d78f1a3037a](https://www.tenders.gov.au/Atm/Show/147951e6-e397-4077-aa95-6d78f1a3037a)
- **Saw** 2024-06-11: Department of Home Affairs, Provision of In-Service Support (ISS) for multiple ABF vessels including Thaiyak, Bay Class and Ocean Shield | 78180000 - Transportation repair or maintenance services | Amended | planned Quarter 4 2023/2024 | ref HOMEAFFAIRS/2153/APP (571FA927-5A83-4276-A646-537EA885D856). [source](https://web.archive.org/web/20240611174823/https://www.tenders.gov.au/App/Show/79d264ea-05cb-fe57-f31e-53ba79a954f0)  
  **Predicted** If an Australian Government agency lists a planned transport procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2025-06-11.  
  **Happened** 2024-09-06, 87 days later: Department of Home Affairs, Multi-Vessel In-Service Support. [austender:44d55b90-1a8b-4289-b758-52e922491ffb](https://www.tenders.gov.au/Atm/Show/44d55b90-1a8b-4289-b758-52e922491ffb)

Signals with no tender (false alarms): 2021-03-27 Department of Home Affairs (60C602C7-194F-451D-974A-4DE35869A726); 2022-03-21 Department of Industry, Science and Resources (34090257-DE6A-4C8A-9F7B-955919F967DA); 2022-10-26 Department of Home Affairs (1E8A5421-5D3B-402E-8146-106D6826165E).
Tenders with no signal (misses): [austender:47fa91f6-0ab5-4e84-aeb5-3e9f2b2be08d](https://www.tenders.gov.au/Atm/Show/47fa91f6-0ab5-4e84-aeb5-3e9f2b2be08d) 2026-11-27; [austender:bff6a12b-20fe-4a23-a2f3-f23a27e4fc63](https://www.tenders.gov.au/Atm/Show/bff6a12b-20fe-4a23-a2f3-f23a27e4fc63) 2026-11-27; [austender:79b3ee80-5df7-432b-bf4c-7bf8a9c10352](https://www.tenders.gov.au/Atm/Show/79b3ee80-5df7-432b-bf4c-7bf8a9c10352) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-07-01 to 2026-11-27; plus lab/corpus_extra/w4pw-au-austender-atms.jsonl (5705 tenders). Thresholds: lab/bench.py, top of file.

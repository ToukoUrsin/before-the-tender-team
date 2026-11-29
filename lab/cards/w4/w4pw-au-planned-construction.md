# PARTIAL: Australia: planned procurements in annual procurement plans, construction

**Idea.** Every Australian Government entity must publish an Annual Procurement Plan on AusTender listing its planned procurements with the planned quarter; when the approach to market is published, its page quotes the plan reference.
**Rule.** If an Australian Government agency lists a planned construction procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** AusTender, Annual Procurement Plans (planned procurements per agency)

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2022-10-25: before 30% (95 of 322), after 15% (16 of 110))

| | |
|---|---|
| Signals | 554 in the file, 432 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 26%: 111 of 432 (95% interval 22% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=432) |
| Baseline 2: matched organisations without the signal | 97% (33 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 1.00 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.03 (95% interval 1.02 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1 of 122 codes ever seen in a notice |
| Lead time (signal to tender) | median 126.0 days; middle half 50.5 to 199.5; 86% at least 30 days ahead (n=111) |
| Real tenders in scope | 2826; caught 113 (4.0%); missed 2713 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the approach to market
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 432 | 15% (65) | 2.4% (67 of 2826) | 1.00 |
| balanced | 365 | 432 | 26% (111) | 4.0% (113 of 2826) | 1.00 |
| wide | 730 | 431 | 28% (119) | 4.3% (121 of 2826) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 432 scoreable signals (need 30)
- PASS **hit rate**: 26%, 95% interval 22% to 30% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 122 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 1.00 to 1.00) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.8% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 126.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-10-25: before 30% (95 of 322), after 15% (16 of 110)

## Leakage
- Signals with any linked tender: 122. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0.8%.
- Hits inside 7 days: 3 (2.7%). Signals dated by an archive copy or an estimate: 554. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 122; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-10-25: before 30% (95 of 322), after 15% (16 of 110). Does not hold.

## Organisations
- 18 organisations in the signals, 18 found as buyers in the corpus (17 exact name, 1 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-14: Department of Defence, EST07502 - Holsworthy Tobruk Lines Minor R&M | 72100000 - Building construction and support and maintenance and repair services | As Published | planned Quarter 1 2022/2023 | ref SEG-EWP-FY2022/23-042 (866037A6-C5BF-4816-85A1-EB46257E2DD8). [source](https://web.archive.org/web/20220314030320/https://www.tenders.gov.au/App/Show/78970c4e-b2f1-cbf8-8b0f-e51af0df6fdc?page=8)  
  **Predicted** If an Australian Government agency lists a planned construction procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2023-03-14.  
  **Happened** 2022-07-18, 126 days later: Department of Defence - DSRG, Holsworthy Tobruk Lines Minor Repairs and Maintenance, NSW. [austender:f516b6ea-cd9c-49f5-a63f-a123666502f6](https://www.tenders.gov.au/Atm/Show/f516b6ea-cd9c-49f5-a63f-a123666502f6)
- **Saw** 2022-03-14: Department of Defence, EST08191 Oakey Combined Mess Minor Refurb | 72100000 - Building construction and support and maintenance and repair services | As Published | planned Quarter 1 2022/2023 | ref SEG-EWP-FY2022/23-014 (F3E9E21C-FF98-45B7-BF40-E1712504A618). [source](https://web.archive.org/web/20220314152204/https://www.tenders.gov.au/App/Show/78970c4e-b2f1-cbf8-8b0f-e51af0df6fdc?page=9)  
  **Predicted** If an Australian Government agency lists a planned construction procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2023-03-14.  
  **Happened** 2022-09-29, 199 days later: Department of Defence - DSRG, Oakey Combined Mess Minor Refurbishment, QLD. [austender:6d47ed37-b819-4814-9721-17a64bd66fc9](https://www.tenders.gov.au/Atm/Show/6d47ed37-b819-4814-9721-17a64bd66fc9)
- **Saw** 2022-03-14: Department of Defence, EST07005 - HMAS Penguin Bldg 6 Refurbishment | 72100000 - Building construction and support and maintenance and repair services | As Published | planned Quarter 4 2021/2022 | ref SEG-EWP-FY2021/22-039 (34B29369-D5AF-413B-B8F7-D2BC86F924A1). [source](https://web.archive.org/web/20220314152302/https://www.tenders.gov.au/App/Show/78970c4e-b2f1-cbf8-8b0f-e51af0df6fdc?page=4)  
  **Predicted** If an Australian Government agency lists a planned construction procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2023-03-14.  
  **Happened** 2022-04-07, 24 days later: Department of Defence - DSRG, HMAS Penguin Building 6 Refurbishment, NSW. [austender:742cedb2-7d93-4f94-8387-d4cff8d51551](https://www.tenders.gov.au/Atm/Show/742cedb2-7d93-4f94-8387-d4cff8d51551)
- **Saw** 2022-10-25: Department of Defence, Army Aviation Omnibus Program of Works (consisting of ESTL4503PH1 ARH Facilities, ESTL4507PH1 Blackhawk and EST09098 HQ | 72100000 - Building construction and support and maintenance and repair services | As Published | planned Quarter 3 2022/2023 | ref SEG-CFI-ESTL4503PH1 (6C93F0E0-D40D-44DD-A086-1F9EEDE3F520). [source](https://web.archive.org/web/20221025011041/https://www.tenders.gov.au/App/Show/78970c4e-b2f1-cbf8-8b0f-e51af0df6fdc?page=14)  
  **Predicted** If an Australian Government agency lists a planned construction procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2023-10-25.  
  **Happened** 2023-07-03, 251 days later: Department of Defence - DSRG, Army Aviation Program of Works (Townsville) - Request for Tender - Managing Contractor (MCC-1 2021). [austender:3cae6bb1-739b-400b-9f04-38dcc0d52309](https://www.tenders.gov.au/Atm/Show/3cae6bb1-739b-400b-9f04-38dcc0d52309)
- **Saw** 2022-10-26: Department of Infrastructure, Transport, Regional Development, Communications, Sport and the Arts, Roof Restoration - Norfolk Island Government House | 72100000 - Building construction and support and maintenance and repair services | As Published | planned Quarter 2 2022/2023 | ref 2022/23-05 (1A75BAAA-DC88-41F2-9DBB-DB5591C2337A). [source](https://web.archive.org/web/20221026100730/https://www.tenders.gov.au/App/Show/57a2a143-9082-d237-2e07-322ec0a21e23?page=2)  
  **Predicted** If an Australian Government agency lists a planned construction procurement in its annual procurement plan, expect the approach to market quoting that plan reference within 365 days. Window closes 2023-10-26.  
  **Happened** 2022-12-15, 50 days later: Department of Infrastructure, Transport, Regional Development, Communications, Sport and the Arts, Roof Restoration for Government House on Norfolk Island. [austender:80860291-928c-423c-874f-cfab4ec19ddf](https://www.tenders.gov.au/Atm/Show/80860291-928c-423c-874f-cfab4ec19ddf)

Signals with no tender (false alarms): 2021-03-17 Australian Nuclear Science and Technology Organisation (6773BEDA-C215-41F5-B782-10ADD1652666); 2022-03-14 Department of Defence (F5D7865B-1DBD-4004-B2E8-C59409AD1CB6); 2022-10-25 Department of Defence (E049C145-CA75-48E4-8CBE-DC887C21962B).
Tenders with no signal (misses): [austender:47fa91f6-0ab5-4e84-aeb5-3e9f2b2be08d](https://www.tenders.gov.au/Atm/Show/47fa91f6-0ab5-4e84-aeb5-3e9f2b2be08d) 2026-11-27; [austender:bff6a12b-20fe-4a23-a2f3-f23a27e4fc63](https://www.tenders.gov.au/Atm/Show/bff6a12b-20fe-4a23-a2f3-f23a27e4fc63) 2026-11-27; [austender:79b3ee80-5df7-432b-bf4c-7bf8a9c10352](https://www.tenders.gov.au/Atm/Show/79b3ee80-5df7-432b-bf4c-7bf8a9c10352) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-07-01 to 2026-11-27; plus lab/corpus_extra/w4pw-au-austender-atms.jsonl (5705 tenders). Thresholds: lab/bench.py, top of file.

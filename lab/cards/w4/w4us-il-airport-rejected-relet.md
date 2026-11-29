# PROVEN: Illinois: airport item with all bids rejected -> the same contract number in a later IDOT Notice of Letting

**Idea.** When a state transport department rejects all bids on an airport job it almost always advertises the same job again, under the same contract number, some months later.
**Rule.** When an airport item in an IDOT letting gets the status Rejected (all bids rejected), expect the same contract number in a later IDOT Notice of Letting (Transportation Bulletin) within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Illinois Department of Transportation, Transportation Bulletin, Notice of Letting pages (item status and status date)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 76 in the file, 65 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 51%: 33 of 65 (95% interval 39% to 63%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.9% (organisation level; after the signal: 51%; n=65) |
| Baseline 2: matched organisations without the signal | 0% (19 control organisations) |
| Same organisations, same length of time just before the signal | 52% |
| Lift over random days | 9.03 (95% interval 3.27 to 24.97) |
| Lift over matched organisations | 67.00 (95% interval 4.19 to 1070.88) |
| Lead time (signal to tender) | median 88.0 days; middle half 33.0 to 186.0; 76% at least 30 days ahead (n=33) |
| Real tenders in scope | 240; caught 35 (15%); missed 205 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the re-letting
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 68 | 35% (24) | 10% (25 of 240) | 9.33 |
| balanced | 365 | 65 | 51% (33) | 15% (35 of 240) | 9.03 |
| wide | 540 | 59 | 54% (32) | 15% (36 of 240) | 10.26 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 65 scoreable signals (need 30)
- PASS **hit rate**: 51%, 95% interval 39% to 63% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 9.03 (95% interval 3.27 to 24.97) over a baseline of 4.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 67.00 (95% interval 4.19 to 1070.88) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 76 of 76 dates are estimates; scored 45 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 88.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-05-18: before 49% (22 of 45), after 55% (11 of 20)

## Leakage
- Signals with any linked tender: 37. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (9.1%). Signals dated by an archive copy or an estimate: 76. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-18: before 49% (22 of 45), after 55% (11 of 20). Holds.

## Organisations
- 42 organisations in the signals, 42 found as buyers in the corpus (42 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-11-01: ILAV-VE: Vermilion Regional Airport (Danville) (airport owner; contract let by the Illinois Department of Transportation), Bids rejected: item 03A-VE055 of the letting of 2021-07-30: Realign Taxiway A, Phase 1 (ILREJ-2021-07-30-03A-VE055). [source](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/59d7cf64-1b64-4e46-8110-c154207bf5bf)  
  **Predicted** When an airport item in an IDOT letting gets the status Rejected (all bids rejected), expect the same contract number in a later IDOT Notice of Letting (Transportation Bulletin) within 365 days. Window closes 2022-11-01.  
  **Happened** 2022-05-06, 186 days later: ILAV-VE: Vermilion Regional Airport (Danville) (airport owner; contract let by the Illinois Department of Transportation), Realign Taxiway A, Phase 1. [idot:2022-06-17:01A-VE055](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/47e17f06-726a-42d4-8b61-3be2d42f059e)
- **Saw** 2022-11-06: ILAV-UN: University of Illinois-Willard Airport (Champaign-Urbana) (airport owner; contract let by the Illinois Department of Transportation), Bids rejected: item 03A-UN061 of the letting of 2022-06-17: New Runway 4 and 22 FAA PAPIs (ILREJ-2022-06-17-03A-UN061). [source](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/47e17f06-726a-42d4-8b61-3be2d42f059e)  
  **Predicted** When an airport item in an IDOT letting gets the status Rejected (all bids rejected), expect the same contract number in a later IDOT Notice of Letting (Transportation Bulletin) within 365 days. Window closes 2023-11-06.  
  **Happened** 2022-12-09, 33 days later: ILAV-UN: University of Illinois-Willard Airport (Champaign-Urbana) (airport owner; contract let by the Illinois Department of Transportation), New Runway 4 and 22 FAA PAPIs - Phase 1 Electrical. [idot:2023-01-20:05A-UN061](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/99f15991-4050-4117-960e-b012f888a553)
- **Saw** 2024-01-14: ILAV-ED: Edgar County Airport (Paris) (airport owner; contract let by the Illinois Department of Transportation), Bids rejected: item 06A-ED021 of the letting of 2023-09-22: Replace Runway 9/27 Pulse Light Approach Slope Indicator (PLASI) with a Precision Approach Path Indicator (PAPI) (ILREJ-2023-09-22-06A-ED021). [source](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/e4d3f35d-9a45-4bed-91fa-8b8c732b2703)  
  **Predicted** When an airport item in an IDOT letting gets the status Rejected (all bids rejected), expect the same contract number in a later IDOT Notice of Letting (Transportation Bulletin) within 365 days. Window closes 2025-01-13.  
  **Happened** 2024-01-26, 12 days later: ILAV-ED: Edgar County Airport (Paris) (airport owner; contract let by the Illinois Department of Transportation), Replace Runway 9/27 Pulse Light Approach Slope Indicator (PLASI) with a Precision Approach Path Indicator (PAPI). [idot:2024-03-08:01A-ED021](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/0c6f6f5f-8100-4d32-8c1f-5fba38202905)
- **Saw** 2024-07-01: ILAV-BN: Benton Municipal Airport (airport owner; contract let by the Illinois Department of Transportation), Bids rejected: item 06A-BN020 of the letting of 2024-04-26: Replace Runway and Taxiway Lights, Windcone, and REILS (ILREJ-2024-04-26-06A-BN020). [source](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/d0438961-bc6d-484b-8110-d1e7df4e6150)  
  **Predicted** When an airport item in an IDOT letting gets the status Rejected (all bids rejected), expect the same contract number in a later IDOT Notice of Letting (Transportation Bulletin) within 365 days. Window closes 2025-07-01.  
  **Happened** 2024-09-27, 88 days later: ILAV-BN: Benton Municipal Airport (airport owner; contract let by the Illinois Department of Transportation), Replace Runway and Taxiway Lights, Windcone, and REILS. [idot:2024-11-08:04A-BN020](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/8654773c-6109-47ab-9675-034559c1e2c3)
- **Saw** 2024-08-15: ILAV-RB: Crawford County Airport (Robinson) (airport owner; contract let by the Illinois Department of Transportation), Bids rejected: item 07A-RB022 of the letting of 2023-11-17: Install LED Precision Approach Path Indicator (PAPI) System and Associated Electrical Improvements of Duct, Structures, Cabling, and Vault Work (ILREJ-2023-11-17-07A-RB022). [source](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/89771424-6569-48fc-861a-6a446617c78e)  
  **Predicted** When an airport item in an IDOT letting gets the status Rejected (all bids rejected), expect the same contract number in a later IDOT Notice of Letting (Transportation Bulletin) within 365 days. Window closes 2025-08-15.  
  **Happened** 2025-03-14, 211 days later: ILAV-RB: Crawford County Airport (Robinson) (airport owner; contract let by the Illinois Department of Transportation), Install LED Precision Approach Path Indicator (PAPI) System and Associated Electrical Improvements of Duct, Structures, Cabling, and Vault Work. [idot:2025-04-25:08A-RB022](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/fe525018-7cb6-485a-a179-a954694c85d0)

Signals with no tender (false alarms): 2020-04-09 ILAV-TR: Tri-Township Airport (Savanna) (airport owner; contract let by the Illinois Department of Transportation) (ILREJ-2020-01-17-07A-TR009); 2022-05-22 ILAV-LW: Lawrenceville-Vincennes International Airport (airport owner; contract let by the Illinois Department of Transportation) (ILREJ-2021-06-11-05A-LW030); 2024-02-03 ILAV-FL: Flora Municipal Airport (airport owner; contract let by the Illinois Department of Transportation) (ILREJ-2023-11-17-03A-FL035).
Tenders with no signal (misses): [idot:2026-11-06:01A-AU072](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/e46f681e-d9d6-470b-8681-93bf2f5b201b) 2026-09-25; [idot:2026-09-18:02A-AU075](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/65d994df-81db-4009-9161-3614364e03e7) 2026-08-07; [idot:2026-09-18:03A-VE060](https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/65d994df-81db-4009-9161-3614364e03e7) 2026-08-07.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-01-24 to 2026-09-25; plus lab/corpus_extra/w4us-il-idot-airport-lettings.jsonl (323 tenders). Thresholds: lab/bench.py, top of file.

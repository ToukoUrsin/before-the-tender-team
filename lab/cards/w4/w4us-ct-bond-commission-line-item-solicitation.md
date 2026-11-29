# PARTIAL: Connecticut: the State Bond Commission funds a named building and kind of work in an item cost table, then a state buyer advertises that job

**Idea.** Most Bond Commission items for state buildings carry a small table: one line per job, with the building, the kind of work (roof, chiller, elevator, cameras) and the dollars. These lines are far more numerous than items with a project number. The test: does a solicitation naming the same building and kind of work appear on the state bid board afterwards.
**Rule.** If a Connecticut State Bond Commission agenda item lists a named state building with a kind of work and a dollar amount in its cost table (and does not say bids were already received), expect a solicitation from a state buyer on CTsource that names the same building and the same kind of work within 547 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Connecticut State Bond Commission, meeting agendas (Office of Policy and Management, one PDF per meeting)

**Verdict: PARTIAL.** fails: hit rate (7.9%, 95% interval 4.3% to 14% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.30 (95% interval 0.54 to 3.14) over a baseline of 6.0%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 168 in the file, 127 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.9%: 10 of 127 (95% interval 4.3% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.0% (organisation level; after the signal: 7.9%; n=127) |
| Baseline 2: matched organisations without the signal | 0.5% (5 control organisations) |
| Same organisations, same length of time just before the signal | 3.3% |
| Lift over random days | 1.30 (95% interval 0.54 to 3.14) |
| Lift over matched organisations | 9.55 (95% interval 1.36 to 67.02) |
| Lead time (signal to tender) | median 441.5 days; middle half 300.8 to 484.8; 100% at least 30 days ahead (n=10) |
| Real tenders in scope | 927; caught 15 (1.6%); missed 912 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the solicitation
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 140 | 3.6% (5) | 0.5% (5 of 927) | 0.75 |
| balanced | 547 | 127 | 7.9% (10) | 1.6% (15 of 927) | 1.30 |
| wide | 730 | 115 | 10% (12) | 2.2% (20 of 927) | 1.65 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 127 scoreable signals (need 30)
- FAIL **hit rate**: 7.9%, 95% interval 4.3% to 14% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.30 (95% interval 0.54 to 3.14) over a baseline of 6.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.55 (95% interval 1.36 to 67.02) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 441.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-12-15: before 7.7% (7 of 91), after 8.3% (3 of 36)

## Leakage
- Signals with any linked tender: 17. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-15: before 7.7% (7 of 91), after 8.3% (3 of 36). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-21: DAS Construction Services, State Bond Commission agenda of 2021-12-21, item 48, Department Of Emergency Services And Public Protection, cost-table line: Replace Generator Systems – Troop A, F and I, 750,000 dollars. (2021-12-21#48#REPLACE-GENERATOR-SYSTEMS-TROOP-A-F-AND-I). [source](https://portal.ct.gov/opm/-/media/opm/bud-capital-budget/agendas/cy-2021/agenda_dec21_2021_revised.pdf?rev=3df11796fd4640d59c2666083960e231&hash=96CFD7494AD8ECF152362C3FE2FFAFFB)  
  **Predicted** If a Connecticut State Bond Commission agenda item lists a named state building with a kind of work and a dollar amount in its cost table (and does not say bids were already received), expect a solicitation from a state buyer on CTsource that names the same building and the same kind of work within 547 days. Window closes 2023-06-21.  
  **Happened** 2023-04-13, 478 days later: DAS Construction Services, [CT-ITB] Invitation to Bid for Construction Services. [ctsource:112480](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/112480?customerid=51)
- **Saw** 2021-12-21: DAS Construction Services, State Bond Commission agenda of 2021-12-21, item 42, Department Of Administrative Services, cost-table line: Design HVAC Replacement – 505 Hudson Street - Hartford, 55,000 dollars. (2021-12-21#42#DESIGN-HVAC-REPLACEMENT-505-HUDSON-STREET-HARTFORD). [source](https://portal.ct.gov/opm/-/media/opm/bud-capital-budget/agendas/cy-2021/agenda_dec21_2021_revised.pdf?rev=3df11796fd4640d59c2666083960e231&hash=96CFD7494AD8ECF152362C3FE2FFAFFB)  
  **Predicted** If a Connecticut State Bond Commission agenda item lists a named state building with a kind of work and a dollar amount in its cost table (and does not say bids were already received), expect a solicitation from a state buyer on CTsource that names the same building and the same kind of work within 547 days. Window closes 2023-06-21.  
  **Happened** 2023-04-28, 493 days later: DAS Construction Services, [CT-ITB] Invitation to Bid for Construction Services. [ctsource:113238](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/113238?customerid=51)
- **Saw** 2023-06-30: DAS Construction Services, State Bond Commission agenda of 2023-06-30, item 5, Department Of Correction, cost-table line: Window and Door Replacement – Phase I – Osborn CI, 10,000,000 dollars. (2023-06-30#5#WINDOW-AND-DOOR-REPLACEMENT-PHASE-I-OSBORN-CI). [source](https://portal.ct.gov/opm/-/media/opm/bud-capital-budget/agendas/cy-2023/revisedagenda_june30_2023.pdf?rev=1342d1669c8344fdac2077de3a3c2e5d&hash=B9B0FAC39485B7B9A6D951C220A5EA8D)  
  **Predicted** If a Connecticut State Bond Commission agenda item lists a named state building with a kind of work and a dollar amount in its cost table (and does not say bids were already received), expect a solicitation from a state buyer on CTsource that names the same building and the same kind of work within 547 days. Window closes 2024-12-28.  
  **Happened** 2024-04-12, 287 days later: DAS Construction Services, [CT-ITB] BI‐JA-485‐CMR ‐ Notice of CMR Invitation to Bid ‐ 99A Final Cleaning. [ctsource:123293](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/123293?customerid=51)
- **Saw** 2024-06-07: DAS Construction Services, State Bond Commission agenda of 2024-06-07, item 6, Department Of Correction, cost-table line: Hartford CC & Bridgeport CC – HVAC installation and electrical upgrades, 25,000,000 dollars. (2024-06-07#6#HARTFORD-CC-BRIDGEPORT-CC-HVAC-INSTALLATION-AND-EL). [source](https://portal.ct.gov/opm/-/media/opm/bud-capital-budget/agendas/cy-2024/agenda_jun7_2024revised.pdf?rev=9ebdf67188ac4041bed077df3a807cd0&hash=473BC0F58F90367AA5F5B4FC6C37579C)  
  **Predicted** If a Connecticut State Bond Commission agenda item lists a named state building with a kind of work and a dollar amount in its cost table (and does not say bids were already received), expect a solicitation from a state buyer on CTsource that names the same building and the same kind of work within 547 days. Window closes 2025-12-06.  
  **Happened** 2025-02-19, 257 days later: DAS Construction Services, [CT-RFQ] Request for Qualifications for Architect/Engineer (A/E) Services. [ctsource:132515](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/132515?customerid=51)
- **Saw** 2025-04-11: DAS Construction Services, State Bond Commission agenda of 2025-04-11, item 32, Department Of Administrative Services, cost-table line: 395 West Main Interior Renovations (DCF), 280,000 dollars. (2025-04-11#32#395-WEST-MAIN-INTERIOR-RENOVATIONS-DCF). [source](https://portal.ct.gov/-/media/opm/bud-capital-budget/agendas/cy-2025/agenda_apr11_2025.pdf?rev=6dfcbea4154c4ef5ab81eb23c51d1c9b)  
  **Predicted** If a Connecticut State Bond Commission agenda item lists a named state building with a kind of work and a dollar amount in its cost table (and does not say bids were already received), expect a solicitation from a state buyer on CTsource that names the same building and the same kind of work within 547 days. Window closes 2026-10-10.  
  **Happened** 2026-06-08, 423 days later: DAS Construction Services, [CT-ITB] Invitation to Bid for Construction Services. [ctsource:144634](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/144634?customerid=51)

Signals with no tender (false alarms): 2020-12-18 DAS Construction Services (2020-12-18#19#DESIGN-PARKING-LOT-REPLACEMENT-LIBRARY-FOR-THE-BLI); 2022-07-29 DAS Construction Services (2022-07-29#9#FIRE-ALARM-REPLACEMENT-BROOKLYN-CI); 2023-12-15 DAS Construction Services (2023-12-15#25#LOWER-COLLINSVILLE-DAM-BURLINGTON-AVON).
Tenders with no signal (misses): [ctsource:147011](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/147011?customerid=51) 2026-11-23; [ctsource:146975](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/146975?customerid=51) 2026-11-20; [ctsource:146918](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/146918?customerid=51) 2026-11-18.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-09-16 to 2026-11-26; plus lab/corpus_extra/w4us-ct-ctsource-board-numbers.jsonl (16027 tenders). Thresholds: lab/bench.py, top of file.

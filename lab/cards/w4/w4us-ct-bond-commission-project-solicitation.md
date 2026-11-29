# PARTIAL: Connecticut: the State Bond Commission allocates money to a numbered state building project (no bids yet), then the state construction office advertises it

**Idea.** A state agency may not spend bond money before the State Bond Commission allocates it. The agenda item names the agency, the building, the work and the state project number. The state construction office then posts the designer request or the invitation to bid under the same project number. Items that say the money is to award a contract on bids already received are left out (they are in the control file).
**Rule.** If the Connecticut State Bond Commission allocates bond funds to a state building project with a project number and the item does not say bids were already received, expect a solicitation carrying that project number from the state construction office (DAS Construction Services) on CTsource within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Connecticut State Bond Commission, meeting agendas (Office of Policy and Management, one PDF per meeting)

**Verdict: PARTIAL.** fails: enough signals (20 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 2.24 (95% interval 0.57 to 8.88) over a baseline of 9.8%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 11.00 (95% interval 0.65 to 186.63) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-06-07: before 21% (3 of 14), after 33% (2 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 25 in the file, 20 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 5 of 20 (95% interval 11% to 47%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.8% (organisation level; after the signal: 25%; n=20) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 21% |
| Lift over random days | 2.24 (95% interval 0.57 to 8.88) |
| Lift over matched organisations | 11.00 (95% interval 0.65 to 186.63) |
| Lead time (signal to tender) | median 119.0 days; middle half 109.0 to 137.0; 80% at least 30 days ahead (n=5) |
| Real tenders in scope | 193; caught 11 (5.7%); missed 182 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the solicitation
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 182 | 22 | 27% (6) | 5.7% (11 of 193) | 2.76 |
| balanced | 365 | 20 | 25% (5) | 5.7% (11 of 193) | 2.24 |
| wide | 547 | 19 | 26% (5) | 6.7% (13 of 193) | 2.46 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 20 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 11% to 47% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.24 (95% interval 0.57 to 8.88) over a baseline of 9.8%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 11.00 (95% interval 0.65 to 186.63) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 119.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-06-07: before 21% (3 of 14), after 33% (2 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 9. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (20%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-06-07: before 21% (3 of 14), after 33% (2 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-21: DAS Construction Services, State Bond Commission agenda of 2021-12-21, item 2: Office Of The Chief Medical Examiner, project BI-2B-483, 2,500,000 dollars. : These funds are requested to finance the design of expansion and renovations to the Office of the Chief Medical Examiner in Farmington. This project consists of the addit (BI-2B-483@2021-12-21). [source](https://portal.ct.gov/opm/-/media/opm/bud-capital-budget/agendas/cy-2021/agenda_dec21_2021_revised.pdf?rev=3df11796fd4640d59c2666083960e231&hash=96CFD7494AD8ECF152362C3FE2FFAFFB)  
  **Predicted** If the Connecticut State Bond Commission allocates bond funds to a state building project with a project number and the item does not say bids were already received, expect a solicitation carrying that project number from the state construction office (DAS Construction Services) on CTsource within 365 days. Window closes 2022-12-21.  
  **Happened** 2022-04-19, 119 days later: DAS Construction Services, [CT-RFQ] Request for Qualifications for Architect/Engineer (A/E) Consultants. [ctsource:100390](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/100390?customerid=51)
- **Saw** 2022-03-31: DAS Construction Services, State Bond Commission agenda of 2022-03-31, item 1: Department Of Mental Health And Addiction Services, project BI-MH-146, 500,000 dollars. : These funds are requested to finance a planning and design study of a new Whiting Forensic Hospital in Middletown. The existing hospital is over 50 years old  (BI-MH-146@2022-03-31). [source](https://portal.ct.gov/opm/-/media/opm/bud-capital-budget/agendas/cy-2022/agenda_mar31_2022-revised.pdf?rev=19a5176841c146daa53f07776f135e5c&hash=61D0992C7FDB512F7057C83832AAC531)  
  **Predicted** If the Connecticut State Bond Commission allocates bond funds to a state building project with a project number and the item does not say bids were already received, expect a solicitation carrying that project number from the state construction office (DAS Construction Services) on CTsource within 365 days. Window closes 2023-03-31.  
  **Happened** 2022-07-18, 109 days later: DAS Construction Services, [CT-RFQ] Request for Qualifications for Architect/Engineer (A/E) Consultants (Study). [ctsource:102902](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/102902?customerid=51)
- **Saw** 2024-06-07: DAS Construction Services, State Bond Commission agenda of 2024-06-07, item 34, 48: Department Of Children And Families, project BI-YS-185, 1,823,261 dollars. : These funds are requested, along with those under Item 46 and Item 48, to finance alterations, renovations and improvements at Solnit South in Middletown. These funds (BI-YS-185@2024-06-07). [source](https://portal.ct.gov/opm/-/media/opm/bud-capital-budget/agendas/cy-2024/agenda_jun7_2024revised.pdf?rev=9ebdf67188ac4041bed077df3a807cd0&hash=473BC0F58F90367AA5F5B4FC6C37579C)  
  **Predicted** If the Connecticut State Bond Commission allocates bond funds to a state building project with a project number and the item does not say bids were already received, expect a solicitation carrying that project number from the state construction office (DAS Construction Services) on CTsource within 365 days. Window closes 2025-06-07.  
  **Happened** 2024-06-10, 3 days later: DAS Construction Services, [CT-ITB] Invitation to Bid for Construction Services. [ctsource:126319](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/126319?customerid=51)
- **Saw** 2024-08-08: DAS Construction Services, State Bond Commission agenda of 2024-08-08, item 18: Department Of Administrative Services, project BI-2B-487, 1,000,000 dollars. : These funds are requested, along with those under Item 29, to finance alterations, renovations, and improvements to the Connecticut Building at the Eastern States Expos (BI-2B-487@2024-08-08). [source](https://portal.ct.gov/opm/-/media/opm/bud-capital-budget/agendas/cy-2024/agenda_aug8_2024.pdf?rev=a6727ef4a82d49ac8c2544b34e331718&hash=0F19264083C546CDF40EAEF15106B732)  
  **Predicted** If the Connecticut State Bond Commission allocates bond funds to a state building project with a project number and the item does not say bids were already received, expect a solicitation carrying that project number from the state construction office (DAS Construction Services) on CTsource within 365 days. Window closes 2025-08-08.  
  **Happened** 2024-12-23, 137 days later: DAS Construction Services, [CT-ITB] Invitation to Bid for Construction Services. [ctsource:131746](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/131746?customerid=51)
- **Saw** 2025-04-11: DAS Construction Services, State Bond Commission agenda of 2025-04-11, item 16, 17, 35: Agricultural Experiment Station, project BI-P-91, 18,000,000 dollars. : These funds are requested, along with those under Item 17 and Item 35, to finance architectural and engineering design fees to accommodate added programming and carbon (BI-P-91@2025-04-11). [source](https://portal.ct.gov/-/media/opm/bud-capital-budget/agendas/cy-2025/agenda_apr11_2025.pdf?rev=6dfcbea4154c4ef5ab81eb23c51d1c9b)  
  **Predicted** If the Connecticut State Bond Commission allocates bond funds to a state building project with a project number and the item does not say bids were already received, expect a solicitation carrying that project number from the state construction office (DAS Construction Services) on CTsource within 365 days. Window closes 2026-04-11.  
  **Happened** 2025-08-28, 139 days later: DAS Construction Services, [CT-ITB] Invitation to Bid for Construction Services. [ctsource:138691](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/138691?customerid=51)

Signals with no tender (false alarms): 2021-07-23 DAS Construction Services (BI-2B-393@2021-07-23); 2023-10-06 DAS Construction Services (BI-2B-499@2023-10-06); 2024-06-07 DAS Construction Services (BI-YS-184@2024-06-07).
Tenders with no signal (misses): [ctsource:146750](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/146750?customerid=51) 2026-11-10; [ctsource:147007](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/147007?customerid=51) 2026-11-03; [ctsource:147060](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/147060?customerid=51) 2026-11-02.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-09-16 to 2026-11-26; plus lab/corpus_extra/w4us-ct-ctsource-board-numbers.jsonl (16027 tenders). Thresholds: lab/bench.py, top of file.

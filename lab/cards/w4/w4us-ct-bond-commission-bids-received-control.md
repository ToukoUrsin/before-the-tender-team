# PARTIAL: Control: Connecticut State Bond Commission items that say the bids were already received

**Idea.** The tender-first half of the same register, split by the words of the item itself: "to award a construction contract based on bids received on ...". The invitation to bid was posted months before the vote, so nothing new should follow. Expected to fail.
**Rule.** Control: if the item says the bids were already received, a new solicitation carrying that project number should NOT follow within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Connecticut State Bond Commission, meeting agendas (Office of Policy and Management, one PDF per meeting)

**Verdict: PARTIAL.** fails: enough signals (12 scoreable signals (need 30)); fails: hit rate (8.3%, 95% interval 1.5% to 35% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 0.87 (95% interval 0.11 to 6.75) over a baseline of 10%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 3.00 (95% interval 0.13 to 67.06) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2022-05-26: before 0% (0 of 8), after 25% (1 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 12 in the file, 12 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.3%: 1 of 12 (95% interval 1.5% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 10% (organisation level; after the signal: 8.3%; n=12) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 0.87 (95% interval 0.11 to 6.75) |
| Lift over matched organisations | 3.00 (95% interval 0.13 to 67.06) |
| Lead time (signal to tender) | median 63.0 days; middle half 63.0 to 63.0; 100% at least 30 days ahead (n=1) |
| Real tenders in scope | 209; caught 3 (1.4%); missed 206 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the solicitation
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 182 | 12 | 8.3% (1) | 1.4% (3 of 209) | 0.95 |
| balanced | 365 | 12 | 8.3% (1) | 1.4% (3 of 209) | 0.87 |
| wide | 547 | 12 | 8.3% (1) | 1.9% (4 of 209) | 1.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 12 scoreable signals (need 30)
- FAIL **hit rate**: 8.3%, 95% interval 1.5% to 35% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.87 (95% interval 0.11 to 6.75) over a baseline of 10%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 3.00 (95% interval 0.13 to 67.06) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 63.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-05-26: before 0% (0 of 8), after 25% (1 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 1. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-05-26: before 0% (0 of 8), after 25% (1 of 4); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-12-08: DAS Construction Services, State Bond Commission agenda of 2022-12-08, item 15: Department Of Correction, project BI-JA-485, 63,200,000 dollars. : These funds are requested to award a construction contract for an exterior door and window replacement project and Osborn Correctional Institute in Somers. This project consists of (BI-JA-485@2022-12-08). [source](https://portal.ct.gov/opm/-/media/opm/bud-capital-budget/agendas/cy-2022/agenda_dec8_2022_revised.pdf?rev=d91bf70178594ffa827c50f0850e4380&hash=0F6E31159DF1841E33AB99966D1FEA73)  
  **Predicted** Control: if the item says the bids were already received, a new solicitation carrying that project number should NOT follow within 365 days. Window closes 2023-12-08.  
  **Happened** 2023-02-09, 63 days later: DAS Construction Services, [CT-ITB] BI-JA-485-CMR Notice of CMR Invitation to Bid-1. [ctsource:111433](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/111433?customerid=51)

Signals with no tender (false alarms): 2020-09-29 DAS Construction Services (BI-2B-387@2020-09-29); 2021-12-21 DAS Construction Services (BI-MH-121@2021-12-21); 2022-05-26 DAS Construction Services (BI-JA-467@2022-05-26).
Tenders with no signal (misses): [ctsource:147011](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/147011?customerid=51) 2026-11-23; [ctsource:146750](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/146750?customerid=51) 2026-11-10; [ctsource:146703](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/146703?customerid=51) 2026-11-06.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-09-16 to 2026-11-26; plus lab/corpus_extra/w4us-ct-ctsource-board-numbers.jsonl (16027 tenders). Thresholds: lab/bench.py, top of file.

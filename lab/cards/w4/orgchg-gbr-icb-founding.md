# PARTIAL: England: a new integrated care board is founded -> its first own call

**Idea.** A newly founded NHS commissioning body takes over the contracts of the bodies it replaces and should start tendering in its own name soon after its start day.
**Rule.** If a new integrated care board is founded, expect a call for competition in its own name within 365 days of its start day.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** NHS Organisation Data Service (ODS) ORD API, role RO318 integrated care board; Health and Care Act 2022 on legislation.gov.uk

**Verdict: PARTIAL.** fails: beats matched organisations without the signal (lift 1.64 (95% interval 0.98 to 2.74) over a baseline of 33%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2022-04-28: before 55% (22 of 40), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 48 in the file, 40 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 55%: 22 of 40 (95% interval 40% to 69%) |
| Baseline 1: same organisations, random days away from the signal's own window | 19% (organisation level; after the signal: 55%; n=40) |
| Baseline 2: matched organisations without the signal | 33% (80 control organisations) |
| Same organisations, same length of time just before the signal | 5.0% |
| Lift over random days | 2.81 (95% interval 1.42 to 5.54) |
| Lift over matched organisations | 1.64 (95% interval 0.98 to 2.74) |
| Lead time (signal to tender) | median 175.5 days; middle half 114.2 to 296.5; 100% at least 30 days ahead (n=22) |
| Real tenders in scope | 487; caught 126 (26%); missed 361 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the start day we wait for the first call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 182 | 43 | 37% (16) | 10% (50 of 487) | 2.55 |
| balanced | 365 | 40 | 55% (22) | 26% (126 of 487) | 2.81 |
| wide | 730 | 40 | 72% (29) | 54% (264 of 487) | 5.78 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 40 scoreable signals (need 30)
- PASS **hit rate**: 55%, 95% interval 40% to 69% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.81 (95% interval 1.42 to 5.54) over a baseline of 19%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.64 (95% interval 0.98 to 2.74) over a baseline of 33%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 175.5 days (need 30)
- FAIL **holds after the cut date**: cut 2022-04-28: before 55% (22 of 40), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 37. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-04-28: before 55% (22 of 40), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 48 organisations in the signals, 43 found as buyers in the corpus (38 exact name, 2 by name inside name, 3 by key words, 0 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-28: NHS CHESHIRE AND MERSEYSIDE INTEGRATED CARE BOARD, Integrated care board QYG founded 1 July 2022 under the Health and Care Act 2022 (Royal Assent 28 April 2022), replacing clinical commissioning groups. [source](https://www.legislation.gov.uk/ukpga/2022/31/introduction/enacted)  
  **Predicted** If a new integrated care board is founded, expect a call for competition in its own name within 365 days of its start day. Window closes 2023-07-01.  
  **Happened** 2022-10-07, 162 days later: Cheshire & Merseyside ICB, Hospice based end of life (EOL) care services. [CF-6beb0ca9-1bc3-4449-9b63-04bdb29c1393](https://www.contractsfinder.service.gov.uk/Notice/6beb0ca9-1bc3-4449-9b63-04bdb29c1393)
- **Saw** 2022-04-28: NHS HUMBER AND NORTH YORKSHIRE INTEGRATED CARE BOARD, Integrated care board QOQ founded 1 July 2022 under the Health and Care Act 2022 (Royal Assent 28 April 2022), replacing clinical commissioning groups. [source](https://www.legislation.gov.uk/ukpga/2022/31/introduction/enacted)  
  **Predicted** If a new integrated care board is founded, expect a call for competition in its own name within 365 days of its start day. Window closes 2023-07-01.  
  **Happened** 2022-08-16, 110 days later: NHS HUMBER & NORTH YORKSHIRE ICB, Wheelchair & Postural Services - Hull & East Riding of Yorkshire. [CF-0c085729-c120-4214-8bc7-f96d7ae5f1ed](https://www.contractsfinder.service.gov.uk/Notice/0c085729-c120-4214-8bc7-f96d7ae5f1ed)
- **Saw** 2022-04-28: NHS KENT AND MEDWAY INTEGRATED CARE BOARD, Integrated care board QKS founded 1 July 2022 under the Health and Care Act 2022 (Royal Assent 28 April 2022), replacing clinical commissioning groups. [source](https://www.legislation.gov.uk/ukpga/2022/31/introduction/enacted)  
  **Predicted** If a new integrated care board is founded, expect a call for competition in its own name within 365 days of its start day. Window closes 2023-07-01.  
  **Happened** 2023-02-02, 280 days later: NHS Kent & Medway Integrated Care Board, NHS Talking Therapies (formerly known as IAPT). [CF-33cf4940-984c-4a81-acb1-83e363b6e0a2](https://www.contractsfinder.service.gov.uk/Notice/33cf4940-984c-4a81-acb1-83e363b6e0a2)
- **Saw** 2022-04-28: NHS NORTH EAST LONDON INTEGRATED CARE BOARD, Integrated care board QMF founded 1 July 2022 under the Health and Care Act 2022 (Royal Assent 28 April 2022), replacing clinical commissioning groups. [source](https://www.legislation.gov.uk/ukpga/2022/31/introduction/enacted)  
  **Predicted** If a new integrated care board is founded, expect a call for competition in its own name within 365 days of its start day. Window closes 2023-07-01.  
  **Happened** 2022-07-20, 83 days later: NHS North East London, PRJ-1082 Community Diagnostics Services in North East London. [CF-0ccd4a48-5fd9-4679-a24c-0e034256c392](https://www.contractsfinder.service.gov.uk/Notice/0ccd4a48-5fd9-4679-a24c-0e034256c392)
- **Saw** 2022-04-28: NHS BLACK COUNTRY INTEGRATED CARE BOARD, Integrated care board QUA founded 1 July 2022 under the Health and Care Act 2022 (Royal Assent 28 April 2022), replacing clinical commissioning groups. [source](https://www.legislation.gov.uk/ukpga/2022/31/introduction/enacted)  
  **Predicted** If a new integrated care board is founded, expect a call for competition in its own name within 365 days of its start day. Window closes 2023-07-01.  
  **Happened** 2023-05-05, 372 days later: NHS Black Country Integrated Care Board, NHS 111 Services (Midlands) - Invitation to Tender (ITT). [CF-a9ffe83f-3df9-4d1b-ac86-a304686c1ed4](https://www.contractsfinder.service.gov.uk/Notice/a9ffe83f-3df9-4d1b-ac86-a304686c1ed4)

Signals with no tender (false alarms): 2022-04-28 NHS HEREFORDSHIRE AND WORCESTERSHIRE INTEGRATED CARE BOARD; 2022-04-28 NHS LEICESTER, LEICESTERSHIRE AND RUTLAND INTEGRATED CARE BOARD; 2022-04-28 NHS NOTTINGHAM AND NOTTINGHAMSHIRE INTEGRATED CARE BOARD.
Tenders with no signal (misses): [FTS-110185-2026](https://www.find-tender.service.gov.uk/Notice/110185-2026) 2026-11-20; [FTS-108569-2026](https://www.find-tender.service.gov.uk/Notice/108569-2026) 2026-11-16; [FTS-107729-2026](https://www.find-tender.service.gov.uk/Notice/107729-2026) 2026-11-12.

Corpus: 4,720,359 notices (2,120,847 calls), 2014-12-17 to 2026-11-26; plus lab/corpus_extra/w4oc-uk-calls.jsonl (222664 tenders). Thresholds: lab/bench.py, top of file.

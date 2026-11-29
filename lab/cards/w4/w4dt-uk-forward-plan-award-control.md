# PARTIAL: England: council Forward Plans, key decisions to AWARD or extend a contract (control group)

**Idea.** Control group: a forward-plan item that awards or extends a contract comes after the tender, so no new tender for the same object should follow.
**Rule.** Control: if an English council lists a key decision to award, extend or vary a named contract on its forward plan, a NEW tender notice from that council naming the same object within 365 days is not expected (the tender came before).
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Statutory Forward Plans of key decisions on council Modern.gov sites (29 English councils)

**Verdict: PARTIAL.** fails: hit rate (5.8%, 95% interval 4.7% to 7.0% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.52 (95% interval 1.09 to 2.11) over a baseline of 3.8%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-11-14: before 7.0% (72 of 1035), after 2.9% (13 of 444))

| | |
|---|---|
| Signals | 1871 in the file, 1479 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.8%: 85 of 1479 (95% interval 4.7% to 7.0%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.8% (organisation level; after the signal: 5.8%; n=1479) |
| Baseline 2: matched organisations without the signal | 0.8% (24 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 1.52 (95% interval 1.09 to 2.11) |
| Lift over matched organisations | 6.84 (95% interval 3.79 to 12.33) |
| Lead time (signal to tender) | median 137.0 days; middle half 42.0 to 229.0; 82% at least 30 days ahead (n=85) |
| Real tenders in scope | 5551; caught 93 (1.7%); missed 5458 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: which control items
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["award"] | 986 | 6.6% (65) | 1.2% (69 of 5551) | 1.57 |
| balanced | ["award", "extension"] | 1479 | 5.8% (85) | 1.7% (93 of 5551) | 1.52 |
| wide | ["award", "extension"] | 1479 | 5.8% (85) | 1.7% (93 of 5551) | 1.52 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1479 scoreable signals (need 30)
- FAIL **hit rate**: 5.8%, 95% interval 4.7% to 7.0% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.52 (95% interval 1.09 to 2.11) over a baseline of 3.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 6.84 (95% interval 3.79 to 12.33) over a baseline of 0.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 137.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-11-14: before 7.0% (72 of 1035), after 2.9% (13 of 444)

## Leakage
- Signals with any linked tender: 100. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (5.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-14: before 7.0% (72 of 1035), after 2.9% (13 of 444). Does not hold.

## Organisations
- 28 organisations in the signals, 28 found as buyers in the corpus (28 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-06: Kent County Council, 23/00011 - Interpreting and Communication Services for People who are D/deaf and Deafblind - Contract Award (KENT:63044). [source](https://democracy.kent.gov.uk/mgIssueHistoryHome.aspx?IId=63044)  
  **Predicted** Control: if an English council lists a key decision to award, extend or vary a named contract on its forward plan, a NEW tender notice from that council naming the same object within 365 days is not expected (the tender came before). Window closes 2024-02-06.  
  **Happened** 2023-06-23, 137 days later: Kent County Council, SC220248: Interpreting and Communication Services for People who are D/deaf and deaf blind (June 2023). [cf:6aafd5c3-7ec0-4ab3-9174-7e5ae0fa1e6e](https://www.contractsfinder.service.gov.uk/Notice/e187997f-ec65-4dff-a846-5949d7d64cb7)
- **Saw** 2023-03-09: Newcastle-under-Lyme Borough Council, Internal Audit Contract Extension (NEWCASTLEUL:28641). [source](https://moderngov.newcastle-staffs.gov.uk/mgIssueHistoryHome.aspx?IId=28641)  
  **Predicted** Control: if an English council lists a key decision to award, extend or vary a named contract on its forward plan, a NEW tender notice from that council naming the same object within 365 days is not expected (the tender came before). Window closes 2024-03-08.  
  **Happened** 2023-10-24, 229 days later: Newcastle-under-Lyme Borough Council, INTERNAL AUDIT SERVICE. [cf:62b19f11-2ee2-490c-a637-4f586b78fdab](https://www.contractsfinder.service.gov.uk/Notice/05341181-6141-4b41-8ec3-cb1515e7ceed)
- **Saw** 2023-08-04: London Borough of Brent, Child Weight Management Service award of contract (BRENT:71200). [source](https://democracy.brent.gov.uk/mgIssueHistoryHome.aspx?IId=71200)  
  **Predicted** Control: if an English council lists a key decision to award, extend or vary a named contract on its forward plan, a NEW tender notice from that council naming the same object within 365 days is not expected (the tender came before). Window closes 2024-08-03.  
  **Happened** 2023-08-14, 10 days later: London Borough of Brent, Child Weight Management Programme. [cf:c508bc23-b9c0-4d2d-bb38-a3f88ddffc30](https://www.contractsfinder.service.gov.uk/Notice/3436bce3-21da-46e9-9dea-cead6da07228)
- **Saw** 2023-09-13: London Borough of Haringey, Appointment of Multi Disciplinary design team & Housing gateway stage 0 sign off (HARINGEY:84822). [source](https://www.minutes.haringey.gov.uk/mgIssueHistoryHome.aspx?IId=84822)  
  **Predicted** Control: if an English council lists a key decision to award, extend or vary a named contract on its forward plan, a NEW tender notice from that council naming the same object within 365 days is not expected (the tender came before). Window closes 2024-09-12.  
  **Happened** 2023-10-25, 42 days later: London Borough of Haringey, Construction Related Multi-Disciplinary Services - Architectural and related services. [cf:87403c64-07f2-42e1-b7b5-df4cc25fb77e](https://www.contractsfinder.service.gov.uk/Notice/6f196406-9cb9-4e17-afb6-3f5ba22d0b24)
- **Saw** 2024-11-07: London Borough of Haringey, Variation of contract for works at Lordship Lane depot (HARINGEY:89001). [source](https://www.minutes.haringey.gov.uk/mgIssueHistoryHome.aspx?IId=89001)  
  **Predicted** Control: if an English council lists a key decision to award, extend or vary a named contract on its forward plan, a NEW tender notice from that council naming the same object within 365 days is not expected (the tender came before). Window closes 2025-11-07.  
  **Happened** 2025-09-23, 320 days later: London Borough of Haringey, Bruce Castle Park, Lordship Lane, N17 - Tree Removal & Purning. [cf:627a41d8-fa5b-435d-9730-4e2420520fcd](https://www.contractsfinder.service.gov.uk/Notice/f0a5403d-fbb4-40c4-ba3c-4c6d9940d00d)

Signals with no tender (false alarms): 2022-11-30 Bedford Borough Council (BEDFORD:47644); 2023-02-03 London Borough of Haringey (HARINGEY:82757); 2024-02-29 Sefton Council (SEFTON:74995).
Tenders with no signal (misses): [FTS-112161-2026](https://www.find-tender.service.gov.uk/Notice/112161-2026) 2026-11-26; [FTS-112289-2026](https://www.find-tender.service.gov.uk/Notice/112289-2026) 2026-11-26; [FTS-112090-2026](https://www.find-tender.service.gov.uk/Notice/112090-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-04 to 2026-11-26; plus lab/corpus_extra/w4dt-uk-council-notices.jsonl (18411 tenders). Thresholds: lab/bench.py, top of file.

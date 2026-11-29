# PARTIAL: Ireland: school project shown Completed (or dropped off the list after On Site), then a fit-out supply call naming the school

**Idea.** Does completion date the fit-out purchases, or are they already done?
**Rule.** If a school project is shown Completed (or leaves the list after On Site), expect a supply call for furniture or room equipment naming the school within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Department of Education (Ireland), 'Current status of large scale projects being delivered under the school building programme'

**Verdict: PARTIAL.** fails: hit rate (2.9%, 95% interval 1.0% to 8.2% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.03 (95% interval 0.24 to 4.46) over a baseline of 2.8%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.22 (95% interval 0.07 to 0.68) over a baseline of 15%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 103 in the file, 103 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.9%: 3 of 103 (95% interval 1.0% to 8.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.8% (organisation level; after the signal: 2.9%; n=103) |
| Baseline 2: matched organisations without the signal | 15% (11 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 1.03 (95% interval 0.24 to 4.46) |
| Lift over matched organisations | 0.22 (95% interval 0.07 to 0.68) |
| Lead time (signal to tender) | median 175.0 days; middle half 99.0 to 195.5; 67% at least 30 days ahead (n=3) |
| Real tenders in scope | 55; caught 10 (18%); missed 45 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 183 | 103 | 1.9% (2) | 3.6% (2 of 55) | 1.29 |
| balanced | 365 | 103 | 2.9% (3) | 18% (10 of 55) | 1.03 |
| wide | 730 | 85 | 3.5% (3) | 20% (11 of 55) | 0.78 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 103 scoreable signals (need 30)
- FAIL **hit rate**: 2.9%, 95% interval 1.0% to 8.2% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.03 (95% interval 0.24 to 4.46) over a baseline of 2.8%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.22 (95% interval 0.07 to 0.68) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 175.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-31: before 2.7% (2 of 73), after 3.3% (1 of 30)

## Leakage
- Signals with any linked tender: 4. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 103. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-31: before 2.7% (2 of 73), after 3.3% (1 of 30). Holds.

## Organisations
- 103 organisations in the signals, 103 found as buyers in the corpus (103 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-10-21: Blackwater Community School, Lismore (roll 91509E), Blackwater Community School, Lismore (Waterford, roll number 91509E): status 'Completed' in the list (stage in the previous list version: onsite) (IE-LSP-91509E-DONE). [source](https://web.archive.org/web/20211021054027/https://assets.gov.ie/100106/550d327e-96e4-41e5-b990-262a39d4be7c.pdf)  
  **Predicted** If a school project is shown Completed (or leaves the list after On Site), expect a supply call for furniture or room equipment naming the school within 365 days. Window closes 2022-10-21.  
  **Happened** 2022-04-14, 175 days later: Blackwater Community School, Lismore (roll 91509E), Tender  Loose Furniture for Blackwater Community School,Lismore ,Co Waterford. [iesch:91509E:etenders-212086]()
- **Saw** 2023-11-14: Waterpark College, Waterford City (roll 64940L), Waterpark College, Waterford City (Waterford, roll number 64940L): status '(no longer on the list; last shown On Site)' in the list (stage in the previous list version: onsite) (IE-LSP-64940L-DONE). [source](https://web.archive.org/web/20231114155436/https://assets.gov.ie/236734/ba92fba1-2d82-4781-b226-fc4f640f0276.pdf)  
  **Predicted** If a school project is shown Completed (or leaves the list after On Site), expect a supply call for furniture or room equipment naming the school within 365 days. Window closes 2024-11-13.  
  **Happened** 2023-12-07, 23 days later: Waterpark College, Waterford City (roll 64940L), Call for tenders for the supply and delivery of loose furniture, library furniture and school lockers to Waterpark College, Co. Waterford. [iesch:64940L:ted-742351-2023](https://ted.europa.eu/en/notice/-/detail/742351-2023)
- **Saw** 2025-10-02: Malahide & Portmarnock ETSS (roll 68308L), Malahide & Portmarnock ETSS (Dublin, roll number 68308L): status '(no longer on the list; last shown On Site)' in the list (stage in the previous list version: onsite) (IE-LSP-68308L-DONE). [source](https://web.archive.org/web/20251002022615/https://assets.gov.ie/static/documents/dbc8bc00/Current_status_of_large_scale_projects_being_delivered_under_the_School_Build.pdf)  
  **Predicted** If a school project is shown Completed (or leaves the list after On Site), expect a supply call for furniture or room equipment naming the school within 365 days. Window closes 2026-10-02.  
  **Happened** 2026-05-06, 216 days later: Malahide & Portmarnock ETSS (roll 68308L), Call for Tenders for the supply, delivery, installation and maintenance of tools and equipment for T4 subjects to Malahide Portmarnock Educate Together Secondary School (68308L). [iesch:68308L:etenders-8066255](https://www.etenders.gov.ie/epps/cft/prepareViewCfTWS.do?resourceId=8066255)

Signals with no tender (false alarms): 2020-10-30 Curraghmore NS (roll 17327D) (IE-LSP-17327D-DONE); 2021-12-24 Gaelscoil Chluain Meala, Baile Gaelach (roll 20007C) (IE-LSP-20007C-DONE); 2024-03-31 Scoil Mhuire gan Smál, Blarney (roll 62090D) (IE-LSP-62090D-DONE).
Tenders with no signal (misses): [iesch:70830N:ted-343726-2026](https://ted.europa.eu/en/notice/-/detail/343726-2026) 2026-05-20; [iesch:68308L:etenders-5791426](https://www.etenders.gov.ie/epps/cft/prepareViewCfTWS.do?resourceId=5791426) 2025-05-29; [iesch:63280N:etenders-5188509](https://www.etenders.gov.ie/epps/cft/prepareViewCfTWS.do?resourceId=5188509) 2025-02-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2013-05-10 to 2026-11-16; plus lab/corpus_extra/w4bs-iewb-ie-school-named-notices.jsonl (1194 tenders). Thresholds: lab/bench.py, top of file.

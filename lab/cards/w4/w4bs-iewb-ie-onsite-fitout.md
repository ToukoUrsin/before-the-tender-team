# PARTIAL: Ireland: school project first shown On Site, then a fit-out supply call naming the school (furniture, room equipment, IT, kitchen, sports, science)

**Idea.** Once the builder is on site the school (or its education and training board) buys the loose furniture and the equipment for the specialist rooms.
**Rule.** If a school project is first shown On Site in the Department's list, expect a supply call for furniture or room equipment naming the school on TED or eTenders within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Department of Education (Ireland), 'Current status of large scale projects being delivered under the school building programme'

**Verdict: PARTIAL.** fails: hit rate (14%, 95% interval 8.4% to 22% (lower end must reach 10%)); fails: beats matched organisations without the signal (lift 2.46 (95% interval 0.98 to 6.15) over a baseline of 5.3%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 113 in the file, 101 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 14 of 101 (95% interval 8.4% to 22%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.3% (organisation level; after the signal: 14%; n=101) |
| Baseline 2: matched organisations without the signal | 5.3% (15 control organisations) |
| Same organisations, same length of time just before the signal | 2.0% |
| Lift over random days | 8.13 (95% interval 1.76 to 37.59) |
| Lift over matched organisations | 2.46 (95% interval 0.98 to 6.15) |
| Lead time (signal to tender) | median 292.5 days; middle half 241.0 to 452.8; 100% at least 30 days ahead (n=14) |
| Real tenders in scope | 61; caught 48 (79%); missed 13 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 113 | 8.0% (9) | 51% (31 of 61) | 7.40 |
| balanced | 730 | 101 | 14% (14) | 79% (48 of 61) | 8.13 |
| wide | 1095 | 79 | 16% (13) | 92% (56 of 61) | 10.88 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 101 scoreable signals (need 30)
- FAIL **hit rate**: 14%, 95% interval 8.4% to 22% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 8.13 (95% interval 1.76 to 37.59) over a baseline of 1.3%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 2.46 (95% interval 0.98 to 6.15) over a baseline of 5.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 292.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-11-14: before 15% (12 of 79), after 9.1% (2 of 22)

## Leakage
- Signals with any linked tender: 17. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 113. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-11-14: before 15% (12 of 79), after 9.1% (2 of 22). Holds.

## Organisations
- 113 organisations in the signals, 113 found as buyers in the corpus (113 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-23: Scoil Mhuire gan Smál, Blarney (roll 62090D), Scoil Mhuire gan Smál, Blarney (Cork, roll number 62090D): status 'On Site' in the list (stage in the previous list version: s3) (IE-LSP-62090D-ONSITE). [source](https://web.archive.org/web/20210723182711/https://www.education.ie/en/Schools-Colleges/Services/Building-Works/Major-Projects/current-status-of-large-scale-projects.pdf)  
  **Predicted** If a school project is first shown On Site in the Department's list, expect a supply call for furniture or room equipment naming the school on TED or eTenders within 730 days. Window closes 2023-07-23.  
  **Happened** 2022-11-22, 487 days later: Scoil Mhuire gan Smál, Blarney (roll 62090D), Request for Tenders for the supply & delivery of Science Laboratory Equipment to Scoil Mhuire Gan Smal, Blarney, Co. Cork. [iesch:62090D:etenders-228460]()
- **Saw** 2023-03-06: Waterpark College, Waterford City (roll 64940L), Waterpark College, Waterford City (Waterford, roll number 64940L): status 'On Site' in the list (stage in the previous list version: s3) (IE-LSP-64940L-ONSITE). [source](https://web.archive.org/web/20230306172740/https://assets.gov.ie/236734/ba92fba1-2d82-4781-b226-fc4f640f0276.pdf)  
  **Predicted** If a school project is first shown On Site in the Department's list, expect a supply call for furniture or room equipment naming the school on TED or eTenders within 730 days. Window closes 2025-03-05.  
  **Happened** 2023-12-07, 276 days later: Waterpark College, Waterford City (roll 64940L), Call for tenders for the supply and delivery of loose furniture, library furniture and school lockers to Waterpark College, Co. Waterford. [iesch:64940L:ted-742351-2023](https://ted.europa.eu/en/notice/-/detail/742351-2023)
- **Saw** 2023-03-06: St. Joseph's College, Lucan (roll 60263V), St. Joseph's College, Lucan (Dublin, roll number 60263V): status 'On Site' in the list (stage in the previous list version: s3) (IE-LSP-60263V-ONSITE). [source](https://web.archive.org/web/20230306172740/https://assets.gov.ie/236734/ba92fba1-2d82-4781-b226-fc4f640f0276.pdf)  
  **Predicted** If a school project is first shown On Site in the Department's list, expect a supply call for furniture or room equipment naming the school on TED or eTenders within 730 days. Window closes 2025-03-05.  
  **Happened** 2024-04-16, 407 days later: St. Joseph's College, Lucan (roll 60263V), Call for tenders for the supply and delivery of Science Laboratory Equipment to St. Joseph's College, Lucan (60263V). [iesch:60263V:ted-223434-2024](https://ted.europa.eu/en/notice/-/detail/223434-2024)
- **Saw** 2024-06-29: St Finian's College, Mullingar (roll 63280N), St Finian's College, Mullingar (Westmeath, roll number 63280N): status 'On Site' in the list (stage in the previous list version: s3) (IE-LSP-63280N-ONSITE). [source](https://web.archive.org/web/20240629032835/https://assets.gov.ie/236734/ba92fba1-2d82-4781-b226-fc4f640f0276.pdf)  
  **Predicted** If a school project is first shown On Site in the Department's list, expect a supply call for furniture or room equipment naming the school on TED or eTenders within 730 days. Window closes 2026-06-29.  
  **Happened** 2025-02-21, 237 days later: St Finian's College, Mullingar (roll 63280N), Call for Tenders dated 19th February 2025 for the supply, delivery, installation and maintenance of tools and equipment for T4 subjects for St Finian’s College, Mullingar 63280N. [iesch:63280N:ted-116443-2025](https://ted.europa.eu/en/notice/-/detail/116443-2025)
- **Saw** 2024-10-25: Holy Family Community School , Rathcoole (roll 91301D), Holy Family Community School , Rathcoole (Dublin, roll number 91301D): status 'On Site' in the list (stage in the previous list version: s3) (IE-LSP-91301D-ONSITE). [source](https://web.archive.org/web/20241025171454/https://assets.gov.ie/236734/ba92fba1-2d82-4781-b226-fc4f640f0276.pdf)  
  **Predicted** If a school project is first shown On Site in the Department's list, expect a supply call for furniture or room equipment naming the school on TED or eTenders within 730 days. Window closes 2026-10-25.  
  **Happened** 2025-02-24, 122 days later: Holy Family Community School , Rathcoole (roll 91301D), cFT Call for Tender for the Supply and Delivery of Design and Communication Graphics Equipment at Holy Family Community School,Kilteel Road,Rathcoole,Co Dublin. [iesch:91301D:ted-122305-2025](https://ted.europa.eu/en/notice/-/detail/122305-2025)

Signals with no tender (false alarms): 2020-10-30 Kanturk BNS & SN an Chlochair, Kanturk. (roll 17087J) (IE-LSP-17087J-ONSITE); 2022-02-10 Baile an Phusta NS, Ardee (roll 01554B) (IE-LSP-01554B-ONSITE); 2023-11-14 St. Canice's NS, Kilkenny City (roll 19626A) (IE-LSP-19626A-ONSITE).
Tenders with no signal (misses): [iesch:91301D:ted-794644-2026](https://ted.europa.eu/en/notice/-/detail/794644-2026) 2026-11-16; [iesch:68308L:etenders-8066255](https://www.etenders.gov.ie/epps/cft/prepareViewCfTWS.do?resourceId=8066255) 2026-05-06; [iesch:68308L:etenders-5791426](https://www.etenders.gov.ie/epps/cft/prepareViewCfTWS.do?resourceId=5791426) 2025-05-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2013-05-10 to 2026-11-16; plus lab/corpus_extra/w4bs-iewb-ie-school-named-notices.jsonl (1194 tenders). Thresholds: lab/bench.py, top of file.

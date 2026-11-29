# PARTIAL: Ireland: POST-PRIMARY school project first shown On Site, then a fit-out supply call naming the school

**Idea.** Post-primary schools buy the loose furniture and the equipment of the specialist rooms (science, woodwork, engineering, home economics, PE) themselves by open call while the builder is on site; primary schools mostly do not.
**Rule.** If a post-primary school project (roll number starting 6, 7, 8 or 9) is first shown On Site in the Department's list, expect a supply call for furniture or room equipment naming the school on TED or eTenders within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Department of Education (Ireland), 'Current status of large scale projects being delivered under the school building programme'

**Verdict: PARTIAL.** fails: beats matched organisations without the signal (lift 1.98 (95% interval 0.86 to 4.56) over a baseline of 18%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 36 in the file, 33 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 12 of 33 (95% interval 22% to 53%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.1% (organisation level; after the signal: 36%; n=33) |
| Baseline 2: matched organisations without the signal | 18% (15 control organisations) |
| Same organisations, same length of time just before the signal | 6.1% |
| Lift over random days | 8.25 (95% interval 1.64 to 41.63) |
| Lift over matched organisations | 1.98 (95% interval 0.86 to 4.56) |
| Lead time (signal to tender) | median 334.5 days; middle half 255.0 to 472.8; 100% at least 30 days ahead (n=12) |
| Real tenders in scope | 57; caught 46 (81%); missed 11 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 36 | 19% (7) | 51% (29 of 57) | 6.40 |
| balanced | 730 | 33 | 36% (12) | 81% (46 of 57) | 8.25 |
| wide | 1095 | 26 | 38% (10) | 91% (52 of 57) | 8.65 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 33 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 22% to 53% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 8.25 (95% interval 1.64 to 41.63) over a baseline of 3.1%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.98 (95% interval 0.86 to 4.56) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 334.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-06: before 41% (9 of 22), after 27% (3 of 11)

## Leakage
- Signals with any linked tender: 14. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 36. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-03-06: before 41% (9 of 22), after 27% (3 of 11). Holds.

## Organisations
- 36 organisations in the signals, 36 found as buyers in the corpus (36 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-01: Gaelcholáiste Chiarraí, Trá Lí (roll 70560K), Gaelcholáiste Chiarraí, Trá Lí (Kerry, roll number 70560K): status 'On Site' in the list (stage in the previous list version: s3) (IE-LSP-70560K-ONSITE). [source](https://web.archive.org/web/20210501053334/https://assets.gov.ie/100106/550d327e-96e4-41e5-b990-262a39d4be7c.pdf)  
  **Predicted** If a post-primary school project (roll number starting 6, 7, 8 or 9) is first shown On Site in the Department's list, expect a supply call for furniture or room equipment naming the school on TED or eTenders within 730 days. Window closes 2023-05-01.  
  **Happened** 2022-08-12, 468 days later: Gaelcholáiste Chiarraí, Trá Lí (roll 70560K), Supply, Delivery and Installation/Assembly of Loose Furniture for Gaelcholáiste Chiarraí. [iesch:70560K:ted-440490-2022](https://ted.europa.eu/en/notice/-/detail/440490-2022)
- **Saw** 2021-06-09: Blackwater Community School, Lismore (roll 91509E), Blackwater Community School, Lismore (Waterford, roll number 91509E): status 'On Site' in the list (stage in the previous list version: s3) (IE-LSP-91509E-ONSITE). [source](https://web.archive.org/web/20210609054431/https://assets.gov.ie/100106/550d327e-96e4-41e5-b990-262a39d4be7c.pdf)  
  **Predicted** If a post-primary school project (roll number starting 6, 7, 8 or 9) is first shown On Site in the Department's list, expect a supply call for furniture or room equipment naming the school on TED or eTenders within 730 days. Window closes 2023-06-09.  
  **Happened** 2022-04-14, 309 days later: Blackwater Community School, Lismore (roll 91509E), Tender  Loose Furniture for Blackwater Community School,Lismore ,Co Waterford. [iesch:91509E:etenders-212086]()
- **Saw** 2021-07-23: Scoil Mhuire gan Smál, Blarney (roll 62090D), Scoil Mhuire gan Smál, Blarney (Cork, roll number 62090D): status 'On Site' in the list (stage in the previous list version: s3) (IE-LSP-62090D-ONSITE). [source](https://web.archive.org/web/20210723182711/https://www.education.ie/en/Schools-Colleges/Services/Building-Works/Major-Projects/current-status-of-large-scale-projects.pdf)  
  **Predicted** If a post-primary school project (roll number starting 6, 7, 8 or 9) is first shown On Site in the Department's list, expect a supply call for furniture or room equipment naming the school on TED or eTenders within 730 days. Window closes 2023-07-23.  
  **Happened** 2022-11-22, 487 days later: Scoil Mhuire gan Smál, Blarney (roll 62090D), Request for Tenders for the supply & delivery of Science Laboratory Equipment to Scoil Mhuire Gan Smal, Blarney, Co. Cork. [iesch:62090D:etenders-228460]()
- **Saw** 2024-06-29: St Finian's College, Mullingar (roll 63280N), St Finian's College, Mullingar (Westmeath, roll number 63280N): status 'On Site' in the list (stage in the previous list version: s3) (IE-LSP-63280N-ONSITE). [source](https://web.archive.org/web/20240629032835/https://assets.gov.ie/236734/ba92fba1-2d82-4781-b226-fc4f640f0276.pdf)  
  **Predicted** If a post-primary school project (roll number starting 6, 7, 8 or 9) is first shown On Site in the Department's list, expect a supply call for furniture or room equipment naming the school on TED or eTenders within 730 days. Window closes 2026-06-29.  
  **Happened** 2025-02-21, 237 days later: St Finian's College, Mullingar (roll 63280N), Call for Tenders for the supply, delivery, installation and maintenance of tools and equipment for T4 subjects for St Finian’s College, Mullingar 63280N. [iesch:63280N:ted-117028-2025](https://ted.europa.eu/en/notice/-/detail/117028-2025)
- **Saw** 2024-10-25: Holy Family Community School , Rathcoole (roll 91301D), Holy Family Community School , Rathcoole (Dublin, roll number 91301D): status 'On Site' in the list (stage in the previous list version: s3) (IE-LSP-91301D-ONSITE). [source](https://web.archive.org/web/20241025171454/https://assets.gov.ie/236734/ba92fba1-2d82-4781-b226-fc4f640f0276.pdf)  
  **Predicted** If a post-primary school project (roll number starting 6, 7, 8 or 9) is first shown On Site in the Department's list, expect a supply call for furniture or room equipment naming the school on TED or eTenders within 730 days. Window closes 2026-10-25.  
  **Happened** 2025-02-24, 122 days later: Holy Family Community School , Rathcoole (roll 91301D), cFT Call for Tender for the Supply,Delivery and Installation of Construction Studies Tools and Equipment and Wood Preparation Machines at Holy Family CS ,Kilteel Road,Rathcoole ,Co Dublin. [iesch:91301D:ted-120031-2025](https://ted.europa.eu/en/notice/-/detail/120031-2025)

Signals with no tender (false alarms): 2020-12-05 St. David's Holy Faith, Co-Educational School, Greystones (roll 61830M) (IE-LSP-61830M-ONSITE); 2022-02-10 Gaelcholáiste Luimní (roll 76101I) (IE-LSP-76101I-ONSITE); 2023-11-14 Presentation Secondary School, Kilkenny City (roll 61590S) (IE-LSP-61590S-ONSITE).
Tenders with no signal (misses): [iesch:91301D:ted-794644-2026](https://ted.europa.eu/en/notice/-/detail/794644-2026) 2026-11-16; [iesch:68308L:etenders-8066255](https://www.etenders.gov.ie/epps/cft/prepareViewCfTWS.do?resourceId=8066255) 2026-05-06; [iesch:68308L:etenders-5791426](https://www.etenders.gov.ie/epps/cft/prepareViewCfTWS.do?resourceId=5791426) 2025-05-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2013-05-10 to 2026-11-16; plus lab/corpus_extra/w4bs-iewb-ie-school-named-notices.jsonl (1194 tenders). Thresholds: lab/bench.py, top of file.

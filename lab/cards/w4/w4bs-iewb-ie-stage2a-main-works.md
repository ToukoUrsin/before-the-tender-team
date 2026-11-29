# PARTIAL: Ireland: school project first shown at Stage 2a (Developed Sketch Scheme), then the main works tender naming the school

**Idea.** One stage earlier than 2b: does the sketch-scheme stage already date the works tender?
**Rule.** If a school project is first shown at Stage 2a in the Department's list, expect a main works tender naming the school on TED or eTenders within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Department of Education (Ireland), 'Current status of large scale projects being delivered under the school building programme'

**Verdict: PARTIAL.** fails: hit rate (9.3%, 95% interval 5.3% to 16% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 2.91 (95% interval 0.96 to 8.87) over a baseline of 2.9%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.32 (95% interval 0.17 to 0.60) over a baseline of 30%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-11-14: before 13% (11 of 86), after 0% (0 of 32))

| | |
|---|---|
| Signals | 146 in the file, 118 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.3%: 11 of 118 (95% interval 5.3% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.9% (organisation level; after the signal: 9.3%; n=118) |
| Baseline 2: matched organisations without the signal | 30% (23 control organisations) |
| Same organisations, same length of time just before the signal | 5.1% |
| Lift over random days | 2.91 (95% interval 0.96 to 8.87) |
| Lift over matched organisations | 0.32 (95% interval 0.17 to 0.60) |
| Lead time (signal to tender) | median 564.0 days; middle half 411.5 to 638.0; 100% at least 30 days ahead (n=11) |
| Real tenders in scope | 67; caught 33 (49%); missed 34 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 146 | 1.4% (2) | 6.0% (4 of 67) | 0.84 |
| balanced | 730 | 118 | 9.3% (11) | 49% (33 of 67) | 2.91 |
| wide | 1095 | 86 | 17% (15) | 70% (47 of 67) | 8.38 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 118 scoreable signals (need 30)
- FAIL **hit rate**: 9.3%, 95% interval 5.3% to 16% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.91 (95% interval 0.96 to 8.87) over a baseline of 2.9%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.32 (95% interval 0.17 to 0.60) over a baseline of 30%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 564.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-11-14: before 13% (11 of 86), after 0% (0 of 32)

## Leakage
- Signals with any linked tender: 16. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 146. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-11-14: before 13% (11 of 86), after 0% (0 of 32). Does not hold.

## Organisations
- 146 organisations in the signals, 146 found as buyers in the corpus (146 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-03-26: St Thomas Junior NS, Jobstown, Tallaght, D24 (roll 19702N), St Thomas Junior NS, Jobstown, Tallaght, D24 (Dublin, roll number 19702N): status 'Stage 2a (Developed Sketch Scheme)' in the list (stage in the previous list version: s1) (IE-LSP-19702N-S2A). [source](https://web.archive.org/web/20210326215555/https://assets.gov.ie/100106/550d327e-96e4-41e5-b990-262a39d4be7c.pdf)  
  **Predicted** If a school project is first shown at Stage 2a in the Department's list, expect a main works tender naming the school on TED or eTenders within 730 days. Window closes 2023-03-26.  
  **Happened** 2022-02-08, 319 days later: St Thomas Junior NS, Jobstown, Tallaght, D24 (roll 19702N), New school for St. Thomas’ JNS, Tallaght, Dublin 24 – Electrical Contractor. [iesch:19702N:ted-67846-2022](https://ted.europa.eu/en/notice/-/detail/67846-2022)
- **Saw** 2021-05-01: Coláiste Cholmcille, Inverin (roll 71250A), Coláiste Cholmcille, Inverin (Galway, roll number 71250A): status 'Stage 2a (Developed Sketch Scheme)' in the list (stage in the previous list version: s1) (IE-LSP-71250A-S2A). [source](https://web.archive.org/web/20210501053334/https://assets.gov.ie/100106/550d327e-96e4-41e5-b990-262a39d4be7c.pdf)  
  **Predicted** If a school project is first shown at Stage 2a in the Department's list, expect a main works tender naming the school on TED or eTenders within 730 days. Window closes 2023-05-01.  
  **Happened** 2022-11-16, 564 days later: Coláiste Cholmcille, Inverin (roll 71250A), The proposed works include for the construction of a new post-primary school Extension an Refurbishment of existing school building at Colaiste Cholmcille Inverin , Co Galway on a 1.76 ha _ 4.35 acres. [iesch:71250A:etenders-4727738](https://www.etenders.gov.ie/epps/cft/prepareViewCfTWS.do?resourceId=4727738)
- **Saw** 2021-05-01: St. Corban's NS, Naas (roll 17254C), St. Corban's NS, Naas (Kildare, roll number 17254C): status 'Stage 2a (Developed Sketch Scheme)' in the list (stage in the previous list version: s1) (IE-LSP-17254C-S2A). [source](https://web.archive.org/web/20210501053334/https://assets.gov.ie/100106/550d327e-96e4-41e5-b990-262a39d4be7c.pdf)  
  **Predicted** If a school project is first shown at Stage 2a in the Department's list, expect a main works tender naming the school on TED or eTenders within 730 days. Window closes 2023-05-01.  
  **Happened** 2023-02-14, 654 days later: St. Corban's NS, Naas (roll 17254C), Construction of new 2 Storey School at Naas Co. Kildare. [iesch:17254C:ted-94157-2023](https://ted.europa.eu/en/notice/-/detail/94157-2023)
- **Saw** 2021-05-22: Oaklands Community College, Edenderry (roll 72540O), Oaklands Community College, Edenderry (Offaly, roll number 72540O): status 'Stage 2a (Developed Sketch Scheme)' in the list (stage in the previous list version: s1) (IE-LSP-72540O-S2A). [source](https://web.archive.org/web/20210522093524/https://assets.gov.ie/100106/550d327e-96e4-41e5-b990-262a39d4be7c.pdf)  
  **Predicted** If a school project is first shown at Stage 2a in the Department's list, expect a main works tender naming the school on TED or eTenders within 730 days. Window closes 2023-05-22.  
  **Happened** 2022-06-24, 398 days later: Oaklands Community College, Edenderry (roll 72540O), Temporary accommodation Modular classroom building at Oaklands Community College. [iesch:72540O:etenders-217267]()
- **Saw** 2022-04-30: St Catherine's Special school, Newcastle (roll 19522L), St Catherine's Special school, Newcastle (Wicklow, roll number 19522L): status 'Stage 2a (Developed Sketch Scheme)' in the list (stage in the previous list version: s1) (IE-LSP-19522L-S2A). [source](https://web.archive.org/web/20220430033931/https://assets.gov.ie/100106/550d327e-96e4-41e5-b990-262a39d4be7c.pdf)  
  **Predicted** If a school project is first shown at Stage 2a in the Department's list, expect a main works tender naming the school on TED or eTenders within 730 days. Window closes 2024-04-29.  
  **Happened** 2024-01-24, 634 days later: St Catherine's Special school, Newcastle (roll 19522L), St Catherine's Special School, Kilcoole, Co Wicklow - Electrical Reserved Specialist. [iesch:19522L:ted-47833-2024](https://ted.europa.eu/en/notice/-/detail/47833-2024)

Signals with no tender (false alarms): 2020-10-30 St. Canice's NS, Kilkenny City (roll 19626A) (IE-LSP-19626A-S2A); 2022-02-10 Gaelscoil Lorgan, Castleblaney (roll 20327U) (IE-LSP-20327U-S2A); 2023-11-14 Ard Scoil Mhuire, Corbally (roll 64290V) (IE-LSP-64290V-S2A).
Tenders with no signal (misses): [iesch:62460K:ted-138968-2026](https://ted.europa.eu/en/notice/-/detail/138968-2026) 2026-02-27; [iesch:70760S:ted-235823-2025](https://ted.europa.eu/en/notice/-/detail/235823-2025) 2025-04-11; [iesch:70760S:ted-156057-2025](https://ted.europa.eu/en/notice/-/detail/156057-2025) 2025-03-11.

Corpus: 4,720,359 notices (2,120,847 calls), 2013-05-10 to 2026-11-16; plus lab/corpus_extra/w4bs-iewb-ie-school-named-notices.jsonl (1194 tenders). Thresholds: lab/bench.py, top of file.

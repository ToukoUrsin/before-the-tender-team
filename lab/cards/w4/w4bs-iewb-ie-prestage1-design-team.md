# PARTIAL: Ireland: school project first shown at Pre Stage 1, then a design-team call naming the school

**Idea.** Pre Stage 1 is when the design team is appointed.
**Rule.** If a school project is first shown at Pre Stage 1 in the Department's list, expect a design-team call (architect, engineers, quantity surveyor) naming the school on TED or eTenders within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Department of Education (Ireland), 'Current status of large scale projects being delivered under the school building programme'

**Verdict: PARTIAL.** fails: hit rate (3.0%, 95% interval 1.2% to 7.4% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 3.38 (95% interval 0.50 to 23.05) over a baseline of 0.6%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.10 (95% interval 0.29 to 4.10) over a baseline of 2.7%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-11-14: before 4.1% (4 of 98), after 0% (0 of 36))

| | |
|---|---|
| Signals | 144 in the file, 134 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 3.0%: 4 of 134 (95% interval 1.2% to 7.4%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.6% (organisation level; after the signal: 3.0%; n=134) |
| Baseline 2: matched organisations without the signal | 2.7% (15 control organisations) |
| Same organisations, same length of time just before the signal | 0.8% |
| Lift over random days | 3.38 (95% interval 0.50 to 23.05) |
| Lift over matched organisations | 1.10 (95% interval 0.29 to 4.10) |
| Lead time (signal to tender) | median 178.0 days; middle half 140.0 to 251.2; 100% at least 30 days ahead (n=4) |
| Real tenders in scope | 7; caught 4 (57%); missed 3 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 144 | 2.1% (3) | 43% (3 of 7) | 4.93 |
| balanced | 730 | 134 | 3.0% (4) | 57% (4 of 7) | 3.38 |
| wide | 1095 | 98 | 4.1% (4) | 57% (4 of 7) | 4.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 134 scoreable signals (need 30)
- FAIL **hit rate**: 3.0%, 95% interval 1.2% to 7.4% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 3.38 (95% interval 0.50 to 23.05) over a baseline of 0.6%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.10 (95% interval 0.29 to 4.10) over a baseline of 2.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 178.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-11-14: before 4.1% (4 of 98), after 0% (0 of 36)

## Leakage
- Signals with any linked tender: 6. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 144. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-11-14: before 4.1% (4 of 98), after 0% (0 of 36). Does not hold.

## Organisations
- 144 organisations in the signals, 144 found as buyers in the corpus (144 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2020-10-30: St. Aloysius College, Carrigtwohill (roll 62140P), St. Aloysius College, Carrigtwohill (Cork, roll number 62140P): status 'Pre-stage 1' in the list (stage in the previous list version: not on the list) (IE-LSP-62140P-PRE1). [source](https://web.archive.org/web/20201030201154/https://www.education.ie/en/Schools-Colleges/Services/Building-Works/Major-Projects/current-status-of-large-scale-projects.pdf)  
  **Predicted** If a school project is first shown at Pre Stage 1 in the Department's list, expect a design-team call (architect, engineers, quantity surveyor) naming the school on TED or eTenders within 730 days. Window closes 2022-10-30.  
  **Happened** 2021-04-02, 154 days later: St. Aloysius College, Carrigtwohill (roll 62140P), Building Services (M&E) Engineering Services for Major Extension at St Aloysius College, Carrigtwohill, Co. Cork. [iesch:62140P:ted-166454-2021](https://ted.europa.eu/en/notice/-/detail/166454-2021)
- **Saw** 2020-10-30: Selskar College (roll 71680C), Selskar College (Wexford, roll number 71680C): status 'Pre-stage 1' in the list (stage in the previous list version: not on the list) (IE-LSP-71680C-PRE1). [source](https://web.archive.org/web/20201030201154/https://www.education.ie/en/Schools-Colleges/Services/Building-Works/Major-Projects/current-status-of-large-scale-projects.pdf)  
  **Predicted** If a school project is first shown at Pre Stage 1 in the Department's list, expect a design-team call (architect, engineers, quantity surveyor) naming the school on TED or eTenders within 730 days. Window closes 2022-10-30.  
  **Happened** 2021-05-20, 202 days later: Selskar College (roll 71680C), Life Safety Upgrade Works at Selskar College, Westgate, Wexford. [iesch:71680C:etenders-190699]()
- **Saw** 2020-10-30: Skerries Community College (roll 76078Q), Skerries Community College (Dublin, roll number 76078Q): status 'Pre-stage 1' in the list (stage in the previous list version: not on the list) (IE-LSP-76078Q-PRE1). [source](https://web.archive.org/web/20201030201154/https://www.education.ie/en/Schools-Colleges/Services/Building-Works/Major-Projects/current-status-of-large-scale-projects.pdf)  
  **Predicted** If a school project is first shown at Pre Stage 1 in the Department's list, expect a design-team call (architect, engineers, quantity surveyor) naming the school on TED or eTenders within 730 days. Window closes 2022-10-30.  
  **Happened** 2021-12-03, 399 days later: Skerries Community College (roll 76078Q), Skerries Community College- Mechanical &  Electrical Consultant to Assist with Replacement Lifts. [iesch:76078Q:etenders-204089]()
- **Saw** 2021-08-27: St Annin's, Rosscahill (roll 14590D), St Annin's, Rosscahill (Galway, roll number 14590D): status 'Pre Stage 1' in the list (stage in the previous list version: brief) (IE-LSP-14590D-PRE1). [source](https://web.archive.org/web/20210827233716/https://assets.gov.ie/100106/550d327e-96e4-41e5-b990-262a39d4be7c.pdf)  
  **Predicted** If a school project is first shown at Pre Stage 1 in the Department's list, expect a design-team call (architect, engineers, quantity surveyor) naming the school on TED or eTenders within 730 days. Window closes 2023-08-27.  
  **Happened** 2021-12-03, 98 days later: St Annin's, Rosscahill (roll 14590D), Architectural Services for the major refurbishment of the existing building and the construction of an Extension of 876 m2 at St Annin’s National School, Rosscahill, Co Galway.. [iesch:14590D:ted-618084-2021](https://ted.europa.eu/en/notice/-/detail/618084-2021)

Signals with no tender (false alarms): 2020-10-30 Gaelscoil Riada, Raithin, Baile Átha an Rí (roll 20237T) (IE-LSP-20237T-PRE1); 2022-04-30 Holy Trinity N.S.,Westport (roll 08302J) (IE-LSP-08302J-PRE1); 2023-11-14 St Colmcille's NS (roll 16979S) (IE-LSP-16979S-PRE1).
Tenders with no signal (misses): [iesch:68078U:ted-558519-2026](https://ted.europa.eu/en/notice/-/detail/558519-2026) 2026-08-12; [iesch:17103E:etenders-7961494](https://www.etenders.gov.ie/epps/cft/prepareViewCfTWS.do?resourceId=7961494) 2026-04-22; [iesch:62140P:etenders-7961494](https://www.etenders.gov.ie/epps/cft/prepareViewCfTWS.do?resourceId=7961494) 2026-04-22.

Corpus: 4,720,359 notices (2,120,847 calls), 2013-05-10 to 2026-11-16; plus lab/corpus_extra/w4bs-iewb-ie-school-named-notices.jsonl (1194 tenders). Thresholds: lab/bench.py, top of file.

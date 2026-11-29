# PARTIAL: Ireland: school project first shown at Stage 2b (Detailed Design), then the main works tender naming the school (TED or eTenders)

**Idea.** Stage 2b is the last design stage of an Irish school building project; the first list version that shows it should be followed by the main contractor tender naming the school.
**Rule.** If a school project is first shown at Stage 2b (Detailed Design) in the Department's list, expect a main works tender naming the school on TED or eTenders within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Department of Education (Ireland), 'Current status of large scale projects being delivered under the school building programme'

**Verdict: PARTIAL.** fails: beats matched organisations without the signal (lift 1.47 (95% interval 0.83 to 2.58) over a baseline of 14%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-03-06: before 25% (21 of 84), after 10% (3 of 29))

| | |
|---|---|
| Signals | 135 in the file, 113 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 24 of 113 (95% interval 15% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.1% (organisation level; after the signal: 21%; n=113) |
| Baseline 2: matched organisations without the signal | 14% (23 control organisations) |
| Same organisations, same length of time just before the signal | 6.2% |
| Lift over random days | 8.35 (95% interval 2.56 to 27.26) |
| Lift over matched organisations | 1.47 (95% interval 0.83 to 2.58) |
| Lead time (signal to tender) | median 329.5 days; middle half 263.2 to 420.5; 96% at least 30 days ahead (n=24) |
| Real tenders in scope | 99; caught 71 (72%); missed 28 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 135 | 10% (14) | 43% (43 of 99) | 5.87 |
| balanced | 730 | 113 | 21% (24) | 72% (71 of 99) | 8.35 |
| wide | 1095 | 96 | 27% (26) | 83% (82 of 99) | 8.18 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 113 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 15% to 30% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 8.35 (95% interval 2.56 to 27.26) over a baseline of 2.1%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.47 (95% interval 0.83 to 2.58) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 329.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-03-06: before 25% (21 of 84), after 10% (3 of 29)

## Leakage
- Signals with any linked tender: 28. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 135. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-03-06: before 25% (21 of 84), after 10% (3 of 29). Does not hold.

## Organisations
- 135 organisations in the signals, 135 found as buyers in the corpus (135 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-24: Coláiste Cholmcille, Inverin (roll 71250A), Coláiste Cholmcille, Inverin (Galway, roll number 71250A): status 'Stage 2b (Detailed Design)' in the list (stage in the previous list version: s2a) (IE-LSP-71250A-S2B). [source](https://web.archive.org/web/20211224184536/https://assets.gov.ie/100106/550d327e-96e4-41e5-b990-262a39d4be7c.pdf)  
  **Predicted** If a school project is first shown at Stage 2b (Detailed Design) in the Department's list, expect a main works tender naming the school on TED or eTenders within 730 days. Window closes 2023-12-24.  
  **Happened** 2022-11-16, 327 days later: Coláiste Cholmcille, Inverin (roll 71250A), The proposed works include for the construction of a new post-primary school Extension an Refurbishment of existing school building at Colaiste Cholmcille Inverin , Co Galway on a 1.76 ha _ 4.35 acres. [iesch:71250A:etenders-4727738](https://www.etenders.gov.ie/epps/cft/prepareViewCfTWS.do?resourceId=4727738)
- **Saw** 2021-12-24: St. Corban's NS, Naas (roll 17254C), St. Corban's NS, Naas (Kildare, roll number 17254C): status 'Stage 2b (Detailed Design)' in the list (stage in the previous list version: s2a) (IE-LSP-17254C-S2B). [source](https://web.archive.org/web/20211224184536/https://assets.gov.ie/100106/550d327e-96e4-41e5-b990-262a39d4be7c.pdf)  
  **Predicted** If a school project is first shown at Stage 2b (Detailed Design) in the Department's list, expect a main works tender naming the school on TED or eTenders within 730 days. Window closes 2023-12-24.  
  **Happened** 2023-02-14, 417 days later: St. Corban's NS, Naas (roll 17254C), Construction of new 2 Storey School at Naas Co. Kildare. [iesch:17254C:ted-94157-2023](https://ted.europa.eu/en/notice/-/detail/94157-2023)
- **Saw** 2022-04-30: St Michael's Special School, Hackettstown, Skerries (roll 19757P), St Michael's Special School, Hackettstown, Skerries (Dublin, roll number 19757P): status 'Stage 2b (Detailed Design)' in the list (stage in the previous list version: s2a) (IE-LSP-19757P-S2B). [source](https://web.archive.org/web/20220430033931/https://assets.gov.ie/100106/550d327e-96e4-41e5-b990-262a39d4be7c.pdf)  
  **Predicted** If a school project is first shown at Stage 2b (Detailed Design) in the Department's list, expect a main works tender naming the school on TED or eTenders within 730 days. Window closes 2024-04-29.  
  **Happened** 2022-11-23, 207 days later: St Michael's Special School, Hackettstown, Skerries (roll 19757P), New Special Needs School Building. [iesch:19757P:ted-649405-2022](https://ted.europa.eu/en/notice/-/detail/649405-2022)
- **Saw** 2023-03-06: Sancta Maria College (roll 60341P), Sancta Maria College (Dublin, roll number 60341P): status 'Stage 2b (Detailed Design)' in the list (stage in the previous list version: s3) (IE-LSP-60341P-S2B). [source](https://web.archive.org/web/20230306172740/https://assets.gov.ie/236734/ba92fba1-2d82-4781-b226-fc4f640f0276.pdf)  
  **Predicted** If a school project is first shown at Stage 2b (Detailed Design) in the Department's list, expect a main works tender naming the school on TED or eTenders within 730 days. Window closes 2025-03-05.  
  **Happened** 2023-09-18, 196 days later: Sancta Maria College (roll 60341P), Sancta Maria College PE Hall Addition and Renovation. [iesch:60341P:ted-560285-2023](https://ted.europa.eu/en/notice/-/detail/560285-2023)
- **Saw** 2023-11-14: Oaklands Community College, Edenderry (roll 72540O), Oaklands Community College, Edenderry (Offaly, roll number 72540O): status 'Stage 2b (Detailed Design)' in the list (stage in the previous list version: s2a) (IE-LSP-72540O-S2B). [source](https://web.archive.org/web/20231114155436/https://assets.gov.ie/236734/ba92fba1-2d82-4781-b226-fc4f640f0276.pdf)  
  **Predicted** If a school project is first shown at Stage 2b (Detailed Design) in the Department's list, expect a main works tender naming the school on TED or eTenders within 730 days. Window closes 2025-11-13.  
  **Happened** 2025-01-27, 440 days later: Oaklands Community College, Edenderry (roll 72540O), Oaklands Community College. [iesch:72540O:ted-54992-2025](https://ted.europa.eu/en/notice/-/detail/54992-2025)

Signals with no tender (false alarms): 2020-10-30 Gaelscoil Lir (roll 20531T) (IE-LSP-20531T-S2B); 2021-12-24 Scoil Chrónáin, Rathcoole (roll 19503H) (IE-LSP-19503H-S2B); 2023-03-06 Coláiste Pobail Fóla (roll 76594L) (IE-LSP-76594L-S2B).
Tenders with no signal (misses): [iesch:62460K:ted-138968-2026](https://ted.europa.eu/en/notice/-/detail/138968-2026) 2026-02-27; [iesch:70760S:ted-235823-2025](https://ted.europa.eu/en/notice/-/detail/235823-2025) 2025-04-11; [iesch:70760S:ted-156057-2025](https://ted.europa.eu/en/notice/-/detail/156057-2025) 2025-03-11.

## Earlier claim
- {"where": "lane w4-asset-age, part bld, section 4 (TED only, looser name matching)", "n_signals": 144, "hit_rate": 0.193, "median_lead_days": 332, "baseline": 0.062, "verdict": "PARTIAL", "text": "first at Stage 2b -> main works tender naming the school: 9.0% of 144 in a year, 19.3% in two (random days 6.2%)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2013-05-10 to 2026-11-16; plus lab/corpus_extra/w4bs-iewb-ie-school-named-notices.jsonl (1194 tenders). Thresholds: lab/bench.py, top of file.

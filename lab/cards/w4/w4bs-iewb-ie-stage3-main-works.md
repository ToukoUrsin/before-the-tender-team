# DEAD: Ireland: school project first shown at Stage 3 (Tender Stage), then the main works tender naming the school

**Idea.** The list says 'Tender Stage': is the tender still to come when the list shows it?
**Rule.** If a school project is first shown at Stage 3 (Tender Stage) in the Department's list, expect a main works tender naming the school on TED or eTenders within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Department of Education (Ireland), 'Current status of large scale projects being delivered under the school building programme'

**Verdict: DEAD.** almost never followed by a tender: 0.9% of 116, interval tops out at 4.7%

| | |
|---|---|
| Signals | 116 in the file, 116 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 0.9%: 1 of 116 (95% interval 0.1% to 4.7%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.6% (organisation level; after the signal: 0.9%; n=116) |
| Baseline 2: matched organisations without the signal | 12% (23 control organisations) |
| Same organisations, same length of time just before the signal | 12% |
| Lift over random days | 0.32 (95% interval 0.05 to 1.99) |
| Lift over matched organisations | 0.11 (95% interval 0.02 to 0.57) |
| Lead time (signal to tender) | median 144.0 days; middle half 144.0 to 144.0; 100% at least 30 days ahead (n=1) |
| Real tenders in scope | 73; caught 1 (1.4%); missed 72 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 183 | 116 | 0.9% (1) | 1.4% (1 of 73) | 0.51 |
| balanced | 365 | 116 | 0.9% (1) | 1.4% (1 of 73) | 0.32 |
| wide | 730 | 98 | 2.0% (2) | 5.5% (4 of 73) | 0.43 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 116 scoreable signals (need 30)
- FAIL **hit rate**: 0.9%, 95% interval 0.1% to 4.7% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.32 (95% interval 0.05 to 1.99) over a baseline of 3.6%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.11 (95% interval 0.02 to 0.57) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 144.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-11-14: before 1.2% (1 of 84), after 0% (0 of 32)

## Leakage
- Signals with any linked tender: 3. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 116. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-11-14: before 1.2% (1 of 84), after 0% (0 of 32). Does not hold.

## Organisations
- 116 organisations in the signals, 116 found as buyers in the corpus (116 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-23: Moville Community College (roll 76084L), Moville Community College (Donegal, roll number 76084L): status 'Stage 3 (Tender Stage)' in the list (stage in the previous list version: s2b) (IE-LSP-76084L-S3). [source](https://web.archive.org/web/20210723182711/https://www.education.ie/en/Schools-Colleges/Services/Building-Works/Major-Projects/current-status-of-large-scale-projects.pdf)  
  **Predicted** If a school project is first shown at Stage 3 (Tender Stage) in the Department's list, expect a main works tender naming the school on TED or eTenders within 365 days. Window closes 2022-07-23.  
  **Happened** 2021-12-14, 144 days later: Moville Community College (roll 76084L), Electrical Installation:  Extension to Post-Primary School for Moville Community College at Moville, County Donegal (1) (1). [iesch:76084L:ted-636798-2021](https://ted.europa.eu/en/notice/-/detail/636798-2021)

Signals with no tender (false alarms): 2020-10-30 SN Creachmhaoil, Craughwell, Athenry (roll 05754G) (IE-LSP-05754G-S3); 2021-10-21 Scoil Naomh Eanna, Bullan, Loughrea (roll 18112K) (IE-LSP-18112K-S3); 2023-11-14 Sandymount Park Educate Together Secondary School, Rosyln Park (roll 68305F) (IE-LSP-68305F-S3).
Tenders with no signal (misses): [iesch:08490N:ted-536028-2026](https://ted.europa.eu/en/notice/-/detail/536028-2026) 2026-08-03; [iesch:18936K:ted-751412-2024](https://ted.europa.eu/en/notice/-/detail/751412-2024) 2024-12-09; [iesch:19503H:ted-592748-2024](https://ted.europa.eu/en/notice/-/detail/592748-2024) 2024-10-02.

Corpus: 4,720,359 notices (2,120,847 calls), 2013-05-10 to 2026-11-16; plus lab/corpus_extra/w4bs-iewb-ie-school-named-notices.jsonl (1194 tenders). Thresholds: lab/bench.py, top of file.

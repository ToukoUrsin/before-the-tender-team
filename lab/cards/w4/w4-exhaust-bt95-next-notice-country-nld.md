# PARTIAL: TED next-notice field, buyers in NLD

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.37 (95% interval 0.84 to 2.24) over a baseline of 16%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 352 in the file, 139 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 22%: 30 of 139 (95% interval 16% to 29%) |
| Baseline 1: same organisations, random days away from the signal's own window | 16% (organisation level; after the signal: 22%; n=139) |
| Baseline 2: matched organisations without the signal | 9.3% (277 control organisations) |
| Same organisations, same length of time just before the signal | 16% |
| Lift over random days | 1.37 (95% interval 0.84 to 2.24) |
| Lift over matched organisations | 2.26 (95% interval 1.24 to 4.10) |
| Lead time (signal to tender) | median 1396.0 days; middle half 1114.8 to 1477.5; 100% at least 30 days ahead (n=30) |
| Real tenders in scope | 12234; caught 74 (0.6%); missed 12160 |
| Of those in Viran's dataset | 113 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 150 | 20% (30) | 0.5% (59 of 12234) | 1.51 |
| balanced | 90 | 139 | 22% (30) | 0.6% (74 of 12234) | 1.37 |
| wide | 270 | 103 | 33% (34) | 1.0% (123 of 12234) | 1.29 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 139 scoreable signals (need 30)
- PASS **hit rate**: 22%, 95% interval 16% to 29% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.37 (95% interval 0.84 to 2.24) over a baseline of 16%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.26 (95% interval 1.24 to 4.10) over a baseline of 9.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1396.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-05-16: before 22% (21 of 97), after 21% (9 of 42)

## Leakage
- Signals with any linked tender: 67. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 352.

## Out of time
- cut 2022-05-16: before 22% (21 of 97), after 21% (9 of 42). Holds.

## Organisations
- 127 organisations in the signals, 127 found as buyers in the corpus (81 exact name, 0 by name inside name, 0 by key words, 46 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-03: Gemeente Rotterdam, Stempassen | Estimated timing for further notices: 2025 | parsed window 2025-01-01..2025-12-31 (year) (393477-2021). [source](https://ted.europa.eu/en/notice/-/detail/393477-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-09-30.  
  **Happened** 2025-05-23, 1389 days later: Gemeente Rotterdam, Verkiezingsdrukwerk stembiljetten, kandidatenlijsten en stemboxen 1-D-31898-24. [ted:334657-2025](https://ted.europa.eu/en/notice/-/detail/334657-2025)
- **Saw** 2021-12-20: Gemeente Helmond, Raamovereenkomst bodemonderzoek | Estimated timing for further notices: december 2025 | parsed window 2025-12-01..2025-12-31 (month) (650437-2021). [source](https://ted.europa.eu/en/notice/-/detail/650437-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-03-16.  
  **Happened** 2025-12-17, 1458 days later: Gemeente Helmond, Raamovereenkomst voor bodemonderzoeken. [ted:840369-2025](https://ted.europa.eu/en/notice/-/detail/840369-2025)
- **Saw** 2022-02-04: Gemeente Sittard-Geleen, Aanbesteding Raamovereenkomst levering Hard- en Software | Estimated timing for further notices: Januari 2026 | parsed window 2026-01-01..2026-01-31 (month) (60537-2022). [source](https://ted.europa.eu/en/notice/-/detail/60537-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-04-16.  
  **Happened** 2026-03-16, 1501 days later: Gemeente Sittard-Geleen, Raamovereenkomst ICT hard en software. [ted:179275-2026](https://ted.europa.eu/en/notice/-/detail/179275-2026)
- **Saw** 2022-06-21: Gemeente Rijssen-Holten, EA Brandverzekering gemeente Rijssen-Holten 2023 ev | Estimated timing for further notices: In 2025 en aansluitend aan voormelde periode telkens stilzwijgend wordt verlengd voor in beginsel 12 maanden dan wel in overleg met het verzekeringspanel voor telkens een andere overeen te komen perio | parse (333204-2022). [source](https://ted.europa.eu/en/notice/-/detail/333204-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-09-30.  
  **Happened** 2025-07-08, 1113 days later: Gemeente Rijssen-Holten, EA NOP Brandverzekering gemeente Rijssen-Holten 2025 ev.. [ted:442054-2025](https://ted.europa.eu/en/notice/-/detail/442054-2025)
- **Saw** 2022-11-08: Gemeente Zwolle, Gemeente Zwolle - Groot Onderhoud Gesloten Verhardingen 2023-2024 | Estimated timing for further notices: September 2024 | parsed window 2024-09-01..2024-09-30 (month) (616099-2022). [source](https://ted.europa.eu/en/notice/-/detail/616099-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-12-14.  
  **Happened** 2024-09-23, 685 days later: Gemeente Zwolle, Groot Onderhoud Asfaltverhardingen. [ted:570502-2024](https://ted.europa.eu/en/notice/-/detail/570502-2024)

Signals with no tender (false alarms): 2023-01-30 Stichting Xtra (59392-2023); 2021-06-15 Ministerie van Defensie (299099-2021); 2022-02-23 Waterschap Rivierenland (98433-2022).
Tenders with no signal (misses): [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:824681-2026](https://ted.europa.eu/en/notice/-/detail/824681-2026) 2026-11-27; [ted:824898-2026](https://ted.europa.eu/en/notice/-/detail/824898-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

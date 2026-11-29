# PARTIAL: TED next-notice field (day, month or quarter stated), buyers in NLD

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.79 (95% interval 0.71 to 4.52) over a baseline of 11%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.98 (95% interval 0.76 to 5.20) over a baseline of 10%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 131 in the file, 47 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 21%: 10 of 47 (95% interval 12% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 21%; n=47) |
| Baseline 2: matched organisations without the signal | 10% (183 control organisations) |
| Same organisations, same length of time just before the signal | 12% |
| Lift over random days | 1.79 (95% interval 0.71 to 4.52) |
| Lift over matched organisations | 1.98 (95% interval 0.76 to 5.20) |
| Lead time (signal to tender) | median 1398.0 days; middle half 779.0 to 1442.0; 100% at least 30 days ahead (n=10) |
| Real tenders in scope | 8971; caught 37 (0.4%); missed 8934 |
| Of those in Viran's dataset | 83 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 54 | 22% (12) | 0.4% (32 of 8971) | 1.78 |
| balanced | 90 | 47 | 21% (10) | 0.4% (37 of 8971) | 1.79 |
| wide | 270 | 41 | 34% (14) | 0.5% (48 of 8971) | 1.59 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 47 scoreable signals (need 30)
- PASS **hit rate**: 21%, 95% interval 12% to 35% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.79 (95% interval 0.71 to 4.52) over a baseline of 11%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.98 (95% interval 0.76 to 5.20) over a baseline of 10%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1398.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-04-04: before 24% (8 of 33), after 14% (2 of 14)

## Leakage
- Signals with any linked tender: 27. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 131.

## Out of time
- cut 2022-04-04: before 24% (8 of 33), after 14% (2 of 14). Holds.

## Organisations
- 66 organisations in the signals, 66 found as buyers in the corpus (40 exact name, 0 by name inside name, 0 by key words, 26 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-11-12: Buha BV, Beeldbestek onderhoud gazons Op grond van artikel 2.82 van de Aanbestedingswet is deelname aan deze aanbestedingsprocedure voorbehouden. | Estimated timing for further notices: 1 november 2025 | parsed window 2025-11-01..2025-11-30 (month) (578827-2021). [source](https://ted.europa.eu/en/notice/-/detail/578827-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-02-13.  
  **Happened** 2025-10-03, 1421 days later: BUHA BV, Onderhoud grasvelden gemeente Doetinchem. [ted:646984-2025](https://ted.europa.eu/en/notice/-/detail/646984-2025)
- **Saw** 2021-11-16: Gemeente Stichtse Vecht, Aannemer Kockengen Waterproof | Estimated timing for further notices: Verwachte startdatum offertefase: 7-1-2022. | parsed window 2022-01-07..2022-01-07 (date) (584199-2021). [source](https://ted.europa.eu/en/notice/-/detail/584199-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-04-07.  
  **Happened** 2022-02-04, 80 days later: Gemeente Stichtse Vecht, Aannemer Kockengen Waterproof Fase 8 & 9. [ted:59591-2022](https://ted.europa.eu/en/notice/-/detail/59591-2022)
- **Saw** 2021-12-13: Gemeente Rijssen-Holten, EA Asfaltonderhoud gemeenten Hellendoorn, Rijssen-Holten en Hellendoorn 2022 e.v. | Estimated timing for further notices: Q3 of Q4 2025 | parsed window 2025-10-01..2025-12-31 (quarter) (634392-2021). [source](https://ted.europa.eu/en/notice/-/detail/634392-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-02-13.  
  **Happened** 2025-09-18, 1375 days later: Gemeente Hellendoorn, EA Asfaltonderhoud  WT4 gemeenten 2026 e.v.. [ted:610683-2025](https://ted.europa.eu/en/notice/-/detail/610683-2025)
- **Saw** 2021-12-20: Gemeente Helmond, Raamovereenkomst bodemonderzoek | Estimated timing for further notices: december 2025 | parsed window 2025-12-01..2025-12-31 (month) (650437-2021). [source](https://ted.europa.eu/en/notice/-/detail/650437-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-03-16.  
  **Happened** 2025-12-17, 1458 days later: Gemeente Helmond, Raamovereenkomst voor bodemonderzoeken. [ted:840369-2025](https://ted.europa.eu/en/notice/-/detail/840369-2025)
- **Saw** 2022-11-08: Gemeente Zwolle, Gemeente Zwolle - Groot Onderhoud Gesloten Verhardingen 2023-2024 | Estimated timing for further notices: September 2024 | parsed window 2024-09-01..2024-09-30 (month) (616099-2022). [source](https://ted.europa.eu/en/notice/-/detail/616099-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-12-14.  
  **Happened** 2024-09-23, 685 days later: Gemeente Zwolle, Groot Onderhoud Asfaltverhardingen. [ted:570502-2024](https://ted.europa.eu/en/notice/-/detail/570502-2024)

Signals with no tender (false alarms): 2021-01-08 Instituut Fysieke Veiligheid (6352-2021); 2021-06-25 Rijksuniversiteit Groningen (318482-2021); 2022-04-01 Waterschap Vechtstromen (170477-2022).
Tenders with no signal (misses): [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:824681-2026](https://ted.europa.eu/en/notice/-/detail/824681-2026) 2026-11-27; [ted:824898-2026](https://ted.europa.eu/en/notice/-/detail/824898-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

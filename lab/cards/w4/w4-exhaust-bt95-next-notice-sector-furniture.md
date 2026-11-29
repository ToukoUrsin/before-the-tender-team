# PROVEN: TED next-notice field, sector furniture

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1235 in the file, 788 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 189 of 788 (95% interval 21% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 14% (organisation level; after the signal: 24%; n=788) |
| Baseline 2: matched organisations without the signal | 6.6% (1811 control organisations) |
| Same organisations, same length of time just before the signal | 19% |
| Lift over random days | 1.66 (95% interval 1.35 to 2.05) |
| Lift over matched organisations | 3.61 (95% interval 2.70 to 4.82) |
| Lead time (signal to tender) | median 1360.0 days; middle half 676.0 to 1464.0; 99% at least 30 days ahead (n=189) |
| Real tenders in scope | 101862; caught 252 (0.2%); missed 101610 |
| Of those in Viran's dataset | 499 in scope, 2 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 829 | 16% (132) | 0.2% (167 of 101862) | 1.56 |
| balanced | 90 | 788 | 24% (189) | 0.2% (252 of 101862) | 1.66 |
| wide | 270 | 566 | 37% (210) | 0.4% (406 of 101862) | 1.50 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 788 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 21% to 27% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.66 (95% interval 1.35 to 2.05) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.61 (95% interval 2.70 to 4.82) over a baseline of 6.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1360.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-07-11: before 24% (134 of 551), after 23% (55 of 237)

## Leakage
- Signals with any linked tender: 303. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1235.

## Out of time
- cut 2022-07-11: before 24% (134 of 551), after 23% (55 of 237). Holds.

## Organisations
- 819 organisations in the signals, 819 found as buyers in the corpus (571 exact name, 0 by name inside name, 0 by key words, 248 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-03-09: Université de Limoges, Fourniture, livraison, et installation de mobilier et équipements de bureau adaptés destinés aux personnels BOE de l'Université de Limoges | Estimated timing for further notices: Février 2025. | parsed window 2025-02-01..2025-02-28 (month) (117533-2021). [source](https://ted.europa.eu/en/notice/-/detail/117533-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-05-15.  
  **Happened** 2025-05-07, 1520 days later: UNIVERSITE DE LIMOGES, Fourniture, livraison, et installation de mobilier et équipements de bureau adaptés destinés aux personnels BOE de l'Université de Limoges. [ted:292146-2025](https://ted.europa.eu/en/notice/-/detail/292146-2025)
- **Saw** 2021-06-30: Riigi Kaitseinvesteeringute Keskus, Aknakatete ostmine | Estimated timing for further notices: Eeldatavasti 48 kuu pärast | parsed window 2025-03-30..2025-09-30 (relative) (328021-2021). [source](https://ted.europa.eu/en/notice/-/detail/328021-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-09-28.  
  **Happened** 2025-07-03, 1464 days later: Riigi Kaitseinvesteeringute Keskus, Aknakatete ostmine. [ted:431807-2025](https://ted.europa.eu/en/notice/-/detail/431807-2025)
- **Saw** 2021-10-19: ville de Mulhouse, acquisition de mobiliers de bureau pour la Ville de Mulhouse | Estimated timing for further notices: 01/09/2025 | parsed window 2025-09-01..2025-09-01 (date) (529372-2021). [source](https://ted.europa.eu/en/notice/-/detail/529372-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-11-30.  
  **Happened** 2025-07-10, 1360 days later: Ville de Mulhouse, Acquisition de mobiliers de bureau pour la Ville de Mulhouse.. [ted:451016-2025](https://ted.europa.eu/en/notice/-/detail/451016-2025)
- **Saw** 2022-03-28: ОБЩИНА ВАРНА, „Доставка на хигиенни и почистващи материали за нуждите на Община Варна и подразделения ѝ включени в списъка по чл.12, ал.1, т.1 от ЗОП“ | Estimated timing for further notices: март 2024 | parsed window 2024-03-01..2024-03-31 (month) (159847-2022). [source](https://ted.europa.eu/en/notice/-/detail/159847-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-06-14.  
  **Happened** 2024-02-02, 676 days later: ОБЩИНА ВАРНА, „Доставка на хигиенни и почистващи материали в изпълнение на проект № BG05SFPR002-2.001-0075 „Грижа в дома в община Варна“, включени в списъка по чл.12, ал.1, т.1 от ЗОП“. [ted:69519-2024](https://ted.europa.eu/en/notice/-/detail/69519-2024)
- **Saw** 2025-09-29: Wirtschaftsbetriebe Duisburg - AöR in Namen und Rechnung für die GfB, 2025-0644 GfB mbH: Lieferung von Elektrohaushaltgeräten für den Zeitraum 01.01.2026- 31.12.2026 | BT-95: Ende Kalenderjahr 2026 analog zu dieser Ausschreibung | parsed window 2026-01-01..2026-12-31 (year) (635314-2025). [source](https://ted.europa.eu/en/notice/-/detail/635314-2025)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-09-30.  
  **Happened** 2026-09-08, 344 days later: Wirtschaftsbetriebe Duisburg - AöR in Namen und Rechnung für die GfB, 2026-0537 GfB mbH: Beschaffung von Elektrohaushaltgeräten für den Zeitraum 01.01.2027- 31.12.2027. [ted:618564-2026](https://ted.europa.eu/en/notice/-/detail/618564-2026)

Signals with no tender (false alarms): 2023-01-11 université de Lorraine (17690-2023); 2021-05-18 Galway Roscommon Education and Training Board (249054-2021); 2022-02-15 ville de Bagnolet (81447-2022).
Tenders with no signal (misses): [ted:824603-2026](https://ted.europa.eu/en/notice/-/detail/824603-2026) 2026-11-27; [ted:824628-2026](https://ted.europa.eu/en/notice/-/detail/824628-2026) 2026-11-27; [ted:824634-2026](https://ted.europa.eu/en/notice/-/detail/824634-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

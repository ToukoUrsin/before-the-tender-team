# PARTIAL: TED BT-95: any recurrence text that contains a date or period

**Idea.** Any date or period a buyer writes in the recurrence field of its notice marks when the next call comes.
**Rule.** If a buyer's notice has a recurrence text (BT-95) with a future date or period, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices, recurrence statement: eForms field BT-95 (RecurringProcurementDescription) and, before November 2023, the same statement in the older form (section VI.1, estimated timing for further notices)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.38 (95% interval 1.34 to 1.42) over a baseline of 36%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 31875 in the file, 12045 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 50%: 5988 of 12045 (95% interval 49% to 51%) |
| Baseline 1: same organisations, random days away from the signal's own window | 36% (organisation level; after the signal: 50%; n=11937) |
| Baseline 2: matched organisations without the signal | 15% (7742 control organisations) |
| Same organisations, same length of time just before the signal | 38% |
| Lift over random days | 1.38 (95% interval 1.34 to 1.42) |
| Lift over matched organisations | 3.42 (95% interval 3.26 to 3.58) |
| Lead time (signal to tender) | median 365.0 days; middle half 281.0 to 638.0; 95% at least 30 days ahead (n=5988) |
| Real tenders in scope | 403233; caught 13173 (3.3%); missed 390060 |
| Of those in Viran's dataset | 2697 in scope, 78 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 12598 | 40% (5091) | 2.4% (9741 of 403233) | 1.39 |
| balanced | 90 | 12045 | 50% (5988) | 3.3% (13173 of 403233) | 1.38 |
| wide | 270 | 9541 | 60% (5741) | 4.7% (19022 of 403233) | 1.14 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 12045 scoreable signals (need 30)
- PASS **hit rate**: 50%, 95% interval 49% to 51% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.38 (95% interval 1.34 to 1.42) over a baseline of 36%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.42 (95% interval 3.26 to 3.58) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.5% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 365.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-06: before 50% (4189 of 8442), after 50% (1799 of 3603)

## Leakage
- Signals with any linked tender: 7817. Tender on or before the signal (and none after): 47. Same procedure as the signal: 117. Share not ahead: 0.5%.
- Hits inside 7 days: 114 (1.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 31875.

## Out of time
- cut 2024-03-06: before 50% (4189 of 8442), after 50% (1799 of 3603). Holds.

## Organisations
- 9738 organisations in the signals, 9737 found as buyers in the corpus (4993 exact name, 1 by name inside name, 0 by key words, 4743 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-22: Państwowy Fundusz Rehabilitacji Osób Niepełnosprawnych, Usługi infolinii dla Systemu iPFRON+. | BT-95: IV kwartał 2023 | parsed window 2023-10-01..2023-12-31 (quarter) (170967-2023). [source](https://ted.europa.eu/en/notice/-/detail/170967-2023)  
  **Predicted** If a buyer's notice has a recurrence text (BT-95) with a future date or period, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-02-13.  
  **Happened** 2023-12-28, 281 days later: Państwowy Fundusz Rehabilitacji Osób Niepełnosprawnych, Świadczenie usług infolinii Systemu iPFRON+ oraz SOW. [ted:792426-2023](https://ted.europa.eu/en/notice/-/detail/792426-2023)
- **Saw** 2024-03-20: Szpitale Pomorskie Sp. z o.o., Sukcesywne dostawy masek termoplastycznych, kartridży do ACT wraz z dzierżawą aparatu oraz odczynników do aparatu AQT 90 FLEX dla Szpitali Pomorskich  | BT-95: Termin ogłoszenia kolejnego postępowania - marzec 2026 | parsed window 2026-03-01..2026-03-31 (month) (167352-2024). [source](https://ted.europa.eu/en/notice/-/detail/167352-2024)  
  **Predicted** If a buyer's notice has a recurrence text (BT-95) with a future date or period, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-06-14.  
  **Happened** 2025-12-18, 638 days later: Szpitale Pomorskie Sp. z o.o., Sukcesywne dostawy wyrobów medycznych dla Szpitali Pomorskich Sp. z o. o. - intensywna terapia noworodków i dorosłych. [ted:845280-2025](https://ted.europa.eu/en/notice/-/detail/845280-2025)
- **Saw** 2024-04-12: Berliner Wasserbetriebe, Rahmenvereinbarung (RV) Natronlauge (NaOH) 49-50 Prozent für mehrere Klärwerke (in Lose) | BT-95: vsl. ab Juni / 2026 | parsed window 2026-01-01..2026-12-31 (year) (218719-2024). [source](https://ted.europa.eu/en/notice/-/detail/218719-2024)  
  **Predicted** If a buyer's notice has a recurrence text (BT-95) with a future date or period, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-09-30.  
  **Happened** 2026-06-18, 797 days later: Berliner Wasserbetriebe, Rahmenvereinbarung (RV) für die Lieferung von Natronlauge (NaOH) 49-50 Prozent. [ted:419772-2026](https://ted.europa.eu/en/notice/-/detail/419772-2026)
- **Saw** 2024-09-24: Gmina Pszczyna Urząd Miejski w Pszczynie, Kompleksową sprzedaż paliwa gazowego do obiektów Zamawiającego w 2025 roku | BT-95: Przewidywany termin kolejnego ogłoszenia o zamówieniu Wrzesień 2025 rok | parsed window 2025-09-01..2025-09-30 (month) (572779-2024). [source](https://ted.europa.eu/en/notice/-/detail/572779-2024)  
  **Predicted** If a buyer's notice has a recurrence text (BT-95) with a future date or period, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-12-14.  
  **Happened** 2025-09-24, 365 days later: Gmina Pszczyna Urząd Miejski w Pszczynie, Kompleksową sprzedaż paliwa gazowego do obiektów Zamawiającego w 2026 roku. [ted:625531-2025](https://ted.europa.eu/en/notice/-/detail/625531-2025)
- **Saw** 2025-06-10: ОБЩИНА НОВИ ПАЗАР, Превоз на ученици през учебната 2024/2025 година по 8 осем обособени позиции | BT-95: 2025 г | parsed window 2025-01-01..2025-12-31 (year) (369785-2025). [source](https://ted.europa.eu/en/notice/-/detail/369785-2025)  
  **Predicted** If a buyer's notice has a recurrence text (BT-95) with a future date or period, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-09-30.  
  **Happened** 2025-09-15, 97 days later: ОБЩИНА НОВИ ПАЗАР, Превоз на ученици през учебната 2025/2026 година по 9 девит обособени позиции. [ted:601493-2025](https://ted.europa.eu/en/notice/-/detail/601493-2025)

Signals with no tender (false alarms): 2023-01-02 Chełmski Park Wodny i Targowiska Miejskie Sp. z o.o. w Chełmie (121-2023); 2023-06-07 université du Havre (338053-2023); 2023-12-19 Ogres novada pašvaldība (769275-2023).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27; [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27.

## Earlier claim
- {"where": "lab/cards/recurrence-bt95-any-dated-text.md", "n_signals": 4315, "hit_rate": 0.5098, "median_lead_days": 331.0, "baseline": 0.3874, "verdict": "PARTIAL", "text": "2200 of 4315 (51%), random days 39%, lift 1.32 (1.25 to 1.38)"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

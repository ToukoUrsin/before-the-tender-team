# PARTIAL: TED next-notice field (day, month or quarter stated), sector it

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.22 (95% interval 0.96 to 1.54) over a baseline of 24%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 665 in the file, 389 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 114 of 389 (95% interval 25% to 34%) |
| Baseline 1: same organisations, random days away from the signal's own window | 24% (organisation level; after the signal: 29%; n=389) |
| Baseline 2: matched organisations without the signal | 7.8% (1265 control organisations) |
| Same organisations, same length of time just before the signal | 29% |
| Lift over random days | 1.22 (95% interval 0.96 to 1.54) |
| Lift over matched organisations | 3.73 (95% interval 2.57 to 5.41) |
| Lead time (signal to tender) | median 1113.5 days; middle half 726.5 to 1418.5; 98% at least 30 days ahead (n=114) |
| Real tenders in scope | 64781; caught 271 (0.4%); missed 64510 |
| Of those in Viran's dataset | 213 in scope, 1 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 414 | 21% (88) | 0.3% (190 of 64781) | 1.09 |
| balanced | 90 | 389 | 29% (114) | 0.4% (271 of 64781) | 1.22 |
| wide | 270 | 290 | 40% (115) | 0.7% (430 of 64781) | 1.18 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 389 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 25% to 34% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.22 (95% interval 0.96 to 1.54) over a baseline of 24%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.73 (95% interval 2.57 to 5.41) over a baseline of 7.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 1113.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-07-15: before 23% (63 of 273), after 44% (51 of 116)

## Leakage
- Signals with any linked tender: 172. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 665.

## Out of time
- cut 2022-07-15: before 23% (63 of 273), after 44% (51 of 116). Holds.

## Organisations
- 420 organisations in the signals, 420 found as buyers in the corpus (301 exact name, 0 by name inside name, 0 by key words, 119 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-02-04: Berliner Wasserbetriebe, Rahmenvertrag Jährliche Penetrationstest | Estimated timing for further notices: 1. Quartal 2026 | parsed window 2026-01-01..2026-03-31 (quarter) (62561-2022). [source](https://ted.europa.eu/en/notice/-/detail/62561-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-05-15.  
  **Happened** 2025-12-19, 1414 days later: Berliner Wasserbetriebe, Labor- Informations- und Managementsystem (LIMS). [ted:847676-2025](https://ted.europa.eu/en/notice/-/detail/847676-2025)
- **Saw** 2022-08-03: informatique CDC, prestations intellectuelles D'Assistance a maitrise D'Oeuvre - ingenierie reseaux et securite | Estimated timing for further notices: juin 2026 | parsed window 2026-06-01..2026-06-30 (month) (423834-2022). [source](https://ted.europa.eu/en/notice/-/detail/423834-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-09-13.  
  **Happened** 2026-09-02, 1491 days later: CDC Informatique, PRESTATIONS ACCOMPAGNEMENT RUN/EXPERTISE GIGA/SAILPOINT. [ted:605434-2026](https://ted.europa.eu/en/notice/-/detail/605434-2026)
- **Saw** 2022-11-16: Szentendrei Rendészeti Igazgatóság, Közterületi feladatokat támogató rendszer | Estimated timing for further notices: 2025. november | parsed window 2025-11-01..2025-11-30 (month) (635794-2022). [source](https://ted.europa.eu/en/notice/-/detail/635794-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-02-13.  
  **Happened** 2025-12-01, 1111 days later: Szentendrei Rendészeti Igazgatóság, Közterületi feladatokat támogató rendszer. [ted:795490-2025](https://ted.europa.eu/en/notice/-/detail/795490-2025)
- **Saw** 2023-09-01: Zarząd Dróg Miejskich, Utrzymanie ITS | Estimated timing for further notices: wrzesień 2024 | parsed window 2024-09-01..2024-09-30 (month) (527043-2023). [source](https://ted.europa.eu/en/notice/-/detail/527043-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-12-14.  
  **Happened** 2024-08-02, 336 days later: Zarząd Dróg Miejskich w Poznaniu, Wykonywanie prac konserwacyjnych i serwisowych sygnalizacji świetlnych na terenie miasta Poznania. [ted:467908-2024](https://ted.europa.eu/en/notice/-/detail/467908-2024)
- **Saw** 2023-11-15: БЪЛГАРСКИ СПОРТЕН ТОТАЛИЗАТОР ДП, „Поддръжка на софтуерни системи“, по обособени позиции | Estimated timing for further notices: октомври 2025 г. | parsed window 2025-10-01..2025-10-31 (month) (693028-2023). [source](https://ted.europa.eu/en/notice/-/detail/693028-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-01-14.  
  **Happened** 2025-11-10, 726 days later: БЪЛГАРСКИ СПОРТЕН ТОТАЛИЗАТОР ДП, „Поддръжка на софтуерни системи“, по обособени позиции. [ted:744937-2025](https://ted.europa.eu/en/notice/-/detail/744937-2025)

Signals with no tender (false alarms): 2023-01-09 crpnpac (13010-2023); 2021-06-11 IMSA (292993-2021); 2022-03-02 Nadleśnictwo "Śnieżka" (111837-2022).
Tenders with no signal (misses): [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27; [ted:824634-2026](https://ted.europa.eu/en/notice/-/detail/824634-2026) 2026-11-27; [ted:824687-2026](https://ted.europa.eu/en/notice/-/detail/824687-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

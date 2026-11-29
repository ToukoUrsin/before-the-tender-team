# PROVEN: TED next-notice field (day, month or quarter stated), sector transport

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1179 in the file, 766 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 46%: 356 of 766 (95% interval 43% to 50%) |
| Baseline 1: same organisations, random days away from the signal's own window | 26% (organisation level; after the signal: 46%; n=766) |
| Baseline 2: matched organisations without the signal | 5.0% (2150 control organisations) |
| Same organisations, same length of time just before the signal | 31% |
| Lift over random days | 1.79 (95% interval 1.55 to 2.06) |
| Lift over matched organisations | 9.26 (95% interval 6.74 to 12.71) |
| Lead time (signal to tender) | median 389.5 days; middle half 340.0 to 1061.2; 99% at least 30 days ahead (n=356) |
| Real tenders in scope | 86391; caught 551 (0.6%); missed 85840 |
| Of those in Viran's dataset | 286 in scope, 2 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 815 | 37% (298) | 0.4% (377 of 86391) | 1.85 |
| balanced | 90 | 766 | 46% (356) | 0.6% (551 of 86391) | 1.79 |
| wide | 270 | 677 | 58% (395) | 0.9% (793 of 86391) | 1.38 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 766 scoreable signals (need 30)
- PASS **hit rate**: 46%, 95% interval 43% to 50% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.79 (95% interval 1.55 to 2.06) over a baseline of 26%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.26 (95% interval 6.74 to 12.71) over a baseline of 5.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 389.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-11-23: before 41% (222 of 537), after 59% (134 of 229)

## Leakage
- Signals with any linked tender: 488. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1179.

## Out of time
- cut 2022-11-23: before 41% (222 of 537), after 59% (134 of 229). Holds.

## Organisations
- 740 organisations in the signals, 740 found as buyers in the corpus (469 exact name, 0 by name inside name, 0 by key words, 271 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-03-16: Miejskie Przedsiębiorstwo Komunikacyjne Sp. z o.o. we Wrocławiu, Świadczenie usług w zakresie przewozu dzieci i uczniów niepełnosprawnych do wrocławskich placówek oświatowych | Estimated timing for further notices: Kwiecień 2024 r. | parsed window 2024-04-01..2024-04-30 (month) (131142-2021). [source](https://ted.europa.eu/en/notice/-/detail/131142-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-07-14.  
  **Happened** 2024-02-09, 1060 days later: Miejskie Przedsiębiorstwo Komunikacyjne Sp. z o.o. we Wrocławiu, Świadczenie usług w zakresie przewozu dzieci i uczniów z niepełnosprawnościami  do wrocławskich placówek oświatowych w podziale na 9 zadań.. [ted:84699-2024](https://ted.europa.eu/en/notice/-/detail/84699-2024)
- **Saw** 2022-07-08: slw Schulverein, Schülertransporte 2022/2023 Elisabethinum Axams | Estimated timing for further notices: Juli 2023 | parsed window 2023-07-01..2023-07-31 (month) (369917-2022). [source](https://ted.europa.eu/en/notice/-/detail/369917-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-10-14.  
  **Happened** 2023-08-01, 389 days later: slw Schulverein, Schülertransporte 2023/2024 Elisabethinum Axams. [ted:466982-2023](https://ted.europa.eu/en/notice/-/detail/466982-2023)
- **Saw** 2022-08-10: département de la Marne, attribution d'un service de transport à destination des personnes à mobilité réduite portant l'appellation &quot;Mobulys&quot; | Estimated timing for further notices: août 2026 | parsed window 2026-08-01..2026-08-31 (month) (437658-2022). [source](https://ted.europa.eu/en/notice/-/detail/437658-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-11-14.  
  **Happened** 2026-07-28, 1448 days later: DEPARTEMENT DE LA MARNE, Attribution d'un service de transport à destination des personnes à mobilité réduite portant l'appellation MOBULYS. [ted:519337-2026](https://ted.europa.eu/en/notice/-/detail/519337-2026)
- **Saw** 2022-12-09: ОБЩИНА ТЕРВЕЛ, Определяне на изпълнител за обществен превоз на пътници по автобусна линия ТЕРВЕЛ – ГРАДНИЦА - ТЕРВЕЛ | Estimated timing for further notices: юли-август 2023 г. | parsed window 2023-08-01..2023-08-31 (month) (685886-2022). [source](https://ted.europa.eu/en/notice/-/detail/685886-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-11-14.  
  **Happened** 2023-08-08, 242 days later: ОБЩИНА ТЕРВЕЛ, Специализиран превоз на деца , ученици и учители през учебната 2023-2024 г. на територията на Община Тервел, по три обособени позиции. [ted:481148-2023](https://ted.europa.eu/en/notice/-/detail/481148-2023)
- **Saw** 2023-03-10: Berliner Feuerwehr, 1 Tanklöschfahrzeug TLF 4000 | Estimated timing for further notices: 1. Quartal 2024 | parsed window 2024-01-01..2024-03-31 (quarter) (147635-2023). [source](https://ted.europa.eu/en/notice/-/detail/147635-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-05-15.  
  **Happened** 2024-02-13, 340 days later: Berliner Feuerwehr, 2 Notarzteinsatzfahrzeug. [ted:91002-2024](https://ted.europa.eu/en/notice/-/detail/91002-2024)

Signals with no tender (false alarms): 2023-01-09 "Łódzka Kolej Aglomeracyjna" sp. z o.o. (14628-2023); 2021-04-27 Commune de Montmagny (208882-2021); 2022-01-28 uc-irsa (46679-2022).
Tenders with no signal (misses): [ted:824603-2026](https://ted.europa.eu/en/notice/-/detail/824603-2026) 2026-11-27; [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27; [ted:824634-2026](https://ted.europa.eu/en/notice/-/detail/824634-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

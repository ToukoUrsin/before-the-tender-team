# DEAD: EU: architect award or design contest result naming a building, then the works call

**Idea.** The architect is chosen for a named building; the works call should follow.
**Rule.** If a buyer publishes an award notice for architectural services or a design contest result naming a building, expect a works call from the same buyer naming the same building within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design contest notices; architectural service notices, CPV 712)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.86, interval 0.79 to 0.95, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 21720 in the file, 13363 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 1518 of 13363 (95% interval 11% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 13% (organisation level; after the signal: 11%; n=6545) |
| Baseline 2: matched organisations without the signal | 0.9% (4749 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 0.86 (95% interval 0.79 to 0.95) |
| Lift over matched organisations | 12.32 (95% interval 10.27 to 14.77) |
| Lead time (signal to tender) | median 407.0 days; middle half 227.2 to 575.0; 95% at least 30 days ahead (n=1518) |
| Real tenders in scope | 192995; caught 8073 (4.2%); missed 184922 |
| Of those in Viran's dataset | 516 in scope, 24 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 17449 | 6.4% (1124) | 2.2% (4262 of 192995) | 0.74 |
| balanced | 730 | 13363 | 11% (1518) | 4.2% (8073 of 192995) | 0.86 |
| wide | 1095 | 9537 | 15% (1465) | 6.0% (11603 of 192995) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 13363 scoreable signals (need 30)
- PASS **hit rate**: 11%, 95% interval 11% to 12% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.86 (95% interval 0.79 to 0.95) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 12.32 (95% interval 10.27 to 14.77) over a baseline of 0.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 407.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-11-10: before 8.4% (784 of 9372), after 18% (734 of 3991)

## Leakage
- Signals with any linked tender: 4375. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 24 (1.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 21718.

## Out of time
- cut 2023-11-10: before 8.4% (784 of 9372), after 18% (734 of 3991). Holds.

## Organisations
- 8731 organisations in the signals, 8730 found as buyers in the corpus (8730 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-27: Instituto da Habitação e da Reabilitação Urbana, I. P., Concurso público de conceção para a elaboração do projeto do conjunto habitacional dos Três Vales - OP_12, em Almada. [source](https://ted.europa.eu/en/notice/-/detail/286247-2022)  
  **Predicted** If a buyer publishes an award notice for architectural services or a design contest result naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2024-05-26.  
  **Happened** 2024-03-28, 671 days later: Instituto da Habitação e da Reabilitação Urbana, I.P., PA.150.2024.0000203 - Empreitada de construção da Operação PIA.12 Conjunto Habitacional dos Três Vales, Almada. [ted:185706-2024](https://ted.europa.eu/en/notice/-/detail/185706-2024)
- **Saw** 2023-08-03: Tallinna Linnavaraamet, Käo Tugikeskuse hoone (Pae tn 37 // Võidujooksu tn 18) ideekonkurss. [source](https://ted.europa.eu/en/notice/-/detail/471332-2023)  
  **Predicted** If a buyer publishes an award notice for architectural services or a design contest result naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2025-08-02.  
  **Happened** 2025-02-28, 575 days later: Tallinna Linnavaraamet, Käo Tugikeskuse (Võidujooksu tn 18) uue hoone ehitustööd. [ted:134816-2025](https://ted.europa.eu/en/notice/-/detail/134816-2025)
- **Saw** 2024-03-05: REGIONE MARCHE - Settore SUAM Lavori Pubblici, Procedura aperta per affidamento progettazione definitiva ed esecutiva con riserva di affidamento di D.L. e C.S.E. per restauro e adeguamento funzionale di Palazzo Sacconi a Montalto delle Marche. [source](https://ted.europa.eu/en/notice/-/detail/135447-2024)  
  **Predicted** If a buyer publishes an award notice for architectural services or a design contest result naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2026-03-05.  
  **Happened** 2025-04-16, 407 days later: Regione Marche, (BANDO PL 07/2025 - PNRR) Procedura telematica aperta per l'affidamento dei lavori di "Restauro e adeguamento funzionale di Palazzo Sacconi, sito in Viale Peretti e Viale Trento nel comune di Montalto delle Marche (AP)". [ted:249478-2025](https://ted.europa.eu/en/notice/-/detail/249478-2025)
- **Saw** 2024-06-18: Górnośląskie Centrum Medyczne im. prof. Leszka Gieca Śląskiego Uniwersytetu Medycznego w Katowicach, 1.	Udzielanie świadczeń zdrowotnych w zakresie pielęgniarstwa w Oddziale Laryngologii i Onkologii Laryngologicznej.         
2.	Udzielanie świadczeń zdrowotnych w zakresie pielęgniarstwa w pozostałych. [source](https://ted.europa.eu/en/notice/-/detail/359624-2024)  
  **Predicted** If a buyer publishes an award notice for architectural services or a design contest result naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2026-06-18.  
  **Happened** 2025-01-31, 227 days later: Górnośląskie Centrum Medyczne im. prof. Leszka Gieca Śląskiego Uniwersytetu Medycznego w Katowicach, Przebudowa i remont Oddziału Laryngologii i Onkologii Laryngologicznej. [ted:67062-2025](https://ted.europa.eu/en/notice/-/detail/67062-2025)
- **Saw** 2024-11-18: Bezirksamt Reinickendorf von Berlin, Gebietsbeauftragter Fördergebiet Residenzstraße 2025-2026. [source](https://ted.europa.eu/en/notice/-/detail/702239-2024)  
  **Predicted** If a buyer publishes an award notice for architectural services or a design contest result naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2026-11-18.  
  **Happened** 2025-02-13, 87 days later: Bezirksamt Reinickendorf von Berlin, Neubau Residenzstraße Teil UK
von Pankower Allee - Holländer Straße. [ted:99534-2025](https://ted.europa.eu/en/notice/-/detail/99534-2025)

Signals with no tender (false alarms): 2021-01-04 Operator Gazociągów Przesyłowych Gaz-System S.A., ul. Mszczonowska 4, 02-337 Warszawa; 2022-04-15 GEWOFAG Wohnen GmbH; 2023-08-16 région Ile de France.
Tenders with no signal (misses): [ted:824543-2026](https://ted.europa.eu/en/notice/-/detail/824543-2026) 2026-11-27; [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27; [ted:824597-2026](https://ted.europa.eu/en/notice/-/detail/824597-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

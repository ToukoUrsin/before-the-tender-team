# PROVEN: A tender ends with no winner in a country where the re-run takes longer (Romania, Hungary, Estonia, Bulgaria, Croatia, Slovenia, Spain)

**Idea.** In some countries the buyer needs a new approval or a new file before calling again, so the gap between the failed tender and the new call is longer.
**Rule.** If a result notice of a buyer in Romania, Hungary, Estonia, Bulgaria, Croatia, Slovenia or Spain reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms) of seven countries, no lot got a winner

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 6000 in the file, 6000 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 39%: 2314 of 6000 (95% interval 37% to 40%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 39%; n=6000) |
| Baseline 2: matched organisations without the signal | 0.6% (2312 control organisations) |
| Same organisations, same length of time just before the signal | 25% |
| Lift over random days | 3.49 (95% interval 3.23 to 3.77) |
| Lift over matched organisations | 64.11 (95% interval 46.24 to 88.89) |
| Lead time (signal to tender) | median 30.0 days; middle half 11.0 to 75.0; 50% at least 30 days ahead (n=2314) |
| Real tenders in scope | 122831; caught 3978 (3.2%); missed 118853 |
| Of those in Viran's dataset | 1183 in scope, 25 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 6000 | 31% (1863) | 2.2% (2741 of 122831) | 4.33 |
| balanced | 180 | 6000 | 39% (2314) | 3.2% (3978 of 122831) | 3.49 |
| wide | 365 | 4705 | 46% (2147) | 4.4% (5458 of 122831) | 2.61 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6000 scoreable signals (need 30)
- PASS **hit rate**: 39%, 95% interval 37% to 40% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.49 (95% interval 3.23 to 3.77) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 64.11 (95% interval 46.24 to 88.89) over a baseline of 0.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.5% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 30.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-24: before 40% (1685 of 4200), after 35% (629 of 1800)

## Leakage
- Signals with any linked tender: 2775. Tender on or before the signal (and none after): 0. Same procedure as the signal: 26. Share not ahead: 0.5%.
- Hits inside 7 days: 357 (15%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 6000.

## Out of time
- cut 2025-09-24: before 40% (1685 of 4200), after 35% (629 of 1800). Holds.

## Organisations
- 2465 organisations in the signals, 2465 found as buyers in the corpus (2465 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-09-20: LICEUL TEHNOLOGIC "EDMOND NICOLAU"BRAILA, Result notice, no winner in any lot (all tenders rejected): Furnizare  material didactic pentru  săli de sport în cadrul proiectului “Educație pentru performanță” finațat prin PNRR pentru Liceul Tehnologic” Edmond Nicola. [source](https://ted.europa.eu/en/notice/-/detail/566965-2024)  
  **Predicted** If a result notice of a buyer in Romania, Hungary, Estonia, Bulgaria, Croatia, Slovenia or Spain reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-03-19.  
  **Happened** 2024-12-04, 75 days later: LICEUL TEHNOLOGIC "EDMOND NICOLAU"BRAILA, Furnizare  material didactic pentru  săli de sport în cadrul proiectului “Educație pentru performanță” finațat prin PNRR pentru Liceul Tehnologic” Edmond Nicolau ” Brăila. [ted:741122-2024](https://ted.europa.eu/en/notice/-/detail/741122-2024)
- **Saw** 2024-11-06: REGIA NATIONALA A PADURILOR - ROMSILVA RA - SUCURSALA DIRECTIA SILVICA HUNEDOARA, Result notice, no winner in any lot (all tenders rejected): Servicii de exploatare, transport si incarcat mecanizat masa lemnoasa VIII D.S. Hunedoara 2024. [source](https://ted.europa.eu/en/notice/-/detail/674713-2024)  
  **Predicted** If a result notice of a buyer in Romania, Hungary, Estonia, Bulgaria, Croatia, Slovenia or Spain reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-05-05.  
  **Happened** 2024-12-06, 30 days later: REGIA NATIONALA A PADURILOR - ROMSILVA RA - SUCURSALA DIRECTIA SILVICA HUNEDOARA, Servicii de exploatare, transport si incarcat mecanizat masa lemnoasa I D.S. Hunedoara 2025. [ted:747474-2024](https://ted.europa.eu/en/notice/-/detail/747474-2024)
- **Saw** 2025-01-10: ОБЩИНА ВИДИН, Result notice, no winner in any lot (no tenders received): „Обществен превоз на пътници по автобусни линии от утвърдените общинска, областна и републиканска транспортни схеми, квота на Община Видин, по обособени позиции. [source](https://ted.europa.eu/en/notice/-/detail/15046-2025)  
  **Predicted** If a result notice of a buyer in Romania, Hungary, Estonia, Bulgaria, Croatia, Slovenia or Spain reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-07-09.  
  **Happened** 2025-01-21, 11 days later: ОБЩИНА ВИДИН, „Обществен превоз на пътници по автобусни линии от утвърдените общинска и областна транспортни схеми, квота на Община Видин, по две обособени позиции”. [ted:40381-2025](https://ted.europa.eu/en/notice/-/detail/40381-2025)
- **Saw** 2025-10-02: ACET S.A. Suceava, Result notice, no winner in any lot (all tenders rejected): SV-CL-02 - Reabilitarea si extinderea statiilor de epurare din aglomerarea Suceava - LOT 1 Reabilitarea statiei de epurare Suceava. [source](https://ted.europa.eu/en/notice/-/detail/645575-2025)  
  **Predicted** If a result notice of a buyer in Romania, Hungary, Estonia, Bulgaria, Croatia, Slovenia or Spain reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-03-31.  
  **Happened** 2026-02-02, 123 days later: ACET S.A. Suceava, SV-CL-02 - Reabilitarea si extinderea statiilor de epurare din aglomerarea Suceava - LOT 1 Reabilitarea statiei de epurare Suceava. [ted:72562-2026](https://ted.europa.eu/en/notice/-/detail/72562-2026)
- **Saw** 2025-10-03: COMPANIA NATIONALA DE ADMINISTRARE A INFRASTRUCTURII RUTIERE S.A., Result notice, no winner in any lot (all tenders rejected): „Acord-cadru de servicii de întreținere, reparare și furnizare piese de schimb pentru cilindrii Compactori AMMANN ARX110, pe o perioadă de 2 ani”. [source](https://ted.europa.eu/en/notice/-/detail/647648-2025)  
  **Predicted** If a result notice of a buyer in Romania, Hungary, Estonia, Bulgaria, Croatia, Slovenia or Spain reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-04-01.  
  **Happened** 2025-10-07, 4 days later: COMPANIA NATIONALA DE ADMINISTRARE A INFRASTRUCTURII RUTIERE S.A., „Acord-cadru de servicii de întreținere, reparare și furnizare piese de schimb pentru cilindri Compactori AMMANN ARX110, pe o perioadă de 2 ani”. [ted:654617-2025](https://ted.europa.eu/en/notice/-/detail/654617-2025)

Signals with no tender (false alarms): 2024-01-03 sihtasutus Põhja-Eesti Regionaalhaigla; 2024-11-13 DIRECTIA GENERALA PENTRU ADMINISTRAREA PATRIMONIULUI IMOBILIAR; 2025-09-08 Budapesti Közlekedési Zártkörűen Működő Részvénytársaság.
Tenders with no signal (misses): [ted:824612-2026](https://ted.europa.eu/en/notice/-/detail/824612-2026) 2026-11-27; [ted:824615-2026](https://ted.europa.eu/en/notice/-/detail/824615-2026) 2026-11-27; [ted:824622-2026](https://ted.europa.eu/en/notice/-/detail/824622-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

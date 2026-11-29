# PROVEN: TED prior notices with a planned date: notices that shorten the time limit

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 7450 in the file, 6570 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 75%: 4905 of 6570 (95% interval 74% to 76%) |
| Baseline 1: same organisations, random days away from the signal's own window | 35% (organisation level; after the signal: 75%; n=6570) |
| Baseline 2: matched organisations without the signal | 13% (3834 control organisations) |
| Same organisations, same length of time just before the signal | 41% |
| Lift over random days | 2.15 (95% interval 2.08 to 2.23) |
| Lift over matched organisations | 5.70 (95% interval 5.35 to 6.08) |
| Lead time (signal to tender) | median 44.0 days; middle half 24.0 to 76.0; 71% at least 30 days ahead (n=4905) |
| Real tenders in scope | 132585; caught 10642 (8.0%); missed 121943 |
| Of those in Viran's dataset | 1387 in scope, 120 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 6950 | 61% (4210) | 5.5% (7245 of 132585) | 2.26 |
| balanced | 90 | 6570 | 75% (4905) | 8.0% (10642 of 132585) | 2.15 |
| wide | 270 | 5467 | 85% (4635) | 12% (15521 of 132585) | 1.70 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6570 scoreable signals (need 30)
- PASS **hit rate**: 75%, 95% interval 74% to 76% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.15 (95% interval 2.08 to 2.23) over a baseline of 35%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.70 (95% interval 5.35 to 6.08) over a baseline of 13%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 44.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-10: before 75% (3435 of 4602), after 75% (1470 of 1968)

## Leakage
- Signals with any linked tender: 6195. Tender on or before the signal (and none after): 62. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 387 (7.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 7450.

## Out of time
- cut 2025-09-10: before 75% (3435 of 4602), after 75% (1470 of 1968). Holds.

## Organisations
- 1683 organisations in the signals, 1683 found as buyers in the corpus (381 exact name, 0 by name inside name, 0 by key words, 1302 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-08-12: Agencia Estatal de Administración Tributaria, Spain – Software development services – Servicios para el desarrollo, gestión y mantenimiento de infraestructuras informativas de los sistemas abiertos en el DIT | planned date of the contract notice (BT-127): 2024-09-16 | notice type pin-rtl (484358-2024). [source](https://ted.europa.eu/en/notice/-/detail/484358-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-12-15.  
  **Happened** 2024-09-25, 44 days later: Dirección General de la Agencia Estatal de Administración Tributaria, Servicios para el desarrollo, gestión y mantenimiento de infraestructuras informáticas de los sistemas centralizados y de servicio a oficinas en el Departamento de Informática Tributaria de la Agencia Estatal de Administración Tributaria. [ted:574543-2024](https://ted.europa.eu/en/notice/-/detail/574543-2024)
- **Saw** 2024-10-31: Deutsches Museum von Meisterwerken der Naturwissenschaft und Technik (AdöR), Germany – Museum-exhibition services – Ausstellungsbau Sonderausstellung "NewFoodSystems" | planned date of the contract notice (BT-127): 2024-11-08 | notice type pin-rtl (664698-2024). [source](https://ted.europa.eu/en/notice/-/detail/664698-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-02-06.  
  **Happened** 2024-11-08, 8 days later: Deutsches Museum von Meisterwerken der Naturwissenschaft
und Technik (AdöR), Sonderausstellung New Food System - Ausstellungsbau. [ted:682567-2024](https://ted.europa.eu/en/notice/-/detail/682567-2024)
- **Saw** 2024-12-03: Die Autobahn GmbH des Bundes - NL Westfalen, Germany – Concrete work – A42, Bohrpfahlprobebelastung | planned date of the contract notice (BT-127): 2025-02-27 | notice type pin-rtl (736127-2024). [source](https://ted.europa.eu/en/notice/-/detail/736127-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-05-28.  
  **Happened** 2025-03-31, 118 days later: Die Autobahn GmbH des Bundes - NL Westfalen, A42 sechsstreifiger Ausbau; Erdbaulos 1.BA. [ted:203232-2025](https://ted.europa.eu/en/notice/-/detail/203232-2025)
- **Saw** 2025-07-07: Państwowe Gospodarstwo Leśne Lasy Państwowe Nadleśnictwo Olsztynek, Poland – Forestry services – Wykonywanie usług z zakresu gospodarki leśnej na terenie Nadleśnictwa Olsztynek w roku 2026 | planned date of the contract notice (BT-127): 2025-10-16 | notice type pin-rtl (440248-2025). [source](https://ted.europa.eu/en/notice/-/detail/440248-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-01-14.  
  **Happened** 2025-07-31, 24 days later: Skarb Państwa -Państwowe Gospodarstwo Leśne Lasy Państwowe - Nadleśnictwo Olsztynek, Wykonanie usług polegających na koszeniu traw i roślinności zielnej oraz wycinaniu drzew i krzewów wraz ze zbiorem i usunięciem biomasy na terenie Obszaru Natura 2000 Ostoja Napiwodzko – Ramucka (PLB 280007). [ted:501389-2025](https://ted.europa.eu/en/notice/-/detail/501389-2025)
- **Saw** 2025-12-03: Madonas novada pašvaldība, Latvia – Design and execution of research and development – Dabas aizsardzības plāna izstrāde Aizsargājamam ainavu apvidum “Vestiena” | planned date of the contract notice (BT-127): 2026-01-05 | notice type pin-rtl (801524-2025). [source](https://ted.europa.eu/en/notice/-/detail/801524-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-04-05.  
  **Happened** 2026-02-17, 76 days later: Madonas novada pašvaldība, Dabas aizsardzības plāna izstrāde aizsargājamo ainavu apvidum “Vestiena”. [ted:112527-2026](https://ted.europa.eu/en/notice/-/detail/112527-2026)

Signals with no tender (false alarms): 2023-10-12 Pyhäjärven kaupunki (615879-2023); 2024-08-27 Fakultní nemocnice v Motole (512692-2024); 2025-07-15 Agencia Estatal de Administración Tributaria (462238-2025).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824569-2026](https://ted.europa.eu/en/notice/-/detail/824569-2026) 2026-11-27; [ted:824576-2026](https://ted.europa.eu/en/notice/-/detail/824576-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# DEAD: Warranty and service end after the buyer's own award: an X-ray or ultrasound device, 2 years on -> maintenance tender

**Idea.** A new scanner comes with a warranty or a first service period. When it ends, the hospital must buy maintenance. The award notice dates the start of that clock.
**Rule.** If a buyer's TED award notice shows it bought an X-ray or ultrasound device, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 2nd anniversary of the award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices (Commission TED CSV open data 2006-2023, TED 2023-2026)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.99, interval 0.86 to 1.15, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 2299 in the file, 2288 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 352 of 2288 (95% interval 14% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 15%; n=2126) |
| Baseline 2: matched organisations without the signal | 9.4% (858 control organisations) |
| Same organisations, same length of time just before the signal | 18% |
| Lift over random days | 0.99 (95% interval 0.86 to 1.15) |
| Lift over matched organisations | 1.64 (95% interval 1.40 to 1.92) |
| Lead time (signal to tender) | median 254.5 days; middle half 102.8 to 446.0; 90% at least 30 days ahead (n=352) |
| Real tenders in scope | 6037; caught 690 (11%); missed 5347 |
| Of those in Viran's dataset | 68 in scope, 3 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2288 | 13% (305) | 9.0% (542 of 6037) | 1.04 |
| balanced | 365 | 2288 | 15% (352) | 11% (690 of 6037) | 0.99 |
| wide | 730 | 1690 | 19% (317) | 14% (829 of 6037) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2288 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 14% to 17% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.99 (95% interval 0.86 to 1.15) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.64 (95% interval 1.40 to 1.92) over a baseline of 9.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 254.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-07-02: before 16% (262 of 1690), after 15% (90 of 598)

## Leakage
- Signals with any linked tender: 459. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 7 (2.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2299.

## Out of time
- cut 2023-07-02: before 16% (262 of 1690), after 15% (90 of 598). Does not hold.

## Organisations
- 1511 organisations in the signals, 1501 found as buyers in the corpus (1456 exact name, 39 by name inside name, 6 by key words, 0 by national id); 10 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-07-01: Wojewódzki Szpital Specjalistyczny w Białej Podlaskiej, Cewnik balonowy typu semi-compliant (award notice of 2021-07-01, CPV 33111710). [source](https://ted.europa.eu/en/notice/-/detail/146286-2021)  
  **Predicted** If a buyer's TED award notice shows it bought an X-ray or ultrasound device, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 2nd anniversary of the award. Window closes 2024-06-30.  
  **Happened** 2022-10-11, 102 days later: Wojewódzki Szpital Specjalistyczny w Białej Podlaskiej, Usługa serwisowa Rezonansu magnetycznego Signa Architect oraz  Angiografu ARTIS ONE, w podziale na 2 części.. [ted:556411-2022](https://ted.europa.eu/en/notice/-/detail/556411-2022)
- **Saw** 2022-07-01: Comunidad de Madrid, Consejería de Sanidad, Hospital General Universitario Gregorio Marañón, Suministro e instalación de una sala de cardiología avanzada modelo Artis Icono (award notice of 2021-07-01, CPV 33111700). [source](https://ted.europa.eu/en/notice/-/detail/31481-2021)  
  **Predicted** If a buyer's TED award notice shows it bought an X-ray or ultrasound device, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 2nd anniversary of the award. Window closes 2024-06-30.  
  **Happened** 2023-09-20, 446 days later: Hospital General Universitario Gregorio Marañón, Serv.Mantenimiento integral: preventivo, correctivo y materiales de diversos equipos de la marca Philips del Hospital General Universitario Gregorio Marañón. [ted:566670-2023](https://ted.europa.eu/en/notice/-/detail/566670-2023)
- **Saw** 2022-07-01: Departamento de Salud Valencia — Arnau de Vilanova — Llíria — Dirección Económica-Gerencia, 1: equipo móvil fluoroscopia digital (award notice of 2021-07-01, CPV 33111000). [source](https://ted.europa.eu/en/notice/-/detail/38659-2021)  
  **Predicted** If a buyer's TED award notice shows it bought an X-ray or ultrasound device, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 2nd anniversary of the award. Window closes 2024-06-30.  
  **Happened** 2022-08-02, 32 days later: Departamento de Salud Valencia - Arnau de Vilanova - Llíria. Dirección Económica-Gerencia, Suministro por Arrendamiento con Opción de Compra y Mantenimiento de Sala Radiología digital directa con suspensión a techo robotizada y tres detectores para el Hospital Arnau de Vilanova del Departamento de Salud Valencia Arnau de Vilanova-Llíria. [ted:420024-2022](https://ted.europa.eu/en/notice/-/detail/420024-2022)
- **Saw** 2024-07-10: Wojewódzki Szpital Specjalistyczny im. Najświętszej Maryi Panny, DOSTAWA SPRZĘTU JEDNORAZOWEGO UŻYTKU DLA ODDZIAŁU CHIRURGII NACZYNIOWEJ Wojewódzkiego Szpitala Specjalistycznego im. Najświętszej Maryi Panny w Częstochowie (award notice of 2023-07-10, CPV 33111730). [source](https://ted.europa.eu/en/notice/-/detail/414054-2023)  
  **Predicted** If a buyer's TED award notice shows it bought an X-ray or ultrasound device, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 2nd anniversary of the award. Window closes 2026-07-10.  
  **Happened** 2025-03-21, 254 days later: Wojewódzki Szpital Specjalistyczny Im. Najświętszej Maryi Panny, PEŁNA OPIEKA SERWISOWA ANGIOGRAFU, STACJONARNEGO APARATU RTG, ORAZ TOMOGRAFU KOMPUTEROWEGO FIRMY SIEMENS,  A TAKŻE AUTOMATYCZNEGO SYSTEMU DO SZYBKIEJ IDENTYFIKACJI MIKROORGANIZMÓW VITEK MS FIRMY BIOMÉRIEUX ORAZ AUTOMATYCZNEGO SYSTEMU ZAMKNIĘTEGO DO RT PCR ELITE INGENIUS FIRMY ELITECH
WYKORZYSTYWANYCH W WOJEWÓDZKIM SZPITALU SPECJALISTYCZNYM IM. NAJŚWIĘTSZEJ MARYI PANNY W CZĘSTOCHOWIE. [ted:184637-2025](https://ted.europa.eu/en/notice/-/detail/184637-2025)
- **Saw** 2024-07-19: Wojewódzki Szpital Wielospecjalistyczny im. dr. Jana Jonstona w Lesznie, Dostawy sprzętu zużywalnego do wykonywania badań koronarografii i zabiegów angioplastyki wieńcowej (award notice of 2023-07-19, CPV 33111730). [source](https://ted.europa.eu/en/notice/-/detail/436607-2023)  
  **Predicted** If a buyer's TED award notice shows it bought an X-ray or ultrasound device, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 2nd anniversary of the award. Window closes 2026-07-19.  
  **Happened** 2026-02-24, 585 days later: Wojewódzki Szpital Wielospecjalistyczny im. dr. Jana Jonstona w Lesznie, Świadczenie usług przeglądów technicznych oraz napraw urządzeń medycznych będących własnością Zamawiającego. [ted:130417-2026](https://ted.europa.eu/en/notice/-/detail/130417-2026)

Signals with no tender (false alarms): 2021-07-01 Kliniczny Szpital Wojewódzki nr 2 im. św. Jadwigi Królowej w Rzeszowie; 2022-07-01 Uniwersytecki Szpital Kliniczny im. Jana Mikulicza-Radeckiego we Wrocławiu; 2023-07-02 Gerencia de Atención Especializada de Miranda de Ebro.
Tenders with no signal (misses): [ted:825074-2026](https://ted.europa.eu/en/notice/-/detail/825074-2026) 2026-11-27; [ted:825196-2026](https://ted.europa.eu/en/notice/-/detail/825196-2026) 2026-11-27; [ted:825459-2026](https://ted.europa.eu/en/notice/-/detail/825459-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

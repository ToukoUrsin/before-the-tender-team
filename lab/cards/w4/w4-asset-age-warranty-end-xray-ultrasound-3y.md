# DEAD: Warranty and service end after the buyer's own award: an X-ray or ultrasound device, 3 years on -> maintenance tender

**Idea.** A new scanner comes with a warranty or a first service period. When it ends, the hospital must buy maintenance. The award notice dates the start of that clock.
**Rule.** If a buyer's TED award notice shows it bought an X-ray or ultrasound device, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 3rd anniversary of the award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices (Commission TED CSV open data 2006-2023, TED 2023-2026)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.99, interval 0.85 to 1.14, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 2267 in the file, 2237 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 327 of 2237 (95% interval 13% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 15%; n=2089) |
| Baseline 2: matched organisations without the signal | 10% (863 control organisations) |
| Same organisations, same length of time just before the signal | 16% |
| Lift over random days | 0.99 (95% interval 0.85 to 1.14) |
| Lift over matched organisations | 1.46 (95% interval 1.24 to 1.71) |
| Lead time (signal to tender) | median 257.0 days; middle half 99.0 to 447.0; 88% at least 30 days ahead (n=327) |
| Real tenders in scope | 5926; caught 602 (10%); missed 5324 |
| Of those in Viran's dataset | 49 in scope, 3 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2237 | 12% (274) | 8.3% (494 of 5926) | 0.97 |
| balanced | 365 | 2237 | 15% (327) | 10% (602 of 5926) | 0.99 |
| wide | 730 | 1663 | 18% (292) | 13% (754 of 5926) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2237 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 13% to 16% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.99 (95% interval 0.85 to 1.14) over a baseline of 15%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.46 (95% interval 1.24 to 1.71) over a baseline of 10%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 257.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-07-02: before 14% (238 of 1663), after 16% (89 of 574)

## Leakage
- Signals with any linked tender: 425. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 7 (2.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2267.

## Out of time
- cut 2023-07-02: before 14% (238 of 1663), after 16% (89 of 574). Does not hold.

## Organisations
- 1563 organisations in the signals, 1538 found as buyers in the corpus (1453 exact name, 73 by name inside name, 12 by key words, 0 by national id); 25 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-01: Consorcio Hospital General Universitario de Valencia, Suministro mediante arrendamiento con opción de compra de contrato mixto de suministro de un equipo de angiografía digital monoplano, así como para la realizaci (award notice of 2019-07-01, CPV 33111721). [source](https://ted.europa.eu/en/notice/-/detail/443077-2019)  
  **Predicted** If a buyer's TED award notice shows it bought an X-ray or ultrasound device, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 3rd anniversary of the award. Window closes 2023-07-01.  
  **Happened** 2021-10-08, 99 days later: Consorcio Hospital General Universitario de Valencia, Mantenimiento equipos electromedicina. [ted:510180-2021](https://ted.europa.eu/en/notice/-/detail/510180-2021)
- **Saw** 2022-07-01: Hospital General Universitario Gregorio Marañón, Suministro e instalación de tres portátiles de rayos X digital para el Hospital General Universitario Gregorio Marañón. Emergencia sanitaria COVID-19 (award notice of 2020-07-01, CPV 33111000). [source](https://ted.europa.eu/en/notice/-/detail/370858-2020)  
  **Predicted** If a buyer's TED award notice shows it bought an X-ray or ultrasound device, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 3rd anniversary of the award. Window closes 2024-06-30.  
  **Happened** 2023-09-20, 446 days later: Hospital General Universitario Gregorio Marañón, Serv.Mantenimiento integral: preventivo, correctivo y materiales de diversos equipos de la marca Philips del Hospital General Universitario Gregorio Marañón. [ted:566670-2023](https://ted.europa.eu/en/notice/-/detail/566670-2023)
- **Saw** 2023-07-02: Spitalul Clinic Județean de Urgență „Sf.Spiridon” Iași, GHID PENTRU ANGIOPLASTIE CORONARIANA TIP B (award notice of 2021-07-01, CPV 33111730). [source](https://ted.europa.eu/en/notice/-/detail/17379-2021)  
  **Predicted** If a buyer's TED award notice shows it bought an X-ray or ultrasound device, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 3rd anniversary of the award. Window closes 2025-07-01.  
  **Happened** 2024-03-15, 257 days later: SPITALUL CLINIC JUDETEAN DE URGENTA SF.SPIRIDON IASI, ACORD CADRU FURNIZARE SERVICII DE SERVICE, INTRETINERE SI PIESE DE SCHIMB LA ECHIPAMENTE  MEDICALE. [ted:157491-2024](https://ted.europa.eu/en/notice/-/detail/157491-2024)
- **Saw** 2024-07-01: Semmelweis Egyetem, Prémium kardiológiai ultrahang (award notice of 2022-07-01, CPV 33112200). [source](https://ted.europa.eu/en/notice/-/detail/121808-2022)  
  **Predicted** If a buyer's TED award notice shows it bought an X-ray or ultrasound device, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 3rd anniversary of the award. Window closes 2026-07-01.  
  **Happened** 2024-07-26, 25 days later: Semmelweis Egyetem, Philips ultrahangok 24 havi karbantartása javítása. [ted:449007-2024](https://ted.europa.eu/en/notice/-/detail/449007-2024)
- **Saw** 2024-07-01: EDP Salut Sant Joan de Reus - Baix Camp, Contratación de la actualización de un equipo de resonancia magnética para el Hospital Sant Joan de Reus (award notice of 2022-07-01, CPV 33111610). [source](https://ted.europa.eu/en/notice/-/detail/2911-2022)  
  **Predicted** If a buyer's TED award notice shows it bought an X-ray or ultrasound device, expect its call for repair and maintenance of medical equipment that names that kind of device within one year either side of the 3rd anniversary of the award. Window closes 2026-07-01.  
  **Happened** 2026-03-04, 611 days later: EDP Salut Sant Joan de Reus Baix Camp, 0159/25 - Contratación del servicio de mantenimiento de equipamiento de electromedicina para la EDP Salut Sant Joan de Reus - Baix Camp. [ted:152098-2026](https://ted.europa.eu/en/notice/-/detail/152098-2026)

Signals with no tender (false alarms): 2021-07-01 "Spitalul Municipal „Anton Cincu"" Tecuci"; 2022-07-01 Nemocnice Na Homolce; 2023-07-02 Oblastní nemocnice Příbram, a.s..
Tenders with no signal (misses): [ted:825074-2026](https://ted.europa.eu/en/notice/-/detail/825074-2026) 2026-11-27; [ted:825196-2026](https://ted.europa.eu/en/notice/-/detail/825196-2026) 2026-11-27; [ted:825459-2026](https://ted.europa.eu/en/notice/-/detail/825459-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PROVEN: Italy: design lot for a public building -> works lot quoting the same project code (CUP), any procedure

**Idea.** In Italy every public investment has a project code (CUP) and every tender lot must quote it. The designer is hired first; the works tender for the same building is a different procedure that quotes the same code. The design lot is the dated early warning.
**Rule.** If the first tender lot quoting a project code is a design-service lot for a public building, expect a works lot in another procedure (any procedure, direct awards included) quoting the same code within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ANAC open data: register of tender lots (dataset cig, monthly files) and the CUP-CIG link file (dataset cup)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 39018 in the file, 28538 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 57%: 16390 of 28538 (95% interval 57% to 58%) |
| Baseline 1: same organisations, random days away from the signal's own window | 98% (organisation level; after the signal: 100%; n=19073) |
| Baseline 2: matched organisations without the signal | 99% (1125 control organisations) |
| Same organisations, same length of time just before the signal | 99% |
| Lift over random days | 1.02 (95% interval 1.01 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.01 (95% interval 1.01 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1794 of 24937 codes ever seen in a notice |
| Lead time (signal to tender) | median 139.0 days; middle half 55.0 to 285.0; 86% at least 30 days ahead (n=16390) |
| Real tenders in scope | 673546; caught 26890 (4.0%); missed 646656 |
| Of those in Viran's dataset | 10 in scope, 0 caught |

## What to tune: how long we wait for the next lot
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 33783 | 49% (16705) | 3.2% (21791 of 673546) | 1.03 |
| balanced | 730 | 28538 | 57% (16390) | 4.0% (26890 of 673546) | 1.02 |
| wide | 1095 | 23848 | 60% (14376) | 4.4% (29333 of 673546) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 28538 scoreable signals (need 30)
- PASS **hit rate**: 57%, 95% interval 57% to 58% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1794 of 24937 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.02 (95% interval 1.01 to 1.02) over a baseline of 98%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 39018 of 39018 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 6.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 139.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-05-04: before 55% (10906 of 20007), after 64% (5484 of 8531)

## Leakage
- Signals with any linked tender: 24937. Tender on or before the signal (and none after): 1500. Same procedure as the signal: 0. Share not ahead: 6.0%.
- Hits inside 7 days: 515 (3.1%). Signals dated by an archive copy or an estimate: 39018. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 24937; already in a notice on or before the signal date: 1794; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-05-04: before 55% (10906 of 20007), after 64% (5484 of 8531). Holds.

## Organisations
- 8239 organisations in the signals, 8212 found as buyers in the corpus (5812 exact name, 70 by name inside name, 9 by key words, 2321 by national id); 27 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-07-13: RETE METROPOLITANA DEL NORD SARDEGNA, [gym/sport] design lot CIG 927144701B (affidamento diretto): 'RIQUALIFICAZIONE IMPIANTI SPORTIVI ' INCARICO PROFESSIONALE PROGETTAZIONE ESECUTIVA - DL - CSP E CSE (C54E21000090002:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/927144701B)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for a public building, expect a works lot in another procedure (any procedure, direct awards included) quoting the same code within 730 days. Window closes 2024-07-12.  
  **Happened** 2023-10-20, 464 days later: RETE METROPOLITANA DEL NORD SARDEGNA, AFFIDAMENTO LAVORI DELL'INTERVENTO PST56R - COMUNE DI VALLEDORIA 'RIQUALIFICAZIONE IMPIANTI SPORTIVI'. [anac:A01BF1C832](https://dettaglio-cig.anticorruzione.it/cig/A01BF1C832)
- **Saw** 2022-07-15: COMUNE DI CERRETTO LANGHE, [school] design lot CIG 9327284E3D (affidamento diretto): LEGGE N. 160/2019 ART. 1 COMMA 29 E SS. - LAVORI DI INSTALLAZIONE DI IMPIANTO FOTOVOLTAICO SU FABBRICATO EX-SCUOLA - AFFIDAMENTO PROFESSIONALE (J51B22001210006:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/9327284E3D)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for a public building, expect a works lot in another procedure (any procedure, direct awards included) quoting the same code within 730 days. Window closes 2024-07-14.  
  **Happened** 2022-08-05, 21 days later: COMUNE DI CERRETTO LANGHE, LEGGE N. 160/2019 ART. 1 COMMA 29 E SS. - LAVORI DI INSTALLAZIONE DI IMPIANTO FOTOVOLTAICO SU FABBRICATO EX-SCUOLA. [anac:9343344362](https://dettaglio-cig.anticorruzione.it/cig/9343344362)
- **Saw** 2022-11-25: COMUNE DI POPOLI, [nursery] design lot CIG 951303981F (affidamento diretto): PROGETTAZIONE DEFINITIVA/ESECUTIVA, DIREZIONE LAVORI, CSP, MISURA E CONTABILITÀ PER LA REALIZZAZIONE DI STRUTTURE DA DESTINARE AD ASILI NIDO E SCUOLE DI INFANZIA, DA FINANZIARE NELL'AMBITO DEL PNNR, MISSIONE 4 - ISTRUZIONE E RICERCA - COMPON (E71B22001730006:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/951303981F)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for a public building, expect a works lot in another procedure (any procedure, direct awards included) quoting the same code within 730 days. Window closes 2024-11-24.  
  **Happened** 2023-04-13, 139 days later: COMUNE DI POPOLI, REALIZZAZIONE DI STRUTTURE DA DESTINARE AD ASILI NIDO E SCUOLE DI INFANZIA, DA FINANZIARE NELL'AMBITO DEL PNNR, MISSIONE 4 - ISTRUZIONE E RICERCA - COMPONENTE 1. [anac:9743014D7D](https://dettaglio-cig.anticorruzione.it/cig/9743014D7D)
- **Saw** 2022-12-16: AZIENDA SANITARIA PROVINCIALE DI AGRIGENTO, [community health house] design lot CIG 951140862E (affidamento diretto): PROGETTAZIONE DI FATTIBILITÀ TECNICO ECONOMICA, DIREZIONE DEI LAVORI E COORDINAMENTO DELLA SICUREZZA IN FASE DI ESECUZIONE PER L'INTERVENTO FINANZIATO NELL'AMBITO DEL PIANO NAZIONALE DI RIPRESA E RESILIENZA (PNRR) - MISSIONE 6 (C62C21002050006:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/951140862E)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for a public building, expect a works lot in another procedure (any procedure, direct awards included) quoting the same code within 730 days. Window closes 2024-12-15.  
  **Happened** 2023-09-27, 285 days later: AZIENDA SANITARIA PROVINCIALE DI AGRIGENTO, APPALTO INTEGRATO PER LA REALIZZAZIONE DELL'INTERVENTO FINANZIATO CON FONDI DEL PNRR RIGUARDANTE 'CASA DELLA COMUNITÀ DI RAFFADALI, IN C.DA BUTERMINI/RIBECCHI) . [anac:A00C99C065](https://dettaglio-cig.anticorruzione.it/cig/A00C99C065)
- **Saw** 2024-07-23: COMUNE DI SAN BIAGIO DI CALLALTA, [school] design lot CIG B2896F9887 (affidamento diretto): PROGETTAZIONE, COORDINAMENTO DELLA SICUREZZA E DIREZIONE DEI LAVORI DI EFFICIENTAMENTO ENERGETICO PRESSO LA SCUOLA SECONDARIA DI I° GRADO A. MARTINI DI SAN BIAGIO DI CALLALTA (I74D23000880006:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/B2896F9887)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for a public building, expect a works lot in another procedure (any procedure, direct awards included) quoting the same code within 730 days. Window closes 2026-07-23.  
  **Happened** 2024-09-16, 55 days later: COMUNE DI SAN BIAGIO DI CALLALTA, LAVORI DI EFFICIENTAMENTO ENERGETICO PRESSO LA SCUOLA SECONDARIA DI I° GRADO A. MARTINI DI SAN BIAGIO DI CALLALTA - INSTALLAZIONE IMPIANTO FOTOVOLTAICO. [anac:B307E3CE82](https://dettaglio-cig.anticorruzione.it/cig/B307E3CE82)

Signals with no tender (false alarms): 2019-01-08 COMUNE DI LOCRI (F19C18000060008:LAVORI); 2021-05-07 COMUNE DI SANT ANGELO DEI LOMBARDI (D66G19000110001:LAVORI); 2023-02-03 COMUNE DI COMABBIO (E58G22000010001:LAVORI).
Tenders with no signal (misses): [ted:671554-2026](https://ted.europa.eu/en/notice/-/detail/671554-2026) 2026-09-30; [anac:BD2938ED86](https://dettaglio-cig.anticorruzione.it/cig/BD2938ED86) 2026-09-30; [anac:BD282AE090](https://dettaglio-cig.anticorruzione.it/cig/BD282AE090) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-01 to 2026-09-30; plus lab/corpus_extra/w4bs-it-anac-works-lots.jsonl (869233 tenders). Thresholds: lab/bench.py, top of file.

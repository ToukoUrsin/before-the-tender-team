# PROVEN: Italy: design lot for a hospital, community health house or care home -> works lot quoting the same project code (CUP)

**Idea.** In Italy every public investment has a project code (CUP) and every tender lot must quote it. The designer is hired first; the works tender for the same building is a different procedure that quotes the same code. The design lot is the dated early warning.
**Rule.** If the first tender lot quoting a project code is a design-service lot for a hospital, community health house or care home, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ANAC open data: register of tender lots (dataset cig, monthly files) and the CUP-CIG link file (dataset cup)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3949 in the file, 3116 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 28%: 878 of 3116 (95% interval 27% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | 92% (organisation level; after the signal: 97%; n=3105) |
| Baseline 2: matched organisations without the signal | 91% (854 control organisations) |
| Same organisations, same length of time just before the signal | 95% |
| Lift over random days | 1.05 (95% interval 1.04 to 1.07) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.07 (95% interval 1.06 to 1.09) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 111 of 2835 codes ever seen in a notice |
| Lead time (signal to tender) | median 269.0 days; middle half 161.0 to 427.0; 98% at least 30 days ahead (n=878) |
| Real tenders in scope | 70275; caught 1044 (1.5%); missed 69231 |
| Of those in Viran's dataset | 5 in scope, 0 caught |

## What to tune: how long we wait for the next lot
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 3495 | 19% (671) | 1.0% (707 of 70275) | 1.05 |
| balanced | 730 | 3116 | 28% (878) | 1.5% (1044 of 70275) | 1.05 |
| wide | 1095 | 2776 | 32% (885) | 1.7% (1199 of 70275) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3116 scoreable signals (need 30)
- PASS **hit rate**: 28%, 95% interval 27% to 30% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 37 of 1281 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.05 (95% interval 1.04 to 1.07) over a baseline of 92%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 3949 of 3949 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 2.8% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 269.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-16: before 30% (659 of 2195), after 24% (219 of 921)

## Leakage
- Signals with any linked tender: 1281. Tender on or before the signal (and none after): 36. Same procedure as the signal: 0. Share not ahead: 2.8%.
- Hits inside 7 days: 5 (0.6%). Signals dated by an archive copy or an estimate: 3949. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 2835; already in a notice on or before the signal date: 111; only ever in awards, direct awards or prior notices (no call): 1554.

## Out of time
- cut 2023-03-16: before 30% (659 of 2195), after 24% (219 of 921). Holds.

## Organisations
- 924 organisations in the signals, 919 found as buyers in the corpus (474 exact name, 1 by name inside name, 0 by key words, 444 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-01-21: AZIENDA ULSS N. 3 SERENISSIMA, [community health house] design lot CIG 9054383937 (affidamento diretto): PROGETTAZIONE DEFINITIVA/ESECUTIVA DEL NUOVO DISTRETTO DI MARGHERA (J71B21005250001:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/9054383937)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for a hospital, community health house or care home, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days. Window closes 2024-01-21.  
  **Happened** 2023-03-24, 427 days later: AZIENDA ULSS N. 3 SERENISSIMA, NUOVA CASA DELLA COMUNITÀ DI MARGHERA PNRR - M6C1 - INV. 1.1 - INT. 05. [anac:9739203490](https://dettaglio-cig.anticorruzione.it/cig/9739203490)
- **Saw** 2022-08-23: AZIENDA PROVINCIALE PER I SERVIZI SANITARI, [community health house] design lot CIG 9335698DB1 (procedura negoziata per affidamenti sotto soglia): PROGETTAZIONE DEFINITIVA E ESECUTIVA IMPIANTI, RELAZIONE ENERGETICA D.O.ISP. DI CANT. E ASSEVERAZIONE ANTINCENDIO CASA DELLA COMUNITA' PREDAZZO (B25F21002200001:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/9335698DB1)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for a hospital, community health house or care home, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days. Window closes 2024-08-22.  
  **Happened** 2024-04-04, 590 days later: AZIENDA PROVINCIALE PER I SERVIZI SANITARI, AT1860/24 LAVORI DI REALIZZAZIONE DELLA CASA DELLA COMUNITÀ DI PREDAZZO (TN) SULLE P.ED 1729, 3078, 3079 C.C. PREDAZZO. [anac:B113FF6C32](https://dettaglio-cig.anticorruzione.it/cig/B113FF6C32)
- **Saw** 2022-10-05: ASUR MARCHE, [community health house] design lot CIG 9430430D03 (affidamento diretto): SERVIZIO DI GEOLOGIA PER PROGETTAZIONE FATTIBILITÀ OSPEDALE DI COMUNITÀ DI SBT (F81B22001120006:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/9430430D03)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for a hospital, community health house or care home, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days. Window closes 2024-10-04.  
  **Happened** 2023-06-30, 268 days later: AZIENDA SANITARIA TERRITORIALE DI ASCOLI PICENO, PNRR - AFFIDAMENTO CONGIUNTO DELLA PROGETTAZIONE DEFINITIVA-ESECUTIVA E DEI LAVORI DI REALIZZAZIONE DELLA CASA DI COMUNITÀ E DELL'OSPEDALE DI COMUNITÀ DI SAN BE. [anac:991999707F](https://dettaglio-cig.anticorruzione.it/cig/991999707F)
- **Saw** 2023-03-02: AZIENDA USL DI PARMA, [community health house] design lot CIG 9554387194 (affidamento diretto): REALIZZAZIONE CDC DI MONCHIO - NUOVA COSTRUZIONE - PROGETTAZIONE EDILE (D41B20001000002:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/9554387194)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for a hospital, community health house or care home, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days. Window closes 2025-03-01.  
  **Happened** 2023-08-09, 160 days later: AZIENDA USL DI PARMA, NUOVA COSTRUZIONE CASA DELLA COMUNITÀ DI MONCHIO DELLE CORTI. [anac:9753134CC7](https://dettaglio-cig.anticorruzione.it/cig/9753134CC7)
- **Saw** 2023-03-03: AMMINISTRAZIONE COMUNALE DI LAGOSANTO, [hospital] design lot CIG 96939959BC (affidamento diretto): LAGOSANTO CICLABILE: UN ASSE LENTO PER L'INTERMODALITA' TURISTICA LUNGO IL PO DI VOLANO - CUP B11B22000960001 (B11B22000960001:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/96939959BC)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for a hospital, community health house or care home, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days. Window closes 2025-03-02.  
  **Happened** 2023-05-12, 70 days later: AMMINISTRAZIONE COMUNALE DI LAGOSANTO, UN ASSE LENTO PER L'INTERMODALITA' TURISTICA LUNGO IL PO DI VOLANO - CUP B11B22000960001. [anac:9820241F39](https://dettaglio-cig.anticorruzione.it/cig/9820241F39)

Signals with no tender (false alarms): 2019-01-15 AZIENZA SANITARIA LOCALE A.S.L. TO5 (J55F18000470005:LAVORI); 2022-07-01 AZIENDA USL TOSCANA NORD OVEST (J44E22002920006:LAVORI); 2023-03-15 AZIENDA SANITARIA LOCALE BA (D65F22000550006:LAVORI).
Tenders with no signal (misses): [ted:671554-2026](https://ted.europa.eu/en/notice/-/detail/671554-2026) 2026-09-30; [anac:BD286181CF](https://dettaglio-cig.anticorruzione.it/cig/BD286181CF) 2026-09-30; [anac:BD2DE552D7](https://dettaglio-cig.anticorruzione.it/cig/BD2DE552D7) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-01 to 2026-09-30; plus lab/corpus_extra/w4bs-it-anac-works-lots.jsonl (869233 tenders). Thresholds: lab/bench.py, top of file.

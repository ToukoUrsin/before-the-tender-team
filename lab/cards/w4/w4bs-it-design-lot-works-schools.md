# PROVEN: Italy: design lot for a school, nursery, canteen or gym -> works lot quoting the same project code (CUP)

**Idea.** In Italy every public investment has a project code (CUP) and every tender lot must quote it. The designer is hired first; the works tender for the same building is a different procedure that quotes the same code. The design lot is the dated early warning.
**Rule.** If the first tender lot quoting a project code is a design-service lot for a school, nursery, canteen or gym, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ANAC open data: register of tender lots (dataset cig, monthly files) and the CUP-CIG link file (dataset cup)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 26632 in the file, 19232 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 7105 of 19232 (95% interval 36% to 38%) |
| Baseline 1: same organisations, random days away from the signal's own window | 89% (organisation level; after the signal: 91%; n=12819) |
| Baseline 2: matched organisations without the signal | 86% (815 control organisations) |
| Same organisations, same length of time just before the signal | 90% |
| Lift over random days | 1.03 (95% interval 1.02 to 1.04) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.06 (95% interval 1.05 to 1.07) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1265 of 17121 codes ever seen in a notice |
| Lead time (signal to tender) | median 152.0 days; middle half 74.0 to 299.0; 91% at least 30 days ahead (n=7105) |
| Real tenders in scope | 193718; caught 10312 (5.3%); missed 183406 |
| Of those in Viran's dataset | 3 in scope, 0 caught |

## What to tune: how long we wait for the next lot
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 23027 | 32% (7483) | 4.5% (8647 of 193718) | 1.07 |
| balanced | 730 | 19232 | 37% (7105) | 5.3% (10312 of 193718) | 1.03 |
| wide | 1095 | 16113 | 40% (6489) | 5.6% (10927 of 193718) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 19232 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 36% to 38% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 594 of 10927 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.03 (95% interval 1.02 to 1.04) over a baseline of 89%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 26632 of 26632 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 5.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 152.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-05-04: before 38% (5176 of 13467), after 33% (1929 of 5765)

## Leakage
- Signals with any linked tender: 10927. Tender on or before the signal (and none after): 554. Same procedure as the signal: 0. Share not ahead: 5.1%.
- Hits inside 7 days: 105 (1.5%). Signals dated by an archive copy or an estimate: 26632. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 17121; already in a notice on or before the signal date: 1265; only ever in awards, direct awards or prior notices (no call): 6194.

## Out of time
- cut 2023-05-04: before 38% (5176 of 13467), after 33% (1929 of 5765). Holds.

## Organisations
- 7025 organisations in the signals, 7006 found as buyers in the corpus (4967 exact name, 66 by name inside name, 7 by key words, 1966 by national id); 19 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-08-24: COMUNE DI SENIGALLIA, [school] design lot CIG 8879596A6B (affidamento diretto): SERVIZI TECNICI PROFESSIONALI RELATIVI ALLA PROGETTAZIONE DEFINITIVA-ESECUTIVA DELL'INTERVENTO DI MIGLIORAMENTO/ADEGUAMENTO SISMICO, ADEGUAMENTO ANTINCENDIO E SOSTITUZIONE INFISSI DELLA SCUOLA PRIMARIA CESANELLA (H12C18000120004:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/8879596A6B)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for a school, nursery, canteen or gym, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days. Window closes 2023-08-24.  
  **Happened** 2022-12-19, 482 days later: COMUNE DI SENIGALLIA, INTERVENTO DI ADEGUAMENTO SISMICO, ADEGUAMENTO ANTINCENDIO E SOSTITUZIONE INFISSI DELLA SCUOLA PRIMARIA CESANELLA - CUP H12C18000120004 [PNRR - M5.C2 - INVESTIM. [anac:9526502E22](https://dettaglio-cig.anticorruzione.it/cig/9526502E22)
- **Saw** 2022-08-31: COMUNE DI PADOVA, [canteen] design lot CIG 9382276316 (affidamento diretto): NGEU PNRR M4C1I1.2 LLPP EDP 2022/053 SCUOLA PRIMARIA MANIN - NUOVA COSTRUZIONE MENSA. INCARICO REVISIONE PROGETTAZIONE DEFINITIVA, PROGETTAZIONE ESECUTIVA E DIREZIONE LAVORI PER REALIZZAZIONE NUOVA MENSA. OPERE ARCHITETTONICHE, STRUTTURE, IM (H94E22000810006:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/9382276316)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for a school, nursery, canteen or gym, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days. Window closes 2024-08-30.  
  **Happened** 2023-06-26, 299 days later: COMUNE DI PADOVA, NGEU PNRR M4C1I1.2 - SCUOLA PRIMARIA MANIN - NUOVA COSTRUZIONE MENSA - VIA TRE GAROFANI, 50 - PREDISPOSIZIONE NUOVI SPAZI DA ADIBIRE AL SERVIZIO DI MENSA SCOLAS. [anac:9819364B81](https://dettaglio-cig.anticorruzione.it/cig/9819364B81)
- **Saw** 2022-12-15: COMUNE DI SAN GIMIGNANO, [gym/sport] design lot CIG 9546295BD6 (affidamento diretto): SERVIZIO DI PROGETTAZIONE ESECUTIVA IN UNICO LIVELLO, D.L., CSP E CSE DELL'INTERVENTO DENOMINATO 'RIFACIMENTO DEL MANTO DELL'IMPIANTO DA CALCIO A SANTA LUCIA NEL COMUNE DI SAN GIMIGNA (C22H22000540004:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/9546295BD6)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for a school, nursery, canteen or gym, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days. Window closes 2024-12-14.  
  **Happened** 2023-05-16, 152 days later: COMUNE DI SAN GIMIGNANO, LAVORI DI RIFACIMENTO DEL MANTO ERBOSO DEL CAMPO DA CALCIO A 11 DI SANTA LUCIA NEL COMUNE DI SAN GIMIGNANO. [anac:982144941C](https://dettaglio-cig.anticorruzione.it/cig/982144941C)
- **Saw** 2023-05-03: COMUNE DI TORCHIAROLO, [school] design lot CIG 9803669397 (affidamento diretto): SERVIZI DI INGEGNERIA PERDEMOLIZIONE E COSTRUZIONE SCUOLA DELL'INFAZIA VIA CRISTOFORO COLOMBO (G75E22000090006:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/9803669397)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for a school, nursery, canteen or gym, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days. Window closes 2025-05-02.  
  **Happened** 2023-06-06, 34 days later: UNIONE DEI COMUNI MONTEDORO, LAVORI DI DEMOLIZIONE E COSTRUZIONE SCUOLA DELL'INFANZIA DI VIA C. COLOMBO. [anac:9861467402](https://dettaglio-cig.anticorruzione.it/cig/9861467402)
- **Saw** 2024-08-09: COMUNE DI CAMPOROTONDO ETNEO, [nursery] design lot CIG B2BE1EC832 (affidamento diretto): INCARICO DELLA PROGETTAZIONE ESECUTIVA, DIREZIONE LAVORI, C.R.E. E COORDINAMENTO DELLA SICUREZZA IN FASE DI PROGETTAZIONE ED ESECUZIONE DELL'INTERVENTO DI RICONVERSIONE DEL PLESSO SCOLASTICO DI VIA A. DIAZ AD ASILO NIDO PER 20 POSTI (MICRO - (F38H24001000006:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/B2BE1EC832)  
  **Predicted** If the first tender lot quoting a project code is a design-service lot for a school, nursery, canteen or gym, expect a works lot in another procedure (not a direct award) quoting the same code within 730 days. Window closes 2026-08-09.  
  **Happened** 2024-10-22, 74 days later: COMUNE DI CAMPOROTONDO ETNEO, RICONVERSIONE DEL PLESSO SCOLASTICO DI VIA ARMANDO DIAZ AD ASILO NIDO PER 20 POSTI (MICRO-NIDO) NELL'AMBITO DEL PIANO NAZIONALE DI RIPRESA E RESILIENZA (PNRR) M. [anac:B3D7DB160C](https://dettaglio-cig.anticorruzione.it/cig/B3D7DB160C)

Signals with no tender (false alarms): 2019-01-09 UNIONE DI COMUNI TERRE DI CASTELLI (G49B18000030006:LAVORI); 2021-07-02 COMUNE DI BOCA (B47H21003930001:LAVORI); 2023-04-12 COMUNE DI MONZA (B55B22000160006:LAVORI).
Tenders with no signal (misses): [anac:BD2BAFC75D](https://dettaglio-cig.anticorruzione.it/cig/BD2BAFC75D) 2026-09-30; [anac:BD27055C76](https://dettaglio-cig.anticorruzione.it/cig/BD27055C76) 2026-09-30; [anac:A0713DB193](https://dettaglio-cig.anticorruzione.it/cig/A0713DB193) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-01 to 2026-09-30; plus lab/corpus_extra/w4bs-it-anac-works-lots.jsonl (869233 tenders). Thresholds: lab/bench.py, top of file.

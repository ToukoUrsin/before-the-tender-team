# PROVEN: Italy: hospital orders a large scanner under its device project code -> room works lot quoting the same code

**Idea.** Each large device replaced with recovery-plan money (PNRR M6C2 1.1.2) has its own project code. The hospital orders the device first (mostly a call-off from the national Consip framework); the works to prepare the room are a later lot that quotes the same device code.
**Rule.** If a hospital's first device supply lot (CPV 331) quotes a device project code, expect a works lot (room works for the installation) quoting the same code within 730 days, any procedure.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ANAC open data: register of tender lots (dataset cig, monthly files) and the CUP-CIG link file (dataset cup)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1577 in the file, 1536 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 31%: 470 of 1536 (95% interval 28% to 33%) |
| Baseline 1: same organisations, random days away from the signal's own window | 99% (organisation level; after the signal: 100%; n=1536) |
| Baseline 2: matched organisations without the signal | 99% (255 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.01 (95% interval 1.01 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.01 (95% interval 1.01 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 24 of 542 codes ever seen in a notice |
| Lead time (signal to tender) | median 339.5 days; middle half 182.5 to 564.0; 99% at least 30 days ahead (n=470) |
| Real tenders in scope | 22124; caught 471 (2.1%); missed 21653 |
| Of those in Viran's dataset | 4 in scope, 0 caught |

## What to tune: how long we wait for the next lot
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1571 | 17% (266) | 1.1% (247 of 22124) | 1.01 |
| balanced | 730 | 1536 | 31% (470) | 2.1% (471 of 22124) | 1.01 |
| wide | 1095 | 1361 | 33% (444) | 2.3% (507 of 22124) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1536 scoreable signals (need 30)
- PASS **hit rate**: 31%, 95% interval 28% to 33% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 24 of 542 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 1.01 to 1.02) over a baseline of 99%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1577 of 1577 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 3.9% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 339.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-08-09: before 29% (311 of 1076), after 35% (159 of 460)

## Leakage
- Signals with any linked tender: 542. Tender on or before the signal (and none after): 21. Same procedure as the signal: 0. Share not ahead: 3.9%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 1577. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 542; already in a notice on or before the signal date: 24; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-08-09: before 29% (311 of 1076), after 35% (159 of 460). Holds.

## Organisations
- 190 organisations in the signals, 190 found as buyers in the corpus (23 exact name, 1 by name inside name, 0 by key words, 166 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-12: ASST CENTRO SPECIALISTICO ORTOPEDICO TRAUMATOLOGICO GAETANO PINI/CTO, [XRAY] device order CIG 95981736EC (affidamento diretto in adesione ad accordo quadro/convenzione): FORNITURA TELECOMANDATO RADIOLOGICO CONSIP PNRR (D49J22001160002:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/95981736EC)  
  **Predicted** If a hospital's first device supply lot (CPV 331) quotes a device project code, expect a works lot (room works for the installation) quoting the same code within 730 days, any procedure. Window closes 2025-01-11.  
  **Happened** 2023-12-16, 338 days later: ASST CENTRO SPECIALISTICO ORTOPEDICO TRAUMATOLOGICO GAETANO PINI/CTO, AFFIDAMENTO DIRETTO AI SENSI DELLA LEGGE 120/2020 ART. 2 LETT. A DELLA PROGETTAZIONE ESECUTIVA E DEI LAVORI NECESSARI ALL'INSTALLAZIONE DI UN SISTEMA RADIOLOGIC. [anac:A03ECCF28F](https://dettaglio-cig.anticorruzione.it/cig/A03ECCF28F)
- **Saw** 2023-02-03: AZIENDA OSPEDALIERO-UNIVERSITARIA PISANA, [GAMMA] device order CIG 9497517EF4 (affidamento diretto in adesione ad accordo quadro/convenzione): AS- LOTTO 1 GAMMA CAMERE MEDICINA NUCLEARE AOUP - CONSIP PNRR - DITTA GE MEDICAL SYSTEMS ITALIA SPA (D54E22000450002:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/9497517EF4)  
  **Predicted** If a hospital's first device supply lot (CPV 331) quotes a device project code, expect a works lot (room works for the installation) quoting the same code within 730 days, any procedure. Window closes 2025-02-02.  
  **Happened** 2024-08-20, 564 days later: AZIENDA OSPEDALIERO-UNIVERSITARIA PISANA, AQ-OG1 CS N^11-PNRR M6 C2 112-LAVORI ADEGUAMENTO LOCALI PER INSTALLAZIONE GAMMA CAMERE ED 31PIANO I LOC N^10 SO S CHIARA. [anac:A060A3051E](https://dettaglio-cig.anticorruzione.it/cig/A060A3051E)
- **Saw** 2023-04-11: ISTITUTO TUMORI GIOVANNI PAOLO III.R.C.C.S., [XRAY] device order CIG 9607156BEC (affidamento diretto in adesione ad accordo quadro/convenzione): EMISSIONE ORDINE DI FORNITURA - TELECOMANDATO IN ADESIONE AD ACCORDO QUADRO CONSIP 'APPARECCHIATURE DI RADIOLOGIA - TELECOMANDATI E POLIFUNZIONALI' - LOTTO 1' A VALERE SU PNRR - MISSIONE 6 SALUTE - M6 (F99J22001770006:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/9607156BEC)  
  **Predicted** If a hospital's first device supply lot (CPV 331) quotes a device project code, expect a works lot (room works for the installation) quoting the same code within 730 days, any procedure. Window closes 2025-04-10.  
  **Happened** 2023-10-10, 182 days later: ISTITUTO TUMORI GIOVANNI PAOLO III.R.C.C.S., REALIZZAZIONE DEI LAVORI PROPEDEUTICI ALL'INSTALLAZIONE DEL NUOVO TAVOLO TELECOMANDATO DIGITALE - MISSIONE 6 SALUTE - M6.C2 - 1.1.2. AMMODERNAMENTO DEL PARCO TE. [anac:9989363B1E](https://dettaglio-cig.anticorruzione.it/cig/9989363B1E)
- **Saw** 2023-06-20: AZIENDA SANITARIA LOCALE BR, [MRI] device order CIG 9879181E0D (affidamento diretto in adesione ad accordo quadro/convenzione): RMN PNRR (J69J22001330006:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/9879181E0D)  
  **Predicted** If a hospital's first device supply lot (CPV 331) quotes a device project code, expect a works lot (room works for the installation) quoting the same code within 730 days, any procedure. Window closes 2025-06-19.  
  **Happened** 2025-03-27, 646 days later: AZIENDA SANITARIA LOCALE BR, RIBASSO OFFERTO. [anac:B6358F84C9](https://dettaglio-cig.anticorruzione.it/cig/B6358F84C9)
- **Saw** 2023-09-27: AZIENDA OSPEDALIERA G BROTZU, [CT] device order CIG 9962917B30 (affidamento diretto in adesione ad accordo quadro/convenzione): ADESIONE A.Q. PER LA FORNITURA DI TOMOGRAFI A RM, 1,5 TESLA 'BIG BORE' E TC GENERAL PURPOSE/CARDIO, DISPOSIT. E SERV. OPZIONALI PER LE PP.AA. ED.3, LOTTO 2, PER LA FORNITURA DI N. 1 TAC DA DESTINARE ALL (C29J22001420006:LAVORI). [source](https://dettaglio-cig.anticorruzione.it/cig/9962917B30)  
  **Predicted** If a hospital's first device supply lot (CPV 331) quotes a device project code, expect a works lot (room works for the installation) quoting the same code within 730 days, any procedure. Window closes 2025-09-26.  
  **Happened** 2023-12-20, 84 days later: AZIENDA OSPEDALIERA G BROTZU, LAVORI DI ADEGUAMENTO EDILE E IMPIANTISTICO DEI LOCALI DELLA TAC DEL REPARTO DI RADIOLOGIA DEL P.O. BUSINCO' DELL'A.R.N.A.S. 'G. BROTZU' DI CAGLIARI. [anac:A04197C0AC](https://dettaglio-cig.anticorruzione.it/cig/A04197C0AC)

Signals with no tender (false alarms): 2022-03-22 AZIENDA USL VITERBO (G89J20003000002:LAVORI); 2023-02-28 AZIENDA SANITARIA LOCALE ROMA 6 (H79J21016180006:LAVORI); 2023-07-28 AZIENDA OSPEDALIERA PER L EMERGENZA CANNIZZARO (B64E22000730006:LAVORI).
Tenders with no signal (misses): [anac:BD2745597F](https://dettaglio-cig.anticorruzione.it/cig/BD2745597F) 2026-09-30; [anac:BD26A46C89](https://dettaglio-cig.anticorruzione.it/cig/BD26A46C89) 2026-09-30; [anac:BD2B70E92F](https://dettaglio-cig.anticorruzione.it/cig/BD2B70E92F) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-01 to 2026-09-30; plus lab/corpus_extra/w4bs-it-anac-works-lots.jsonl (869233 tenders). Thresholds: lab/bench.py, top of file.

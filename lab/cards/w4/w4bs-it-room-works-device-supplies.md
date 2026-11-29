# DEAD: Italy: room works lot under a device project code -> supply lot (accessories, the device itself, add-ons) quoting the same code

**Idea.** When the hospital tenders the works to prepare the scanner room under the device's project code, the remaining purchases for that device (accessories, injectors, coils, UPS, positioning systems, sometimes the device itself) follow under the same code.
**Rule.** If a works lot quotes a device project code, expect a supply lot quoting the same code within 365 days, any procedure.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ANAC open data: register of tender lots (dataset cig, monthly files) and the CUP-CIG link file (dataset cup)

**Verdict: DEAD.** not ahead of the tender: 83% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 577 in the file, 534 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 77 of 534 (95% interval 12% to 18%) |
| Baseline 1: same organisations, random days away from the signal's own window | 61% (organisation level; after the signal: 93%; n=531) |
| Baseline 2: matched organisations without the signal | 76% (227 control organisations) |
| Same organisations, same length of time just before the signal | 95% |
| Lift over random days | 1.54 (95% interval 1.43 to 1.65) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.22 (95% interval 1.16 to 1.29) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 554 of 562 codes ever seen in a notice |
| Lead time (signal to tender) | median 118.0 days; middle half 61.0 to 203.0; 87% at least 30 days ahead (n=77) |
| Real tenders in scope | 7461; caught 78 (1.1%); missed 7383 |
| Of those in Viran's dataset | 72 in scope, 0 caught |

## What to tune: how long we wait for the next lot
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 567 | 10% (58) | 0.7% (52 of 7461) | 1.54 |
| balanced | 365 | 534 | 14% (77) | 1.1% (78 of 7461) | 1.54 |
| wide | 730 | 298 | 17% (51) | 1.2% (93 of 7461) | 1.41 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 534 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 12% to 18% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 554 of 562 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.54 (95% interval 1.43 to 1.65) over a baseline of 61%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 577 of 577 dates are estimates; scored 0 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 83% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 118.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-06: before 14% (51 of 374), after 16% (26 of 160)

## Leakage
- Signals with any linked tender: 562. Tender on or before the signal (and none after): 468. Same procedure as the signal: 0. Share not ahead: 83%.
- Hits inside 7 days: 3 (3.9%). Signals dated by an archive copy or an estimate: 577. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 562; already in a notice on or before the signal date: 554; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-11-06: before 14% (51 of 374), after 16% (26 of 160). Holds.

## Organisations
- 123 organisations in the signals, 122 found as buyers in the corpus (19 exact name, 0 by name inside name, 2 by key words, 101 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-07-19: AZIENDA SANITARIA LOCALE VC, [LINAC] room works CIG 9967981E21 (affidamento diretto): LAVORI PER OPERE EDILI E IMPIANTISTICHE DI COMPLETAMENTO PROPEDEUTICHE ALL'INSTALLAZIONE DELL'ACCELERATORE LINEARE PER LA RADIOTERAPIA DEL PRESIDIO OSPEDALIERO DI VERCELLI (D69J22001290001:FORNITURE). [source](https://dettaglio-cig.anticorruzione.it/cig/9967981E21)  
  **Predicted** If a works lot quotes a device project code, expect a supply lot quoting the same code within 365 days, any procedure. Window closes 2024-07-18.  
  **Happened** 2023-08-07, 19 days later: AZIENDA SANITARIA LOCALE VC, PORTA SCHERMATA PER BUNKER DELL'ACCELERATORE LINEARE TRUEBEAM PER REPARTO DI RADIOTERAPIA DELL'OSPEDALE DI VERCELLI. [anac:A002CED3BF](https://dettaglio-cig.anticorruzione.it/cig/A002CED3BF)
- **Saw** 2023-08-08: AZIENDA OSPEDALIERA ORDINE MAURIZIANO DI TORINO, [LINAC] room works CIG 9949908BD2 (procedura negoziata per affidamenti sotto soglia): PROCEDURA EX ART. 50 COMMA 1, LETT. C) D.LGS. 36/2023 PER L'AFFIDAMENTO DI OPERE EDILI ED IMPIANTISTICHE DI ADEGUAMENTO DEI LOCALI, PROPEDEUTICHE ALL'INSTALLAZIONE DI UN ACCELERATORE LINEARE PER RADIOTERAPIA NEL CO (G19J21015510001:FORNITURE). [source](https://dettaglio-cig.anticorruzione.it/cig/9949908BD2)  
  **Predicted** If a works lot quotes a device project code, expect a supply lot quoting the same code within 365 days, any procedure. Window closes 2024-08-07.  
  **Happened** 2024-04-15, 251 days later: AZIENDA OSPEDALIERA ORDINE MAURIZIANO DI TORINO, FORNITURA DI GATING RESPIRATORIO. [anac:B14352ECA0](https://dettaglio-cig.anticorruzione.it/cig/B14352ECA0)
- **Saw** 2023-12-14: ASL NO, [XRAY] room works CIG A03B4C7583 (affidamento diretto): LAVORI ANCILLARI EDILI PER INSTALLAZIONE APPARECCHIATURA RADIOLOGICA SALA 5 BORGOMANERO (F99J21015220006:FORNITURE). [source](https://dettaglio-cig.anticorruzione.it/cig/A03B4C7583)  
  **Predicted** If a works lot quotes a device project code, expect a supply lot quoting the same code within 365 days, any procedure. Window closes 2024-12-13.  
  **Happened** 2024-04-10, 118 days later: ASL NO, AFFIDAMENTO FORNITURA E POSA DELLA STRUTTURA IN ACCIAIO PER L'AGGANCIO SOSPESO DEL PENSILE RADIOLOGICO PROPEDEUTICO ALL'INSTALLAZIONE DELL'APPARECCHIATURA RADIO. [anac:B0B1EE026F](https://dettaglio-cig.anticorruzione.it/cig/B0B1EE026F)
- **Saw** 2024-05-14: AZIENDA SOCIO SANITARIA LOCALE N. 2 DELLA GALLURA, [MRI] room works CIG B1A93AB224 (procedura negoziata senza previa pubblicazione): PNRR GRANDI APPARECCHIATURE - LAVORI PER LA SOSTITUZIONE DI N. 2 RM PRESSO IL P.O. GIOVANNI PAOLO II DI OLBIA - DGR N. 33/9 DEL 13/10/2023DGR N. 33/9 DEL 13/10/2023 (B94E22000350006:FORNITURE). [source](https://dettaglio-cig.anticorruzione.it/cig/B1A93AB224)  
  **Predicted** If a works lot quotes a device project code, expect a supply lot quoting the same code within 365 days, any procedure. Window closes 2025-05-14.  
  **Happened** 2024-12-03, 203 days later: AZIENDA REGIONALE DELLA SALUTE REGIONE SARDEGNA, PNRR - FORNITURA ACCESSORI RM 2 PER P.O. GIOVANNI PAOLO II OLBIA. [anac:B49945D3E1](https://dettaglio-cig.anticorruzione.it/cig/B49945D3E1)
- **Saw** 2025-04-30: AZIENDA SOCIO SANITARIA LOCALE N. 8 DI CAGLIARI, [CT] room works CIG B6AA4062CF (affidamento diretto): LAVORI PER L'ADEGUAMENTO DEI LOCALI DELLA SALA TAC PROPEDEUTICI ALL'INSTALLAZIONE DI UN TOMOGRAFO COMPUTERIZZATO (TAC) PRESSO IL P.O. SAN GIUSEPPE DI ISILI (B44E22000250006:FORNITURE). [source](https://dettaglio-cig.anticorruzione.it/cig/B6AA4062CF)  
  **Predicted** If a works lot quotes a device project code, expect a supply lot quoting the same code within 365 days, any procedure. Window closes 2026-04-30.  
  **Happened** 2025-06-30, 61 days later: AZIENDA REGIONALE DELLA SALUTE REGIONE SARDEGNA, PNRR - ACCESSORI PER TAC P.O. SAN GIUSEPPE ISILI. [anac:B77792D124](https://dettaglio-cig.anticorruzione.it/cig/B77792D124)

Signals with no tender (false alarms): 2022-04-26 AZIENDA OSPEDALIERO UNIVERSITARIA DI SASSARI (H84E22001140006:FORNITURE); 2023-12-29 AZIENDA SANITARIA LOCALE TO4 (E99J22001170006:FORNITURE); 2024-10-10 AZIENDA SANITARIA LOCALE ROMA 6 (H19J21017090006:FORNITURE).
Tenders with no signal (misses): [ted:570569-2026](https://ted.europa.eu/en/notice/-/detail/570569-2026) 2026-08-18; [ted:571015-2026](https://ted.europa.eu/en/notice/-/detail/571015-2026) 2026-08-18; [ted:571093-2026](https://ted.europa.eu/en/notice/-/detail/571093-2026) 2026-08-18.

Corpus: 4,720,359 notices (2,120,847 calls), 2018-03-09 to 2026-08-18; plus lab/corpus_extra/w4bs-it-anac-device-code-supply-lots.jsonl (1975 tenders). Thresholds: lab/bench.py, top of file.

# PARTIAL: Italy, mechanism test: works contract of 150,000 EUR or more on a CUP ends early, counted from the LEGAL date (not a public date)

**Idea.** What the buyer does after the termination itself: this is the ceiling a faster source (the buyer's own termination decision on its notice board) could reach.
**Rule.** If a works contract of at least 150,000 EUR on a project code (CUP) is terminated early, expect a new competitive works CIG of the same buyer on the same CUP within 365 days of the legal date of the termination.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** ANAC open data, dataset fine-contratto (end of contract, with reason of early end), joined to ANAC datasets cig and cup

**Verdict: PARTIAL.** fails: signal dates are public dates (518 of 518 dates are estimates and the file does not say how late the real public day can be (limit 10%))

| | |
|---|---|
| Signals | 518 in the file, 511 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 79 of 511 (95% interval 13% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.0% (organisation level; after the signal: 15%; n=510) |
| Baseline 2: matched organisations without the signal | 0% (573 control organisations) |
| Same organisations, same length of time just before the signal | 3.7% |
| Lift over random days | 3.77 (95% interval 2.37 to 5.99) |
| Lift over matched organisations | 159.00 (95% interval 9.89 to 2557.45) |
| Lead time (signal to tender) | median 120.0 days; middle half 61.5 to 175.0; 87% at least 30 days ahead (n=79) |
| Real tenders in scope | 34142; caught 86 (0.2%); missed 34056 |
| Of those in Viran's dataset | 26 in scope, 0 caught |

## What to tune: how long we wait for the new works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 511 | 12% (60) | 0.2% (62 of 34142) | 4.43 |
| balanced | 365 | 511 | 15% (79) | 0.2% (86 of 34142) | 3.77 |
| wide | 540 | 452 | 19% (88) | 0.3% (105 of 34142) | 3.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 511 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 13% to 19% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.77 (95% interval 2.37 to 5.99) over a baseline of 4.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 159.00 (95% interval 9.89 to 2557.45) over a baseline of 0%; need 1.5 with the lower end above 1.2
- FAIL **signal dates are public dates**: 518 of 518 dates are estimates and the file does not say how late the real public day can be (limit 10%)
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 120.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-02: before 16% (56 of 358), after 15% (23 of 153)

## Leakage
- Signals with any linked tender: 102. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (6.3%). Signals dated by an archive copy or an estimate: 518. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-02: before 16% (56 of 358), after 15% (23 of 153). Holds.

## Organisations
- 403 organisations in the signals, 397 found as buyers in the corpus (157 exact name, 0 by name inside name, 0 by key words, 240 by national id); 6 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-22: COMUNE DI EMPOLI, RISOLUZIONE CONTRATTUALE; legal end 2023-06-22; LAVORI; L02 21 EMPOLI - PROCEDURA NEGOZIATA DI CUI ALL'ART 63 D.LGS. 50/2016 AI SENSI DELL'ART.1 COMMA 2 LETT. B) L. 120/2020 PER L'APPALTO DEI LAVORI PER LA REALIZZAZI (88154725A0). [source](https://dettaglio-cig.anticorruzione.it/cig/88154725A0)  
  **Predicted** If a works contract of at least 150,000 EUR on a project code (CUP) is terminated early, expect a new competitive works CIG of the same buyer on the same CUP within 365 days of the legal date of the termination. Window closes 2024-06-21.  
  **Happened** 2023-10-20, 120 days later: COMUNE DI EMPOLI, REALIZZAZIONE DI UNA PARTE DELLA RETE PORTANTE CICLABILE IN ATTUAZIONE DEL BICIPLAN PRIMO STRALCIO - NUOVO PROGETTO DI COMPLETAMENTO. [anac:A017D33429](https://dettaglio-cig.anticorruzione.it/cig/A017D33429)
- **Saw** 2023-09-13: AMMINISTRAZIONE COMUNE BRIENZA, REVOCA DELL'AGGIUDICAZIONE DEFINITIVA; legal end 2023-09-13; LAVORI; LAVORI DI REALIZZAZIONE DI UN MUSEO ARCHEOLOGICO MEDIOEVALE PRESSO EX CONVENTO FRATI MINORI '- P.O. FESR BASILICATA 2014-2020 (9974905003). [source](https://dettaglio-cig.anticorruzione.it/cig/9974905003)  
  **Predicted** If a works contract of at least 150,000 EUR on a project code (CUP) is terminated early, expect a new competitive works CIG of the same buyer on the same CUP within 365 days of the legal date of the termination. Window closes 2024-09-12.  
  **Happened** 2023-09-25, 12 days later: AMMINISTRAZIONE COMUNE BRIENZA, LAVORI DI REALIZZAZIONE DI UN MUSEO ARCHEOLOGICO MEDIOEVALE PRESSO EX CONVENTO FRATI MINORI '- P.O. FESR BASILICATA 2014-2020. [anac:A013692B3D](https://dettaglio-cig.anticorruzione.it/cig/A013692B3D)
- **Saw** 2024-05-31: COMUNE DI ZOCCA, RISOLUZIONE CONTRATTUALE; legal end 2024-05-31; LAVORI; LAVORI DI RIQUALIFICAZIONE AREA SPORTIVA CAMPO DA CALCIO DEL CAPOLUOGO DI ZOCCA (95010545CA). [source](https://dettaglio-cig.anticorruzione.it/cig/95010545CA)  
  **Predicted** If a works contract of at least 150,000 EUR on a project code (CUP) is terminated early, expect a new competitive works CIG of the same buyer on the same CUP within 365 days of the legal date of the termination. Window closes 2025-05-31.  
  **Happened** 2025-02-27, 272 days later: COMUNE DI ZOCCA, LAVORI DI COMPLETAMENTO OPERE DI RIQUALIFICAZIONE DELL'AREA SPORTIVA E DEL CAMPO DA CALCIO - COMUNE DI ZOCCA. [anac:B5D54695A3](https://dettaglio-cig.anticorruzione.it/cig/B5D54695A3)
- **Saw** 2024-09-30: PROVINCIA DI LODI, RISOLUZIONE CONTRATTUALE; legal end 2024-09-30; LAVORI; PROCEDURA APERTA SOPRASOGLIA PER L'AFFIDAMENTO DELL'APPALTO INTEGRATO PER LA PROGETTAZIONE ESECUTIVA ED ESECUZIONE LAVORI DI ADEGUAMENTO SISMICO ED EFFICENTAMEN (A017801A9A). [source](https://dettaglio-cig.anticorruzione.it/cig/A017801A9A)  
  **Predicted** If a works contract of at least 150,000 EUR on a project code (CUP) is terminated early, expect a new competitive works CIG of the same buyer on the same CUP within 365 days of the legal date of the termination. Window closes 2025-09-30.  
  **Happened** 2024-11-29, 60 days later: PROVINCIA DI LODI, GARA EUROPEA A PROCEDURA APERTA PER L'ESECUZIONE DEI LAVORI DI ADEGUAMENTO SISMICO ED EFFICIENTAMENTO ENERGETICO PRESSO L'ISTITUTO TECNICO AGRARIO DI STATO A. TOSI DI CODOGNO – FINANZIATO DALL'UNIONE EUROPEA NEXT GENERATION EU (M4C1I3.3).. [anac:B47FA79341](https://dettaglio-cig.anticorruzione.it/cig/B47FA79341)
- **Saw** 2025-06-13: COMUNE DI MONTICHIARI, RISOLUZIONE CONTRATTUALE; legal end 2025-06-13; LAVORI; PROCEDURA APERTA PER L'APPALTO INTEGRATO DEL SERVIZIO DI PROGETTAZIONE ESECUTIVA ED ESECUZIONE DEI LAVORI DI RIQUALIFICAZIONE DEGLI ALLOGGI DI EDILIZIA RESIDENZ (971889912D). [source](https://dettaglio-cig.anticorruzione.it/cig/971889912D)  
  **Predicted** If a works contract of at least 150,000 EUR on a project code (CUP) is terminated early, expect a new competitive works CIG of the same buyer on the same CUP within 365 days of the legal date of the termination. Window closes 2026-06-13.  
  **Happened** 2025-12-03, 173 days later: COMUNE DI MONTICHIARI, LAVORI DI RIQUALIFICAZIONE DEGLI ALLOGGI DI EDILIZIA RESIDENZIALE PUBBLICA DI PROPRIETA' COMUNALE UBICATI IN VIA VENZAGA. [anac:B966DBE044](https://dettaglio-cig.anticorruzione.it/cig/B966DBE044)

Signals with no tender (false alarms): 2023-01-11 AZIENDA CASA EMILIA-ROMAGNA DELLA PROV.DI PIACENZA (904480378D); 2023-10-31 COMUNE DI CARTOSIO (98750984AA); 2024-08-13 DIREZIONE DEL GENIO MILITAREPER LA M.M. (8947872191).
Tenders with no signal (misses): [ted:670725-2026](https://ted.europa.eu/en/notice/-/detail/670725-2026) 2026-09-30; [ted:670900-2026](https://ted.europa.eu/en/notice/-/detail/670900-2026) 2026-09-30; [ted:670929-2026](https://ted.europa.eu/en/notice/-/detail/670929-2026) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-09-30; plus lab/corpus_extra/w4frt-it-anac-cig-cup-buyers.jsonl (38555 tenders). Thresholds: lab/bench.py, top of file.

# PROVEN: Italy: project-verification contract with a project code (CUP), then the works tender with the same CUP (advertised procedures)

**Idea.** When an Italian buyer registers a contract for the independent verification or validation of the design (verifica della progettazione) under a project code (CUP), the works for that project are tendered under the same code within two years.
**Rule.** If an Italian buyer registers a contract for the independent verification or validation of the design (verifica della progettazione) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ANAC open data: register of all Italian public purchases (CIG) with the CIG-to-CUP project-code table; from 2024 the same record is a dated notice on ANAC's legal-publicity site

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 5156 in the file, 3020 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 23%: 706 of 3020 (95% interval 22% to 25%) |
| Baseline 1: same organisations, random days away from the signal's own window | 72% (organisation level; after the signal: 75%; n=2980) |
| Baseline 2: matched organisations without the signal | 71% (825 control organisations) |
| Same organisations, same length of time just before the signal | 74% |
| Lift over random days | 1.05 (95% interval 1.02 to 1.09) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.06 (95% interval 1.03 to 1.10) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 44 of 2312 codes ever seen in a notice |
| Lead time (signal to tender) | median 145.5 days; middle half 65.2 to 300.8; 88% at least 30 days ahead (n=706) |
| Real tenders in scope | 47277; caught 1072 (2.3%); missed 46205 |
| Of those in Viran's dataset | 73 in scope, 4 caught |

## What to tune: 0.9 = the verification contract has an engineering CPV (71), 0.6 = any CPV
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 2769 | 23% (644) | 2.1% (1004 of 47277) | 1.06 |
| balanced | 0.6 | 3020 | 23% (706) | 2.3% (1072 of 47277) | 1.05 |
| wide | 0.6 | 3020 | 23% (706) | 2.3% (1072 of 47277) | 1.05 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3020 scoreable signals (need 30)
- PASS **hit rate**: 23%, 95% interval 22% to 25% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 1082 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.05 (95% interval 1.02 to 1.09) over a baseline of 72%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 2517 of 5156 dates are estimates; scored 35 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 145.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-10-13: before 25% (519 of 2115), after 21% (187 of 905)

## Leakage
- Signals with any linked tender: 1082. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 14 (2.0%). Signals dated by an archive copy or an estimate: 2517. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 2312; already in a notice on or before the signal date: 44; only ever in awards, direct awards or prior notices (no call): 1230.

## Out of time
- cut 2023-10-13: before 25% (519 of 2115), after 21% (187 of 905). Holds.

## Organisations
- 2288 organisations in the signals, 2262 found as buyers in the corpus (2249 exact name, 8 by name inside name, 5 by key words, 0 by national id); 26 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-05-19: COMUNE DI CALENDASCO, AFFIDAMENTO SERVIZIO DI VERIFICA DEL PROGETTO PRELIMINARE, DEFINITIVO ED ESECUTIVO AI SENSI DELL'ART. 26 DEL D.LGS 50/2016 DEI LAVORI DI 'EFFICIENTAMENTO ENERGETICO E MIGLIORAMENTO SISMICO DELLA SCUOLA PRIMARIA E SECONDA (H68I22000080005). [source](https://dettaglio-cig.anticorruzione.it/cig/9774575A74)  
  **Predicted** If an Italian buyer registers a contract for the independent verification or validation of the design (verifica della progettazione) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days. Window closes 2025-05-18.  
  **Happened** 2023-06-14, 26 days later: COMUNE DI CALENDASCO, PROCEDURA APERTA PER L'AFFIDAMENTO DEI LAVORI DI CUI AL PROGETTO 'INTERVENTI DI EFFICIENTAMENTO ENERGETICO E MESSA IN SICUREZZA NELL'AMBITO DELLA RIQUALIFICAZIONE DELLA SCUOLA G. GOZZANO DI CALENDASCO (PC). CUP: H68I22000080005', INTERVENTO FINANZIATO DALL'UNIONE EUROPEA NEXTGENERATION EU - PNRR - M. [anac:9876912D9D](https://dettaglio-cig.anticorruzione.it/cig/9876912D9D)
- **Saw** 2023-07-13: UNIVERSITA POLITECNICA DELLE MARCHE, SERVIZIO DI INGEGNERIA CONSISTENTE NELLA VERIFICA DELLA PROGETTAZIONE ESECUTIVA, AI SENSI DELL'ART. 26 DEL D. LGS. N. 50/2016, RELATIVA ALL'AGGIORNAMENTO DEL 'PROGETTO DI RISTRUTTURAZIONE E AMPLIAMENTO DELL'EX DEPOSITO D (I33H20000350005). [source](https://dettaglio-cig.anticorruzione.it/cig/9873440C6E)  
  **Predicted** If an Italian buyer registers a contract for the independent verification or validation of the design (verifica della progettazione) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days. Window closes 2025-07-12.  
  **Happened** 2024-05-08, 300 days later: ERDIS ENTE REGIONALE PER IL DIRITTO ALLO STUDIO, LAVORI DI RISTRUTTURAZIONE E AMPLIAMENTO DELL'EX DEPOSITO &QUOT;DERRATE ALIMENTARI&QUOT; DA ADIBIRE A RESIDENZA PER STUDENTI UNIVERSITARI NEL COMUNE DI ANCONA. [anac:B18997229D](https://dettaglio-cig.anticorruzione.it/cig/B18997229D)
- **Saw** 2023-11-10: AZIENDA USL FERRARA, INCARICO PROFESSIONALE DI VERIFICA DELLA PROGETTAZIONE ESECUTIVA DELL'INTERVENTO APC35 - CASA DELLA SALUTE 'CITTADELLA SAN ROCCO' RIQUALIFICAZIONE ANELLO EX OSPEDALE SANT'ANNA - ATTIVITÀ F/15/19 (E72C19000150001). [source](https://dettaglio-cig.anticorruzione.it/cig/A015D8E700)  
  **Predicted** If an Italian buyer registers a contract for the independent verification or validation of the design (verifica della progettazione) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days. Window closes 2025-11-09.  
  **Happened** 2025-04-04, 511 days later: AZIENDA USL FERRARA, CDC PER AUSL FERRARA - LAVORI DI RIQUALIFICAZIONE DELL'ANELLO EX OSPEDALE SANT'ANNA DI FERRARA - F/15/19 – INTERVENTO APC35 - CASA DELLA SALUTE CITTADELLA SAN ROCCO. [anac:B655B950E7](https://dettaglio-cig.anticorruzione.it/cig/B655B950E7)
- **Saw** 2024-08-01: COMUNE DI DASA , INCARICO DI SUPPORTO AL RESPONSABILE UNICO DEL PROCEDIMENTO (RUP) PER TUTTE LE FASI DELL'OPERA FINO ALLA CHIUSURA DEI LAVORI IVI COMPRESA LA VALIDAZIONE DEL PROGETTO. (J95B23000920001). [source](https://dettaglio-cig.anticorruzione.it/cig/B2AA1742A7)  
  **Predicted** If an Italian buyer registers a contract for the independent verification or validation of the design (verifica della progettazione) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days. Window closes 2026-08-01.  
  **Happened** 2024-12-24, 145 days later: COMUNE DI DASA , BANDO DI GARA MEDIANTE PROCEDURA APERTA ESPLETATA TRAMITE PIATTAFORMA TELEMATICA N. 115/2024 - OGGETTO: LAVORI DI REALIZZAZIONE DEL PARCO DEI SENSI MEDITERRANEI RIQUALIFICAZIONE DI UNAREA DEGRADATA - COMUNE DI DASA - CODICE CUP: J95B23000920001. [anac:B4F9BF9786](https://dettaglio-cig.anticorruzione.it/cig/B4F9BF9786)
- **Saw** 2024-09-24: COMUNE DI RAGUSA, VERIFICA DEL PROGETTO INTERVENTO PER LA VALORIZZAZIONE, LA TUTELA E LA FRUIZIONE SOSTENIBILE DEL SIC-ZSC FOCE DEL FIUME IRMINIO CUP F21B20001180006 (F21B20001180006). [source](https://dettaglio-cig.anticorruzione.it/cig/B323A8F982)  
  **Predicted** If an Italian buyer registers a contract for the independent verification or validation of the design (verifica della progettazione) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days. Window closes 2026-09-24.  
  **Happened** 2024-11-28, 65 days later: COMUNE DI RAGUSA, INTERVENTO PER LA VALORIZZAZIONE, LA TUTELA E LA FRUIZIONE SOSTENIBILE DEL SIC - ZSC.. [anac:B47A1B41FE](https://dettaglio-cig.anticorruzione.it/cig/B47A1B41FE)

Signals with no tender (false alarms): 2020-02-07 COMUNE DI ROCCASTRADA (H64I18000450006); 2022-10-28 COMUNE DI COSOLETO (G66B18000170002); 2023-09-12 COMUNE DI LAPPANO (D13C22000350007).
Tenders with no signal (misses): [ted:670725-2026](https://ted.europa.eu/en/notice/-/detail/670725-2026) 2026-09-30; [ted:670900-2026](https://ted.europa.eu/en/notice/-/detail/670900-2026) 2026-09-30; [ted:671045-2026](https://ted.europa.eu/en/notice/-/detail/671045-2026) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-01-01 to 2026-09-30; plus lab/corpus_extra/w4-precursors-it-anac-works.jsonl (240672 tenders). Thresholds: lab/bench.py, top of file.

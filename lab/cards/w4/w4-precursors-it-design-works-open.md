# PARTIAL: Italy: design contract with a project code (CUP), then the works tender with the same CUP (advertised procedures)

**Idea.** When an Italian buyer registers a design or engineering-design contract (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) under a project code (CUP), the works for that project are tendered under the same code within two years.
**Rule.** If an Italian buyer registers a design or engineering-design contract (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ANAC open data: register of all Italian public purchases (CIG) with the CIG-to-CUP project-code table; from 2024 the same record is a dated notice on ANAC's legal-publicity site

**Verdict: PARTIAL.** fails: hit rate (8.8%, 95% interval 8.5% to 9.0% (lower end must reach 10%))

| | |
|---|---|
| Signals | 114202 in the file, 57377 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.8%: 5021 of 57377 (95% interval 8.5% to 9.0%) |
| Baseline 1: same organisations, random days away from the signal's own window | 60% (organisation level; after the signal: 61%; n=36382) |
| Baseline 2: matched organisations without the signal | 62% (713 control organisations) |
| Same organisations, same length of time just before the signal | 63% |
| Lift over random days | 1.02 (95% interval 1.01 to 1.04) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.00 (95% interval 0.99 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 108 of 34636 codes ever seen in a notice |
| Lead time (signal to tender) | median 231.0 days; middle half 112.0 to 401.0; 94% at least 30 days ahead (n=5021) |
| Real tenders in scope | 89163; caught 6846 (7.7%); missed 82317 |
| Of those in Viran's dataset | 165 in scope, 11 caught |

## What to tune: how strict the design link is: 0.9 = design key word and an engineering CPV (71), 0.6 = design key word with any CPV, 0.3 = also any other engineering service (CPV 71) carrying the project code, except works supervision and testing
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 50839 | 9.2% (4668) | 7.2% (6395 of 89163) | 1.03 |
| balanced | 0.6 | 57377 | 8.8% (5021) | 7.7% (6846 of 89163) | 1.02 |
| wide | 0.3 | 72488 | 8.3% (6045) | 9.2% (8251 of 89163) | 1.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 57377 scoreable signals (need 30)
- FAIL **hit rate**: 8.8%, 95% interval 8.5% to 9.0% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 9287 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.02 (95% interval 1.01 to 1.04) over a baseline of 60%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 62117 of 114202 dates are estimates; scored 35 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 231.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-07-05: before 9.2% (3698 of 40206), after 7.7% (1323 of 17171)

## Leakage
- Signals with any linked tender: 9287. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 42 (0.8%). Signals dated by an archive copy or an estimate: 62117. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 34636; already in a notice on or before the signal date: 108; only ever in awards, direct awards or prior notices (no call): 25349.

## Out of time
- cut 2023-07-05: before 9.2% (3698 of 40206), after 7.7% (1323 of 17171). Holds.

## Organisations
- 11581 organisations in the signals, 10766 found as buyers in the corpus (10117 exact name, 426 by name inside name, 223 by key words, 0 by national id); 815 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-26: COMUNE DI ACQUASPARTA, SERVIZIO TECNICO PROGETTAZIONE DEFINITIVA-ESECUTIVA MESSA IN SICUREZZA STRADA COMUNALE CIMAFORMA-MACERINO (G97H20000040006). [source](https://dettaglio-cig.anticorruzione.it/cig/87202734ED)  
  **Predicted** If an Italian buyer registers a design or engineering-design contract (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days. Window closes 2023-05-26.  
  **Happened** 2022-12-06, 559 days later: COMUNE DI ACQUASPARTA, MESSA IN SICUREZZA DELLA STRADA COMUNALE CIMAFORCA-MACERINO. [anac:943489627C](https://dettaglio-cig.anticorruzione.it/cig/943489627C)
- **Saw** 2022-05-04: COMUNE DI SANREMO, INCARICO PROFESSIONALE PROGETTAZIONE ESECUTIVA VILLA MERCEDE - RESTAURO E RECUPERO EDIFICIO DISMESSO DI INTERESSE CULTURALE PER RIUTILIZZO A INIZIATIVE CULTURALI E DI ALTA FORMAZIONE PROFESSIONALE E RECUPERO DEL PARCO UR (G25F21000770001). [source](https://dettaglio-cig.anticorruzione.it/cig/9153484DF1)  
  **Predicted** If an Italian buyer registers a design or engineering-design contract (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days. Window closes 2024-05-03.  
  **Happened** 2023-06-09, 401 days later: COMUNE DI SANREMO, 'VILLA MERCEDE - RESTAURO E RECUPERO EDIFICIO DISMESSO DI INTERESSE CULTURALE PER RIUTILIZZO A INIZIATIVE CULTURALI E DI ALTA FORMAZIONE PROFESSIONALE, RECUPERO DEL PARCO URBANO ANNESSO. [anac:9862932CF4](https://dettaglio-cig.anticorruzione.it/cig/9862932CF4)
- **Saw** 2022-09-07: COMUNE DI ROTONDELLA, ART. 1 COMMA 139 LEGGE 30/12/2018 N. 145 - DECRETO 08 NOVEMBRE 2021 - CONTRIBUTO SPESA PROGETTAZIONE PER L'INTERVENTO: CERVARO - MADONNA DEL CARMINE. CONSOLIDAMENTO PER OPERE DI COLLEGAMENTO - 1^ STRALCIO - INCARICO DI P (D17H20001130005). [source](https://dettaglio-cig.anticorruzione.it/cig/9342510325)  
  **Predicted** If an Italian buyer registers a design or engineering-design contract (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days. Window closes 2024-09-06.  
  **Happened** 2022-12-28, 112 days later: COMUNE DI ROTONDELLA, OPERE DI CONSOLIDAMENTO CENTRO STORICO PER COLLEGAMENTO CERVARO/MADONNA DEL CARMINE*VIA JONIO*OPERE DI CONSOLIDAMENTO STRADA COLLEGAMENTO VIA JONIO/CERVARO/MADONNA DEL CARMINE - I STRALCIO. [anac:95583063A3](https://dettaglio-cig.anticorruzione.it/cig/95583063A3)
- **Saw** 2022-12-07: COMUNE DI FALCIANO DEL MASSICO, MESSA IN SICUREZZA DEL CENTRO UBANO MEDIANTE ELIMINAZIONE E RIDUZIONE DI CEDIMENTI E FENOMENI DI DISSESTO IN ATTO. PROGETTAZIONE DEFINITIVA, ESECUTIVA, CSP, DIREZIONE LAVORI, CONTABILITA' E CSE (I97H22000080001). [source](https://dettaglio-cig.anticorruzione.it/cig/9471483308)  
  **Predicted** If an Italian buyer registers a design or engineering-design contract (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days. Window closes 2024-12-06.  
  **Happened** 2023-07-26, 231 days later: COMUNE DI FALCIANO DEL MASSICO, MESSA IN SICUREZZA DEL CENTRO UBANO MEDIANTE ELIMINAZIONE E RIDUZIONE DI CEDIMENTI E FENOMENI DI DISSESTO IN ATTO. ESECUZIONE LAVORI. [anac:9878945B4D](https://dettaglio-cig.anticorruzione.it/cig/9878945B4D)
- **Saw** 2023-02-13: COMUNE DI SETTIMO TORINESE, PROGETTAZIONE ESECUTIVA, COORDINAMENTO DELLA SICUREZZA IN FASE DI PROGETTAZIONE E ATTIVITA' PRELIMINARI COMPLEMENTARI DEI LAVORI DI 'COMPLETAMENTO DEL PARCO 'TANGENZIALE VERDE' - PARCO INTERCOMUNALE DI CONNESSIONE TRA PA (B31B21003780001). [source](https://dettaglio-cig.anticorruzione.it/cig/9555452072)  
  **Predicted** If an Italian buyer registers a design or engineering-design contract (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days. Window closes 2025-02-12.  
  **Happened** 2023-04-03, 49 days later: COMUNE DI SETTIMO TORINESE, LAVORI DI COMPLETAMENTO DEL PARCO 'TANGENZIALE VERDE' - PARCO INTERCOMUNALE DI CONNESSIONE TRA PARCHI URBANI E REGIONALI IN SETTIMO T.SE - PNRR - MISSIONE 2 - COMPONENTE 2 - INVESTIMENTO 2.1. [anac:9737775A22](https://dettaglio-cig.anticorruzione.it/cig/9737775A22)

Signals with no tender (false alarms): 2020-02-06 COMUNE DI BITONTO (D56E18000130001); 2022-04-12 COMUNE DI MESSINA (F41G08000000008); 2023-05-19 COMUNE DI CORIGLIANO-ROSSANO (G35I23000010004).
Tenders with no signal (misses): [ted:670725-2026](https://ted.europa.eu/en/notice/-/detail/670725-2026) 2026-09-30; [ted:670738-2026](https://ted.europa.eu/en/notice/-/detail/670738-2026) 2026-09-30; [ted:670775-2026](https://ted.europa.eu/en/notice/-/detail/670775-2026) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-01-01 to 2026-09-30; plus lab/corpus_extra/w4-precursors-it-anac-works.jsonl (240672 tenders). Thresholds: lab/bench.py, top of file.

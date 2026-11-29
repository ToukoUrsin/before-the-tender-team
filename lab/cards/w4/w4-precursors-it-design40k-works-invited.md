# PROVEN: Italy: design contract of EUR 40,000 or more with a project code (CUP), then the works tender with the same CUP (advertised or by invitation)

**Idea.** When an Italian buyer registers a design or engineering-design contract worth EUR 40,000 or more (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) under a project code (CUP), the works for that project are tendered under the same code within two years.
**Rule.** If an Italian buyer registers a design or engineering-design contract worth EUR 40,000 or more (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ANAC open data: register of all Italian public purchases (CIG) with the CIG-to-CUP project-code table; from 2024 the same record is a dated notice on ANAC's legal-publicity site

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 58762 in the file, 31575 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 39%: 12220 of 31575 (95% interval 38% to 39%) |
| Baseline 1: same organisations, random days away from the signal's own window | 92% (organisation level; after the signal: 96%; n=19565) |
| Baseline 2: matched organisations without the signal | 84% (850 control organisations) |
| Same organisations, same length of time just before the signal | 94% |
| Lift over random days | 1.04 (95% interval 1.04 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.14 (95% interval 1.13 to 1.15) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 46 of 23312 codes ever seen in a notice |
| Lead time (signal to tender) | median 232.0 days; middle half 116.0 to 395.0; 95% at least 30 days ahead (n=12220) |
| Real tenders in scope | 250020; caught 16702 (6.7%); missed 233318 |
| Of those in Viran's dataset | 148 in scope, 7 caught |

## What to tune: size of the design contract: 0.9 = EUR 40,000 or more and an engineering CPV (71), 0.6 = EUR 40,000 or more, 0.3 = EUR 20,000 or more
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 29021 | 40% (11561) | 6.3% (15844 of 250020) | 1.04 |
| balanced | 0.6 | 31575 | 39% (12220) | 6.7% (16702 of 250020) | 1.04 |
| wide | 0.3 | 41029 | 38% (15635) | 9.1% (22703 of 250020) | 1.05 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 31575 scoreable signals (need 30)
- PASS **hit rate**: 39%, 95% interval 38% to 39% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 23122 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.04 (95% interval 1.04 to 1.05) over a baseline of 92%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 36727 of 58762 dates are estimates; scored 35 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 232.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-04-06: before 37% (8144 of 22109), after 43% (4076 of 9466)

## Leakage
- Signals with any linked tender: 23122. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 89 (0.7%). Signals dated by an archive copy or an estimate: 36727. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 23312; already in a notice on or before the signal date: 46; only ever in awards, direct awards or prior notices (no call): 190.

## Out of time
- cut 2023-04-06: before 37% (8144 of 22109), after 43% (4076 of 9466). Holds.

## Organisations
- 9398 organisations in the signals, 9045 found as buyers in the corpus (8859 exact name, 96 by name inside name, 90 by key words, 0 by national id); 353 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2020-06-08: AMMINISTRAZIONE PROVINCIALE DI FERRARA, INCARICO DI PROGETTAZIONE DEFINITIVA/ESECUTIVA, DIREZIONE LAVORI, COORDINAMENTO PER LA SICUREZZA IN FASE DI PROGETTAZIONE ED ESECUZIONE RELATIVAMENTE AI LAVORI DI ADEGUAMENTO SISMICO DELL'ISTITUTO TECNICO ERCOLE I D'ESTE (J73H19000770001). [source](https://dettaglio-cig.anticorruzione.it/cig/8257924E73)  
  **Predicted** If an Italian buyer registers a design or engineering-design contract worth EUR 40,000 or more (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days. Window closes 2022-06-08.  
  **Happened** 2021-07-08, 395 days later: AMMINISTRAZIONE PROVINCIALE DI FERRARA, LAVORI DI ADEGUAMENTO SISMICO DELL'ISTITUTO PROFESSIONALE IPSIA ERCOLE I D'ESTE UBICATO IN VIA CANAPA N.75, FERRARA. CUP J73H19000770001. [anac:8821087F42](https://dettaglio-cig.anticorruzione.it/cig/8821087F42)
- **Saw** 2021-07-28: COMUNE DI FELITTO, ADEGUAMENTO DEL PROGETTO DEFINITIVO ALLE PRESCRIZIONI DEGLI ENTI SOVRAORDINATI, REDAZIONE DEL PROGETTO ESECUTIVO, GEOLOGIA , ARCHEOLOGIA, DIREZIONE LAVORI, CONTABILITÀ, COORDINAMENTO SICUREZZA E REDAZIONE DEL C.R.E FINAL (I34H20000950001). [source](https://dettaglio-cig.anticorruzione.it/cig/8788706D9D)  
  **Predicted** If an Italian buyer registers a design or engineering-design contract worth EUR 40,000 or more (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days. Window closes 2023-07-28.  
  **Happened** 2021-09-17, 51 days later: COMUNE DI FELITTO, MESSA IN SICUREZZA DEL TERRITORIO A RISCHIO IDROGEOLOGICO DELL'AREA REMOLINO CON RIPRISTINO INFRASTRUTTURE DANNEGGIATE E AUMENTO DEL LIVELLO DI RESILIENZA DAL RISCHIO IDRAULICO E FRANE. [anac:8909802933](https://dettaglio-cig.anticorruzione.it/cig/8909802933)
- **Saw** 2022-07-15: COMUNE DI MONTECATINI TERME, LAVORI DI RESTAURO E RISANAMENTO CONSERVATIVO CON ALLESTIMENTO MUSEOGRAFICO DELLA PALAZZINA REGIA PER LA TRASFORMAZIONE IN MUSEO. SERVIZI DI INGEGNERIA PER PROGETTAZIONE DEFINITIVA/ESECUTIVA E COORDINATORE PER LA PROGETT (B26G17000130005). [source](https://dettaglio-cig.anticorruzione.it/cig/9264958535)  
  **Predicted** If an Italian buyer registers a design or engineering-design contract worth EUR 40,000 or more (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days. Window closes 2024-07-14.  
  **Happened** 2022-11-08, 116 days later: AMMINISTRAZIONE PROVINCIALE DI LUCCA, APPALTO DEI LAVORI DI RESTAURO E RISANAMENTO CONSERVATIVO CON ALLESTIMENTO MUSEOGRAFICO DELLA PALAZZINA REGIA PER LA TRASFORMAZIONE IN MUSEO - 1^ LOTTO FUNZIONALE. [anac:9455560EF1](https://dettaglio-cig.anticorruzione.it/cig/9455560EF1)
- **Saw** 2023-05-03: COMUNE DI VALLEFOGLIA, D'INCARICO PER LA REDAZIONE DELLA PARTE ARCHITETTONICA RELATIVA AL PROGETTO DI FATTIBILITA' TECNICO ECONOMICA, ALLA PROGETTAZIONE DEFINITIVA, ALLA PROGETTAZIONE ESECUTIVA, DELLA DIREZIONE LAVORI, MISURA E CONTABILITA' E  (B37B22000140001). [source](https://dettaglio-cig.anticorruzione.it/cig/9741271F1E)  
  **Predicted** If an Italian buyer registers a design or engineering-design contract worth EUR 40,000 or more (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days. Window closes 2025-05-02.  
  **Happened** 2023-12-21, 232 days later: COMUNE DI VALLEFOGLIA, LAVORI CENTRO PER SERVIZI CULTURALI IN LOCALITA' CASTELLO NEL COMUNE DI LUNANO - INTERVENTO DI RIGENERAZIONE URBANA PER COMUNE DI VALLEFOGLIA (PU). [anac:A03AD5E80E](https://dettaglio-cig.anticorruzione.it/cig/A03AD5E80E)
- **Saw** 2023-10-04: COMUNE DI VIGGIU, SERVIZIO PROGETTAZIONE DEFINITIVA - ESECUTIVA - COORDINAMENTO SICUREZZA E DIREZIONE LAVORI OPERE DI RISTRUTTURAZIONE PALAZZO MUNICIPALE (F98G20003770004). [source](https://dettaglio-cig.anticorruzione.it/cig/A006FDE1A6)  
  **Predicted** If an Italian buyer registers a design or engineering-design contract worth EUR 40,000 or more (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days. Window closes 2025-10-03.  
  **Happened** 2025-04-17, 561 days later: COMUNE DI VIGGIU, RISTRUTTURAZIONE DEL PALAZZO MUNICIPALE. [anac:B68FDCE5C4](https://dettaglio-cig.anticorruzione.it/cig/B68FDCE5C4)

Signals with no tender (false alarms): 2020-02-08 COMUNE DI GAGLIANO ATERNO (I63I19000000001); 2021-09-10 ANAS SPA (F87H20004340001); 2023-03-06 ASMEL CONSORTILE SOC. CONS. A R.L. (H66C22000020001).
Tenders with no signal (misses): [ted:670725-2026](https://ted.europa.eu/en/notice/-/detail/670725-2026) 2026-09-30; [ted:670738-2026](https://ted.europa.eu/en/notice/-/detail/670738-2026) 2026-09-30; [ted:670775-2026](https://ted.europa.eu/en/notice/-/detail/670775-2026) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-01-01 to 2026-09-30; plus lab/corpus_extra/w4-precursors-it-anac-works.jsonl (240672 tenders). Thresholds: lab/bench.py, top of file.

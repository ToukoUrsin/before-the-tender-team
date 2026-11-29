# PROVEN: Italy: design contract of EUR 40,000 or more with a project code (CUP), then the works tender with the same CUP (advertised procedures)

**Idea.** When an Italian buyer registers a design or engineering-design contract worth EUR 40,000 or more (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) under a project code (CUP), the works for that project are tendered under the same code within two years.
**Rule.** If an Italian buyer registers a design or engineering-design contract worth EUR 40,000 or more (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ANAC open data: register of all Italian public purchases (CIG) with the CIG-to-CUP project-code table; from 2024 the same record is a dated notice on ANAC's legal-publicity site

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 58762 in the file, 31575 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 3719 of 31575 (95% interval 11% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 69% (organisation level; after the signal: 71%; n=19603) |
| Baseline 2: matched organisations without the signal | 67% (731 control organisations) |
| Same organisations, same length of time just before the signal | 72% |
| Lift over random days | 1.03 (95% interval 1.02 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.08 (95% interval 1.06 to 1.09) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 46 of 23312 codes ever seen in a notice |
| Lead time (signal to tender) | median 246.0 days; middle half 126.0 to 413.0; 95% at least 30 days ahead (n=3719) |
| Real tenders in scope | 85025; caught 4688 (5.5%); missed 80337 |
| Of those in Viran's dataset | 148 in scope, 7 caught |

## What to tune: size of the design contract: 0.9 = EUR 40,000 or more and an engineering CPV (71), 0.6 = EUR 40,000 or more, 0.3 = EUR 20,000 or more
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 29021 | 12% (3520) | 5.2% (4450 of 85025) | 1.04 |
| balanced | 0.6 | 31575 | 12% (3719) | 5.5% (4688 of 85025) | 1.03 |
| wide | 0.3 | 41029 | 11% (4506) | 6.9% (5897 of 85025) | 1.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 31575 scoreable signals (need 30)
- PASS **hit rate**: 12%, 95% interval 11% to 12% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 6752 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.03 (95% interval 1.02 to 1.05) over a baseline of 69%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 36727 of 58762 dates are estimates; scored 35 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 246.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-04-06: before 12% (2575 of 22109), after 12% (1144 of 9466)

## Leakage
- Signals with any linked tender: 6752. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 21 (0.6%). Signals dated by an archive copy or an estimate: 36727. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 23312; already in a notice on or before the signal date: 46; only ever in awards, direct awards or prior notices (no call): 16560.

## Out of time
- cut 2023-04-06: before 12% (2575 of 22109), after 12% (1144 of 9466). Holds.

## Organisations
- 9398 organisations in the signals, 9045 found as buyers in the corpus (8859 exact name, 96 by name inside name, 90 by key words, 0 by national id); 353 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-14: COMUNE DI CREMONA, PROGETTAZIONE DEFINITIVA ED ESECUTIVA, REDAZIONE PIANO DI SICUREZZA IN FASE DI PROGETTAZIONE E VALIDAZIONE DEL PROGETTO DEI LAVORI DI MESSA IN SICUREZZA DELL'IMPALCATO DEL CAVO CERCA SU VIA DELL'ANNONA. (D17H20000000004). [source](https://dettaglio-cig.anticorruzione.it/cig/8745918FD6)  
  **Predicted** If an Italian buyer registers a design or engineering-design contract worth EUR 40,000 or more (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days. Window closes 2023-06-14.  
  **Happened** 2022-08-01, 413 days later: A.E.M. CREMONA SPA A SOCIO UNICO, LAVORI DI MESSA IN SICUREZZA DELL'IMPALCATO DEL CAVO CERCA IN VIA DELL'ANNONA. [anac:93440856DF](https://dettaglio-cig.anticorruzione.it/cig/93440856DF)
- **Saw** 2022-07-20: COMUNE DI SAN CIPRIANO D AVERSA, PROCEDURA NEGOZIATA SENZA PREVIA PUBBLICAZIOEN DEL BANDO DI GARA PER INCARICO PROFESSIONALE DI PROGETTAZIONE ESECUTIVA, DIREZIONE LAVORI E COORDINAMENTO DELLA SICUREZZA IN FASE DI PROGETTAZIONE ED ESECUZIONE PER I LAVORI (J94H20000800001). [source](https://dettaglio-cig.anticorruzione.it/cig/9264757F53)  
  **Predicted** If an Italian buyer registers a design or engineering-design contract worth EUR 40,000 or more (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days. Window closes 2024-07-19.  
  **Happened** 2022-11-23, 126 days later: COMUNE DI SAN CIPRIANO D AVERSA, PNRR: PROCEDURA APERTA AI SENSI DELL'ART.60 D.LGS.50/2016 PER L'AFFIDAMENTO DEI 'LAVORI DI MESSA IN SICUREZZA DELLA ZONA OVEST DEL TERRITORIO COMUNALE MEDIANTE LA REALIZZAZIONE DI OPERE DI MITIGAZIONE DEL RISCHIO IDROGEOLOGICO E IDRAULICO DEL COMUNE DI SAN CIPRIANO D'AVERSA (CE) '. [anac:950076032D](https://dettaglio-cig.anticorruzione.it/cig/950076032D)
- **Saw** 2022-09-08: COMUNE DI SANT'ELPIDIO A MARE, PROGETTO DI RIGENERAZIONE URBANA DEL COMPARTO CENTRO STORICO SANT'ELPIDIO A MARE SVILUPPO DEI SERVIZI CULTURALI RISTRUTTURAZIONE EDILIZIA 'PALAZZO CIVICA PINACOTECA'. PROGETTAZIONE E COORDINAMENTO DELLA SICUREZZA IN FASE (J13D21001510001). [source](https://dettaglio-cig.anticorruzione.it/cig/9354501A6C)  
  **Predicted** If an Italian buyer registers a design or engineering-design contract worth EUR 40,000 or more (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days. Window closes 2024-09-07.  
  **Happened** 2023-05-12, 246 days later: COMUNE DI SANT'ELPIDIO A MARE, PROCEDURA TELEMATICA APERTA PER L'AFFIDAMENTO DEI LAVORI DI RISTRUTTURAZIONE EDILIZIA DEL PALAZZO 'CIVICA PINACOTECA' SITO IN CORSO BACCIO NEL COMUNE DI SANT'ELPIDIO A MARE (FM). [anac:9809418BCE](https://dettaglio-cig.anticorruzione.it/cig/9809418BCE)
- **Saw** 2023-12-04: COMUNE DI TRECASE, INCARICO PROFESSIONALE PER L'ESECUZIONE DEI SERVIZI TECNICI DI ARCHITETTURA ED INGEGNERIA PER LA PROGETTAZIONE ESECUTIVA, LA DIREZIONE DEI LAVORI E IL COORDINAMENTO PER LA SICUREZZA IN FASE DI PROGETTAZIONE ED ESECUZIONE (E23C22000210001). [source](https://dettaglio-cig.anticorruzione.it/cig/A0206BF605)  
  **Predicted** If an Italian buyer registers a design or engineering-design contract worth EUR 40,000 or more (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days. Window closes 2025-12-03.  
  **Happened** 2024-01-24, 51 days later: COMUNE DI TRECASE, GARA A PROCEDURA TELEMATICA APERTA PER L'APPALTO DI MIGLIORAMENTO DELLA QUALITÀ DEL DECORO URBANO E DEL TESSUTO SOCIALE E AMBIENTALE – INTERVENTO DI RISTRUTTURAZIONE EDILIZIA DELLA CASA COMUNALE: RIQUALIFICAZIONE ENERGETICA ED ADEGUAMENTO STRUTTURALE. COMUNE DI BOSCOTRECASE.. [anac:B010E260A3](https://dettaglio-cig.anticorruzione.it/cig/B010E260A3)
- **Saw** 2024-03-21: COMUNE DI ROSETO CAPO SPULICO, INCARICO DELLA PROGETTAZIONE ESECUTIVA E DEL COORDINATORE DELLA SICUREZZA IN FASE DI PROGETTAZIONE (H77B21000000001). [source](https://dettaglio-cig.anticorruzione.it/cig/B0EC0C2F7E)  
  **Predicted** If an Italian buyer registers a design or engineering-design contract worth EUR 40,000 or more (key words progettazione, progetto definitivo/esecutivo, PFTE, studio di fattibilita ...; works supervision alone does not count) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, published by an open, restricted or other advertised procedure, within 730 days. Window closes 2026-03-21.  
  **Happened** 2025-10-09, 567 days later: COMUNE DI ROSETO CAPO SPULICO, COMUNE DI ROSETO CAPO SPULICO - INTERVENTO DI RIQUALIFICAZIONE DELLE AREE RURALI – IL CIRCUITO DELLA BELLEZZA – RECUPERO DELLE EX SCUOLE DI CAMPAGNA - CONTRATTO ISTITUZIONALE DI SVILUPPO (CIS) CALABRIA - SVELARE BELLEZZA (DELIBERA CIPESS DEL 2/8/2022 N. 30) - CUP: H77B21000000001. [anac:B88D24485F](https://dettaglio-cig.anticorruzione.it/cig/B88D24485F)

Signals with no tender (false alarms): 2020-02-08 COMUNE DI GAGLIANO ATERNO (I63I19000000001); 2022-01-06 COMUNE DI CERISANO (J94E20000570001); 2023-03-10 COMUNE DI LAGO (J76F22000090006).
Tenders with no signal (misses): [ted:670725-2026](https://ted.europa.eu/en/notice/-/detail/670725-2026) 2026-09-30; [ted:670738-2026](https://ted.europa.eu/en/notice/-/detail/670738-2026) 2026-09-30; [ted:670775-2026](https://ted.europa.eu/en/notice/-/detail/670775-2026) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-01-01 to 2026-09-30; plus lab/corpus_extra/w4-precursors-it-anac-works.jsonl (240672 tenders). Thresholds: lab/bench.py, top of file.

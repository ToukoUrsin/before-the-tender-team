# PROVEN: Italy: project-verification contract with a project code (CUP), then the works tender with the same CUP (advertised or by invitation)

**Idea.** When an Italian buyer registers a contract for the independent verification or validation of the design (verifica della progettazione) under a project code (CUP), the works for that project are tendered under the same code within two years.
**Rule.** If an Italian buyer registers a contract for the independent verification or validation of the design (verifica della progettazione) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ANAC open data: register of all Italian public purchases (CIG) with the CIG-to-CUP project-code table; from 2024 the same record is a dated notice on ANAC's legal-publicity site

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 5156 in the file, 3020 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 47%: 1431 of 3020 (95% interval 46% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 92% (organisation level; after the signal: 95%; n=2974) |
| Baseline 2: matched organisations without the signal | 86% (1116 control organisations) |
| Same organisations, same length of time just before the signal | 94% |
| Lift over random days | 1.04 (95% interval 1.02 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.10 (95% interval 1.08 to 1.12) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 44 of 2312 codes ever seen in a notice |
| Lead time (signal to tender) | median 126.0 days; middle half 51.0 to 249.0; 85% at least 30 days ahead (n=1431) |
| Real tenders in scope | 126321; caught 2359 (1.9%); missed 123962 |
| Of those in Viran's dataset | 73 in scope, 4 caught |

## What to tune: 0.9 = the verification contract has an engineering CPV (71), 0.6 = any CPV
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 2769 | 47% (1301) | 1.8% (2208 of 126321) | 1.04 |
| balanced | 0.6 | 3020 | 47% (1431) | 1.9% (2359 of 126321) | 1.04 |
| wide | 0.6 | 3020 | 47% (1431) | 1.9% (2359 of 126321) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3020 scoreable signals (need 30)
- PASS **hit rate**: 47%, 95% interval 46% to 49% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 2272 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.04 (95% interval 1.02 to 1.05) over a baseline of 92%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 2517 of 5156 dates are estimates; scored 35 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 126.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-10-13: before 48% (1010 of 2115), after 47% (421 of 905)

## Leakage
- Signals with any linked tender: 2272. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 40 (2.8%). Signals dated by an archive copy or an estimate: 2517. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 2312; already in a notice on or before the signal date: 44; only ever in awards, direct awards or prior notices (no call): 40.

## Out of time
- cut 2023-10-13: before 48% (1010 of 2115), after 47% (421 of 905). Holds.

## Organisations
- 2288 organisations in the signals, 2262 found as buyers in the corpus (2249 exact name, 8 by name inside name, 5 by key words, 0 by national id); 26 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-11-07: COMUNE DI CERTALDO, S06 22 CERTALDO - PROCEDURA DI GARA NEGOZIATA AI SENSI DELL'ART. 1 C. 2 LETT.B) DEL D.L. 76/2020 COME DA ULTIMO MODIFICATO DALLA LEGGE N 108/2021 'AFFIDAMENTO DEL SERVIZIO DI VERIFICA PREVENTIVA DELLA PROGETTAZIONE DEFIN (J58I21000070005). [source](https://dettaglio-cig.anticorruzione.it/cig/9419672F3A)  
  **Predicted** If an Italian buyer registers a contract for the independent verification or validation of the design (verifica della progettazione) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days. Window closes 2024-11-06.  
  **Happened** 2022-12-28, 51 days later: COMUNE DI CERTALDO, L02 CERTALDO -PIANO NAZIONALE DI RIPRESA E RESILIENZA (PNRR) - M5C2 - INVESTIMENTO 2.1 - RIGENERAZIONE URBANA - INTERVENTO DI RIQUALIFICAZIONE AREA PISCINA - LOTTO 1 - INTERVENTO DI RISTRUTTURAZIONE EDILIZIA MEDIANTE DEMOLIZIONE E RICOSTRUZIONE DEL UN NUOVO IMPIANTO NATATORIO COMUNALE DENOMINATO 'PI. [anac:95507990AB](https://dettaglio-cig.anticorruzione.it/cig/95507990AB)
- **Saw** 2023-01-20: COMUNE DI ZUGLIANO, NEXT GENERATION EU - PIANO NAZIONALE DI RIPRESA E RESILIENZA (PNRR) MISSIONE 4 COMPONENTE 1 INVESTIMENTO 1.1 'PIANO PER ASILI NIDO E SCUOLE DELL'INFANZIA E SERVIZI DI EDUCAZIONE E CURA PER LA PRIMA INFANZIA'. AFFIDAMENTO (H97G22000010006). [source](https://dettaglio-cig.anticorruzione.it/cig/9551083B05)  
  **Predicted** If an Italian buyer registers a contract for the independent verification or validation of the design (verifica della progettazione) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days. Window closes 2025-01-19.  
  **Happened** 2023-05-26, 126 days later: COMUNE DI ZUGLIANO, COMUNE DI ZUGLIANO - LAVORI DI RICONVERSIONE EX EDIFICIO SCOLASTICO DA DESTINARE AD ASILO NIDO. [anac:9848019A5C](https://dettaglio-cig.anticorruzione.it/cig/9848019A5C)
- **Saw** 2023-06-09: COMUNE DI PIACENZA, AFFIDAMENTO SERVIZIO VERIFICA PROGETTAZIONE DEFINITIVA ESECUTIVA DELL'INTERVENTO RIGENERAZIONE E RIFUNZIONALIZZAZIONE COMPARTO SUD EX LABORATORIO PONTIERI (E34E21000280005). [source](https://dettaglio-cig.anticorruzione.it/cig/97884368EA)  
  **Predicted** If an Italian buyer registers a contract for the independent verification or validation of the design (verifica della progettazione) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days. Window closes 2025-06-08.  
  **Happened** 2023-06-28, 19 days later: COMUNE DI PIACENZA, LAVORI PER RIQUALIFICAZIONE E RIFUNZIONALIZZAZIONE DEGLI EDIFICI DELLA ZONA SUD EX LABORATORIO PONTIERI. [anac:99168267B2](https://dettaglio-cig.anticorruzione.it/cig/99168267B2)
- **Saw** 2023-09-15: UNIONE DELLE TERRE D ARGINE, PROCEDURA APERTA AI SENSI DELL'ART.71 DEL D.LGS.36/2023 PER L'AFFIDAMENTO DEL SERVIZIO DI VERIFICA DELLA PROGETTAZIONE DEFINITIVA ED ESECUTIVA AFFERENTE IL PROGETTO N. 70/21 'RIQUALIFICAZIONE E RIFUNZIONALIZZAZIONE DEL C (C93D21001420001). [source](https://dettaglio-cig.anticorruzione.it/cig/A003AD096B)  
  **Predicted** If an Italian buyer registers a contract for the independent verification or validation of the design (verifica della progettazione) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days. Window closes 2025-09-14.  
  **Happened** 2024-05-21, 249 days later: COMUNE DI CARPI, PROCEDURA APERTA DI RILEVANZA EUROPEA AI SENSI DEGLI ARTT. 71 E 108 DEL D.LGS. N. 36/2023 PER L'AFFIDAMENTO DEI LAVORI DI RIQUALIFICAZIONE E RIFUNZIONALIZZAZIONE DEL COMPLESSO IMMOBILIARE CORTE DI FOSSOLI CUP: C93D21001400007 - STRALCIO I (FINANZIATO SISMA 2012) CUP: C93D21001410001 - STRALCIO II E . [anac:B1B6C86690](https://dettaglio-cig.anticorruzione.it/cig/B1B6C86690)
- **Saw** 2024-08-22: SOPRINTENDENZA ARCHEOLOGIA, BELLE ARTI E PAESAGGIO AREA MET. VENEZIA E PROV.BL-PD-TV, PORTOGRUARO (VE) - VERIFICA DELLA PROGETTAZIONE - RESTAURO, CONSOLIDAMENTO, RIDUZIONE DEL RISCHIO SISMICO E CONSOLIDAMENTO DELLE FONDAZIONI DEL CAMPANILE DEL DUOMO DI SANT'ANDREA APOSTOLO (F33G18000370001). [source](https://dettaglio-cig.anticorruzione.it/cig/B2D04E132B)  
  **Predicted** If an Italian buyer registers a contract for the independent verification or validation of the design (verifica della progettazione) carrying a project code (CUP), and no works purchase and no tender call with that CUP is public yet, expect a works tender quoting the same CUP, by any competitive procedure, advertised or by invitation (direct awards do not count), within 730 days. Window closes 2026-08-22.  
  **Happened** 2025-11-03, 438 days later: SOPRINTENDENZA ARCHEOLOGIA, BELLE ARTI E PAESAGGIO AREA MET. VENEZIA E PROV.BL-PD-TV, PER CONTO DELLA SOPRINTENDENZA DI VENEZIA AFFIDAMENTO TRAMITE PROCEDURA NEGOZIATA SENZA PREVIA PUBBLICAZIONE DI UN BANDO AI SENSI DELL'ART. 50, COMMA 1 LETT. D) DEL D. LGS 36/2023 E S.M.I., DEI LAVORI DENOMINATI RESTAURO, CONSOLIDAMENTO, RIDUZIONE DEL RISCHIO SISMICO E CONSOLIDAMENTO DELEL FONDAZION. [anac:B8ECA72063](https://dettaglio-cig.anticorruzione.it/cig/B8ECA72063)

Signals with no tender (false alarms): 2020-02-07 COMUNE DI ROCCASTRADA (H64I18000450006); 2022-09-06 AZIENDA USL DI BOLOGNA (E49J22000600006); 2023-09-05 COMUNE DI SAN POLO D ENZA (G41B22000640001).
Tenders with no signal (misses): [ted:670725-2026](https://ted.europa.eu/en/notice/-/detail/670725-2026) 2026-09-30; [ted:670900-2026](https://ted.europa.eu/en/notice/-/detail/670900-2026) 2026-09-30; [ted:671045-2026](https://ted.europa.eu/en/notice/-/detail/671045-2026) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-01-01 to 2026-09-30; plus lab/corpus_extra/w4-precursors-it-anac-works.jsonl (240672 tenders). Thresholds: lab/bench.py, top of file.

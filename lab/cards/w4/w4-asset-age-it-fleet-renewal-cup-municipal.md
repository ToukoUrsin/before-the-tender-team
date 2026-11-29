# PARTIAL: Italy: project code held by a municipality, province or metropolitan city to buy buses, trains, fire vehicles or ambulances -> vehicle tender lot under a non-direct procedure quoting the code

**Idea.** A project code (CUP) registered as "purchase of goods" for buses, trains, fire vehicles or ambulances is a dated public promise to buy vehicles: the body has the money line and must quote the code in every lot it buys under it. Most of the 2021-2022 codes are fleet-renewal lines of the recovery plan (M2C2 4.4.1 buses, 4.4.2 regional trains, 4.4.3 fire vehicles) and of the national sustainable-mobility plan. This file keeps only codes held by a municipality, province or metropolitan city: these bodies register the code when the grant is assigned, before they buy; transport companies and ministries often register it after the contract.
**Rule.** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: PARTIAL.** fails: hit rate (14%, 95% interval 9.5% to 19% (lower end must reach 10%)); fails: the code is not in tenders before the signal (40 of 72 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.17 (95% interval 1.78 to 2.64) over a baseline of 38%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (44% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 190 in the file, 190 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 26 of 190 (95% interval 9.5% to 19%) |
| Baseline 1: same organisations, random days away from the signal's own window | 38% (organisation level; after the signal: 83%; n=184) |
| Baseline 2: matched organisations without the signal | 76% (216 control organisations) |
| Same organisations, same length of time just before the signal | 76% |
| Lift over random days | 2.17 (95% interval 1.78 to 2.64) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.09 (95% interval 0.98 to 1.21) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 56 of 114 codes ever seen in a notice |
| Lead time (signal to tender) | median 273.0 days; middle half 193.5 to 423.0; 100% at least 30 days ahead (n=26) |
| Real tenders in scope | 3735; caught 19 (0.5%); missed 3716 |
| Of those in Viran's dataset | 12 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 190 | 7.9% (15) | 0.3% (10 of 3735) | 1.83 |
| balanced | 540 | 190 | 14% (26) | 0.5% (19 of 3735) | 2.17 |
| wide | 1095 | 59 | 34% (20) | 0.7% (26 of 3735) | 2.64 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 190 scoreable signals (need 30)
- FAIL **hit rate**: 14%, 95% interval 9.5% to 19% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 40 of 72 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.17 (95% interval 1.78 to 2.64) over a baseline of 38%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 44% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 273.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-06-05: before 20% (12 of 59), after 11% (14 of 131)

## Leakage
- Signals with any linked tender: 72. Tender on or before the signal (and none after): 32. Same procedure as the signal: 0. Share not ahead: 44%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 190. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 114; already in a notice on or before the signal date: 56; only ever in awards, direct awards or prior notices (no call): 42.

## Out of time
- cut 2023-06-05: before 20% (12 of 59), after 11% (14 of 131). Holds.

## Organisations
- 124 organisations in the signals, 118 found as buyers in the corpus (2 exact name, 27 by name inside name, 2 by key words, 87 by national id); 6 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-20: COMUNE DI PORDENONE - PORDENONE -, RINNOVO FLOTTA BUS URBANI E REALIZZAZIONE INFRASTRUTTURE DI RICARICA*VIA PRASECCO*NUOVI BUS URBANI DI TIPOLOGIA FULL ELECTRIC E RELATIVE INFRASTRUTTURE PER LA RICARICA [bus] (B50J22000010001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/B50J22000010001)  
  **Predicted** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2023-06-23, 399 days later: ATAP S.P.A., PROCEDURA APERTA AI SENSI DELL'ART. 60 DEL D.LGS. 50/2016 E S.M.I. PER LA FORNITURA DI N. 6 AUTOBUS ELETTRICI URBANI PIÙ N. 1 OPZIONALE . [anac:9924611017:B50J22000010001](https://dettaglio-cig.anticorruzione.it/cig/9924611017)
- **Saw** 2024-02-14: COMUNE DI BERGAMO - BG -, PIANO STRATEGICO DELLA MOBILITÀ SOSTENIBILE - EROGAZIONE CONTRIBUTI DA DESTINARE ALL'ACQUISTO DI AUTOBUS - ANNI 2019-2023*COMUNE DI BERGAMO*AUTOBUS [bus] (H10J20000000008). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/H10J20000000008)  
  **Predicted** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-11-05, 265 days later: A T B SERVIZI S.P.A., PROCEDURA APERTA PER LA FORNITURA DI NR. 8 AUTOBUS, LUNGHEZZA MASSIMA 12,30 M, CLASSE I, AD ALIMENTAZIONE COMPLETAMENTE ELETTRICA, COMPRESA LA FORNITURA E L'INSTALLAZIONE DEI RELATIVI SISTEMI DI RICARICA ELETTRICA PRESSO IL DEPOSITO AZIENDALE. [anac:B418F2FD79:H10J20000000008](https://dettaglio-cig.anticorruzione.it/cig/B418F2FD79)
- **Saw** 2024-02-14: COMUNE DI CALIMERA - LECCE -, INVESTIMENTI EX ART. 1 C. 134 E SS. DELLA L. 30 DICEMBRE 2018 N. 145 E SS.MM.II. COMUNE DI CALIMERA - ACQUISTO NUOVI SCUOLABUS ELETTRICI*VIA PIAZZA DEL SOLE,11- COMUNE DI CALIMERA*ACQUISTO NUOVI SCUOLABUS ELETTRICI [bus] (I19G23001310002). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/I19G23001310002)  
  **Predicted** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-08-23, 191 days later: COMUNE DI CALIMERA, PROCEDURA APERTA EX ART. 71 DEL D.LGS. N. 36/2023, DA AGGIUDICARE CON IL CRITERIO DELL'OFFERTA ECONOMICAMENTE PIÙ VANTAGGIOSA AI SENSI DELL'ART. 108 DEL D.LGS. N. 36/2023 PER L'AFFIDAMENTO DELLA FORNITURA DI N. 2 SCUOLABUS ELETTRICI OMOLOGATI PER IL TRASPORTO DEGLI ALUNNI DELLE SCUOLE DELL'INFANZIA, PRIMARIE E SECONDARIA DI PRIMO E SECONDO GRADO. [anac:B2D268BAF5:I19G23001310002](https://dettaglio-cig.anticorruzione.it/cig/B2D268BAF5)
- **Saw** 2024-02-14: COMUNE DI MOLFETTA - BA -, COMUNE DI MOLFETTA - II SETTORE SOCIALITÀ - DIRITTO ALLO STUDIO - CONTRIBUTI AGLI INVESTIMENTI DI CUI ALL'EX ART.1 , C.134 E SS.DELLA L. 30/12/2018 N. 145 E SS.MM.II. ANNUALITÀ 2024*VIA CIFARIELLO N.29*SCUOLABUS ELETTRICI [bus] (C50I23000020002). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/C50I23000020002)  
  **Predicted** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-06-21, 128 days later: COMUNE DI MOLFETTA, SCUOLABUS. [anac:B22D795DA7:C50I23000020002](https://dettaglio-cig.anticorruzione.it/cig/B22D795DA7)
- **Saw** 2024-02-14: COMUNE DI ANCONA - AN -, PIANO STRATEGICO NAZIONALE MOBILITÀ SOSTENIBILE*COMUNE DI ANCONA*ACQUISTO BUS URBANI E INFRASTRUTTURE DI SUPPORTO [bus] (E39J21004150004). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/E39J21004150004)  
  **Predicted** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2025-06-25, 497 days later: COMUNE DI ANCONA, AUTOBUS URBANI DI CLASSE I 10.01 A 11.3 M ELETTRICI. [anac:B760FE1A51:E39J21004150004](https://dettaglio-cig.anticorruzione.it/cig/B760FE1A51)

Signals with no tender (false alarms): 2024-02-14 CITTA' METROPOLITANA DI VENEZIA (B10J21000000001); 2022-05-20 COMUNE DI RIMINI - RN - (C90J22000010001); 2024-02-14 COMUNE DI CAGLIARI - CA - (G20J21000020001).
Tenders with no signal (misses): [ted:749452-2026](https://ted.europa.eu/en/notice/-/detail/749452-2026) 2026-10-29; [ted:749997-2026](https://ted.europa.eu/en/notice/-/detail/749997-2026) 2026-10-29; [ted:750812-2026](https://ted.europa.eu/en/notice/-/detail/750812-2026) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-03-28 to 2026-10-29; plus lab/corpus_extra/w4-asset-age-it-anac-cig-vehicle-fleets.jsonl (1475 tenders). Thresholds: lab/bench.py, top of file.

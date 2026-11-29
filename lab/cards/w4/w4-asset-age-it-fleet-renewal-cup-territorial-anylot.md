# PARTIAL: Italy: project code held by a municipality, province, metropolitan city or region to buy buses, trains, fire vehicles or ambulances -> any vehicle purchase lot quoting the code

**Idea.** A project code (CUP) registered as "purchase of goods" for buses, trains, fire vehicles or ambulances is a dated public promise to buy vehicles: the body has the money line and must quote the code in every lot it buys under it. Most of the 2021-2022 codes are fleet-renewal lines of the recovery plan (M2C2 4.4.1 buses, 4.4.2 regional trains, 4.4.3 fire vehicles) and of the national sustainable-mobility plan. This file keeps only codes held by a municipality, province, metropolitan city or region: these bodies register the code when the grant is assigned, before they buy; transport companies and ministries often register it after the contract.
**Rule.** If a municipality, province, metropolitan city or region registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (105 of 179 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.02 (95% interval 1.76 to 2.32) over a baseline of 44%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (45% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2023-12-19: before 44% (32 of 72), after 18% (42 of 231))

| | |
|---|---|
| Signals | 303 in the file, 303 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 74 of 303 (95% interval 20% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | 44% (organisation level; after the signal: 90%; n=278) |
| Baseline 2: matched organisations without the signal | 80% (262 control organisations) |
| Same organisations, same length of time just before the signal | 84% |
| Lift over random days | 2.02 (95% interval 1.76 to 2.32) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.12 (95% interval 1.05 to 1.21) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 105 of 179 codes ever seen in a notice |
| Lead time (signal to tender) | median 307.0 days; middle half 192.5 to 433.2; 99% at least 30 days ahead (n=74) |
| Real tenders in scope | 5599; caught 47 (0.8%); missed 5552 |
| Of those in Viran's dataset | 29 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 303 | 14% (41) | 0.4% (23 of 5599) | 1.85 |
| balanced | 540 | 303 | 24% (74) | 0.8% (47 of 5599) | 2.02 |
| wide | 1095 | 71 | 62% (44) | 1.2% (68 of 5599) | 2.33 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 303 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 20% to 30% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 105 of 179 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.02 (95% interval 1.76 to 2.32) over a baseline of 44%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 45% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 307.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-19: before 44% (32 of 72), after 18% (42 of 231)

## Leakage
- Signals with any linked tender: 179. Tender on or before the signal (and none after): 80. Same procedure as the signal: 0. Share not ahead: 45%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 303. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 179; already in a notice on or before the signal date: 105; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-12-19: before 44% (32 of 72), after 18% (42 of 231). Does not hold.

## Organisations
- 146 organisations in the signals, 139 found as buyers in the corpus (10 exact name, 28 by name inside name, 2 by key words, 99 by national id); 7 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-20: REGIONE AUTONOMA DELLA SICILIA, ACQUISTO DI NUOVI ETR DA DESTINARE AL TRASPORTO FERROVIARIO PASSEGGERI DELLA REGIONE SICILIANA - D.M. 319 DEL 09/08/2021, DEL MINISTERO DELLE INFRASTRUTTURE E DEI TRASPORTI, IN ATTUAZIONE DI QUANTO PREVISTO DAL PNRR  MISURA M2 C2  4.4.2*VIA INTERO TERRITORIO DELLA REGIONE SICIL [train] (G60F22000010001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G60F22000010001)  
  **Predicted** If a municipality, province, metropolitan city or region registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2023-03-22, 306 days later: REGIONE SICILIANA, ACQUISTO DI NUOVI ETR DA DESTINARE AL TRASPORTO FERROVIARIO PASSEGGERI DELLA REGIONE SICILIANA - D.M. 319 DEL 09/08/2021, DEL MINISTERO DELLE INFRASTRUTTURE E DEI TRASPORTI, IN ATTUAZIONE DI QUANTO PREVISTO DAL PNRR MISURA M2 C2 4.4.2*. [anac:9744327904:G60F22000010001](https://dettaglio-cig.anticorruzione.it/cig/9744327904)
- **Saw** 2022-05-20: COMUNE DI REGGIO DI CALABRIA - RC -, PIANO NAZIONALE DI RIPRESA E RESILIENZA (P.N.R.R.)  MISSIONE 2, COMPONENTE 2  INVESTIMENTO 4.4 RINNOVO FLOTTE BUS E TRENI VERDI SUB-INVESTIMENTO 4.4.1  BUS.*REGGIO CALABRIA*FLOTTE BUS E TRENI VERDI [bus] (H30J22000020006). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/H30J22000020006)  
  **Predicted** If a municipality, province, metropolitan city or region registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2023-07-25, 431 days later: COMUNE DI REGGIO CALABRIA, FORNITURA DI N. 22 MEZZI - AFFIDAMENTO DELLA FORNITURA IN ACQUISTO DI N. 66 AUTOBUS AD ALIMENTAZIONE ELETTRICA E DEI SERVIZI CONNESSI E OPZIONALI IN ADESIONE ALL'ACCORDO QUADRO CONSIP 'AUTOBUS ELETTRICI IN ACQUISTO 1. [anac:994606587B:H30J22000020006](https://dettaglio-cig.anticorruzione.it/cig/994606587B)
- **Saw** 2024-02-14: COMUNE DI CALIMERA - LECCE -, INVESTIMENTI EX ART. 1 C. 134 E SS. DELLA L. 30 DICEMBRE 2018 N. 145 E SS.MM.II. COMUNE DI CALIMERA - ACQUISTO NUOVI SCUOLABUS ELETTRICI*VIA PIAZZA DEL SOLE,11- COMUNE DI CALIMERA*ACQUISTO NUOVI SCUOLABUS ELETTRICI [bus] (I19G23001310002). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/I19G23001310002)  
  **Predicted** If a municipality, province, metropolitan city or region registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-08-23, 191 days later: COMUNE DI CALIMERA, PROCEDURA APERTA EX ART. 71 DEL D.LGS. N. 36/2023, DA AGGIUDICARE CON IL CRITERIO DELL'OFFERTA ECONOMICAMENTE PIÙ VANTAGGIOSA AI SENSI DELL'ART. 108 DEL D.LGS. N. 36/2023 PER L'AFFIDAMENTO DELLA FORNITURA DI N. 2 SCUOLABUS ELETTRICI OMOLOGATI PER IL TRASPORTO DEGLI ALUNNI DELLE SCUOLE DELL'INFANZIA, PRIMARIE E SECONDARIA DI PRIMO E SECONDO GRADO. [anac:B2D268BAF5:I19G23001310002](https://dettaglio-cig.anticorruzione.it/cig/B2D268BAF5)
- **Saw** 2024-02-14: REGIONE TOSCANA, PIANO STRATEGICO NAZIONALE DELLA MOBILITÀ SOSTENIBILE (DM 81/2020)*VIA DI NOVOLI N. 26*AUTOBUS E INFRASTRUTTURE PER IL TRASPORTO PUBBLICO LOCALE [bus] (D50J21000080001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/D50J21000080001)  
  **Predicted** If a municipality, province, metropolitan city or region registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-06-05, 112 days later: AUTOLINEE TOSCANE S.P.A., FORNITURA DI N. 16 AUTOBUS CON ALIMENTAZIONE ELETTRICA PLUG-IN DI CLASSE I, A PIANALE RIBASSATO SECONDO LA DIRETTIVA 2007/46 CE O IL REGOLAMENTO (UE) 2018/858, DI LUNGHEZZA COMPRESA TRA 12.000 MM E 12.300 MM PER SEDE OPERATIVA PISA URBANO. [anac:B1FEE53C11:D50J21000080001](https://dettaglio-cig.anticorruzione.it/cig/B1FEE53C11)
- **Saw** 2024-02-14: COMUNE DI FROSINONE - FR -, TPL. ACQUISTO BUS ELETTRICI E RELATIVE INFASTRUTTURE TECNOLOGICHE.*TERRITORIO COMUNALE*TPL. ACQUISTO BUS ELETTRICI E RELATIVE INFASTRUTTURE TECNOLOGICHE. [bus] (E40I23000030006). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/E40I23000030006)  
  **Predicted** If a municipality, province, metropolitan city or region registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2025-06-17, 489 days later: COMUNE DI FROSINONE, D.6 - POR-FESR 21-27 OP5 STRATEGIE TERRITORIALI - POTENZIAMENTO PNRR ACQUISTO BUS ELETTRICI CUP E40I23000030006. [anac:B74FB15ECA:E40I23000030006](https://dettaglio-cig.anticorruzione.it/cig/B74FB15ECA)

Signals with no tender (false alarms): 2024-02-14 CITTA' METROPOLITANA DI VENEZIA (B10J21000000001); 2024-02-14 REGIONE ABRUZZO (C90I22000000002); 2024-02-14 COMUNE DI AVELLINO - AV - (G30J21000070001).
Tenders with no signal (misses): [ted:749250-2026](https://ted.europa.eu/en/notice/-/detail/749250-2026) 2026-10-29; [ted:749452-2026](https://ted.europa.eu/en/notice/-/detail/749452-2026) 2026-10-29; [ted:749997-2026](https://ted.europa.eu/en/notice/-/detail/749997-2026) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-03-28 to 2026-10-29; plus lab/corpus_extra/w4-asset-age-it-anac-cig-vehicle-fleets.jsonl (1475 tenders). Thresholds: lab/bench.py, top of file.

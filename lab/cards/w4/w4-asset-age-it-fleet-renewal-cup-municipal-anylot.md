# PARTIAL: Italy: project code held by a municipality, province or metropolitan city to buy buses, trains, fire vehicles or ambulances -> any vehicle purchase lot quoting the code

**Idea.** A project code (CUP) registered as "purchase of goods" for buses, trains, fire vehicles or ambulances is a dated public promise to buy vehicles: the body has the money line and must quote the code in every lot it buys under it. Most of the 2021-2022 codes are fleet-renewal lines of the recovery plan (M2C2 4.4.1 buses, 4.4.2 regional trains, 4.4.3 fire vehicles) and of the national sustainable-mobility plan. This file keeps only codes held by a municipality, province or metropolitan city: these bodies register the code when the grant is assigned, before they buy; transport companies and ministries often register it after the contract.
**Rule.** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (56 of 114 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.06 (95% interval 1.71 to 2.48) over a baseline of 41%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (36% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2023-06-05: before 46% (27 of 59), after 20% (26 of 131))

| | |
|---|---|
| Signals | 190 in the file, 190 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 28%: 53 of 190 (95% interval 22% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 41% (organisation level; after the signal: 84%; n=184) |
| Baseline 2: matched organisations without the signal | 76% (210 control organisations) |
| Same organisations, same length of time just before the signal | 79% |
| Lift over random days | 2.06 (95% interval 1.71 to 2.48) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.11 (95% interval 1.00 to 1.23) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 56 of 114 codes ever seen in a notice |
| Lead time (signal to tender) | median 368.0 days; middle half 207.0 to 434.0; 100% at least 30 days ahead (n=53) |
| Real tenders in scope | 3783; caught 42 (1.1%); missed 3741 |
| Of those in Viran's dataset | 12 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 190 | 14% (26) | 0.5% (20 of 3783) | 1.82 |
| balanced | 540 | 190 | 28% (53) | 1.1% (42 of 3783) | 2.06 |
| wide | 1095 | 59 | 64% (38) | 1.6% (60 of 3783) | 2.77 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 190 scoreable signals (need 30)
- PASS **hit rate**: 28%, 95% interval 22% to 35% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 56 of 114 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.06 (95% interval 1.71 to 2.48) over a baseline of 41%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 36% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 368.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-06-05: before 46% (27 of 59), after 20% (26 of 131)

## Leakage
- Signals with any linked tender: 114. Tender on or before the signal (and none after): 41. Same procedure as the signal: 0. Share not ahead: 36%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 190. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 114; already in a notice on or before the signal date: 56; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-06-05: before 46% (27 of 59), after 20% (26 of 131). Does not hold.

## Organisations
- 124 organisations in the signals, 118 found as buyers in the corpus (2 exact name, 27 by name inside name, 2 by key words, 87 by national id); 6 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-20: COMUNE DI MANTOVA - MN -, TRASPORTO PUBBLICO LOCALE  URBANO E DI AREA URBANA TRAMITE BUS*VIA ROMA 39*AUTOBUS ELETTRICI E AD IDROGENO E RELATIVE INFRASTRUTTURE [bus] (I60J22000000001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/I60J22000000001)  
  **Predicted** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2023-05-23, 368 days later: APAM ESERCIZIO SPA, FORNITURA AUTOBUS INTERURBANI ELETTRICI. [anac:9823479F4E:I60J22000000001](https://dettaglio-cig.anticorruzione.it/cig/9823479F4E)
- **Saw** 2022-05-20: COMUNE DI CASTIONS DI STRADA - UDINE -, COMUNE DI CASTIONS DI STRADA*TERRITORIO COMUNALE*ACQUISTO DI SCUOLABUS [bus] (I10J21000030006). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/I10J21000030006)  
  **Predicted** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2022-12-13, 207 days later: COMUNE DI CASTIONS DI STRADA, 2022_ACQUISTO/FORNITURA DI NUOVO SCUOLABUS DA DESTINARE AL TRASPORTO SCOLASTICO – L.R. 29/2018 - CON CONTESTUALE ALIENAZIONE DEL PROPRIO MEZZO. [anac:9538946B40:I10J21000030006](https://dettaglio-cig.anticorruzione.it/cig/9538946B40)
- **Saw** 2022-05-20: COMUNE DI FROSINONE - FR -, TPL COMUNE DI FROSINONE*VIA TERRITORIO COMUNALE - TPL*NUOVI AUTOBUS ELETTRICI E RELATIVE INFRASTRUTTURE PER TPL [bus] (E49J22001230001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/E49J22001230001)  
  **Predicted** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2023-07-28, 434 days later: COMUNE DI FROSINONE, AUTOBUS ELETTRICI IN ACQUISTO 1. [anac:A02B17AA2C:E49J22001230001](https://dettaglio-cig.anticorruzione.it/cig/A02B17AA2C)
- **Saw** 2024-02-14: COMUNE DI MOLFETTA - BA -, COMUNE DI MOLFETTA - II SETTORE SOCIALITÀ - DIRITTO ALLO STUDIO - CONTRIBUTI AGLI INVESTIMENTI DI CUI ALL'EX ART.1 , C.134 E SS.DELLA L. 30/12/2018 N. 145 E SS.MM.II. ANNUALITÀ 2024*VIA CIFARIELLO N.29*SCUOLABUS ELETTRICI [bus] (C50I23000020002). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/C50I23000020002)  
  **Predicted** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-06-21, 128 days later: COMUNE DI MOLFETTA, SCUOLABUS. [anac:B22D795DA7:C50I23000020002](https://dettaglio-cig.anticorruzione.it/cig/B22D795DA7)
- **Saw** 2024-02-14: COMUNE DI FROSINONE - FR -, TPL. ACQUISTO BUS ELETTRICI E RELATIVE INFASTRUTTURE TECNOLOGICHE.*TERRITORIO COMUNALE*TPL. ACQUISTO BUS ELETTRICI E RELATIVE INFASTRUTTURE TECNOLOGICHE. [bus] (E40I23000030006). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/E40I23000030006)  
  **Predicted** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2025-06-17, 489 days later: COMUNE DI FROSINONE, D.6 - POR-FESR 21-27 OP5 STRATEGIE TERRITORIALI - POTENZIAMENTO PNRR ACQUISTO BUS ELETTRICI CUP E40I23000030006. [anac:B74FB15ECA:E40I23000030006](https://dettaglio-cig.anticorruzione.it/cig/B74FB15ECA)

Signals with no tender (false alarms): 2024-02-14 CITTA' METROPOLITANA DI VENEZIA (B10J21000000001); 2024-02-14 COMUNE DI CREMONA - CR - (D10J20000040008); 2024-02-14 COMUNE DI CAGLIARI - CA - (G20J21000000006).
Tenders with no signal (misses): [ted:749452-2026](https://ted.europa.eu/en/notice/-/detail/749452-2026) 2026-10-29; [ted:749997-2026](https://ted.europa.eu/en/notice/-/detail/749997-2026) 2026-10-29; [ted:750812-2026](https://ted.europa.eu/en/notice/-/detail/750812-2026) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-03-28 to 2026-10-29; plus lab/corpus_extra/w4-asset-age-it-anac-cig-vehicle-fleets.jsonl (1475 tenders). Thresholds: lab/bench.py, top of file.

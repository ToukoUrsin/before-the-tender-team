# PROVEN: Italy: project code held by a municipality, province or metropolitan city to buy buses, trains, fire vehicles or ambulances -> any vehicle purchase lot quoting the code (hold-out: codes of 2024 to April 2025)

**Idea.** A project code (CUP) registered as "purchase of goods" for buses, trains, fire vehicles or ambulances is a dated public promise to buy vehicles: the body has the money line and must quote the code in every lot it buys under it. HOLD-OUT FILE (codes of 2024 to April 2025). Most of the 2021-2022 codes are fleet-renewal lines of the recovery plan (M2C2 4.4.1 buses, 4.4.2 regional trains, 4.4.3 fire vehicles) and of the national sustainable-mobility plan. This file keeps only codes held by a municipality, province or metropolitan city: these bodies register the code when the grant is assigned, before they buy; transport companies and ministries often register it after the contract.
**Rule.** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 145 in the file, 143 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 69%: 98 of 143 (95% interval 61% to 76%) |
| Baseline 1: same organisations, random days away from the signal's own window | 34% (organisation level; after the signal: 86%; n=132) |
| Baseline 2: matched organisations without the signal | 34% (153 control organisations) |
| Same organisations, same length of time just before the signal | 35% |
| Lift over random days | 2.49 (95% interval 1.95 to 3.18) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.55 (95% interval 1.99 to 3.27) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 4 of 121 codes ever seen in a notice |
| Lead time (signal to tender) | median 207.0 days; middle half 205.0 to 207.0; 98% at least 30 days ahead (n=98) |
| Real tenders in scope | 626; caught 94 (15%); missed 532 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 145 | 68% (98) | 15% (93 of 626) | 3.02 |
| balanced | 540 | 143 | 69% (98) | 15% (94 of 626) | 2.49 |
| wide | 1095 | 0 | n/a (0) | 18% (114 of 626) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 143 scoreable signals (need 30)
- PASS **hit rate**: 69%, 95% interval 61% to 76% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 4 of 121 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.49 (95% interval 1.95 to 3.18) over a baseline of 34%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 144 of 145 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 3.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 207.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-15: before 20% (10 of 49), after 94% (88 of 94)

## Leakage
- Signals with any linked tender: 121. Tender on or before the signal (and none after): 4. Same procedure as the signal: 0. Share not ahead: 3.3%.
- Hits inside 7 days: 1 (1.0%). Signals dated by an archive copy or an estimate: 145. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 121; already in a notice on or before the signal date: 4; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-01-15: before 20% (10 of 49), after 94% (88 of 94). Holds.

## Organisations
- 141 organisations in the signals, 130 found as buyers in the corpus (4 exact name, 64 by name inside name, 1 by key words, 61 by national id); 11 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-12-15: COMUNE DI TARANTO - TA -, KYMA MOBILITA' SPA - SOCIETA' PARTECIPATA GESTORE DEL TRASPORTO PUBBLICO LOCALE*RETE VIARIA DEL COMUNE DI TARANTO*AUTOBUS ELETTRICI E DISPOSITIVI DI RICARICA PER IL RINNOVO DEL PARCO MEZZI DEL TPL [bus] (E50I24000010002). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/E50I24000010002)  
  **Predicted** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2026-06-08.  
  **Happened** 2025-04-03, 109 days later: COMUNE DI TARANTO, FORNITURE PER IL RINNOVO SERVIZI TPL URBANO DEL COMUNE DI TARANTO CON ACQUISTO DI N. 6 MEZZI ELETTRICI E N. 3 INFRASTRUTTURE DI RICARICA.PR PUGLIA FESR-FSE + 2021-2027. OBIETTIVO SPECIFICO RSO2.8. ASSE PRIORITARIO III MOBILITÃÃÃÃÂ  URBANA SOSTENIBILE AZIONE 3.1 SUB AZIONE 3.1.1. [anac:B652398CEC:E50I24000010002](https://dettaglio-cig.anticorruzione.it/cig/B652398CEC)
- **Saw** 2025-02-15: COMUNE DI SAN MANGO SUL CALORE - AVELLINO -, ACQUISTO SCUOLABUS ECOLOGICO*VIA CESARE BATTISTI*SCUOLABUS [bus] (D69I24001090009). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/D69I24001090009)  
  **Predicted** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2026-08-09.  
  **Happened** 2025-09-10, 207 days later: COMUNE DI SAN MANGO SUL CALORE, COMUNE DI SAN MANGO SUL CALORE - FORNITURA IN ACQUISTO, DI N. 1 SCUOLABUS NUOVO DI FABBRICA AD ALIMENTAZIONE ESCLUSIVAMENTE ELETTRICA DI CATEGORIA M3, DI LUNGHEZZA NON MAGGIORE DI 8 M, IDONEO PER LEFFETTUAZIONE DEI SERVIZI SU STRADE EXTRAURBANE, DA DESTINARE AL SERVIZIO DI TRASPORTO STUDENTI DELLE SCUOLE PRIMARIE E SECONDARIE DI 1° GRADO. . [anac:B83266F16B:D69I24001090009](https://dettaglio-cig.anticorruzione.it/cig/B83266F16B)
- **Saw** 2025-02-15: COMUNE DI CASTELNUOVO CILENTO - SALERNO -, ACQUISTO SCUOLABUS ECOLOGICI*TERRITORIO COMUNALE*SCUOLABUS [bus] (F29I24001240009). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/F29I24001240009)  
  **Predicted** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2026-08-09.  
  **Happened** 2025-09-08, 205 days later: COMUNE DI CASTELNUOVO CILENTO SA, COMUNE DI CASTELNUOVO CILENTO - FORNITURA IN ACQUISTO, DI N. 1 SCUOLABUS NUOVO DI FABBRICA AD ALIMENTAZIONE ESCLUSIVAMENTE ELETTRICA DI CATEGORIA M3, DI LUNGHEZZA NON MAGGIORE DI 8 M, IDONEO PER LEFFETTUAZIONE DEI SERVIZI SU STRADE EXTRAURBANE, DA DESTINARE AL SERVIZIO DI TRASPORTO STUDENTI DELLE SCUOLE PRIMARIE E SECONDARIE DI 1° GRADO. . [anac:B827B0A0F9:F29I24001240009](https://dettaglio-cig.anticorruzione.it/cig/B827B0A0F9)
- **Saw** 2025-02-15: COMUNE DI RICIGLIANO - SALERNO -, ACQUISTO SCUOLABUS ECOLOGICI*PIAZZA NUOVA EUROPA 6*SCUOLABUS [bus] (G39I24001940009). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G39I24001940009)  
  **Predicted** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2026-08-09.  
  **Happened** 2025-09-10, 207 days later: COMUNE DI RICIGLIANO, COMUNE DI RICIGLIANO - FORNITURA IN ACQUISTO, DI N. 1 SCUOLABUS NUOVO DI FABBRICA AD ALIMENTAZIONE ESCLUSIVAMENTE ELETTRICA DI CATEGORIA M3, DI LUNGHEZZA NON MAGGIORE DI 8 M, IDONEO PER LEFFETTUAZIONE DEI SERVIZI SU STRADE EXTRAURBANE, DA DESTINARE AL SERVIZIO DI TRASPORTO STUDENTI DELLE SCUOLE PRIMARIE E SECONDARIE DI 1° GRADO. . [anac:B8326D124A:G39I24001940009](https://dettaglio-cig.anticorruzione.it/cig/B8326D124A)
- **Saw** 2025-02-15: COMUNE DI FELITTO - SALERNO -, ACQUISTI SCUOLABUS ECOLOGICI*PIAZZA MERCATO N. 1*SCUOLABUS [bus] (I39I24001310009). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/I39I24001310009)  
  **Predicted** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2026-08-09.  
  **Happened** 2025-09-10, 207 days later: COMUNE DI FELITTO, COMUNE DI FELITTO - FORNITURA IN ACQUISTO, DI N. 1 SCUOLABUS NUOVO DI FABBRICA AD ALIMENTAZIONE ESCLUSIVAMENTE ELETTRICA DI CATEGORIA M3, DI LUNGHEZZA NON MAGGIORE DI 8 M, IDONEO PER LEFFETTUAZIONE DEI SERVIZI SU STRADE EXTRAURBANE, DA DESTINARE AL SERVIZIO DI TRASPORTO STUDENTI DELLE SCUOLE PRIMARIE E SECONDARIE DI 1° GRADO. . [anac:B82F6E780F:I39I24001310009](https://dettaglio-cig.anticorruzione.it/cig/B82F6E780F)

Signals with no tender (false alarms): 2025-01-15 COMUNE DI TERLIZZI - BARI - (B10I24000000002); 2024-11-15 COMUNE DI BARGE - CUNEO - (D89I24001500004); 2025-02-15 COMUNE DI FORINO - AV - (H29I24001000009).
Tenders with no signal (misses): [ted:683282-2026](https://ted.europa.eu/en/notice/-/detail/683282-2026) 2026-10-05; [ted:683307-2026](https://ted.europa.eu/en/notice/-/detail/683307-2026) 2026-10-05; [ted:680699-2026](https://ted.europa.eu/en/notice/-/detail/680699-2026) 2026-10-02.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-02 to 2026-10-05; plus lab/corpus_extra/w4-asset-age-it-anac-cig-vehicle-fleets-holdout.jsonl (332 tenders). Thresholds: lab/bench.py, top of file.

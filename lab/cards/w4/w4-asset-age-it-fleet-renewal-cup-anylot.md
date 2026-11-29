# DEAD: Italy: project code to buy buses, trains, fire vehicles or ambulances -> any vehicle purchase lot quoting the code

**Idea.** A project code (CUP) registered as "purchase of goods" for buses, trains, fire vehicles or ambulances is a dated public promise to buy vehicles: the body has the money line and must quote the code in every lot it buys under it. Most of the 2021-2022 codes are fleet-renewal lines of the recovery plan (M2C2 4.4.1 buses, 4.4.2 regional trains, 4.4.3 fire vehicles) and of the national sustainable-mobility plan.
**Rule.** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: DEAD.** not ahead of the tender: 71% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 1017 in the file, 1017 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 134 of 1017 (95% interval 11% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 44% (organisation level; after the signal: 88%; n=704) |
| Baseline 2: matched organisations without the signal | 78% (501 control organisations) |
| Same organisations, same length of time just before the signal | 88% |
| Lift over random days | 2.00 (95% interval 1.83 to 2.18) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.13 (95% interval 1.08 to 1.18) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 490 of 611 codes ever seen in a notice |
| Lead time (signal to tender) | median 303.5 days; middle half 173.0 to 416.0; 94% at least 30 days ahead (n=134) |
| Real tenders in scope | 10482; caught 143 (1.4%); missed 10339 |
| Of those in Viran's dataset | 59 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1017 | 7.6% (77) | 0.9% (99 of 10482) | 1.87 |
| balanced | 540 | 1017 | 13% (134) | 1.4% (143 of 10482) | 2.00 |
| wide | 1095 | 170 | 44% (74) | 2.1% (217 of 10482) | 1.94 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1017 scoreable signals (need 30)
- PASS **hit rate**: 13%, 95% interval 11% to 15% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 484 of 605 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.00 (95% interval 1.83 to 2.18) over a baseline of 44%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 71% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 303.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-19: before 33% (60 of 180), after 8.8% (74 of 837)

## Leakage
- Signals with any linked tender: 605. Tender on or before the signal (and none after): 431. Same procedure as the signal: 0. Share not ahead: 71%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 1017. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 611; already in a notice on or before the signal date: 490; only ever in awards, direct awards or prior notices (no call): 6.

## Out of time
- cut 2023-12-19: before 33% (60 of 180), after 8.8% (74 of 837). Does not hold.

## Organisations
- 270 organisations in the signals, 243 found as buyers in the corpus (31 exact name, 40 by name inside name, 17 by key words, 155 by national id); 27 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-20: soggetto privato (holder name masked in OpenCUP), ACQUISTO AUTOBUS ELETTRICI NELL'AMBITO DEL PROGETTO FULL GREEN - MILANO*MILANO*AUTOBUS ELETTRICI [bus] (F40J22000010001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/F40J22000010001)  
  **Predicted** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2022-11-09, 173 days later: Azienda Trasporti Milanesi S.p.A., Procedura telematica aperta per la fornitura di autobus elettrici alimentati a batteria, categoria M3, classe I, da 12 e 18 metri a pianale integralmente ribassato. [ted:620742-2022](https://ted.europa.eu/en/notice/-/detail/620742-2022)
- **Saw** 2024-02-14: soggetto privato (holder name masked in OpenCUP), RINNOVO PARCO AUTOBUS PER TPL SU GOMMA CON VEICOLI A BASSO IMPATTO AMBIENTALE*BACINO BOLOGNESE E FERRARESE*AUTOBUS PER TPL SU GOMMA A BASSO IMPATTO AMBIENTALE [bus] (H20J20000000008). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/H20J20000000008)  
  **Predicted** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-12-11, 301 days later: TPER S.P.A., FORNITURA DI N. 4 MINIBUS INDCAR MOBI CLASSE II ALIMENTATI A METANO COMPRESSO CNG. [anac:B4BEC3ED04:H20J20000000008](https://dettaglio-cig.anticorruzione.it/cig/B4BEC3ED04)
- **Saw** 2024-02-14: soggetto privato (holder name masked in OpenCUP), RINNOVO PARCO AUTOBUS URBANI - RISORSE DEL D.M. N. 223/2020*COMUNE DI GENOVA*AUTOBUS URBANI [bus] (H39J21001060003). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/H39J21001060003)  
  **Predicted** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2025-04-02, 413 days later: AMT - AZIENDA MOBILITA' E TRASPORTI S.P.A., FORNITURA DI N.1 AUTOBUS IVECO INDCAR MOBI L7. [anac:B64F88A54A:H39J21001060003](https://dettaglio-cig.anticorruzione.it/cig/B64F88A54A)
- **Saw** 2024-02-14: soggetto privato (holder name masked in OpenCUP), ACQUISTO AUTOBUS PER TRASPORTO PUBBLICO LOCALE E REALIZZAZIONE DELLE INFRASTRUTTURE DI SUPPORTO AI SENSI DEL DECRETO INTERMINISTERIALE N. 81 DEL 14/02/2020*VIA DONATORI DI SANGUE 7*AUTOBUS PER TRASPORTO PUBBLICO LOCALE E RELATIVE INFRASTRUTTURE [bus] (C19I20000200003). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/C19I20000200003)  
  **Predicted** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-04-12, 58 days later: AZIENDA SERVIZI MUNICIPALI RIETI SPA, N. 10 AUTOBUS CLASSE I CON ALIMENTAZIONE A METANO CNG . [anac:B13304D3E9:C19I20000200003](https://dettaglio-cig.anticorruzione.it/cig/B13304D3E9)
- **Saw** 2024-02-14: AGENZIA FORESTALE REGIONALE DELL'UMBRIA, REGIONE UMBRIA COMUNI AREA INTERNA VALNERINA - NORCIA COMUNE CAPOFILA*NORCIA*MEZZI ED ATTREZZATURE PER ANTINCENDIO BOSCHIVO [fire vehicle] (E51G22000050001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/E51G22000050001)  
  **Predicted** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2025-05-13, 454 days later: AGENZIA FORESTALE REGIONALE, FORNITURA DI N.1 AUTOCARRO 4X4 DI MASSA ALMENO 130 Q.LI COMPLETO DI MODULO ANTINCENDIO. [anac:B6D177BE0A:E51G22000050001](https://dettaglio-cig.anticorruzione.it/cig/B6D177BE0A)

Signals with no tender (false alarms): 2024-02-14 soggetto privato (holder name masked in OpenCUP) (B10B21000000007); 2024-02-14 COMUNE DI PALERMO - PA - (D70J09000000005); 2024-02-14 soggetto privato (holder name masked in OpenCUP) (G89J21000580008).
Tenders with no signal (misses): [ted:749197-2026](https://ted.europa.eu/en/notice/-/detail/749197-2026) 2026-10-29; [ted:749250-2026](https://ted.europa.eu/en/notice/-/detail/749250-2026) 2026-10-29; [ted:749452-2026](https://ted.europa.eu/en/notice/-/detail/749452-2026) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-03-28 to 2026-10-29; plus lab/corpus_extra/w4-asset-age-it-anac-cig-vehicle-fleets.jsonl (1475 tenders). Thresholds: lab/bench.py, top of file.

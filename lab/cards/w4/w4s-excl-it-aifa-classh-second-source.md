# DEAD: Italy: a hospital medicine (class H) gets a second holder on the AIFA class H list; the buyers that bought it run a competitive lot

**Idea.** The AIFA list of reimbursed hospital medicines shows every holder per active substance; the first list with a second holder marks the first generic or biosimilar of a hospital medicine in Italy.
**Rule.** If a class H medicine that had one holder gets a second holder with a new product name on the AIFA class H list, expect a competitive lot naming the substance or the new product within 180 days from each buyer that had run a lot naming it before.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** AIFA lists of class A and class H medicines by active substance (CSV, published a few times a year; older files from the Wayback Machine)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.14, interval 0.88 to 1.48, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1017 in the file, 948 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 107 of 948 (95% interval 9.4% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.9% (organisation level; after the signal: 11%; n=948) |
| Baseline 2: matched organisations without the signal | 0.0% (257 control organisations) |
| Same organisations, same length of time just before the signal | 17% |
| Lift over random days | 1.14 (95% interval 0.88 to 1.48) |
| Lift over matched organisations | 153.57 (95% interval 14.67 to 1607.93) |
| Lead time (signal to tender) | median 75.0 days; middle half 28.5 to 108.0; 74% at least 30 days ahead (n=107) |
| Real tenders in scope | 114533; caught 212 (0.2%); missed 114321 |
| Of those in Viran's dataset | 39 in scope, 0 caught |

## What to tune: how long we wait for the competitive lot
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 60 | 1017 | 4.4% (45) | 0.1% (96 of 114533) | 1.29 |
| balanced | 180 | 948 | 11% (107) | 0.2% (212 of 114533) | 1.14 |
| wide | 365 | 838 | 17% (144) | 0.3% (318 of 114533) | 0.95 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 948 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 9.4% to 13% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.14 (95% interval 0.88 to 1.48) over a baseline of 9.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 153.57 (95% interval 14.67 to 1607.93) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 75.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-30: before 12% (98 of 838), after 8.2% (9 of 110)

## Leakage
- Signals with any linked tender: 175. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 10 (9.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-09-30: before 12% (98 of 838), after 8.2% (9 of 110). Holds.

## Organisations
- 156 organisations in the signals, 156 found as buyers in the corpus (156 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-10-31: SOCIETA DI COMMITTENZA REGIONE PIEMONTE S.P.A. SIGLABILE S.C.R. - PIEMONTE S.P.A., AIFA list of class H medicines of 2021-10-31: Cabazitaxel has a second holder (ACCORD HEALTHCARE SLU, DR. REDDY'S SRL; new product names: CABAZITAXEL); on every list up to 2021-03-15 the only holder was SANOFI-AVENTIS GROUPE. This buyer ran a lot naming the substance or the first brand before (last: (CABAZITAXEL). [source](https://www.aifa.gov.it/documents/20142/1630516/Classe_H_per_principio_attivo_31-10-2021.csv)  
  **Predicted** If a class H medicine that had one holder gets a second holder with a new product name on the AIFA class H list, expect a competitive lot naming the substance or the new product within 180 days from each buyer that had run a lot naming it before. Window closes 2022-04-29.  
  **Happened** 2022-02-16, 108 days later: SOCIETA DI COMMITTENZA REGIONE PIEMONTE S.P.A. SIGLABILE S.C.R. - PIEMONTE S.P.A., LOTTO 337 - CABAZITAXEL. [anac:90773702B2](https://dettaglio-cig.anticorruzione.it/cig/90773702B2)
- **Saw** 2023-03-22: REGIONE LIGURIA, AIFA list of class H medicines of 2023-03-22: Pirfenidone has a second holder (DR. REDDY'S SRL, SANDOZ SPA, TEVA ITALIA SRL; new product names: PIRFENIDONE); on every list up to 2022-02-15 the only holder was ROCHE REGISTRATION GMBH. This buyer ran a lot naming the substance or the first brand befor (PIRFENIDONE). [source](https://www.aifa.gov.it/documents/20142/2016501/Classe_H_per_principio_attivo_22-03-2023.csv)  
  **Predicted** If a class H medicine that had one holder gets a second holder with a new product name on the AIFA class H list, expect a competitive lot naming the substance or the new product within 180 days from each buyer that had run a lot naming it before. Window closes 2023-09-18.  
  **Happened** 2023-06-05, 75 days later: REGIONE LIGURIA, LOTTO N. 1937 - L04AX05 - PIRFENIDONE - COMPRESSE - 801 MG - COMPRESSA. [anac:975860606E](https://dettaglio-cig.anticorruzione.it/cig/975860606E)
- **Saw** 2023-03-22: ENTE REGIONE MARCHE, AIFA list of class H medicines of 2023-03-22: Trabectedina has a second holder (TEVA B.V.; new product names: TRABECTEDINA); on every list up to 2022-02-15 the only holder was PHARMA MAR S.A.. This buyer ran a lot naming the substance or the first brand before (last: 2021-06-30, PROCEDURA RISTRETTA) (TRABECTEDINA). [source](https://www.aifa.gov.it/documents/20142/2016501/Classe_H_per_principio_attivo_22-03-2023.csv)  
  **Predicted** If a class H medicine that had one holder gets a second holder with a new product name on the AIFA class H list, expect a competitive lot naming the substance or the new product within 180 days from each buyer that had run a lot naming it before. Window closes 2023-09-18.  
  **Happened** 2023-04-19, 28 days later: ENTE REGIONE MARCHE, LOTTO 3 - L01CX01 TRABECTEDINA. [anac:97797855E3](https://dettaglio-cig.anticorruzione.it/cig/97797855E3)
- **Saw** 2023-03-22: REGIONE TOSCANA, AIFA list of class H medicines of 2023-03-22: Paliperidone has a second holder (AMDIPHARM LTD, TEVA ITALIA SRL; new product names: BYANNLI, PALIPERIDONE, PALMEUX); on every list up to 2022-02-15 the only holder was JANSSEN CILAG INTERNAT.N.V.. This buyer ran a lot naming the substance or the first b (PALIPERIDONE). [source](https://www.aifa.gov.it/documents/20142/2016501/Classe_H_per_principio_attivo_22-03-2023.csv)  
  **Predicted** If a class H medicine that had one holder gets a second holder with a new product name on the AIFA class H list, expect a competitive lot naming the substance or the new product within 180 days from each buyer that had run a lot naming it before. Window closes 2023-09-18.  
  **Happened** 2023-03-29, 7 days later: REGIONE TOSCANA, LOTTO 3324 - PALIPERIDONE. [anac:974046452C](https://dettaglio-cig.anticorruzione.it/cig/974046452C)
- **Saw** 2025-09-30: SOCIETA DI COMMITTENZA REGIONE PIEMONTE S.P.A. SIGLABILE S.C.R. - PIEMONTE S.P.A., AIFA list of class H medicines of 2025-09-30: Raltegravir has a second holder (DR.REDDY'S SRL; new product names: RALTEGRAVIR); on every list up to 2024-06-17 the only holder was MERCK SHARP & DOHME BV. This buyer ran a lot naming the substance or the first brand before (last: 2025-05-15, PROCEDURA  (RALTEGRAVIR). [source](https://www.aifa.gov.it/documents/20142/3442801/Classe_H_per_principio_attivo_30-09-2025.csv)  
  **Predicted** If a class H medicine that had one holder gets a second holder with a new product name on the AIFA class H list, expect a competitive lot naming the substance or the new product within 180 days from each buyer that had run a lot naming it before. Window closes 2026-03-29.  
  **Happened** 2026-02-25, 148 days later: SOCIETA DI COMMITTENZA REGIONE PIEMONTE S.P.A. SIGLABILE S.C.R. - PIEMONTE S.P.A., RALTEGRAVIR. [anac:BA9395FEC9](https://dettaglio-cig.anticorruzione.it/cig/BA9395FEC9)

Signals with no tender (false alarms): 2021-03-15 AGENZIA REGIONALE PER L'INFORMATICA E LA TELEMATICA (TALIDOMIDE); 2023-12-15 AZIENDA ZERO (SUGAMMADEX); 2025-09-30 AZIENDA SANITARIA TERRITORIALE DI PESARO E URBINO (ELTROMBOPAG).
Tenders with no signal (misses): [ted:672177-2026](https://ted.europa.eu/en/notice/-/detail/672177-2026) 2026-09-30; [ted:672548-2026](https://ted.europa.eu/en/notice/-/detail/672548-2026) 2026-09-30; [ted:673973-2026](https://ted.europa.eu/en/notice/-/detail/673973-2026) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-01-01 to 2026-09-30; plus lab/corpus_extra/w4s-it-anac-drug-lots.jsonl (270569 tenders). Thresholds: lab/bench.py, top of file.

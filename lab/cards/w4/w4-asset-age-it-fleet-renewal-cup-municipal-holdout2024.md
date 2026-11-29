# PARTIAL: Italy: project code held by a municipality, province or metropolitan city to buy buses, trains, fire vehicles or ambulances -> vehicle tender lot under a non-direct procedure quoting the code (hold-out: codes of 2024 to April 2025)

**Idea.** A project code (CUP) registered as "purchase of goods" for buses, trains, fire vehicles or ambulances is a dated public promise to buy vehicles: the body has the money line and must quote the code in every lot it buys under it. HOLD-OUT FILE (codes of 2024 to April 2025). Most of the 2021-2022 codes are fleet-renewal lines of the recovery plan (M2C2 4.4.1 buses, 4.4.2 regional trains, 4.4.3 fire vehicles) and of the national sustainable-mobility plan. This file keeps only codes held by a municipality, province or metropolitan city: these bodies register the code when the grant is assigned, before they buy; transport companies and ministries often register it after the contract.
**Rule.** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: PARTIAL.** fails: hit rate (9.1%, 95% interval 5.4% to 15% (lower end must reach 10%)); fails: the code is not in tenders before the signal (2 of 17 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.29 (95% interval 0.94 to 1.76) over a baseline of 33%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (12% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2025-01-15: before 16% (8 of 49), after 5.3% (5 of 94))

| | |
|---|---|
| Signals | 145 in the file, 143 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.1%: 13 of 143 (95% interval 5.4% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 33% (organisation level; after the signal: 42%; n=132) |
| Baseline 2: matched organisations without the signal | 32% (138 control organisations) |
| Same organisations, same length of time just before the signal | 34% |
| Lift over random days | 1.29 (95% interval 0.94 to 1.76) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.32 (95% interval 0.96 to 1.81) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 4 of 121 codes ever seen in a notice |
| Lead time (signal to tender) | median 54.0 days; middle half 38.0 to 119.0; 85% at least 30 days ahead (n=13) |
| Real tenders in scope | 522; caught 10 (1.9%); missed 512 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 145 | 9.0% (13) | 1.7% (9 of 522) | 1.30 |
| balanced | 540 | 143 | 9.1% (13) | 1.9% (10 of 522) | 1.29 |
| wide | 1095 | 0 | n/a (0) | 2.5% (13 of 522) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 143 scoreable signals (need 30)
- FAIL **hit rate**: 9.1%, 95% interval 5.4% to 15% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 2 of 17 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.29 (95% interval 0.94 to 1.76) over a baseline of 33%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 144 of 145 dates are estimates; scored 0 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 12% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 54.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-01-15: before 16% (8 of 49), after 5.3% (5 of 94)

## Leakage
- Signals with any linked tender: 17. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 12%.
- Hits inside 7 days: 1 (7.7%). Signals dated by an archive copy or an estimate: 145. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 121; already in a notice on or before the signal date: 4; only ever in awards, direct awards or prior notices (no call): 104.

## Out of time
- cut 2025-01-15: before 16% (8 of 49), after 5.3% (5 of 94). Does not hold.

## Organisations
- 141 organisations in the signals, 130 found as buyers in the corpus (4 exact name, 64 by name inside name, 1 by key words, 61 by national id); 11 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-14: COMUNE DI NAPOLI - NA -, PROGETTAZIONE, COSTRUZIONE FORNITURA E IMMISSIONE IN LINEA DI ROTABILI PER LA MANUTENZIONE DELLA LINEA 1 DELLA METROPOLITANA DI NAPOLI. LOTTO 1-LOCOMOTORE DI MANOVRA E SOCCORSO*VIA CERVATES 55/5*1 LOCOMOTORE DI MANOVRA E SOCCORSO [train] (B60F20000000005). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/B60F20000000005)  
  **Predicted** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-08-30, 198 days later: COMUNE DI NAPOLI, LOCOMOTORE DI MANOVRA E SOCCORSO. [anac:B2DF0D16D2:B60F20000000005](https://dettaglio-cig.anticorruzione.it/cig/B2DF0D16D2)
- **Saw** 2024-08-15: UNIONE DEI COMUNI DELL'ALTA VALLE ARROSCIA, CORSO MARIO PONZONI 135 PIEVE DI TECO*VIA CORSO PONZONI 135 PIEVE DI TECO*SCUOLABUS/ATTREZZATURE/VOUCHER/PERSONALE [bus] (E34D24003020001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/E34D24003020001)  
  **Predicted** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2026-02-06.  
  **Happened** 2024-12-12, 119 days later: UNIONE DEI COMUNI DELL'ALTA VALLE ARROSCIA, SCUOLABUS. [anac:B4B8CC0F89:E34D24003020001](https://dettaglio-cig.anticorruzione.it/cig/B4B8CC0F89)
- **Saw** 2024-11-15: COMUNE DI TERMOLI - CB -, COMUNE DI TERMOLI*ALTRI*NUOVI AUTOBUS DA DESTINARE AL TRASPORTO PUBBLICO URBANO [bus] (G30I24000000001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G30I24000000001)  
  **Predicted** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2026-05-09.  
  **Happened** 2024-12-06, 21 days later: ACCORDO CONVENZIONALE CONSORTILE PER L'ISTITUZIONE DELLA CENTRALE UNICA DI COMMITTENZA COMUNI DI CAMPOMARINO, GUGLIONESI E TERMOLI, L'APPALTO HA AD OGGETTO LA FORNITURA DI N. 12 AUTOBUS A METANO, DI CUI N. 4 DI LUNGHEZZA PARI A 12 M. E N. 8 DI LUNGHEZZA PARI A 8 M., CONFORMI ALLE SPECIFICHE TECNICHE DI CUI AL CAPITOLATO TECNICO E ALLE CLAUSOLE CONTRATTUALI CONTENUTE NEI CRITERI AMBIENTALI MINIMI DI CUI AI CAM PER L'ACQUISTO, LEASING, LOCAZIONE, NOLEGGIO DI VEICOLI ADIBITI AL TRASPORTO SU STRADA E PER I SERVIZI DI TRASPORTO PUBBLICO TERRESTRE, SERVIZI SPECIALI DI TRASPORTO PASSEGGERI SU STRADA (APPROVATO CON DM 17 GIUGNO 2021, PUBBLICATO IN G.U.R.I. N. 157 DEL 2 LUGLIO 2021).. [anac:B4A4140F8C:G30I24000000001](https://dettaglio-cig.anticorruzione.it/cig/B4A4140F8C)
- **Saw** 2025-02-15: COMUNE DI BUONALBERGO - BENEVENTO -, ACQUISTO SCUOLABUS ECOLOGICO*STRADE CITTADINE*SCUOLABUS [bus] (D29I24000810009). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/D29I24000810009)  
  **Predicted** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2026-08-09.  
  **Happened** 2025-03-25, 38 days later: AGENZIA CAMPANA PER LA MOBILITA , LE INFRASTRUTTURE E LE RETI ACAMIR, LOTTO 2 FORNITURA DI ALMENO N. 25 (VENTICINQUE) SCUOLABUS . [anac:B62D07F5DC:D29I24000810009](https://dettaglio-cig.anticorruzione.it/cig/B62D07F5DC)
- **Saw** 2025-03-15: CITTA' METROPOLITANA DI BARI, ATO CITTA METROPOLITANA DI BARI*VIA VARIE STRADE CITTÀ METROPOLITANA*AUTOBUS [bus] (C90I19000010001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/C90I19000010001)  
  **Predicted** If a municipality, province or metropolitan city registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2026-09-06.  
  **Happened** 2025-05-08, 54 days later: CONSORZIO TRASPORTI AZ. PUGLIESI CO.TR.A.P., N. 13 AUTOBUS LUNGHEZZA COMPRESA TRA 11,60 E 12,30 METRI, CLASSE II, ALIMENTAZIONE CNG EURO VI. [anac:B6BE4B7764:C90I19000010001](https://dettaglio-cig.anticorruzione.it/cig/B6BE4B7764)

Signals with no tender (false alarms): 2025-01-15 COMUNE DI TERLIZZI - BARI - (B10I24000000002); 2024-06-15 UNIONE DEI COMUNI VALDICHIANA SENESE (D99I24000270002); 2025-02-15 COMUNE DI ROCCAMONFINA - CASERTA - (G59I24001580001).
Tenders with no signal (misses): [ted:683282-2026](https://ted.europa.eu/en/notice/-/detail/683282-2026) 2026-10-05; [ted:683307-2026](https://ted.europa.eu/en/notice/-/detail/683307-2026) 2026-10-05; [ted:680699-2026](https://ted.europa.eu/en/notice/-/detail/680699-2026) 2026-10-02.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-02 to 2026-10-05; plus lab/corpus_extra/w4-asset-age-it-anac-cig-vehicle-fleets-holdout.jsonl (332 tenders). Thresholds: lab/bench.py, top of file.

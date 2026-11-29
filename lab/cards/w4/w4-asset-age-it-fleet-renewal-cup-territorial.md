# DEAD: Italy: project code held by a municipality, province, metropolitan city or region to buy buses, trains, fire vehicles or ambulances -> vehicle tender lot under a non-direct procedure quoting the code

**Idea.** A project code (CUP) registered as "purchase of goods" for buses, trains, fire vehicles or ambulances is a dated public promise to buy vehicles: the body has the money line and must quote the code in every lot it buys under it. Most of the 2021-2022 codes are fleet-renewal lines of the recovery plan (M2C2 4.4.1 buses, 4.4.2 regional trains, 4.4.3 fire vehicles) and of the national sustainable-mobility plan. This file keeps only codes held by a municipality, province, metropolitan city or region: these bodies register the code when the grant is assigned, before they buy; transport companies and ministries often register it after the contract.
**Rule.** If a municipality, province, metropolitan city or region registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: DEAD.** not ahead of the tender: 52% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 303 in the file, 303 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 40 of 303 (95% interval 9.8% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 43% (organisation level; after the signal: 88%; n=278) |
| Baseline 2: matched organisations without the signal | 78% (272 control organisations) |
| Same organisations, same length of time just before the signal | 82% |
| Lift over random days | 2.05 (95% interval 1.78 to 2.37) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.13 (95% interval 1.05 to 1.22) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 105 of 179 codes ever seen in a notice |
| Lead time (signal to tender) | median 273.0 days; middle half 187.5 to 434.0; 100% at least 30 days ahead (n=40) |
| Real tenders in scope | 5539; caught 22 (0.4%); missed 5517 |
| Of those in Viran's dataset | 29 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 303 | 7.6% (23) | 0.2% (11 of 5539) | 1.86 |
| balanced | 540 | 303 | 13% (40) | 0.4% (22 of 5539) | 2.05 |
| wide | 1095 | 71 | 32% (23) | 0.5% (29 of 5539) | 2.47 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 303 scoreable signals (need 30)
- FAIL **hit rate**: 13%, 95% interval 9.8% to 17% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 76 of 118 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.05 (95% interval 1.78 to 2.37) over a baseline of 43%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 52% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 273.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-12-19: before 19% (14 of 72), after 11% (26 of 231)

## Leakage
- Signals with any linked tender: 118. Tender on or before the signal (and none after): 61. Same procedure as the signal: 0. Share not ahead: 52%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 303. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 179; already in a notice on or before the signal date: 105; only ever in awards, direct awards or prior notices (no call): 61.

## Out of time
- cut 2023-12-19: before 19% (14 of 72), after 11% (26 of 231). Holds.

## Organisations
- 146 organisations in the signals, 139 found as buyers in the corpus (10 exact name, 28 by name inside name, 2 by key words, 99 by national id); 7 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-20: COMUNE DI CREMONA - CR -, AUTOBUS AD EMISSIONI ZERO CON ALIMENTAZIONE ELETTRICA O AD IDROGENO E INFRASTRUTTURE DI SUPPORTO ALL'ALIMENTAZIONE*VIA POSTUMIA*AUTOBUS ELETTRICI O AD IDROGENO E REALIZZAZIONE RELATIVE INFRASTRUTTURE DI SUPPORTO ALL'ALIMENTAZIONE [bus] (D10J22000000001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/D10J22000000001)  
  **Predicted** If a municipality, province, metropolitan city or region registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2023-07-25, 431 days later: ARRIVA ITALIA S.R.L., FORNITURA DI AUTOBUS DA 10,5M A TRAZIONE ELETTRICA. [anac:9971418272:D10J22000000001](https://dettaglio-cig.anticorruzione.it/cig/9971418272)
- **Saw** 2022-05-20: REGIONE AUTONOMA VALLE D'AOSTA, ACQUISTO DI N. 2 AUTOBUS PER IL TRASPORTO PUBBLICO LOCALE NEL COMUNE DI AOSTA*VIA REGIONE VALLE D'AOSTA*2 AUTOBUS [bus] (B79J21038730008). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/B79J21038730008)  
  **Predicted** If a municipality, province, metropolitan city or region registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2023-10-16, 514 days later: SVAP S.R.L., PROCEDURA APERTA PER L'AFFIDAMENTO DELLA FORNITURA N^ 2 AUTOBUS ALIMENTATI AD IDROGENO DESTINATI AL SERVIZIO DI TRASPORTO PUBBLICO LOCALE (TPL). [anac:A00DCA126B:B79J21038730008](https://dettaglio-cig.anticorruzione.it/cig/A00DCA126B)
- **Saw** 2024-02-14: REGIONE AUTONOMA VALLE D'AOSTA, DIPARTIMENTO TRASPORTI E MOBILITÀ SOSTENIBILE*VIA LOC AUTOPORTO 32*AUTOBUS BASSA EMISSIONE [bus] (B59I22003710001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/B59I22003710001)  
  **Predicted** If a municipality, province, metropolitan city or region registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-11-06, 266 days later: SVAP S.R.L., PROCEDURA APERTA AI SENSI DELL'ART. 71 DEL D.LGS. 36/2023, PER LA FORNITURA DI N. 4 AUTOBUS URBANI CLASSE I FINO A 9,70 METRI AD ALIMENTAZIONE ESCLUSIVAMENTE ELETTRICA DA DESTINARE AL SERVIZIO DI TRAPORTO PUBBLICO LOCALE. CUP – B59I22003710001. [anac:B41CB080C7:B59I22003710001](https://dettaglio-cig.anticorruzione.it/cig/B41CB080C7)
- **Saw** 2024-02-14: COMUNE DI TRANI - BARI -, ACQUISTO SCUOLA BUS ALIMENTAZIONE ELETTRICA*VIA TENENTE MORRICO, 2*N. 3 SCUOLA BUS ALIMENTAZIONE ELETTRICA [bus] (C70I23000060001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/C70I23000060001)  
  **Predicted** If a municipality, province, metropolitan city or region registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-08-09, 177 days later: COMUNE DI TRANI, PROCEDURA APERTA AI SENSI DELL'ART. 71 DEL D.LGS. 36/2023 PER LA FORNITURA DI N. 3 SCUOLABUS ELETTRICI PER IL TRASPORTO DI ALUNNI DELLE SCUOLE DELL'INFANZIA, PRIMARIE E SECONDARIE DI PRIMO GRADO E DELLE RELATIVE INFRASTRUTTURE DI RICARICA. [anac:B2BDA4793A:C70I23000060001](https://dettaglio-cig.anticorruzione.it/cig/B2BDA4793A)
- **Saw** 2024-02-14: COMUNE DI VERONA - VERONA -, TRASPORTO PUBBLICO LOCALE*INTERO TERRITORIO COMUNALE*AUTOBUS ELETTRICI E RELATIVE INFRASTRUTTURE DI RICARICA [bus] (I30J20000010001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/I30J20000010001)  
  **Predicted** If a municipality, province, metropolitan city or region registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-06-05, 112 days later: AZIENDA TRASPORTI VERONA SRL IN SIGLA ATV SRL, PROCEDURA RISTRETTA AI SENSI DELL'ART. 156 DEL D.LGS. N. 36/2023 PER LA FORNITURA DI N. 8 AUTOBUS URBANI, 12 MT CIRCA, AD ALIMENTAZIONE ELETTRICA IN UN UNICO LOTTO (OLTRE POSSIBILI OPZIONI). [anac:B1FE5B2D24:I30J20000010001](https://dettaglio-cig.anticorruzione.it/cig/B1FE5B2D24)

Signals with no tender (false alarms): 2024-02-14 CITTA' METROPOLITANA DI VENEZIA (B10J21000000001); 2024-02-14 REGIONE ABRUZZO (C90I22000000002); 2022-05-20 COMUNE DI CAGLIARI - CA - (G20J22000000006).
Tenders with no signal (misses): [ted:749250-2026](https://ted.europa.eu/en/notice/-/detail/749250-2026) 2026-10-29; [ted:749452-2026](https://ted.europa.eu/en/notice/-/detail/749452-2026) 2026-10-29; [ted:749997-2026](https://ted.europa.eu/en/notice/-/detail/749997-2026) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-03-28 to 2026-10-29; plus lab/corpus_extra/w4-asset-age-it-anac-cig-vehicle-fleets.jsonl (1475 tenders). Thresholds: lab/bench.py, top of file.

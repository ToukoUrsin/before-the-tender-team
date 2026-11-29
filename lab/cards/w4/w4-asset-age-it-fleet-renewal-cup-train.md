# PARTIAL: Italy: project code to buy trains -> vehicle tender lot under a non-direct procedure quoting the code

**Idea.** A project code (CUP) registered as "purchase of goods" for buses, trains, fire vehicles or ambulances is a dated public promise to buy vehicles: the body has the money line and must quote the code in every lot it buys under it. Most of the 2021-2022 codes are fleet-renewal lines of the recovery plan (M2C2 4.4.1 buses, 4.4.2 regional trains, 4.4.3 fire vehicles) and of the national sustainable-mobility plan.
**Rule.** If a public body or transport company registers a project code to buy trains, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: PARTIAL.** fails: hit rate (3.7%, 95% interval 1.5% to 9.2% (lower end must reach 10%)); fails: the code is not in tenders before the signal (5 of 9 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.01 (95% interval 1.59 to 2.53) over a baseline of 47%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (44% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2023-12-19: before 7.0% (3 of 43), after 1.6% (1 of 64))

| | |
|---|---|
| Signals | 107 in the file, 107 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 3.7%: 4 of 107 (95% interval 1.5% to 9.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | 47% (organisation level; after the signal: 94%; n=86) |
| Baseline 2: matched organisations without the signal | 87% (97 control organisations) |
| Same organisations, same length of time just before the signal | 93% |
| Lift over random days | 2.01 (95% interval 1.59 to 2.53) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.08 (95% interval 0.98 to 1.19) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 24 of 33 codes ever seen in a notice |
| Lead time (signal to tender) | median 290.5 days; middle half 170.0 to 373.5; 75% at least 30 days ahead (n=4) |
| Real tenders in scope | 2980; caught 5 (0.2%); missed 2975 |
| Of those in Viran's dataset | 14 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 107 | 2.8% (3) | 0.1% (3 of 2980) | 1.89 |
| balanced | 540 | 107 | 3.7% (4) | 0.2% (5 of 2980) | 2.01 |
| wide | 1095 | 40 | 7.5% (3) | 0.2% (5 of 2980) | 2.03 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 107 scoreable signals (need 30)
- FAIL **hit rate**: 3.7%, 95% interval 1.5% to 9.2% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 5 of 9 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.01 (95% interval 1.59 to 2.53) over a baseline of 47%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 44% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 290.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-19: before 7.0% (3 of 43), after 1.6% (1 of 64)

## Leakage
- Signals with any linked tender: 9. Tender on or before the signal (and none after): 4. Same procedure as the signal: 0. Share not ahead: 44%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 107. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 33; already in a notice on or before the signal date: 24; only ever in awards, direct awards or prior notices (no call): 24.

## Out of time
- cut 2023-12-19: before 7.0% (3 of 43), after 1.6% (1 of 64). Does not hold.

## Organisations
- 27 organisations in the signals, 24 found as buyers in the corpus (8 exact name, 1 by name inside name, 0 by key words, 15 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-20: ARST S.P.A., ACQUISTO DI MATERIALE ROTABILE AD IDROGENO DA DESTINARE ALLA LINEA FERROVIARIA SASSARI-ALGHERO E SASSARI -SORSO*LINEA FERROVIARIA SASSARI-ALGHERO E SASSARI-SORSO*ACQUISTO DI MATERIALE ROTABILE AD IDROGENO [train] (F50J21000020001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/F50J21000020001)  
  **Predicted** If a public body or transport company registers a project code to buy trains, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2022-12-28, 222 days later: ARST S.P.A., PROCEDURA APERTA, AI SENSI DELL'ARTICOLO 123, COMMA 1 E ARTICOLO 60 DEL D.LGS. N. 50/2016, PER L'APPALTO DELLA FORNITURA DI N.1 UNITÀ DI TRAZIONE (UDT) BIDIREZIONALE, A TRAZIONE ELETTRICA AD ALIMENTAZIONE A GAS IDROGENO, DA UTILIZZARE SULLE LINEE FERROVIARIE A SCARTAMENTO DI 950 MM DI ARST S.P.A. GARA N, 157/2022. [anac:95466321F3:F50J21000020001](https://dettaglio-cig.anticorruzione.it/cig/95466321F3)
- **Saw** 2022-05-20: TRENITALIA S.P.A., TRENITALIA SPA - DIREZIONE BUSINESS IC*PIAZZA CROCCE ROSSA 1*MATERIALE ROTABILE - NUOVE CARROZZE INTERCITY NOTTE [train] (D50J21000110006). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/D50J21000110006)  
  **Predicted** If a public body or transport company registers a project code to buy trains, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2022-06-03, 14 days later: Trenitalia S.p.A. - Direzione Acquisti, Acquisto Carrozze Notte per il Servizio Intercity di Trenitalia. [ted:302830-2022](https://ted.europa.eu/en/notice/-/detail/302830-2022)
- **Saw** 2023-06-05: REGIONE AUTONOMA VALLE D'AOSTA, FORNITURA DI N. 4 TRENI ELETTRICI A SERVIZIO DEL TRASPORTO FERROVIARIO DELLA REGIONE AUTONOMA VALLE DAOSTA*REGIONE VALLE D'AOSTA*FORNITURA DI N. 4 TRENI ELETTRICI [train] (B60J21000010003). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/B60J21000010003)  
  **Predicted** If a public body or transport company registers a project code to buy trains, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2024-11-26.  
  **Happened** 2024-07-26, 417 days later: REGIONE AUTONOMA VALLE D AOSTA, FORNITURA DI ULTERIORI DUE TRENI ELETTRICI A SERVIZIO DEL TRASPORTO FERROVIARIO DELLA REGIONE AUTONOMA VALLE D'AOSTA. [anac:B29D619235:B60J21000010003](https://dettaglio-cig.anticorruzione.it/cig/B29D619235)
- **Saw** 2024-02-14: soggetto privato (holder name masked in OpenCUP), FORNITURA DI N° 8 LOCOMOTORI FERROVIARI PER LE LINEE GESTITE DA ENTE AUTONOMO VOLTURNO SRL - SCARTAMENTO ORDINARIO E RIDOTTO*CAMPANIA*NUOVI LOCOMOTORI FERROVIARI [train] (F60F22000000006). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/F60F22000000006)  
  **Predicted** If a public body or transport company registers a project code to buy trains, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2025-02-07, 359 days later: ENTE AUTONOMO VOLTURNO SRL, APPALTO PER L'AFFIDAMENTO DELLA FORNITURA DI N. 8 LOCOMOTORI A BASSO IMPATTO AMBIENTALE PER MOVIMENTAZIONE IN IMPIANTI INDUSTRIALI E RECUPERO IN LINEA DI CONVOGLI FERROVIARI . [anac:B583C76815:F60F22000000006](https://dettaglio-cig.anticorruzione.it/cig/B583C76815)

Signals with no tender (false alarms): 2023-12-19 SOCIETÀ UNICA ABRUZZESE DI TRASPORTO TUA S.P.A. (B20F23000000005); 2022-05-20 soggetto privato (holder name masked in OpenCUP) (D30F22000050008); 2024-02-14 PRESIDENZA DEL CONSIGLIO DEI MINISTRI (E30F99000000001).
Tenders with no signal (misses): [ted:749250-2026](https://ted.europa.eu/en/notice/-/detail/749250-2026) 2026-10-29; [ted:750161-2026](https://ted.europa.eu/en/notice/-/detail/750161-2026) 2026-10-29; [ted:745526-2026](https://ted.europa.eu/en/notice/-/detail/745526-2026) 2026-10-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-03-28 to 2026-10-29; plus lab/corpus_extra/w4-asset-age-it-anac-cig-vehicle-fleets.jsonl (1475 tenders). Thresholds: lab/bench.py, top of file.

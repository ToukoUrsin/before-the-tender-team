# DEAD: Italy: project code to buy trains -> any vehicle purchase lot quoting the code

**Idea.** A project code (CUP) registered as "purchase of goods" for buses, trains, fire vehicles or ambulances is a dated public promise to buy vehicles: the body has the money line and must quote the code in every lot it buys under it. Most of the 2021-2022 codes are fleet-renewal lines of the recovery plan (M2C2 4.4.1 buses, 4.4.2 regional trains, 4.4.3 fire vehicles) and of the national sustainable-mobility plan.
**Rule.** If a public body or transport company registers a project code to buy trains, expect a vehicle purchase lot of any procedure quoting the same code within 540 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: DEAD.** not ahead of the tender: 70% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 107 in the file, 107 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.5%: 8 of 107 (95% interval 3.8% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 44% (organisation level; after the signal: 94%; n=86) |
| Baseline 2: matched organisations without the signal | 89% (88 control organisations) |
| Same organisations, same length of time just before the signal | 98% |
| Lift over random days | 2.10 (95% interval 1.65 to 2.67) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.06 (95% interval 0.97 to 1.17) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 24 of 33 codes ever seen in a notice |
| Lead time (signal to tender) | median 264.0 days; middle half 176.8 to 319.2; 88% at least 30 days ahead (n=8) |
| Real tenders in scope | 3001; caught 7 (0.2%); missed 2994 |
| Of those in Viran's dataset | 14 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 107 | 6.5% (7) | 0.2% (5 of 3001) | 1.93 |
| balanced | 540 | 107 | 7.5% (8) | 0.2% (7 of 3001) | 2.10 |
| wide | 1095 | 40 | 18% (7) | 0.3% (8 of 3001) | 1.85 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 107 scoreable signals (need 30)
- FAIL **hit rate**: 7.5%, 95% interval 3.8% to 14% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 24 of 33 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.10 (95% interval 1.65 to 2.67) over a baseline of 44%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 70% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 264.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-19: before 16% (7 of 43), after 1.6% (1 of 64)

## Leakage
- Signals with any linked tender: 33. Tender on or before the signal (and none after): 23. Same procedure as the signal: 0. Share not ahead: 70%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 107. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 33; already in a notice on or before the signal date: 24; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2023-12-19: before 16% (7 of 43), after 1.6% (1 of 64). Does not hold.

## Organisations
- 27 organisations in the signals, 24 found as buyers in the corpus (8 exact name, 1 by name inside name, 0 by key words, 15 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-20: ARST S.P.A., ACQUISTO DI MATERIALE ROTABILE AD IDROGENO DA DESTINARE ALLA LINEA FERROVIARIA SASSARI-ALGHERO E SASSARI -SORSO*LINEA FERROVIARIA SASSARI-ALGHERO E SASSARI-SORSO*ACQUISTO DI MATERIALE ROTABILE AD IDROGENO [train] (F50J21000020001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/F50J21000020001)  
  **Predicted** If a public body or transport company registers a project code to buy trains, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2022-12-28, 222 days later: ARST S.P.A., PROCEDURA APERTA, AI SENSI DELL'ARTICOLO 123, COMMA 1 E ARTICOLO 60 DEL D.LGS. N. 50/2016, PER L'APPALTO DELLA FORNITURA DI N.1 UNITÀ DI TRAZIONE (UDT) BIDIREZIONALE, A TRAZIONE ELETTRICA AD ALIMENTAZIONE A GAS IDROGENO, DA UTILIZZARE SULLE LINEE FERROVIARIE A SCARTAMENTO DI 950 MM DI ARST S.P.A. GARA N, 157/2022. [anac:95466321F3:F50J21000020001](https://dettaglio-cig.anticorruzione.it/cig/95466321F3)
- **Saw** 2022-05-20: REGIONE AUTONOMA DELLA SICILIA, ACQUISTO DI NUOVI ETR DA DESTINARE AL TRASPORTO FERROVIARIO PASSEGGERI DELLA REGIONE SICILIANA - D.M. 319 DEL 09/08/2021, DEL MINISTERO DELLE INFRASTRUTTURE E DEI TRASPORTI, IN ATTUAZIONE DI QUANTO PREVISTO DAL PNRR  MISURA M2 C2  4.4.2*VIA INTERO TERRITORIO DELLA REGIONE SICIL [train] (G60F22000010001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G60F22000010001)  
  **Predicted** If a public body or transport company registers a project code to buy trains, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2023-03-22, 306 days later: REGIONE SICILIANA, ACQUISTO DI NUOVI ETR DA DESTINARE AL TRASPORTO FERROVIARIO PASSEGGERI DELLA REGIONE SICILIANA - D.M. 319 DEL 09/08/2021, DEL MINISTERO DELLE INFRASTRUTTURE E DEI TRASPORTI, IN ATTUAZIONE DI QUANTO PREVISTO DAL PNRR MISURA M2 C2 4.4.2*. [anac:9744327904:G60F22000010001](https://dettaglio-cig.anticorruzione.it/cig/9744327904)
- **Saw** 2022-05-20: TRENITALIA S.P.A., TRENITALIA SPA - DIREZIONE BUSINESS IC*PIAZZA CROCCE ROSSA 1*MATERIALE ROTABILE - NUOVE CARROZZE INTERCITY NOTTE [train] (D50J21000110006). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/D50J21000110006)  
  **Predicted** If a public body or transport company registers a project code to buy trains, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2022-06-03, 14 days later: Trenitalia S.p.A. - Direzione Acquisti, Acquisto Carrozze Notte per il Servizio Intercity di Trenitalia. [ted:302830-2022](https://ted.europa.eu/en/notice/-/detail/302830-2022)
- **Saw** 2023-01-01: TRENTINO TRASPORTI S.P.A., ACQUISTO DI TRENI AD ALIMENTAZIONE ELETTRICA O AD IDROGENO PER IL RINNOVO DELLE FLOTTE DEL MATERIALE ROTABILE FERROVIARIO UTILIZZATO PER SERVIZI DI TRASPORTO REGIONALE DI INTERESSE DELLE REGIONI E PROVINCE AUTONOME*TRENTINO*ACQUISTO DI TRENI AD ALIMENTAZIONE ELETTRICA O AD IDROGE [train] (J40J21000090003). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/J40J21000090003)  
  **Predicted** If a public body or transport company registers a project code to buy trains, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2024-06-24.  
  **Happened** 2023-06-23, 173 days later: TRENTINO TRASPORTI S.P.A., FORNITURA DI N. 1 (UN) TRENO A MEDIA CAPACITÀ DI TIPO BIDIREZIONALE, A TRAZIONE ELETTRICA, MONOPIANO, COMPOSIZIONE BLOCCATA, POTENZA DISTRIBUITA (EMU) E VELOCITÀ MASSIMA PARI A 160 KM/H, DA UTILIZZARSI PER IL SERVIZIO DI TRASPORTO PASSEGGERI REGIONALE SU LINEE CONVENZIONALI A 3 KV IN CORRENTE CONTINUA DELL'INFRASTRUTTURA FERROVIARIA RFI. [anac:99013726A7:J40J21000090003](https://dettaglio-cig.anticorruzione.it/cig/99013726A7)
- **Saw** 2024-02-14: soggetto privato (holder name masked in OpenCUP), FORNITURA DI N° 8 LOCOMOTORI FERROVIARI PER LE LINEE GESTITE DA ENTE AUTONOMO VOLTURNO SRL - SCARTAMENTO ORDINARIO E RIDOTTO*CAMPANIA*NUOVI LOCOMOTORI FERROVIARI [train] (F60F22000000006). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/F60F22000000006)  
  **Predicted** If a public body or transport company registers a project code to buy trains, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2025-02-07, 359 days later: ENTE AUTONOMO VOLTURNO SRL, APPALTO PER L'AFFIDAMENTO DELLA FORNITURA DI N. 8 LOCOMOTORI A BASSO IMPATTO AMBIENTALE PER MOVIMENTAZIONE IN IMPIANTI INDUSTRIALI E RECUPERO IN LINEA DI CONVOGLI FERROVIARI . [anac:B583C76815:F60F22000000006](https://dettaglio-cig.anticorruzione.it/cig/B583C76815)

Signals with no tender (false alarms): 2023-12-19 SOCIETÀ UNICA ABRUZZESE DI TRASPORTO TUA S.P.A. (B20F23000000005); 2022-05-20 soggetto privato (holder name masked in OpenCUP) (D30F22000050008); 2024-02-14 PRESIDENZA DEL CONSIGLIO DEI MINISTRI (E19F05000040001).
Tenders with no signal (misses): [ted:749250-2026](https://ted.europa.eu/en/notice/-/detail/749250-2026) 2026-10-29; [ted:750161-2026](https://ted.europa.eu/en/notice/-/detail/750161-2026) 2026-10-29; [ted:745526-2026](https://ted.europa.eu/en/notice/-/detail/745526-2026) 2026-10-28.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-03-28 to 2026-10-29; plus lab/corpus_extra/w4-asset-age-it-anac-cig-vehicle-fleets.jsonl (1475 tenders). Thresholds: lab/bench.py, top of file.

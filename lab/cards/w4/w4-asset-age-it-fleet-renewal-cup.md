# DEAD: Italy: project code to buy buses, trains, fire vehicles or ambulances -> vehicle tender lot under a non-direct procedure quoting the code

**Idea.** A project code (CUP) registered as "purchase of goods" for buses, trains, fire vehicles or ambulances is a dated public promise to buy vehicles: the body has the money line and must quote the code in every lot it buys under it. Most of the 2021-2022 codes are fleet-renewal lines of the recovery plan (M2C2 4.4.1 buses, 4.4.2 regional trains, 4.4.3 fire vehicles) and of the national sustainable-mobility plan.
**Rule.** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: DEAD.** not ahead of the tender: 70% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 1017 in the file, 1017 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.6%: 87 of 1017 (95% interval 7.0% to 10%) |
| Baseline 1: same organisations, random days away from the signal's own window | 44% (organisation level; after the signal: 87%; n=704) |
| Baseline 2: matched organisations without the signal | 76% (501 control organisations) |
| Same organisations, same length of time just before the signal | 85% |
| Lift over random days | 1.98 (95% interval 1.81 to 2.16) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.15 (95% interval 1.09 to 1.20) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 490 of 611 codes ever seen in a notice |
| Lead time (signal to tender) | median 280.0 days; middle half 148.5 to 408.0; 92% at least 30 days ahead (n=87) |
| Real tenders in scope | 10263; caught 80 (0.8%); missed 10183 |
| Of those in Viran's dataset | 59 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1017 | 5.1% (52) | 0.5% (52 of 10263) | 1.88 |
| balanced | 540 | 1017 | 8.6% (87) | 0.8% (80 of 10263) | 1.98 |
| wide | 1095 | 170 | 28% (47) | 1.0% (105 of 10263) | 2.16 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1017 scoreable signals (need 30)
- FAIL **hit rate**: 8.6%, 95% interval 7.0% to 10% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 305 of 386 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.98 (95% interval 1.81 to 2.16) over a baseline of 44%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 70% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 280.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-19: before 21% (37 of 180), after 6.0% (50 of 837)

## Leakage
- Signals with any linked tender: 386. Tender on or before the signal (and none after): 272. Same procedure as the signal: 0. Share not ahead: 70%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 1017. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 611; already in a notice on or before the signal date: 490; only ever in awards, direct awards or prior notices (no call): 225.

## Out of time
- cut 2023-12-19: before 21% (37 of 180), after 6.0% (50 of 837). Does not hold.

## Organisations
- 270 organisations in the signals, 243 found as buyers in the corpus (31 exact name, 40 by name inside name, 17 by key words, 155 by national id); 27 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-20: ARST S.P.A., FORNITURA DI AUTOBUS AD ALIMENTAZIONE A METANO, ELETTRICA O AD IDROGENO E RELATIVE INFRASTRUTTURE DI ALIMENTAZIONE DA DESTINARE AI SERVIZI EXTRAURBANI E SUBURBANI*REGIONE SARDEGNA*AUTOBUS AD ALIMENTAZIONE A METANO, ELETTRICA O AD IDROGENO E RELATIVE INFRASTRUTTURE DI ALIMENTAZION [bus] (F70J21000060001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/F70J21000060001)  
  **Predicted** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2022-10-07, 140 days later: ARST S.P.A., FORNITURA N^ 3 AUTOBUS ALLESTIMENTO SUBURBANO 'LUNGHI' AD ALIMENTAZIONE A GAS IDROGENO. [anac:9433426566:F70J21000060001](https://dettaglio-cig.anticorruzione.it/cig/9433426566)
- **Saw** 2022-05-20: soggetto privato (holder name masked in OpenCUP), ACQUISTO AUTOBUS A TRAZIONE ELETTRICA E ACQUISTO E REALIZZAZIONE DI INFRASTRUTTURE DI RICARICA PER AUTOBUS A TRAZIONE ELETTRICA*AREA URBANA DI TORINO*AUTOBUS E INFRASTRUTTURE DI RICARICA AUTOBUS A TRAZIONE ELETTRICA [bus] (J10J22000000001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/J10J22000000001)  
  **Predicted** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2023-09-22, 490 days later: GRUPPO TORINESE TRASPORTI SPA, APPALTO N. 162/2023 AFFIDAMENTO ACCORDO QUADRO PER L'ACQUISTO DI AUTOBUS URBANI 7 METRI CIRCA A TRAZIONE ELETTRICA E APPARATIDI RICARICA. [anac:A012332E1D:J10J22000000001](https://dettaglio-cig.anticorruzione.it/cig/A012332E1D)
- **Saw** 2024-02-14: REGIONE ABRUZZO, ACQUISTO MATERIALE ROTABILE SU GOMMA*VIA LEONARDO DA VINCI, 6*AUTOBUS [bus] (C90B22000030001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/C90B22000030001)  
  **Predicted** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-11-20, 280 days later: SOCIETA' UNICA ABRUZZESE DI TRASPORTO S.P.A. UNIPERSONALE, FORNITURA DI N. 8 AUTOBUS URBANI CNG 12 M NUOVI DI FABBRICA IN PRONTA CONSEGNA PER IMMA-TRICOLAZIONE ENTRO IL 31.12.2024. [anac:B458D9EAA2:C90B22000030001](https://dettaglio-cig.anticorruzione.it/cig/B458D9EAA2)
- **Saw** 2024-02-14: soggetto privato (holder name masked in OpenCUP), FORNITURA DI N. 55 AUTOBUS NUOVI A METANO - BACINO DI PIACENZA*VIA COMUNE DI PIACENZA*FORNITURA DI N. 55 AUTOBUS NUOVI A METANO - BACINO DI PIACENZA [bus] (H30J20000030009). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/H30J20000030009)  
  **Predicted** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2025-03-28, 408 days later: SOCIETA EMILIANA TRASPORTI AUTOFILOVIARI S.P.A., LOTTO 6 E - FORNITURA DI N. 21 AUTOBUS DI CUI 15 OPZIONALI, INCLUSA OPZIONE RICAMBI, CLASSE II, LUNGHEZZA M. 10,5, CON ALIMENTAZIONE DIESEL; ALLESTIMENTO CON POSTO TH. [anac:B63C5CE53C:H30J20000030009](https://dettaglio-cig.anticorruzione.it/cig/B63C5CE53C)
- **Saw** 2024-02-14: soggetto privato (holder name masked in OpenCUP), BUS A BASSO IMPATTO AMBIENTALE E RELATIVE INFRASTRUTTURE DI ALIMENTAZIONE*BACINO BOLOGNESE E FERRARESE*AUTOBUS PER TPL SU GOMMA A BASSO IMPATTO AZIENDALE [bus] (H10J21000020008). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/H10J21000020008)  
  **Predicted** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-03-26, 41 days later: TPER S.P.A., FORNITURA DI N.10 AUTOBUS LUNGHEZZA 12 METRI, (+ MAX. N.60 OPZIONALI), 2 PORTE, ALLESTIMENTO CON POSTO TH - CODICE DELLA STRADA M3 - REGOLAMENTO UN/ECE107/2010 - UN/ECE N.134, CLASSE I, SISTEMA DI TRAZIONE TIPO: -OVC-FCHV (OFF-VEHICLE-CHARGING - FUEL CELL HYDROGEN VEHICLE) -NOVC-FCHV (NOT-OFF-VEHICLE-CHARGING - FUEL CELL HYDROGEN VEHICLE) DRIVE-LINE COMPLETAMENTE ELETTRICA CON FUEL-CELL ALIMENTATA A IDROGENO STOCCATO A BORDO IN FORMA COMPRESSA (CGH2), INCLUSI RICA. [anac:B0F7CDA7CA:H10J21000020008](https://dettaglio-cig.anticorruzione.it/cig/B0F7CDA7CA)

Signals with no tender (false alarms): 2024-02-14 soggetto privato (holder name masked in OpenCUP) (B10B21000000007); 2024-02-14 BRISTOL AUTOSERVIZI S.RL. (D70J20000000009); 2024-02-14 soggetto privato (holder name masked in OpenCUP) (G89J20001550002).
Tenders with no signal (misses): [ted:749197-2026](https://ted.europa.eu/en/notice/-/detail/749197-2026) 2026-10-29; [ted:749250-2026](https://ted.europa.eu/en/notice/-/detail/749250-2026) 2026-10-29; [ted:749452-2026](https://ted.europa.eu/en/notice/-/detail/749452-2026) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-03-28 to 2026-10-29; plus lab/corpus_extra/w4-asset-age-it-anac-cig-vehicle-fleets.jsonl (1475 tenders). Thresholds: lab/bench.py, top of file.

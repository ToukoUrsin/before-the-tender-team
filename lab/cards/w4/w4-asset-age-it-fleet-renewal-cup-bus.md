# DEAD: Italy: project code to buy buses -> vehicle tender lot under a non-direct procedure quoting the code

**Idea.** A project code (CUP) registered as "purchase of goods" for buses, trains, fire vehicles or ambulances is a dated public promise to buy vehicles: the body has the money line and must quote the code in every lot it buys under it. Most of the 2021-2022 codes are fleet-renewal lines of the recovery plan (M2C2 4.4.1 buses, 4.4.2 regional trains, 4.4.3 fire vehicles) and of the national sustainable-mobility plan.
**Rule.** If a public body or transport company registers a project code to buy buses, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: DEAD.** not ahead of the tender: 68% of linked signals have the tender on or before the signal or in the same procedure

| | |
|---|---|
| Signals | 770 in the file, 770 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.7%: 75 of 770 (95% interval 7.8% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 40% (organisation level; after the signal: 84%; n=483) |
| Baseline 2: matched organisations without the signal | 70% (402 control organisations) |
| Same organisations, same length of time just before the signal | 81% |
| Lift over random days | 2.07 (95% interval 1.85 to 2.33) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.20 (95% interval 1.12 to 1.29) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 384 of 486 codes ever seen in a notice |
| Lead time (signal to tender) | median 281.0 days; middle half 168.0 to 408.0; 95% at least 30 days ahead (n=75) |
| Real tenders in scope | 6322; caught 69 (1.1%); missed 6253 |
| Of those in Viran's dataset | 30 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 770 | 5.6% (43) | 0.7% (46 of 6322) | 1.91 |
| balanced | 540 | 770 | 9.7% (75) | 1.1% (69 of 6322) | 2.07 |
| wide | 1095 | 120 | 35% (42) | 1.5% (94 of 6322) | 1.99 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 770 scoreable signals (need 30)
- FAIL **hit rate**: 9.7%, 95% interval 7.8% to 12% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 243 of 316 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.07 (95% interval 1.85 to 2.33) over a baseline of 40%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 68% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 281.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-19: before 26% (32 of 122), after 6.6% (43 of 648)

## Leakage
- Signals with any linked tender: 316. Tender on or before the signal (and none after): 215. Same procedure as the signal: 0. Share not ahead: 68%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 770. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 486; already in a notice on or before the signal date: 384; only ever in awards, direct awards or prior notices (no call): 170.

## Out of time
- cut 2023-12-19: before 26% (32 of 122), after 6.6% (43 of 648). Does not hold.

## Organisations
- 225 organisations in the signals, 200 found as buyers in the corpus (23 exact name, 38 by name inside name, 15 by key words, 124 by national id); 25 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-20: soggetto privato (holder name masked in OpenCUP), ACQUISTO AUTOBUS A TRAZIONE ELETTRICA E ACQUISTO E REALIZZAZIONE DI INFRASTRUTTURE DI RICARICA PER AUTOBUS A TRAZIONE ELETTRICA*AREA URBANA DI TORINO*AUTOBUS E INFRASTRUTTURE DI RICARICA AUTOBUS A TRAZIONE ELETTRICA [bus] (J10J22000000001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/J10J22000000001)  
  **Predicted** If a public body or transport company registers a project code to buy buses, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2023-11-11.  
  **Happened** 2023-09-22, 490 days later: GRUPPO TORINESE TRASPORTI SPA, APPALTO N. 162/2023 AFFIDAMENTO ACCORDO QUADRO PER L'ACQUISTO DI AUTOBUS URBANI 7 METRI CIRCA A TRAZIONE ELETTRICA E APPARATIDI RICARICA. [anac:A012332E1D:J10J22000000001](https://dettaglio-cig.anticorruzione.it/cig/A012332E1D)
- **Saw** 2024-02-14: COMUNE DI NOVARA - NO -, COMUNE DI NOVARA*VIA GENERALI*AUTOBUS PER IL TRASPORTO PUBBLICO LOCALE - PIANO STRATEGICO DELLA MOBILITÀ SOSTENIBILE - 2020 [bus] (F10J20000000001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/F10J20000000001)  
  **Predicted** If a public body or transport company registers a project code to buy buses, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-11-21, 281 days later: SUN S.P.A., FORNITURA DI N. 2 AUTOSNODATI URBANI 18 METRI CA, CLASSE I, A PIANALE INTEGRALMENTE RIBASSATO, ALIMENTATI A METANO DESTINATI AL TRASPORTO PUBBLICO LOCALE. [anac:B463515CE6:F10J20000000001](https://dettaglio-cig.anticorruzione.it/cig/B463515CE6)
- **Saw** 2024-02-14: AGENZIA CAMPANA PER LA MOBILITÀ SOSTENIBILE, ACQUISTO AUTOBUS PER SERVIZI DI LINEA*VIA G. PORZIO CENTRO DIREZIONALE ISOLA C3*AUTOBUS [bus] (B20A20000040001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/B20A20000040001)  
  **Predicted** If a public body or transport company registers a project code to buy buses, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-07-26, 163 days later: AGENZIA CAMPANA PER LA MOBILITA , LE INFRASTRUTTURE E LE RETI ACAMIR, GARA EUROPEA A PROCEDURA TELEMATICA APERTA AI SENSI DELLART.71 DEL D. LGS. 36/2023 AVENTE AD OGGETTO, L'AGGIUDICAZIONE, CON IL CRITERIO DELL'EOPV, SULLA BASE DEL MIGLIOR RAPPORTO QUALITÃ /PREZZO, DI UN ACCORDO QUADRO CON UN UNICO OPERATORE ECONOMICO PER L'AFFIDAMENTO DELLA FORNITURA, IN ACQUISTO, DI AUTOBUS NUOVI DI FABBRICA ALIMENTATI A GASOLIO DI CATEGORIA M3, CLASSE II, DI LUNGHEZZA COMPRESA TRA 7,70M E 8,30M, DA DESTINARE AI SERVIZI MINIMI DI TRASPORTO PUBBLICO DI LINEA DELLA REGIONE CAMPANIA.. [anac:B29804D4F0:B20A20000040001](https://dettaglio-cig.anticorruzione.it/cig/B29804D4F0)
- **Saw** 2024-02-14: soggetto privato (holder name masked in OpenCUP), FORNITURA DI N. 55 AUTOBUS NUOVI A METANO - BACINO DI PIACENZA*VIA COMUNE DI PIACENZA*FORNITURA DI N. 55 AUTOBUS NUOVI A METANO - BACINO DI PIACENZA [bus] (H30J20000030009). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/H30J20000030009)  
  **Predicted** If a public body or transport company registers a project code to buy buses, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2025-03-28, 408 days later: SOCIETA EMILIANA TRASPORTI AUTOFILOVIARI S.P.A., LOTTO 6 E - FORNITURA DI N. 21 AUTOBUS DI CUI 15 OPZIONALI, INCLUSA OPZIONE RICAMBI, CLASSE II, LUNGHEZZA M. 10,5, CON ALIMENTAZIONE DIESEL; ALLESTIMENTO CON POSTO TH. [anac:B63C5CE53C:H30J20000030009](https://dettaglio-cig.anticorruzione.it/cig/B63C5CE53C)
- **Saw** 2024-02-14: ARST S.P.A., FORNITURA AUTOBUS PER IL TRASPORTO PUBBLICO LOCALE E REGIONALE CON AUTOBUS CON TECNOLOGIE DI ALIMENTAZIONE INNOVATIVE*VIA POSADA 8/10 - CAGLIARI*FORNITURA AUTOBUS PER IL TRASPORTO URBANO ED EXTRAURBANO [bus] (F70J20000040001). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/F70J20000040001)  
  **Predicted** If a public body or transport company registers a project code to buy buses, expect a vehicle tender lot under a non-direct procedure (not a direct award, not a framework call-off) quoting the same code within 540 days. Window closes 2025-08-07.  
  **Happened** 2024-04-11, 57 days later: ARST S.P.A., FORNITURA DI N° 35 AUTOBUS CLASSE II (INTERURBANI) A TRAZIONE CON ALIMENTAZIONE IBRIDA (ELETTRICA-DIESEL), NUOVI DI FABBRICA E A PIANALE RIALZATO CON BAGAGLIERA. [anac:B12D3A5D89:F70J20000040001](https://dettaglio-cig.anticorruzione.it/cig/B12D3A5D89)

Signals with no tender (false alarms): 2024-02-14 soggetto privato (holder name masked in OpenCUP) (B10B21000000007); 2024-02-14 COMUNE DI CATANIA - CT - (D69J21016580001); 2024-02-14 soggetto privato (holder name masked in OpenCUP) (H30I22000010009).
Tenders with no signal (misses): [ted:749197-2026](https://ted.europa.eu/en/notice/-/detail/749197-2026) 2026-10-29; [ted:749250-2026](https://ted.europa.eu/en/notice/-/detail/749250-2026) 2026-10-29; [ted:749452-2026](https://ted.europa.eu/en/notice/-/detail/749452-2026) 2026-10-29.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-03-28 to 2026-10-29; plus lab/corpus_extra/w4-asset-age-it-anac-cig-vehicle-fleets.jsonl (1475 tenders). Thresholds: lab/bench.py, top of file.

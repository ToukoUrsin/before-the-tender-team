# PARTIAL: Italy: project code to buy buses, trains, fire vehicles or ambulances -> any vehicle purchase lot quoting the code (hold-out: codes of 2024 to April 2025)

**Idea.** A project code (CUP) registered as "purchase of goods" for buses, trains, fire vehicles or ambulances is a dated public promise to buy vehicles: the body has the money line and must quote the code in every lot it buys under it. HOLD-OUT FILE (codes of 2024 to April 2025). Most of the 2021-2022 codes are fleet-renewal lines of the recovery plan (M2C2 4.4.1 buses, 4.4.2 regional trains, 4.4.3 fire vehicles) and of the national sustainable-mobility plan.
**Rule.** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** OpenCUP open data (bulk file OpendataComplessivo.zip, national register of project codes)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (38 of 217 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.50 (95% interval 1.33 to 1.69) over a baseline of 58%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (14% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 344 in the file, 317 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 48%: 152 of 317 (95% interval 43% to 53%) |
| Baseline 1: same organisations, random days away from the signal's own window | 58% (organisation level; after the signal: 87%; n=234) |
| Baseline 2: matched organisations without the signal | 54% (301 control organisations) |
| Same organisations, same length of time just before the signal | 59% |
| Lift over random days | 1.50 (95% interval 1.33 to 1.69) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.63 (95% interval 1.43 to 1.85) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 38 of 217 codes ever seen in a notice |
| Lead time (signal to tender) | median 207.0 days; middle half 132.0 to 207.0; 93% at least 30 days ahead (n=152) |
| Real tenders in scope | 2638; caught 129 (4.9%); missed 2509 |
| Of those in Viran's dataset | 24 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 344 | 44% (153) | 4.7% (123 of 2638) | 1.62 |
| balanced | 540 | 317 | 48% (152) | 4.9% (129 of 2638) | 1.50 |
| wide | 1095 | 0 | n/a (0) | 5.8% (152 of 2638) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 317 scoreable signals (need 30)
- PASS **hit rate**: 48%, 95% interval 43% to 53% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 38 of 217 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.50 (95% interval 1.33 to 1.69) over a baseline of 58%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 332 of 344 dates are estimates; scored 0 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 14% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 207.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-15: before 48% (147 of 304), after 38% (5 of 13)

## Leakage
- Signals with any linked tender: 217. Tender on or before the signal (and none after): 30. Same procedure as the signal: 0. Share not ahead: 14%.
- Hits inside 7 days: 3 (2.0%). Signals dated by an archive copy or an estimate: 344. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 217; already in a notice on or before the signal date: 38; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-02-15: before 48% (147 of 304), after 38% (5 of 13). Holds.

## Organisations
- 188 organisations in the signals, 171 found as buyers in the corpus (14 exact name, 65 by name inside name, 3 by key words, 89 by national id); 17 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-08-15: AUTOGUIDOVIE SPA, FORNITURA AUTOBUS ALIMENTATI A METANO CON RELATIVO IMPIANTO DI RIFORNIMENTO (INCLUSE SPESE TECNICHE) DEDICATE AL TPL DI PAVIA*STRADA CAMPEGGI, 17 PAVIA*AUTOBUS ALIMENTATI A METANO E RELATIVO IMPIANTO DI RIFORNIMENTO (INCLUSE SPESE TECNICHE) [bus] (J10B24000030009). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/J10B24000030009)  
  **Predicted** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2026-02-06.  
  **Happened** 2024-12-19, 126 days later: AUTO GUIDOVIE ITALIANE SOCIETA' PER AZIONI ENUNCIABILE ANCHE, IN FORMA ABBREVIATA AUTOGUIDOVIE S.P.A. O AGI S.P.A., FORNITURA, IN SEGUITO AD ACCORDO QUADRO, DI 40 AUTOBUS A METANO CNG, NUOVI DI FABBRICA DI ULTIMA GENERAZIONE, DI CLASSE II, SECONDO IL REGOLAMENTO UNECE N. 107 E S.M.I. E REGOLAMENTO UE 2018/858 E S.M.I., DI LUNGHEZZA COMPRESA TRA 11.850 MM E 12.000 MM. [anac:B4EB81EF40:J10B24000030009](https://dettaglio-cig.anticorruzione.it/cig/B4EB81EF40)
- **Saw** 2024-08-15: COMUNE DI MONTE ISOLA - BRESCIA -, PER TPL*VIA SIVIANO*ACQUISTO DUE AUTOBUS [bus] (J90I24000010009). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/J90I24000010009)  
  **Predicted** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2026-02-06.  
  **Happened** 2025-03-20, 217 days later: COMUNE DI MONTE ISOLA, FORNITURA DI N. 2 AUTOBUS DI CLASSE A NUOVI DI FABBRICA, ALIMENTATI A GASOLIO, PER SERVIZI DI TRASPORTO PUBBLICO LOCALE. [anac:B61B5A28C2:J90I24000010009](https://dettaglio-cig.anticorruzione.it/cig/B61B5A28C2)
- **Saw** 2024-11-15: AUTOGUIDOVIE SPA, FORNITURA DI AUTOBUS CON ALIMENTAZIONE ELETTRICA PLUG-IN, NUOVI DI FABBRICA, DI ULTIMA GENERAZIONE, DI CLASSE I CONFORMI ALLA DIRETTIVA 2007/46CE, A PIANALE RIBASSATO, DI LUNGHEZZA COMPRESA TRA 11,850 MM E 12,450MM*VIA STRADA CAMPEGGI, 17 PAVIA*AUTOBUS ELETTRICI URBANI [bus] (J10B24000050009). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/J10B24000050009)  
  **Predicted** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2026-05-09.  
  **Happened** 2024-12-23, 38 days later: AUTO GUIDOVIE ITALIANE SOCIETA' PER AZIONI ENUNCIABILE ANCHE, IN FORMA ABBREVIATA AUTOGUIDOVIE S.P.A. O AGI S.P.A., FORNITURA, IN SEGUITO AD ACCORDO QUADRO, DI TRE AUTOBUS CON ALIMENTAZIONE ELETTRICA PLUG-IN, NUOVI DI FABBRICA, DI ULTIMA GENERAZIONE, DI CLASSE I CONFORMI ALLA DIRETTIVA 2007/46 CE, A PIANALE RIBASSATO, DI LUNGHEZZA COMPRESA TRA 11.850 MM E 12.450 MM DA ADIBIRE AL SERVIZIO DI T.P.L. DELL'URBANO DI PAVIA. [anac:B4F1FDCB9C:J10B24000050009](https://dettaglio-cig.anticorruzione.it/cig/B4F1FDCB9C)
- **Saw** 2025-02-15: COMUNE DI MONTEMILETTO - AVELLINO -, ACQUISTO SCUOLABUS ECOLOGICI*VIA ROMA 2*SCUOLABUS [bus] (B99I25000030009). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/B99I25000030009)  
  **Predicted** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2026-08-09.  
  **Happened** 2025-09-10, 207 days later: COMUNE DI MONTEMILETTO, COMUNE DI MONTEMILETTO - FORNITURA IN ACQUISTO, DI N. 1 SCUOLABUS NUOVO DI FABBRICA AD ALIMENTAZIONE ESCLUSIVAMENTE ELETTRICA DI CATEGORIA M3, DI LUNGHEZZA NON MAGGIORE DI 8 M, IDONEO PER LEFFETTUAZIONE DEI SERVIZI SU STRADE EXTRAURBANE, DA DESTINARE AL SERVIZIO DI TRASPORTO STUDENTI DELLE SCUOLE PRIMARIE E SECONDARIE DI 1° GRADO. . [anac:B82FAFF8E5:B99I25000030009](https://dettaglio-cig.anticorruzione.it/cig/B82FAFF8E5)
- **Saw** 2025-02-15: COMUNE DI PALOMONTE - SALERNO -, ACQUISTO SCUOLABUS ECOLOGICI*VIA A. MASSA , N. 2*SCUOLABUS [bus] (G59I24001590009). [source](https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/G59I24001590009)  
  **Predicted** If a public body or transport company registers a project code to buy buses, trains, fire vehicles or ambulances, expect a vehicle purchase lot of any procedure quoting the same code within 540 days. Window closes 2026-08-09.  
  **Happened** 2025-09-10, 207 days later: COMUNE DI PALOMONTE, COMUNE DI PALOMONTE - FORNITURA IN ACQUISTO, DI N. 1 SCUOLABUS NUOVO DI FABBRICA AD ALIMENTAZIONE ESCLUSIVAMENTE ELETTRICA DI CATEGORIA M3, DI LUNGHEZZA NON MAGGIORE DI 8 M, IDONEO PER LEFFETTUAZIONE DEI SERVIZI SU STRADE EXTRAURBANE, DA DESTINARE AL SERVIZIO DI TRASPORTO STUDENTI DELLE SCUOLE PRIMARIE E SECONDARIE DI 1° GRADO.. [anac:B83327D410:G59I24001590009](https://dettaglio-cig.anticorruzione.it/cig/B83327D410)

Signals with no tender (false alarms): 2024-02-14 SOCIETÀ UNICA ABRUZZESE DI TRASPORTO TUA S.P.A. (B10A24000000005); 2024-10-15 COMUNE DI VITERBO - VT - (D89E23000090002); 2024-11-15 AZIENDA SANITARIA UNIVERSITARIA GIULIANO ISONTINA - ASU GI (G79I24000980002).
Tenders with no signal (misses): [ted:681941-2026](https://ted.europa.eu/en/notice/-/detail/681941-2026) 2026-10-05; [ted:682319-2026](https://ted.europa.eu/en/notice/-/detail/682319-2026) 2026-10-05; [ted:682508-2026](https://ted.europa.eu/en/notice/-/detail/682508-2026) 2026-10-05.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-02 to 2026-10-05; plus lab/corpus_extra/w4-asset-age-it-anac-cig-vehicle-fleets-holdout.jsonl (332 tenders). Thresholds: lab/bench.py, top of file.

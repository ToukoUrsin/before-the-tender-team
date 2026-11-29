# PARTIAL: Italy: new works programme lines planned for the first year

**Idea.** Italian public buyers must list every works project of EUR 150,000 or more in a three-year works programme before they tender it; each line has a code (CUI) and usually the project code (CUP), and the tender lot later quotes one of them.
**Rule.** If a buyer lists a NEW works project for the first year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** MIT Servizio Contratti Pubblici, programmi triennali dei lavori (public REST API, no key)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (1555 of 6706 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 1.00 to 1.01) over a baseline of 88%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (20% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 22281 in the file, 21929 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 3393 of 21929 (95% interval 15% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 88% (organisation level; after the signal: 88%; n=14739) |
| Baseline 2: matched organisations without the signal | 71% (941 control organisations) |
| Same organisations, same length of time just before the signal | 87% |
| Lift over random days | 1.00 (95% interval 1.00 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.24 (95% interval 1.23 to 1.25) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 2421 of 9230 codes ever seen in a notice |
| Lead time (signal to tender) | median 155.0 days; middle half 66.0 to 253.0; 87% at least 30 days ahead (n=3393) |
| Real tenders in scope | 70229; caught 3494 (5.0%); missed 66735 |
| Of those in Viran's dataset | 152 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 22143 | 8.6% (1912) | 2.8% (1961 of 70229) | 0.96 |
| balanced | 365 | 21929 | 15% (3393) | 5.0% (3494 of 70229) | 1.00 |
| wide | 540 | 21373 | 20% (4253) | 6.4% (4469 of 70229) | 1.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 21929 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 15% to 16% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 1555 of 6706 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 1.00 to 1.01) over a baseline of 88%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 20% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 155.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-08-22: before 14% (2241 of 15582), after 18% (1152 of 6347)

## Leakage
- Signals with any linked tender: 6706. Tender on or before the signal (and none after): 1347. Same procedure as the signal: 0. Share not ahead: 20%.
- Hits inside 7 days: 114 (3.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 9230; already in a notice on or before the signal date: 2421; only ever in awards, direct awards or prior notices (no call): 2524.

## Out of time
- cut 2024-08-22: before 14% (2241 of 15582), after 18% (1152 of 6347). Holds.

## Organisations
- 3694 organisations in the signals, 3631 found as buyers in the corpus (2230 exact name, 16 by name inside name, 13 by key words, 1372 by national id); 63 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-07-30: PROVINCIA DI PISA, CONTRATTO ATTUATIVO AQ MANUTENZIONE STRAORDINARIA PONTI - PONTE S.P. 27 KM 6+300 (L80000410508202400007). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=100801)  
  **Predicted** If a buyer lists a NEW works project for the first year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-07-30.  
  **Happened** 2024-08-23, 24 days later: PROVINCIA DI PISA, LAVORI DI ADEGUAMENTO DEL PONTE AL KM 23+180 DELLA SP329 DEL PASSO DI BOCCA DI VALLE NEL COMUNE DI MONTEVERDI MARITTIMO (PI) - RIAPERTURA CONFRONTO COMPETITIVO. [anac:B2D3C0A82E](https://dettaglio-cig.anticorruzione.it/cig/B2D3C0A82E)
- **Saw** 2024-08-02: COMUNITA' MONTANA PARCO ALTO GARDA BRESCIANO, RISTRITTURAZIONE ED EFFICENTAMENTO ENERGETICO SEDE COMUNITÀ MONTANA (L87001990172202400003). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=100986)  
  **Predicted** If a buyer lists a NEW works project for the first year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-08-02.  
  **Happened** 2025-06-13, 315 days later: COMUNITA' MONTANA PARCO ALTO GARDA BRESCIANO, RISTRUTTURAZIONE E RIQUALIFICAZIONE PER L'EFFICIENTAMENTO ENERGETICO DELLA SEDE DELLA COMUNITÀ MONTANA PARCO ALTO GARDA BRESCIANO. [anac:B741CE7597](https://dettaglio-cig.anticorruzione.it/cig/B741CE7597)
- **Saw** 2024-11-04: ISTITUTO NAZIONALE DI FISICA NUCLEARE (I.N.F.N.), INFN-LNS: Lavori di bonifica amianto (L84001850589202400005). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=104022)  
  **Predicted** If a buyer lists a NEW works project for the first year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-11-04.  
  **Happened** 2025-01-09, 66 days later: ISTITUTO NAZIONALE DI FISICA NUCLEARE (I.N.F.N.), LAVORI DI RIMOZIONE DI MANUFATTI RIVESTITI IN AMIANTO PRESSO I LABORATORI NAZIONALI DEL SUD. [anac:B521A8CF5A](https://dettaglio-cig.anticorruzione.it/cig/B521A8CF5A)
- **Saw** 2024-11-20: COMUNE DI VERONA, SEGNALETICA STRADALE – Lavori di messa in sicurezza degli attraversamenti pedonali con l’ausilio di materiali performanti ad alta visibilità (L00215150236202400086). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=104960)  
  **Predicted** If a buyer lists a NEW works project for the first year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-11-20.  
  **Happened** 2025-07-31, 253 days later: COMUNE DI VERONA, LAVORI DI MESSA IN SICUREZZA DEGLI ATTRAVERSAMENTI PEDONALI CON L'AUSILIO DI MATERIALE PERFORMANTE AD ALTA VISIBILITÀ. [anac:B7D31D909F](https://dettaglio-cig.anticorruzione.it/cig/B7D31D909F)
- **Saw** 2024-12-23: CONSORZIO DI BONIFICA PIANURA DI FERRARA, Realizzazione nuovo impianto di scarico del Canale Scorsuro nel diversivo del Po di Volano per la laminazione delle portate di piena del sistema del reticolo idraulico di bonifica (L93076450381202400004). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=106827)  
  **Predicted** If a buyer lists a NEW works project for the first year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-12-23.  
  **Happened** 2025-05-27, 155 days later: CONSORZIO DI BONIFICA PIANURA DI FERRARA, OC170 – PNRR INVESTIMENTO M2C4I2.1A - ORDINANZA N. 35/2024 DEL COMMISSARIO STRAORDINARIO ALLA RICOSTRUZIONE NEL TERRITORIO DELLE REGIONI EMILIA-ROMAGNA, TOSCANA E MARCHE - REALIZZAZIONE NUOVO IMPIANTO DI SCARICO DEL CANALE SCORSURO NEL DIVERSIVO DEL PO DI VOLANO PER LA LAMINAZIONE DELLE PORTATE DI P. [anac:B705BB94CE](https://dettaglio-cig.anticorruzione.it/cig/B705BB94CE)

Signals with no tender (false alarms): 2023-07-03 COMUNE DI VILLACHIARA (L00883000176202400001); 2024-03-08 REGIONE AUTONOMA VALLE D'AOSTA (L80002270074202400024); 2024-07-24 COMUNE DI GALEATA (L80003190404202400016).
Tenders with no signal (misses): [ted:753056-2026](https://ted.europa.eu/en/notice/-/detail/753056-2026) 2026-10-30; [ted:753090-2026](https://ted.europa.eu/en/notice/-/detail/753090-2026) 2026-10-30; [ted:753148-2026](https://ted.europa.eu/en/notice/-/detail/753148-2026) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-31; plus lab/corpus_extra/w4pe-it-anac-works.jsonl (180953 tenders). Thresholds: lab/bench.py, top of file.

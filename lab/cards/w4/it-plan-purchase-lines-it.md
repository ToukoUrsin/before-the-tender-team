# PARTIAL: Italy: purchase programme lines for IT, first year, not yet tendered

**Idea.** Italian public buyers must list every purchase of goods or services of EUR 140,000 or more in a three-year purchase programme before they tender it; each line has a code (CUI), a CPV code, an amount and a planned year, and the tender lot is supposed to quote the code.
**Rule.** If a buyer lists an IT purchase (CPV 30, 48 or 72) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** MIT Servizio Contratti Pubblici, programmi triennali degli acquisti di beni e servizi (public REST API, no key)

**Verdict: PARTIAL.** fails: hit rate (6.3%, 95% interval 5.7% to 6.9% (lower end must reach 10%))

| | |
|---|---|
| Signals | 6751 in the file, 6714 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.3%: 423 of 6714 (95% interval 5.7% to 6.9%) |
| Baseline 1: same organisations, random days away from the signal's own window | 96% (organisation level; after the signal: 96%; n=6489) |
| Baseline 2: matched organisations without the signal | 82% (746 control organisations) |
| Same organisations, same length of time just before the signal | 96% |
| Lift over random days | 0.99 (95% interval 0.99 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.16 (95% interval 1.15 to 1.17) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 600 codes ever seen in a notice |
| Lead time (signal to tender) | median 160.0 days; middle half 68.5 to 235.0; 87% at least 30 days ahead (n=423) |
| Real tenders in scope | 108766; caught 532 (0.5%); missed 108234 |
| Of those in Viran's dataset | 167 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 6744 | 3.6% (244) | 0.3% (293 of 108766) | 1.00 |
| balanced | 365 | 6714 | 6.3% (423) | 0.5% (532 of 108766) | 0.99 |
| wide | 540 | 6627 | 7.2% (477) | 0.5% (602 of 108766) | 0.98 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6714 scoreable signals (need 30)
- FAIL **hit rate**: 6.3%, 95% interval 5.7% to 6.9% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 528 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.99 (95% interval 0.99 to 1.00) over a baseline of 96%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 160.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-05: before 6.3% (295 of 4702), after 6.4% (128 of 2012)

## Leakage
- Signals with any linked tender: 528. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 13 (3.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 600; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 72.

## Out of time
- cut 2024-06-05: before 6.3% (295 of 4702), after 6.4% (128 of 2012). Holds.

## Organisations
- 977 organisations in the signals, 937 found as buyers in the corpus (255 exact name, 11 by name inside name, 8 by key words, 663 by national id); 40 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-19: COMUNE DI VERONA, Noleggio quinquennale di una multifunzione b/n per la stamperia comunale (S00215150236202300015). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=92337)  
  **Predicted** If a buyer lists an IT purchase (CPV 30, 48 or 72) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-01-18.  
  **Happened** 2024-09-09, 234 days later: COMUNE DI VERONA, SERVIZIO DI NOLEGGIO QUINQUENNALE FULL SERVICE DI UNA MULTIFUNZIONE A COLORI A BASSO IMPATTO AMBIENTALE.. [anac:B2F40C31EC](https://dettaglio-cig.anticorruzione.it/cig/B2F40C31EC)
- **Saw** 2024-03-07: ISTAT - ISTITUTO NAZIONALE DI STATISTICA, NUOVO ACCORDO ORACLE ULA E SERVIZI CONNESSI (S80111810588202400008). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=94880)  
  **Predicted** If a buyer lists an IT purchase (CPV 30, 48 or 72) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-03-07.  
  **Happened** 2024-05-14, 68 days later: ISTAT - ISTITUTO NAZIONALE DI STATISTICA, FORNITURA DI UN ACCORDO ORACLE ULA E DEI SERVIZI CONNESSI RELATIVI A HARDWARE, SOFTWARE E SUPPORTO. [anac:B1AAA5AA38](https://dettaglio-cig.anticorruzione.it/cig/B1AAA5AA38)
- **Saw** 2024-03-21: ENTE REGIONE MARCHE, fornitura di una piattaforma per il monitoraggio delle reti sotto-suolo e sopra-suolo (Catasto Infrastrutture) e dei servizi relativi alla formazione, assistenza e manutenzione (S80008630420202400062). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=95646)  
  **Predicted** If a buyer lists an IT purchase (CPV 30, 48 or 72) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-03-21.  
  **Happened** 2024-08-28, 160 days later: ENTE REGIONE MARCHE, AVVIO INDAGINE PRELIMINARE DI MERCATO PER L'AFFIDAMENTO AI SENSI DELLART.50 COMMA 1LET. E) D.LGS 36/2023 DELLA FORNITURA DI UNA PIATTAFORMA PER IL MONITORAGGIO DELLE RETI SOTTOSUOLO E SOPRA-SUOLO (CATASTO INFRASTRUTTURE) E DEI SERVIZI RELATIVI ALLA FORMAZIONE,ASSISTENZA E MANUTENZIONE. [anac:B2DA429496](https://dettaglio-cig.anticorruzione.it/cig/B2DA429496)
- **Saw** 2024-07-26: UNIVERSITA DEGLI STUDI DI PARMA, Software (F00308780345202400044). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=100726)  
  **Predicted** If a buyer lists an IT purchase (CPV 30, 48 or 72) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-07-26.  
  **Happened** 2025-05-16, 294 days later: UNIVERSITA' DEGLI STUDI DI PARMA, LICENZA PERMANENTE PER USO COMMERCIALE DEL SOFTWARE DI MODELLAZIONE CICLO DI VITA DEL PRODOTTO. [anac:B6E1B30F32](https://dettaglio-cig.anticorruzione.it/cig/B6E1B30F32)
- **Saw** 2024-11-25: RAI RADIOTELEVISIONE ITALIANA S.P.A., Servizio di manutenzione piattaforma di quality check (S06382641006202300275). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=97475)  
  **Predicted** If a buyer lists an IT purchase (CPV 30, 48 or 72) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-11-25.  
  **Happened** 2024-12-17, 22 days later: RAI RADIOTELEVISIONE ITALIANA S.P.A., SERVIZIO DI MANUTENZIONE E SUPPORTO DELLE PIATTAFORME DI QUALITY CHECK BATON. [anac:B4E2C1A3DC](https://dettaglio-cig.anticorruzione.it/cig/B4E2C1A3DC)

Signals with no tender (false alarms): 2023-08-02 COMUNITA' MONTANA BUSSENTO-LAMBRO E MINGARDO (F04672600659202300003); 2024-02-29 AUTORITA' NAZIONALE ANTICORRUZIONE (F97584460584202400004); 2024-05-17 SVILUPPO TOSCANA SPA (S00566850459202400001).
Tenders with no signal (misses): [ted:753056-2026](https://ted.europa.eu/en/notice/-/detail/753056-2026) 2026-10-30; [ted:753090-2026](https://ted.europa.eu/en/notice/-/detail/753090-2026) 2026-10-30; [ted:753148-2026](https://ted.europa.eu/en/notice/-/detail/753148-2026) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-31; plus lab/corpus_extra/w4pe-it-anac-purchases.jsonl (147387 tenders). Thresholds: lab/bench.py, top of file.

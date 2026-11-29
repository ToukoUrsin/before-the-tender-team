# PARTIAL: Italy: works programme lines for health buildings, first year, not yet tendered

**Idea.** Italian public buyers must list every works project of EUR 150,000 or more in a three-year works programme before they tender it; each line has a code (CUI) and usually the project code (CUP), and the tender lot later quotes one of them.
**Rule.** If a buyer lists a works project on a health building for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** MIT Servizio Contratti Pubblici, programmi triennali dei lavori (public REST API, no key)

**Verdict: PARTIAL.** fails: hit rate (8.4%, 95% interval 7.2% to 9.8% (lower end must reach 10%))

| | |
|---|---|
| Signals | 1757 in the file, 1742 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.4%: 147 of 1742 (95% interval 7.2% to 9.8%) |
| Baseline 1: same organisations, random days away from the signal's own window | 94% (organisation level; after the signal: 95%; n=1729) |
| Baseline 2: matched organisations without the signal | 78% (617 control organisations) |
| Same organisations, same length of time just before the signal | 91% |
| Lift over random days | 1.01 (95% interval 0.99 to 1.03) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.22 (95% interval 1.19 to 1.26) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 415 codes ever seen in a notice |
| Lead time (signal to tender) | median 198.0 days; middle half 111.5 to 269.0; 90% at least 30 days ahead (n=147) |
| Real tenders in scope | 11363; caught 149 (1.3%); missed 11214 |
| Of those in Viran's dataset | 70 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1755 | 3.9% (69) | 0.5% (59 of 11363) | 0.91 |
| balanced | 365 | 1742 | 8.4% (147) | 1.3% (149 of 11363) | 1.01 |
| wide | 540 | 1721 | 11% (191) | 1.8% (203 of 11363) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1742 scoreable signals (need 30)
- FAIL **hit rate**: 8.4%, 95% interval 7.2% to 9.8% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 291 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 0.99 to 1.03) over a baseline of 94%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 198.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-06: before 7.2% (90 of 1254), after 12% (57 of 488)

## Leakage
- Signals with any linked tender: 291. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (1.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 415; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 124.

## Out of time
- cut 2024-06-06: before 7.2% (90 of 1254), after 12% (57 of 488). Holds.

## Organisations
- 339 organisations in the signals, 338 found as buyers in the corpus (135 exact name, 2 by name inside name, 0 by key words, 201 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-23: COMUNE DI CERVIGNANO DEL FRIULI, Interventi edili ed impiantistici di miglioramento e adeguamento della Casa di riposo "V. Sarcinelli" di Cervignano del Friuli (L81000730309202000013). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=92569)  
  **Predicted** If a buyer lists a works project on a health building for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-01-22.  
  **Happened** 2024-05-13, 111 days later: COMUNE DI CERVIGNANO DEL FRIULI, INTERVENTI EDILI ED IMPIANTISTICI DI MIGLIORAMENTO E ADEGUAMENTO DELLA CASA DI RIPOSO V. SARCINELLI DI CERVIGNANO DEL FRIULI. [anac:B1A6652616](https://dettaglio-cig.anticorruzione.it/cig/B1A6652616)
- **Saw** 2024-02-02: AZIENDA PUBBLICA DI SERVIZI ALLA PERSONA GIOVANNI ENDRIZZI, Ristrutturazione con demolizione e ricostruzione con ampliamento del corpo “Avisio” della A.P.S.P. “Giovanni Endrizzi” di Lavis (TN) (L00322440223202100001). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=93227)  
  **Predicted** If a buyer lists a works project on a health building for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-02-01.  
  **Happened** 2024-12-27, 329 days later: AZIENDA PUBBLICA DI SERVIZI ALLA PERSONA GIOVANNI ENDRIZZI, AT5385/24 RISTRUTTURAZIONE CON DEMOLIZIONE E RICOSTRUZIONE CON AMPLIAMENTO DEL CORPO AVISIO DELLA A.P.S.P. GIOVANNI ENDRIZZI DI LAVIS. [anac:B4FB55DB7D](https://dettaglio-cig.anticorruzione.it/cig/B4FB55DB7D)
- **Saw** 2024-03-19: AZIENDA ULSS N.5 POLESANA, ADEG. ANTINCENDIO DM 19/03/2015 OSP. ROVIGO, TRECENTA, ADRIA (L01013470297202200003). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=95532)  
  **Predicted** If a buyer lists a works project on a health building for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-03-19.  
  **Happened** 2024-10-03, 198 days later: AZIENDA ULSS N.5 POLESANA, AREA 3 OS 30 - IMPIANTI INTERNI ELETTRICI, TELEFONICI, RADIOTELEFONICI E TELEVISIVI.. [anac:B349D1C12F](https://dettaglio-cig.anticorruzione.it/cig/B349D1C12F)
- **Saw** 2024-04-04: COMUNE DI MARINEO, PROGETTO CANILE INTERCOMUNALE (L86000870823202200009). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=96576)  
  **Predicted** If a buyer lists a works project on a health building for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-04-04.  
  **Happened** 2024-05-09, 35 days later: COMUNE DI MARINEO, COSTRUZIONE DI UN CANILE INTERCOMUNALE TRA I COMUNI DI MARINEO, BOLOGNETTA E GODRANO. [anac:B1926FAE31](https://dettaglio-cig.anticorruzione.it/cig/B1926FAE31)
- **Saw** 2024-09-23: AZIENDA OSPEDALIERA ANTONIO CARDARELLI, REALIZZAZIONE DI NR 4 POSTI LETTO ISOLATI IN UTIF - PAD D (Riorganizzazione/Potenziamento del Sistema Sanitario Regionale - DGRC 378/2020) (L06853240635202300025). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=102176)  
  **Predicted** If a buyer lists a works project on a health building for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-09-23.  
  **Happened** 2025-06-18, 268 days later: AZIENDA OSPEDALIERA ANTONIO CARDARELLI, LAVORI DI REALIZZAZIONE ATTRAVERSO RISTRUTTURAZIONE DI NR 4 POSTI LETTO ISOLATI DI TERAPIA INTENSIVA PRESSO IL PADIGLIONE D TERZO PIANO UTIF E DI REALIZZAZIONE DI NR 5 POSTI LETTO DI TERAPIA SEMINTENSIVA MEDIANTE RISTRUTTURAZIONE DI UN REPARTO ESISTENTE PRESSO IL PADIGLIONE D DELL'A.O.R.N. A. CARDAR. [anac:B74C7797E9](https://dettaglio-cig.anticorruzione.it/cig/B74C7797E9)

Signals with no tender (false alarms): 2023-08-10 COMUNITA MONTANA DI SCALVE (L00543250161202400004); 2024-02-09 AZIENDA ULSS N. 3 SERENISSIMA (L02798850273202300016); 2024-06-06 AZIENDA SANITARIA PROVINCIALE DI CATANIA (L04721260877202400023).
Tenders with no signal (misses): [ted:753056-2026](https://ted.europa.eu/en/notice/-/detail/753056-2026) 2026-10-30; [ted:753090-2026](https://ted.europa.eu/en/notice/-/detail/753090-2026) 2026-10-30; [ted:754163-2026](https://ted.europa.eu/en/notice/-/detail/754163-2026) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-31; plus lab/corpus_extra/w4pe-it-anac-works.jsonl (180953 tenders). Thresholds: lab/bench.py, top of file.

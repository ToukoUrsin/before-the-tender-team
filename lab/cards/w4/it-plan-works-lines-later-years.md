# PARTIAL: Italy: works programme lines planned for the second or third year

**Idea.** Italian public buyers must list every works project of EUR 150,000 or more in a three-year works programme before they tender it; each line has a code (CUI) and usually the project code (CUP), and the tender lot later quotes one of them.
**Rule.** If a buyer lists a works project for the second or third year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** MIT Servizio Contratti Pubblici, programmi triennali dei lavori (public REST API, no key)

**Verdict: PARTIAL.** fails: hit rate (1.8%, 95% interval 1.7% to 2.0% (lower end must reach 10%)); fails: the code is not in tenders before the signal (345 of 2429 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.98 (95% interval 0.97 to 0.99) over a baseline of 87%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (11% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 38443 in the file, 37642 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.8%: 698 of 37642 (95% interval 1.7% to 2.0%) |
| Baseline 1: same organisations, random days away from the signal's own window | 87% (organisation level; after the signal: 85%; n=21349) |
| Baseline 2: matched organisations without the signal | 69% (932 control organisations) |
| Same organisations, same length of time just before the signal | 86% |
| Lift over random days | 0.98 (95% interval 0.97 to 0.99) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.23 (95% interval 1.22 to 1.24) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 518 of 3149 codes ever seen in a notice |
| Lead time (signal to tender) | median 203.5 days; middle half 127.5 to 296.0; 94% at least 30 days ahead (n=698) |
| Real tenders in scope | 62727; caught 720 (1.1%); missed 62007 |
| Of those in Viran's dataset | 134 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 38044 | 0.8% (307) | 0.4% (278 of 62727) | 0.89 |
| balanced | 365 | 37642 | 1.8% (698) | 1.1% (720 of 62727) | 0.98 |
| wide | 540 | 36726 | 3.2% (1180) | 2.0% (1273 of 62727) | 1.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 37642 scoreable signals (need 30)
- FAIL **hit rate**: 1.8%, 95% interval 1.7% to 2.0% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 345 of 2429 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.98 (95% interval 0.97 to 0.99) over a baseline of 87%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 11% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 203.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-17: before 0.9% (235 of 26389), after 4.1% (463 of 11253)

## Leakage
- Signals with any linked tender: 2429. Tender on or before the signal (and none after): 275. Same procedure as the signal: 0. Share not ahead: 11%.
- Hits inside 7 days: 5 (0.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 3149; already in a notice on or before the signal date: 518; only ever in awards, direct awards or prior notices (no call): 720.

## Out of time
- cut 2024-06-17: before 0.9% (235 of 26389), after 4.1% (463 of 11253). Holds.

## Organisations
- 3202 organisations in the signals, 3142 found as buyers in the corpus (1924 exact name, 11 by name inside name, 14 by key words, 1193 by national id); 60 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-21: COMUNE DI NICHELINO, CIMITERO CAMPO XII - COMPLETAMENTO NUOVI LOCULI E OSSARI (L94031420014202300005). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=93995)  
  **Predicted** If a buyer lists a works project for the second or third year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-02-20.  
  **Happened** 2024-04-10, 49 days later: COMUNE DI NICHELINO, LAVORI COMPLETAMENTO DEL CAMPO XII – SOLUZIONE 3 – LOTTO 1 DEL P.F.T.E - CIMITERO CAPOLUOGO.. [anac:B128D4389E](https://dettaglio-cig.anticorruzione.it/cig/B128D4389E)
- **Saw** 2024-03-06: COMUNE DI SEGRATE, RIQUALIFICAZIONE ENERGETICA EDIFICI MEDIANTE INSTALLAZIONE DI IMPIANTI FOTOVOLTAICI (L83503670156202400003). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=94834)  
  **Predicted** If a buyer lists a works project for the second or third year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-03-06.  
  **Happened** 2025-02-13, 344 days later: COMUNE DI SEGRATE, APPALTO INTEGRATO PER LA PROGETTAZIONE ESECUTIVA, COMPRESO IL COORDINAMENTO SICUREZZA IN FASE DI PROGETTAZIONE, E REALIZZAZIONE DI N. 4 IMPIANTI FOTOVOLTAICI CONNESSI ALLA RETE ELETTRICA DI E-DISTRIBUZIONE. UTILIZZO DELL'ENERGIA PRODOTTA IN AUTOCONSUMO DIRETTO ED AUTOCONSUMO A DISTANZA. POTENZA COMP. [anac:B59D12F4F0](https://dettaglio-cig.anticorruzione.it/cig/B59D12F4F0)
- **Saw** 2024-08-20: PROVINCIA AUTONOMA DI BOLZANO, 099.005 - Ristrutturazione di bagni e spogliatoi - Centro formazione Frankenberg (L00390090215202400145). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=101368)  
  **Predicted** If a buyer lists a works project for the second or third year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-08-20.  
  **Happened** 2025-06-12, 296 days later: COMUNE DI MALLES VENOSTA, COSTRUZIONE DI UN MARCIAPIEDE LUNGO LA STRADA PROVINCIALE SP105 MAZIA. [anac:B73F229FF4](https://dettaglio-cig.anticorruzione.it/cig/B73F229FF4)
- **Saw** 2024-10-30: PROVINCIA AUTONOMA DI TRENTO, LEVICO - I.F.P. Alberghiero - ampliamento (L00337460224202100055). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=103776)  
  **Predicted** If a buyer lists a works project for the second or third year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-10-30.  
  **Happened** 2025-03-06, 127 days later: PROVINCIA AUTONOMA DI TRENTO, LOTTO 1. [anac:B5EF2C23D9](https://dettaglio-cig.anticorruzione.it/cig/B5EF2C23D9)
- **Saw** 2025-01-17: Comune di Librizzi, Consolidamento periferia sud/est abitato Librizzi centro lungo la SP 126 (L00482300837201900028). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=108310)  
  **Predicted** If a buyer lists a works project for the second or third year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2026-01-17.  
  **Happened** 2025-08-08, 203 days later: UFF. DEL COMM.STRAORD.DEL.PER L ATTUAZ.DEGLI INTERV.PER LA MITIGAZIONE RISCHIO IDROGEOLOGICO, LAVORI. [anac:B7ED056C86](https://dettaglio-cig.anticorruzione.it/cig/B7ED056C86)

Signals with no tender (false alarms): 2023-07-14 COMUNE DI MALNATE (L00243280120202200003); 2024-02-01 COMUNE DI VARESE (L00441340122202400063); 2024-06-01 CONSORZIO 1 TOSCANA NORD (L02350460461202100163).
Tenders with no signal (misses): [ted:753090-2026](https://ted.europa.eu/en/notice/-/detail/753090-2026) 2026-10-30; [ted:753148-2026](https://ted.europa.eu/en/notice/-/detail/753148-2026) 2026-10-30; [ted:753151-2026](https://ted.europa.eu/en/notice/-/detail/753151-2026) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-31; plus lab/corpus_extra/w4pe-it-anac-works.jsonl (180953 tenders). Thresholds: lab/bench.py, top of file.

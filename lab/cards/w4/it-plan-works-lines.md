# PARTIAL: Italy: works programme lines planned for the first year (programma triennale dei lavori, all buyers)

**Idea.** Italian public buyers must list every works project of EUR 150,000 or more in a three-year works programme before they tender it; each line has a code (CUI) and usually the project code (CUP), and the tender lot later quotes one of them.
**Rule.** If a buyer lists a works project for the first year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** MIT Servizio Contratti Pubblici, programmi triennali dei lavori (public REST API, no key)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (3528 of 13458 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.01) over a baseline of 88%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (23% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 46477 in the file, 45796 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 6279 of 45796 (95% interval 13% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 88% (organisation level; after the signal: 88%; n=26186) |
| Baseline 2: matched organisations without the signal | 72% (954 control organisations) |
| Same organisations, same length of time just before the signal | 87% |
| Lift over random days | 1.00 (95% interval 0.99 to 1.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.22 (95% interval 1.21 to 1.23) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 5531 of 18449 codes ever seen in a notice |
| Lead time (signal to tender) | median 168.0 days; middle half 76.0 to 263.0; 89% at least 30 days ahead (n=6279) |
| Real tenders in scope | 74775; caught 6421 (8.6%); missed 68354 |
| Of those in Viran's dataset | 162 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 46174 | 7.3% (3373) | 4.6% (3411 of 74775) | 0.95 |
| balanced | 365 | 45796 | 14% (6279) | 8.6% (6421 of 74775) | 1.00 |
| wide | 540 | 44958 | 18% (7986) | 11% (8365 of 74775) | 1.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 45796 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 13% to 14% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 3528 of 13458 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.01) over a baseline of 88%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 23% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 168.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-07-03: before 13% (4191 of 32120), after 15% (2088 of 13676)

## Leakage
- Signals with any linked tender: 13458. Tender on or before the signal (and none after): 3098. Same procedure as the signal: 0. Share not ahead: 23%.
- Hits inside 7 days: 169 (2.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 18449; already in a notice on or before the signal date: 5531; only ever in awards, direct awards or prior notices (no call): 4991.

## Out of time
- cut 2024-07-03: before 13% (4191 of 32120), after 15% (2088 of 13676). Holds.

## Organisations
- 4451 organisations in the signals, 4356 found as buyers in the corpus (2766 exact name, 25 by name inside name, 19 by key words, 1546 by national id); 95 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-10: UNIONE DEI COMUNI DELLA BASSA ROMAGNA, HOUSING FIRST (L02291370399202400001). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=91568)  
  **Predicted** If a buyer lists a works project for the first year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-01-09.  
  **Happened** 2024-11-28, 323 days later: UNIONE DEI COMUNI DELLA BASSA ROMAGNA, INTERVENTI DI RISTRUTTURAZIONE ALLOGGI HOUSING FIRST. [anac:B47AD93DD7](https://dettaglio-cig.anticorruzione.it/cig/B47AD93DD7)
- **Saw** 2024-01-17: COMUNE DI PODENZANA, DI COMPLETAMENTO OPERA DI REGIMAZIONE IDRAULICA (ARGINE FIUME MAGRA) RIQUALIFICAZIONE BAGNI DI PODENZANA (L00188370456202300008). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=92122)  
  **Predicted** If a buyer lists a works project for the first year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-01-16.  
  **Happened** 2024-07-03, 168 days later: COMUNE DI CARRARA, PROCEDURA NEGOZIATA PER AFFIDAMENTO LAVORI DI INTERVENTO DI COMPLETAMENTO DELL'OPERA DI REGIMAZIONE IDRAULICA (ARGINE FIUME MAGRA) E RIQUALIFICAZIONE AMBIENTALE NELLA FRAZIONE DI BAGNI – COD. CUP D98H23001950002 – COD - CUI L00188370456202300008. [anac:B2534A09C1](https://dettaglio-cig.anticorruzione.it/cig/B2534A09C1)
- **Saw** 2024-03-07: COMUNE DI PRATO, Adeguamento sismico scuola Villa Charitas - lotto 2 (L84006890481202300008). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=94856)  
  **Predicted** If a buyer lists a works project for the first year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-03-07.  
  **Happened** 2024-05-22, 76 days later: COMUNE DI PRATO, APPALTO PER L'AFFIDAMENTO DEI LAVORI DI MIGLIORAMENTO SISMICO PRESSO LA SCUOLA DELL'INFANZIA. [anac:B1C9AB87B4](https://dettaglio-cig.anticorruzione.it/cig/B1C9AB87B4)
- **Saw** 2024-06-20: COMUNE DI FRATTAMINORE, SISTEMAZIONE STRADE E MARCIAPIEDI COMUNALI E RELATIVA MESSA IN SICUREZZA (L01107670638202300001). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=99595)  
  **Predicted** If a buyer lists a works project for the first year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-06-20.  
  **Happened** 2025-03-10, 263 days later: COMUNE DI FRATTAMINORE, LAVORI DI RIQUALIFICAZIONE DI STRADE E MARCIAPIEDI COMUNALI E RELATIVA MESSA IN SICUREZZA. [anac:B5F4538060](https://dettaglio-cig.anticorruzione.it/cig/B5F4538060)
- **Saw** 2024-07-12: COMUNE DI MILANO, LAVORI DI RESTAURO E RISANAMENTO CONSERVATIVO DELL'EX ISTITUTO MARCHIONDI SPAGLIARDI DA DESTINARE A RESIDENZA PER STUDENTI UNIVERSITARI (L01199250158202400155). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=100273)  
  **Predicted** If a buyer lists a works project for the first year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-07-12.  
  **Happened** 2024-08-09, 28 days later: FONDAZIONE COLLEGIO DELLE UNIVERSITA' MILANESI, <P>GARA EUROPEA A PROCEDURA APERTA PER L&#8217;APPALTO INTEGRATO DI PROGETTAZIONE ESECUTIVA ED ESECUZIONE LAVORI DI RESTAURO, RISANAMENTO CONSERVATIVO, BONIFICA DEI MATERIALI CONTENENTI AMIANTO E/O DI FIBRE ARTIFICIALI VETROSE E FORNITURA ARREDI E ATTREZZATURE DIDATTICHE DELL'ISTITUTO EX MARCHIONDI . [anac:B2BD9378C4](https://dettaglio-cig.anticorruzione.it/cig/B2BD9378C4)

Signals with no tender (false alarms): 2023-07-03 COMUNE DI VILLACHIARA (L00883000176202400001); 2024-02-08 CONSORZIO DI BONIFICA MONTANA DEL GARGANO (L84000330716202000002); 2024-06-08 PROVINCIA AUTONOMA DI TRENTO (L00337460224202400004).
Tenders with no signal (misses): [anac:BD9A3FEC34](https://dettaglio-cig.anticorruzione.it/cig/BD9A3FEC34) 2026-10-31; [ted:753056-2026](https://ted.europa.eu/en/notice/-/detail/753056-2026) 2026-10-30; [ted:753090-2026](https://ted.europa.eu/en/notice/-/detail/753090-2026) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-31; plus lab/corpus_extra/w4pe-it-anac-works.jsonl (180953 tenders). Thresholds: lab/bench.py, top of file.

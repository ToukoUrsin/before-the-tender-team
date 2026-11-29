# PROVEN: Italy: works programme lines planned for the first year and not yet tendered, programme year 2025 (second year of data)

**Idea.** Italian public buyers must list every works project of EUR 150,000 or more in a three-year works programme before they tender it; each line has a code (CUI) and usually the project code (CUP), and the tender lot later quotes one of them.
**Rule.** If a buyer lists a works project for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** MIT Servizio Contratti Pubblici, programmi triennali dei lavori (public REST API, no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 41152 in the file, 36301 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 5916 of 36301 (95% interval 16% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 86% (organisation level; after the signal: 90%; n=25901) |
| Baseline 2: matched organisations without the signal | 74% (959 control organisations) |
| Same organisations, same length of time just before the signal | 86% |
| Lift over random days | 1.04 (95% interval 1.04 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.22 (95% interval 1.22 to 1.23) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 7 of 11042 codes ever seen in a notice |
| Lead time (signal to tender) | median 157.0 days; middle half 70.8 to 252.0; 89% at least 30 days ahead (n=5916) |
| Real tenders in scope | 65686; caught 6979 (11%); missed 58707 |
| Of those in Viran's dataset | 191 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 40501 | 9.6% (3886) | 6.1% (4035 of 65686) | 1.05 |
| balanced | 365 | 36301 | 16% (5916) | 11% (6979 of 65686) | 1.04 |
| wide | 540 | 23971 | 21% (4958) | 13% (8435 of 65686) | 1.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 36301 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 16% to 17% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 7 of 8423 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.04 (95% interval 1.04 to 1.05) over a baseline of 86%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 157.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-30: before 16% (4150 of 25479), after 16% (1766 of 10822)

## Leakage
- Signals with any linked tender: 8423. Tender on or before the signal (and none after): 5. Same procedure as the signal: 0. Share not ahead: 0.1%.
- Hits inside 7 days: 159 (2.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 11042; already in a notice on or before the signal date: 7; only ever in awards, direct awards or prior notices (no call): 2619.

## Out of time
- cut 2025-05-30: before 16% (4150 of 25479), after 16% (1766 of 10822). Holds.

## Organisations
- 4425 organisations in the signals, 4313 found as buyers in the corpus (2686 exact name, 18 by name inside name, 19 by key words, 1590 by national id); 112 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-12-06: COMUNE DI BORGOSESIA, Riqualificazione Via Duca d'Aosta (L00210430021202500002). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=105962)  
  **Predicted** If a buyer lists a works project for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-12-06.  
  **Happened** 2025-05-12, 157 days later: COMUNE DI BORGOSESIA, LAVORI RIQUALIFICAZIONE VIA DUCA D'AOSTA. [anac:B6D0405EC3](https://dettaglio-cig.anticorruzione.it/cig/B6D0405EC3)
- **Saw** 2025-03-31: AZIENDA SANITARIA TERRITORIALE DI ASCOLI PICENO, "TRASFERIMENTO CON ADEGUAMENTO AI REQUISITI DI AUTORIZZAZIONE DEL SERVIZIO TRASFUSIONALE OSPEDALE MADONNA DEL SOCCORSO DI SAN BENEDETTO DEL TRONTO" (L02500670449202300005). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=112539)  
  **Predicted** If a buyer lists a works project for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2026-03-31.  
  **Happened** 2026-02-13, 319 days later: AZIENDA SANITARIA TERRITORIALE DI ASCOLI PICENO, LAVORI DI ADEGUAMENTO LOCALI CON TRASFERIMENTO SERVIZIO TRASFUSIONALE OSPEDALE MADONNA DEL SOCCORSO SAN BENEDETTO DEL TRONTO. [anac:BA673973EA](https://dettaglio-cig.anticorruzione.it/cig/BA673973EA)
- **Saw** 2025-05-15: COMUNE DI VENTASSO, INTERVENTI PER IL CONSOLIDAMENTO E LA MESSA IN SICUREZZA, CON SUCCESSIVA RIAPERTURA, DEL PONTE SUL FIUME ENZA INSISTENTE SU RETE VIARIA COMUNALE TRA LA LOC. MONTEDELLO (RE) E LOC. PALANZANO (PR) (L91173360354202500006). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=114371)  
  **Predicted** If a buyer lists a works project for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2026-05-15.  
  **Happened** 2025-06-11, 27 days later: UNIONE MONTANA DEI COMUNI DELL'APPENNINO REGGIANO, PROCEDURA NEGOZIATA AI SENSI DELL'ART. 50, COMMA 1, LETT. D) PER L'AFFIDAMENTO DEGLI INTERVENTI PER IL CONSOLIDAMENTO E LA MESSA IN SICUREZZA, CON SUCCESSIVA RIAPERTURA, DEL PONTE SUL FIUME ENZA INSISTENTE SU RETE VIARIA COMUNALE TRA LA LOC. MONTEDELLO (RE) E LOC. PALANZANO (PR). [anac:B73B5D4659](https://dettaglio-cig.anticorruzione.it/cig/B73B5D4659)
- **Saw** 2025-10-08: COMUNE DI CHERASCO, RIQUALIFICAZIONE URBANA DI VIA VITTORIO EMANUELE II (L82000550044202500001). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=120357)  
  **Predicted** If a buyer lists a works project for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2026-10-08.  
  **Happened** 2026-06-17, 252 days later: COMUNE DI CHERASCO, COMUNE DI CHERASCO – PROCEDURA NEGOZIATA PER L'AFFIDAMENTO DEI LAVORI RIQUALIFICAZIONE URBANA DI VIA VITTORIO EMANUELE II – CUP: B97H25000270005 . [anac:BC14723B52](https://dettaglio-cig.anticorruzione.it/cig/BC14723B52)
- **Saw** 2025-10-10: GEMEINDE PARTSCHINS, Campo da calcio - Rinnovo della superficie in erba sintetica (L82003190210202500001). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=120467)  
  **Predicted** If a buyer lists a works project for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2026-10-10.  
  **Happened** 2025-12-19, 70 days later: GEMEINDE PARTSCHINS, CENTRO SPORTIVO DI PARCINES - CAMPO DA CALCIO - RINNOVO DELLA SUPERFICIE IN ERBA. [anac:B9B7AC172D](https://dettaglio-cig.anticorruzione.it/cig/B9B7AC172D)

Signals with no tender (false alarms): 2024-01-18 FONDO DI ASSISTENZA PER IL PERSONALE DELLA POLIZIA DI STATO (L80183070582202500001); 2025-02-06 COMUNE DI VOGHERA (L00186490181202500007); 2025-05-14 COMUNE DI VERONELLA (L00323160234202500004).
Tenders with no signal (misses): [anac:BD9A3FEC34](https://dettaglio-cig.anticorruzione.it/cig/BD9A3FEC34) 2026-10-31; [ted:753090-2026](https://ted.europa.eu/en/notice/-/detail/753090-2026) 2026-10-30; [ted:753148-2026](https://ted.europa.eu/en/notice/-/detail/753148-2026) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-31; plus lab/corpus_extra/w4pe-it-anac-works-2025.jsonl (179231 tenders). Thresholds: lab/bench.py, top of file.

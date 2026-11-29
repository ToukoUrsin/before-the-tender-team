# PARTIAL: Italy: works programme lines planned for the first year, programme year 2025 (second year of data)

**Idea.** Italian public buyers must list every works project of EUR 150,000 or more in a three-year works programme before they tender it; each line has a code (CUI) and usually the project code (CUP), and the tender lot later quotes one of them.
**Rule.** If a buyer lists a works project for the first year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** MIT Servizio Contratti Pubblici, programmi triennali dei lavori (public REST API, no key)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (4408 of 13083 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.04 (95% interval 1.04 to 1.05) over a baseline of 86%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (30% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 47597 in the file, 41119 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 6421 of 41119 (95% interval 15% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 86% (organisation level; after the signal: 90%; n=29422) |
| Baseline 2: matched organisations without the signal | 73% (959 control organisations) |
| Same organisations, same length of time just before the signal | 87% |
| Lift over random days | 1.04 (95% interval 1.04 to 1.05) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.23 (95% interval 1.22 to 1.24) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 6452 of 17487 codes ever seen in a notice |
| Lead time (signal to tender) | median 152.0 days; middle half 67.0 to 249.0; 88% at least 30 days ahead (n=6421) |
| Real tenders in scope | 67029; caught 7549 (11%); missed 59480 |
| Of those in Viran's dataset | 195 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 46693 | 9.2% (4309) | 6.6% (4423 of 67029) | 1.05 |
| balanced | 365 | 41119 | 16% (6421) | 11% (7549 of 67029) | 1.04 |
| wide | 540 | 26236 | 20% (5295) | 14% (9118 of 67029) | 1.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 41119 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 15% to 16% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 4408 of 13083 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.04 (95% interval 1.04 to 1.05) over a baseline of 86%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 30% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 152.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-06: before 16% (4559 of 28873), after 15% (1862 of 12246)

## Leakage
- Signals with any linked tender: 13083. Tender on or before the signal (and none after): 3973. Same procedure as the signal: 0. Share not ahead: 30%.
- Hits inside 7 days: 193 (3.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 17487; already in a notice on or before the signal date: 6452; only ever in awards, direct awards or prior notices (no call): 4404.

## Out of time
- cut 2025-06-06: before 16% (4559 of 28873), after 15% (1862 of 12246). Holds.

## Organisations
- 4587 organisations in the signals, 4474 found as buyers in the corpus (2811 exact name, 19 by name inside name, 19 by key words, 1625 by national id); 113 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-17: COMUNE DI GUARDIA SANFRAMONDI, PNRR – M1C3 – misura 2.4: sicurezza sismica nei luoghi di culto, torri/campanili – Campanile Chiesa dell’Annunciata – Guardia Sanframondi (BN)  (L00076020627202500004). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=108290)  
  **Predicted** If a buyer lists a works project for the first year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2026-01-17.  
  **Happened** 2025-03-25, 67 days later: COMUNE DI GUARDIA SANFRAMONDI, LAVORI DI RESTAURO AL CAMPANILE DELLA CHIESA AVE GRATIA PLENA. [anac:B615DBE12E](https://dettaglio-cig.anticorruzione.it/cig/B615DBE12E)
- **Saw** 2025-02-15: COMUNE DI FIRENZE, PN METRO PLUS e città medie Sud 2021/2027 - Piano di riqualificazione del centro Unesco - Accordo Quadro (L01307110484202400062). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=110053)  
  **Predicted** If a buyer lists a works project for the first year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2026-02-15.  
  **Happened** 2025-10-22, 249 days later: COMUNE DI FIRENZE, INTERVENTO FINANZIATO CON FONDI EUROPEI, A VALERE SUL PN METRO PLUS E CITTÀ MEDIE SUD 2021-2027, PRIORITÀ 7 RIGENERAZIONE URBANA – OPERAZIONE CODICE PROGETTO FI7.5.1.1.A - PIANO DI RIQUALIFICAZIONE DEL CENTRO UNESCO.. [anac:B8B74D757F](https://dettaglio-cig.anticorruzione.it/cig/B8B74D757F)
- **Saw** 2025-03-06: CITTA' METROPOLITANA DI NAPOLI, Manutenzione Straordinaria, sostituzione Infissi e ripristino Facciate Istituto Livatino (L01263370635202500201). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=110887)  
  **Predicted** If a buyer lists a works project for the first year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2026-03-06.  
  **Happened** 2025-08-05, 152 days later: CITTA METROPOLITANA DI NAPOLI, BANDO L022-2025 MANUTENZIONE STRAORDINARIA IS LIVATINO NAPOLI. [anac:B7E0A51359](https://dettaglio-cig.anticorruzione.it/cig/B7E0A51359)
- **Saw** 2025-06-17: COMUNE DI MONTERENZIO, Intervento di ripristino e messa in sicurezza di Via Cassano (L80013710373202500013). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=115589)  
  **Predicted** If a buyer lists a works project for the first year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2026-06-17.  
  **Happened** 2025-07-11, 24 days later: COMUNE DI MONTERENZIO, DANNI AL PATRIMONIO PUBBLICO IN CONSEGUENZA DELLE AVVERSE CONDIZIONI METEOROLOGICHE CHE, A PARTIRE DAL GIORNO PRIMO MAGGIO 2023, HANNO COLPITO IL TERRITORIO COMUNALE. INTERVENTI DI MESSA IN SICUREZZA FINALIZZATI ALLA TUTELA DELLA PUBBLICA E PRIVATA INCOLUMITÀ - RIPRISTINO VIABILITÀ INFRASTRUTTURE ST. [anac:B79944943E](https://dettaglio-cig.anticorruzione.it/cig/B79944943E)
- **Saw** 2025-08-13: ROMA CAPITALE, RECUPERO, RIGENERAZIONE E RIQUALIFICAZIONE IMPIANTO SPORTIVO CAPITOLINO ESISTENTE SITOVIALE BRUNO PELIZZI 165 - ROMA, DENOMINATO PISCINE DI TORRESPACCATA (L02438750586202501365). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=118058)  
  **Predicted** If a buyer lists a works project for the first year of its three-year works programme, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2026-08-13.  
  **Happened** 2026-06-25, 316 days later: ROMA CAPITALE, PROCEDURA NEGOZIATA, SENZA PUBBLICAZIONE DI UN BANDO DI GARA, AI SENSI DELL'ART.50 COMMA 1 LETT. D) DEL D.LGS. N. 36/2023 PER L'AFFIDAMENTO DEI LAVORI RELATIVI ALL'INTERVENTO PT20250719 RECUPERO, RIGENERAZIONE E RIQUALIFICAZIONE DELL'IMPIANTO SPORTIVO CAPITOLINO ESISTENTE PISCINE DI TORRE SPACCATA S. [anac:BC300912D5](https://dettaglio-cig.anticorruzione.it/cig/BC300912D5)

Signals with no tender (false alarms): 2024-01-18 FONDO DI ASSISTENZA PER IL PERSONALE DELLA POLIZIA DI STATO (L80183070582202500001); 2025-02-11 COMUNE DI TERAMO (L00174750679202200013); 2025-05-27 COMUNE DI AMANDOLA (L80001030446202100002).
Tenders with no signal (misses): [anac:BD9A3FEC34](https://dettaglio-cig.anticorruzione.it/cig/BD9A3FEC34) 2026-10-31; [ted:753090-2026](https://ted.europa.eu/en/notice/-/detail/753090-2026) 2026-10-30; [ted:753148-2026](https://ted.europa.eu/en/notice/-/detail/753148-2026) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-31; plus lab/corpus_extra/w4pe-it-anac-works-2025.jsonl (179231 tenders). Thresholds: lab/bench.py, top of file.

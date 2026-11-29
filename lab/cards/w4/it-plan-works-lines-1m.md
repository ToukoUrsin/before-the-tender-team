# PROVEN: Italy: works programme lines of EUR 1 million or more, first year, not yet tendered

**Idea.** Italian public buyers must list every works project of EUR 150,000 or more in a three-year works programme before they tender it; each line has a code (CUI) and usually the project code (CUP), and the tender lot later quotes one of them.
**Rule.** If a buyer lists a works project of EUR 1 million or more for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** MIT Servizio Contratti Pubblici, programmi triennali dei lavori (public REST API, no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 12457 in the file, 12300 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 1750 of 12300 (95% interval 14% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 90% (organisation level; after the signal: 90%; n=10959) |
| Baseline 2: matched organisations without the signal | 75% (924 control organisations) |
| Same organisations, same length of time just before the signal | 89% |
| Lift over random days | 1.00 (95% interval 0.99 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.20 (95% interval 1.18 to 1.21) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 11 of 3827 codes ever seen in a notice |
| Lead time (signal to tender) | median 181.5 days; middle half 91.0 to 274.0; 91% at least 30 days ahead (n=1750) |
| Real tenders in scope | 63012; caught 1893 (3.0%); missed 61119 |
| Of those in Viran's dataset | 144 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 12391 | 7.1% (877) | 1.5% (946 of 63012) | 0.96 |
| balanced | 365 | 12300 | 14% (1750) | 3.0% (1893 of 63012) | 1.00 |
| wide | 540 | 12128 | 20% (2365) | 4.1% (2589 of 63012) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 12300 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 14% to 15% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 11 of 3251 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 0.99 to 1.00) over a baseline of 90%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 181.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-10: before 14% (1210 of 8679), after 15% (540 of 3621)

## Leakage
- Signals with any linked tender: 3251. Tender on or before the signal (and none after): 6. Same procedure as the signal: 0. Share not ahead: 0.2%.
- Hits inside 7 days: 40 (2.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 3827; already in a notice on or before the signal date: 11; only ever in awards, direct awards or prior notices (no call): 576.

## Out of time
- cut 2024-06-10: before 14% (1210 of 8679), after 15% (540 of 3621). Holds.

## Organisations
- 2600 organisations in the signals, 2572 found as buyers in the corpus (1375 exact name, 9 by name inside name, 9 by key words, 1179 by national id); 28 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-17: COMUNE DI LEGNANO, LA SCUOLA SI FA CITTA' - EX VERRI -EFFICIENTAMENTO ENERGETICO, RISTRUTTURAZIONE INTERNA PER REALIZZAZIONE DI COMMUNITY HUB (L00807960158202400005). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=92218)  
  **Predicted** If a buyer lists a works project of EUR 1 million or more for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-01-16.  
  **Happened** 2024-10-17, 274 days later: COMUNE DI LEGNANO, INDAGINE DI MERCATO LAVORI VERRI. [anac:B386C59BF2](https://dettaglio-cig.anticorruzione.it/cig/B386C59BF2)
- **Saw** 2024-01-29: UNIVERSITA DEGLI STUDI DI TRIESTE, Edifici "C2"-"C5" - Adeguamento alle norme di sicurezza (L80013890324202000007). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=92921)  
  **Predicted** If a buyer lists a works project of EUR 1 million or more for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-01-28.  
  **Happened** 2024-03-04, 35 days later: MINISTERO II.TT. PROVV. INT. OO.PP. VENETO FRIULI TRENTINO, LAVORI DI ADEGUAMENTO EDIFICI C2 C5 NEL COMPRENSORIO UNIVERSITARIO DI P.LE EUROPA,1 - TRIESTE. [anac:B09F03094E](https://dettaglio-cig.anticorruzione.it/cig/B09F03094E)
- **Saw** 2024-01-30: ROMA CAPITALE, MANUTENZIONE STRAORDINARIA TRATTI AMMALORATI STRADE RICADENTI NELL’AMBITO TERRITORIALE LOTTO 1 MUNICIPIO VII (L02438750586202300773). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=93009)  
  **Predicted** If a buyer lists a works project of EUR 1 million or more for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-01-29.  
  **Happened** 2024-12-24, 329 days later: ROMA CAPITALE, PT20230093, RELATIVO ALL'AFFIDAMENTO DEI LAVORI DI MANUTENZIONE STRAORDINARIA TRATTI AMMALORATI STRADE RICADENTI NELL'AMBITO TERRITORIALE LOTTO 1 MUNICIPIO VII CUP J87H22003450004.. [anac:B4F776F05E](https://dettaglio-cig.anticorruzione.it/cig/B4F776F05E)
- **Saw** 2024-03-22: ISTITUTO NAZIONALE PERL ASSICURAZIONE CONTRO GLI INFORTUNI SUL LAVORO, ANCONA: Realizzazione nuova sede (L01165400589201900097). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=95736)  
  **Predicted** If a buyer lists a works project of EUR 1 million or more for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-03-22.  
  **Happened** 2024-09-19, 181 days later: ISTITUTO NAZIONALE PERL ASSICURAZIONE CONTRO GLI INFORTUNI SUL LAVORO, LAVORI FINALIZZATI ALLA COSTRUZIONE DI UN NUOVO EDIFICIO AD ANCONA IN VIA CURTATONE, PREVIA DEMOLIZIONE DELL'ESISTENTE, DA DESTINARE A SEDI INAIL. [anac:B313F49E02](https://dettaglio-cig.anticorruzione.it/cig/B313F49E02)
- **Saw** 2024-05-08: E.R.S.U. - UNIVERSITA STUDI CATANIA, RICONVERSIONE DELLEX PRESIDIO OSPEDALIERO SANTO BAMBINO DI CATANIA IN RESIDENZA UNIVERSITARIA - L.388 V Bando  (L80006770871202200006). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=97902)  
  **Predicted** If a buyer lists a works project of EUR 1 million or more for the first year of its three-year works programme and no works lot quoting its codes exists yet in the ANAC register, expect a works tender lot under a non-direct procedure (ANAC register) quoting the same CUI or the line's CUP within 365 days of the programme being visible on the portal. Window closes 2025-05-08.  
  **Happened** 2024-08-07, 91 days later: CENTRALE UNICA DI COMMITTENZA TRINAKRIA SUD, PROCEDURA DI GARA APERTA PER L'AFFIDAMENTO DELL'APPALTO INTEGRATO DI PROGETTAZIONE ESECUTIVA, COORDINAMENTO DELLA SICUREZZA IN FASE DI PROGETTAZIONE ED ESECUZIONE DEI LAVORI PER LA RICONVERSIONE DELL'EX PRESIDIO OSPEDALIERO SANTO BAMBINO DI CATANIA IN RESIDENZA UNIVERSITARIA SULLA BASE DEL PROGETTO . [anac:B2B6A83DDA](https://dettaglio-cig.anticorruzione.it/cig/B2B6A83DDA)

Signals with no tender (false alarms): 2023-07-03 COMUNE DI VILLACHIARA (L00883000176202400001); 2024-02-01 COMUNE DI VARESE (L00441340122202400006); 2024-05-27 COMUNE DI TERRACINA (L00246180590201900052).
Tenders with no signal (misses): [anac:BD9A3FEC34](https://dettaglio-cig.anticorruzione.it/cig/BD9A3FEC34) 2026-10-31; [ted:753056-2026](https://ted.europa.eu/en/notice/-/detail/753056-2026) 2026-10-30; [ted:753090-2026](https://ted.europa.eu/en/notice/-/detail/753090-2026) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-31; plus lab/corpus_extra/w4pe-it-anac-works.jsonl (180953 tenders). Thresholds: lab/bench.py, top of file.

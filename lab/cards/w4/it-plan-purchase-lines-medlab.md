# PARTIAL: Italy: purchase programme lines for medical and laboratory supplies, first year, not yet tendered

**Idea.** Italian public buyers must list every purchase of goods or services of EUR 140,000 or more in a three-year purchase programme before they tender it; each line has a code (CUI), a CPV code, an amount and a planned year, and the tender lot is supposed to quote the code.
**Rule.** If a buyer lists a medical or laboratory purchase (CPV 33 or 38) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** MIT Servizio Contratti Pubblici, programmi triennali degli acquisti di beni e servizi (public REST API, no key)

**Verdict: PARTIAL.** fails: hit rate (9.9%, 95% interval 9.3% to 11% (lower end must reach 10%))

| | |
|---|---|
| Signals | 8899 in the file, 8865 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 9.9%: 877 of 8865 (95% interval 9.3% to 11%) |
| Baseline 1: same organisations, random days away from the signal's own window | 98% (organisation level; after the signal: 97%; n=8483) |
| Baseline 2: matched organisations without the signal | 79% (563 control organisations) |
| Same organisations, same length of time just before the signal | 99% |
| Lift over random days | 0.99 (95% interval 0.98 to 0.99) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.22 (95% interval 1.21 to 1.24) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 6 of 1417 codes ever seen in a notice |
| Lead time (signal to tender) | median 143.0 days; middle half 69.0 to 229.0; 90% at least 30 days ahead (n=877) |
| Real tenders in scope | 69026; caught 4377 (6.3%); missed 64649 |
| Of those in Viran's dataset | 132 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 8876 | 6.2% (550) | 3.7% (2583 of 69026) | 0.99 |
| balanced | 365 | 8865 | 9.9% (877) | 6.3% (4377 of 69026) | 0.99 |
| wide | 540 | 8413 | 12% (1018) | 7.9% (5436 of 69026) | 0.99 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 8865 scoreable signals (need 30)
- FAIL **hit rate**: 9.9%, 95% interval 9.3% to 11% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 4 of 1157 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 0.99 (95% interval 0.98 to 0.99) over a baseline of 98%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 143.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-26: before 10% (658 of 6478), after 9.2% (219 of 2387)

## Leakage
- Signals with any linked tender: 1157. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0.2%.
- Hits inside 7 days: 18 (2.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1417; already in a notice on or before the signal date: 6; only ever in awards, direct awards or prior notices (no call): 260.

## Out of time
- cut 2024-06-26: before 10% (658 of 6478), after 9.2% (219 of 2387). Holds.

## Organisations
- 366 organisations in the signals, 358 found as buyers in the corpus (102 exact name, 0 by name inside name, 0 by key words, 256 by national id); 8 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-30: AZIENDA SOCIO-SANITARIA TERRITORIALE DEGLI SPEDALI CIVILI DI BRESCIA, MASCHERINE FFP (F03775110988202200019). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=87282)  
  **Predicted** If a buyer lists a medical or laboratory purchase (CPV 33 or 38) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2024-10-29.  
  **Happened** 2024-03-21, 143 days later: AZIENDA SOCIO-SANITARIA TERRITORIALE DEGLI SPEDALI CIVILI DI BRESCIA, MASCHERA CHIRURGICA PEDIATRICA. [anac:B0E98BD90F](https://dettaglio-cig.anticorruzione.it/cig/B0E98BD90F)
- **Saw** 2024-03-29: FONDAZIONE IRCCS ISTITUTO NEUROLOGICO CARLO BESTA, SISTEMA ROBOTICO STEREOTASSICO CON INTERFACCIA DI CONNESSIONE PER L'ESECUZIONE DI ELETTROCOAGULAZIONI TRAMITE ELETTRODI DI PROFONDITA' (F01668320151202400029). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=96378)  
  **Predicted** If a buyer lists a medical or laboratory purchase (CPV 33 or 38) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-03-29.  
  **Happened** 2024-11-13, 229 days later: FONDAZIONE IRCCS ISTITUTO NEUROLOGICO CARLO BESTA, ACQUISTO INSTALLAZIONE MESSA IN FUNZIONE DEL SISTEMA ROBOTICO STEREOTASSICO COMPRENSIVO DI INTERFACCIA DI CONNESSIONE PER ESECUZIONE DI ELETTROCOAGULAZIONE TRAMITE ELETTRODI DI PROFONDITA. [anac:B4387A8B4D](https://dettaglio-cig.anticorruzione.it/cig/B4387A8B4D)
- **Saw** 2024-04-30: AZIENDA SANITARIA OSPEDALIERA SS. ANTONIO E BIAGIO E C. ARRIGO, FORNITURA DI  TEST RAPIDI PER RICERCA QUALITATIVA ANTIGENE SPECIFICO VIRUS SARS-COV-2 E INFLUENZA SU POCT (F01640560064202400022). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=97604)  
  **Predicted** If a buyer lists a medical or laboratory purchase (CPV 33 or 38) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-04-30.  
  **Happened** 2025-03-13, 317 days later: AZIENDA SANITARIA OSPEDALIERA SS. ANTONIO E BIAGIO E C. ARRIGO, FORNITURA DI TEST RAPIDI PER RICERCA QUALITATIVA ANTIGENE SPECIFICO VIRUS SARSCOV- 2 E INFLUENZA SU POCT. [anac:B60B22ED3C](https://dettaglio-cig.anticorruzione.it/cig/B60B22ED3C)
- **Saw** 2024-05-27: CONSIGLIO NAZIONALE DELLE RICERCHE, Permeametro per caratterizzazione di materiali magnetici dolci e Isteresigrafo per caratterizzazione magnetica di magneti permanenti (F80054330586202400045). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=98732)  
  **Predicted** If a buyer lists a medical or laboratory purchase (CPV 33 or 38) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-05-27.  
  **Happened** 2024-06-26, 30 days later: CONSIGLIO NAZIONALE DELLE RICERCHE, FORNITURA DI UN PERMEAMETRO PER LA MISURA DELLE PROPRIET� MAGNETICHE IN DC E AC DI MATERIALI MAGNETICI DOLCI. [anac:B23590A27C](https://dettaglio-cig.anticorruzione.it/cig/B23590A27C)
- **Saw** 2024-12-19: AZIENDA SANITARIA LOCALE TO3 , FORNITURA DI SATURIMETRI E RELATIVO MATERIALE DI CONSUMO OCCORRENTE AL DIPARTIMENTO DI EMERGENZA TERRITORIALE 118 E ALL’ASL TO3 (F09735650013202400118). [source](https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=106606)  
  **Predicted** If a buyer lists a medical or laboratory purchase (CPV 33 or 38) for the first year of its three-year purchase programme and no lot quoting its code exists yet in the ANAC register, expect a goods or services tender lot under a competitive procedure (ANAC register) quoting the same line code within 365 days of the programme being visible on the portal. Window closes 2025-12-19.  
  **Happened** 2025-02-26, 69 days later: AZIENDA SANITARIA LOCALE TO3 , FORNITURA DI SATURIMETRI E MATERIALE DI CONSUMO DEDICATO. [anac:B5D074A134](https://dettaglio-cig.anticorruzione.it/cig/B5D074A134)

Signals with no tender (false alarms): 2023-08-02 COMUNITA' MONTANA BUSSENTO-LAMBRO E MINGARDO (F04672600659202300004); 2024-03-06 AZIENDA USL FERRARA (F01295960387202400063); 2024-05-31 FONDAZIONE HUMAN TECHNOPOLE (F97821360159202400003).
Tenders with no signal (misses): [ted:753056-2026](https://ted.europa.eu/en/notice/-/detail/753056-2026) 2026-10-30; [ted:753157-2026](https://ted.europa.eu/en/notice/-/detail/753157-2026) 2026-10-30; [ted:753170-2026](https://ted.europa.eu/en/notice/-/detail/753170-2026) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-01-01 to 2026-10-31; plus lab/corpus_extra/w4pe-it-anac-purchases.jsonl (147387 tenders). Thresholds: lab/bench.py, top of file.

# DEAD: Asset age from the buyer's own past award: spectrometers, analysers and microscopes, 10 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 10 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought spectrometers, analysers and microscopes, expect its call for the same class (same first five CPV digits) within one year either side of the 10th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.00, interval 0.92 to 1.09, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 3075 in the file, 2679 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 31%: 836 of 2679 (95% interval 29% to 33%) |
| Baseline 1: same organisations, random days away from the signal's own window | 31% (organisation level; after the signal: 31%; n=2287) |
| Baseline 2: matched organisations without the signal | 22% (961 control organisations) |
| Same organisations, same length of time just before the signal | 31% |
| Lift over random days | 1.00 (95% interval 0.92 to 1.09) |
| Lift over matched organisations | 1.42 (95% interval 1.29 to 1.55) |
| Lead time (signal to tender) | median 247.5 days; middle half 94.8 to 442.5; 90% at least 30 days ahead (n=836) |
| Real tenders in scope | 7948; caught 2590 (33%); missed 5358 |
| Of those in Viran's dataset | 103 in scope, 8 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2679 | 26% (699) | 24% (1917 of 7948) | 0.95 |
| balanced | 365 | 2679 | 31% (836) | 33% (2590 of 7948) | 1.00 |
| wide | 730 | 1947 | 38% (736) | 44% (3523 of 7948) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2679 scoreable signals (need 30)
- PASS **hit rate**: 31%, 95% interval 29% to 33% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.92 to 1.09) over a baseline of 31%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.42 (95% interval 1.29 to 1.55) over a baseline of 22%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 247.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-10-23: before 31% (584 of 1876), after 31% (252 of 803)

## Leakage
- Signals with any linked tender: 1090. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 22 (2.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3075.

## Out of time
- cut 2023-10-23: before 31% (584 of 1876), after 31% (252 of 803). Holds.

## Organisations
- 1709 organisations in the signals, 1417 found as buyers in the corpus (991 exact name, 289 by name inside name, 137 by key words, 0 by national id); 292 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-07: Azienda Ospedaliera Universitaria Città della Salute e della Scienza di Torino, spectrometers, analysers and microscopes (award notice of 2014-03-06, CPV 38434540). [source](https://ted.europa.eu/en/notice/-/detail/81434-2014)  
  **Predicted** If a buyer's TED award notice shows it bought spectrometers, analysers and microscopes, expect its call for the same class (same first five CPV digits) within one year either side of the 10th anniversary of that award. Window closes 2025-03-06.  
  **Happened** 2024-05-22, 442 days later: A.O.U. CITTÀ DELLA SALUTE E DELLA SCIENZA DI TORINO, N. 1 MACCHINA CUORE-POLMONE, COMPRENDENTE I RELATIVI ACCESSORI. [ted:300862-2024](https://ted.europa.eu/en/notice/-/detail/300862-2024)
- **Saw** 2023-10-30: Národní muzeum, spectrometers, analysers and microscopes (award notice of 2014-10-29, CPV 38510000). [source](https://ted.europa.eu/en/notice/-/detail/371769-2014)  
  **Predicted** If a buyer's TED award notice shows it bought spectrometers, analysers and microscopes, expect its call for the same class (same first five CPV digits) within one year either side of the 10th anniversary of that award. Window closes 2025-10-29.  
  **Happened** 2025-06-25, 604 days later: Národní muzeum, Digitální 3D optický mikroskop. [ted:408207-2025](https://ted.europa.eu/en/notice/-/detail/408207-2025)
- **Saw** 2024-01-08: Uniwersytet Warszawski, Komory laminarne wraz z pipetorami (award notice of 2015-01-07, CPV 38434540). [source](https://ted.europa.eu/en/notice/-/detail/6492-2015)  
  **Predicted** If a buyer's TED award notice shows it bought spectrometers, analysers and microscopes, expect its call for the same class (same first five CPV digits) within one year either side of the 10th anniversary of that award. Window closes 2026-01-07.  
  **Happened** 2024-09-11, 247 days later: Uniwersytet Warszawski, dostawa aparatury laboratoryjnej dla CeNT UW – termocykler gradientowy. [ted:546763-2024](https://ted.europa.eu/en/notice/-/detail/546763-2024)
- **Saw** 2024-05-14: Autoritatea Nationala pentru Administrare si Reglementare in Comunicatii, spectrometers, analysers and microscopes (award notice of 2015-05-14, CPV 38433300). [source](https://ted.europa.eu/en/notice/-/detail/172364-2015)  
  **Predicted** If a buyer's TED award notice shows it bought spectrometers, analysers and microscopes, expect its call for the same class (same first five CPV digits) within one year either side of the 10th anniversary of that award. Window closes 2026-05-14.  
  **Happened** 2024-08-16, 94 days later: Autoritatea Nationala pentru Administrare si Reglementare in Comunicatii (ANCOM), Contract de furnizare având ca obiect livrarea de analizoare portabile de rețele și servicii de transmisiuni de date (cod CPV: 38433300-2), în conformitate cu cerintele minime obligatorii prevăzute în Sectiunea II: Caietul de sarcini.. [ted:493679-2024](https://ted.europa.eu/en/notice/-/detail/493679-2024)
- **Saw** 2024-07-29: Samodzielny Publiczny Szpital Kliniczny im. prof. A. Grucy CMKP, spectrometers, analysers and microscopes (award notice of 2015-07-29, CPV 38434000). [source](https://ted.europa.eu/en/notice/-/detail/270694-2015)  
  **Predicted** If a buyer's TED award notice shows it bought spectrometers, analysers and microscopes, expect its call for the same class (same first five CPV digits) within one year either side of the 10th anniversary of that award. Window closes 2026-07-29.  
  **Happened** 2024-08-27, 29 days later: Samodzielny Publiczny Szpital Kliniczny im. Prof. A. Grucy CMKP, Dostawa odczynników do oznaczeń immunohematologicznych z najmem automatycznych  analizatorów na okres 48 m-cy. [ted:512440-2024](https://ted.europa.eu/en/notice/-/detail/512440-2024)

Signals with no tender (false alarms): 2021-01-04 Universität Regensburg; 2022-04-19 Ίδρυμα Τεχνολογίας και Έρευνας; Ινστιτούτο Επιστημών Χημικής Μηχανικής; 2023-09-10 Centre hospitalier de Beauvais.
Tenders with no signal (misses): [ted:824834-2026](https://ted.europa.eu/en/notice/-/detail/824834-2026) 2026-11-27; [ted:825921-2026](https://ted.europa.eu/en/notice/-/detail/825921-2026) 2026-11-27; [ted:826259-2026](https://ted.europa.eu/en/notice/-/detail/826259-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PARTIAL: A tender ends with no winner, and the same object comes back

**Idea.** A tender that ends without a winner (cancelled, no offers, all offers rejected, budget too small) leaves the need in place, so the buyer comes back with a new call.
**Rule.** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms) in which no lot got a winner

**Verdict: PARTIAL.** fails: lead time (median 25.0 days (need 30))

| | |
|---|---|
| Signals | 3000 in the file, 3000 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 954 of 3000 (95% interval 30% to 33%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.5% (organisation level; after the signal: 32%; n=3000) |
| Baseline 2: matched organisations without the signal | 0.5% (6127 control organisations) |
| Same organisations, same length of time just before the signal | 25% |
| Lift over random days | 3.33 (95% interval 2.95 to 3.76) |
| Lift over matched organisations | 57.85 (95% interval 35.65 to 93.87) |
| Lead time (signal to tender) | median 25.0 days; middle half 8.0 to 64.0; 46% at least 30 days ahead (n=954) |
| Real tenders in scope | 198832; caught 2175 (1.1%); missed 196657 |
| Of those in Viran's dataset | 2825 in scope, 3 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 3000 | 26% (780) | 0.7% (1474 of 198832) | 4.13 |
| balanced | 180 | 3000 | 32% (954) | 1.1% (2175 of 198832) | 3.33 |
| wide | 365 | 3000 | 36% (1092) | 1.7% (3384 of 198832) | 2.60 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3000 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 30% to 33% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.33 (95% interval 2.95 to 3.76) over a baseline of 9.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 57.85 (95% interval 35.65 to 93.87) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 25.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-25: before 32% (679 of 2124), after 31% (275 of 876)

## Leakage
- Signals with any linked tender: 1143. Tender on or before the signal (and none after): 0. Same procedure as the signal: 20. Share not ahead: 1.0%.
- Hits inside 7 days: 184 (19%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3000.

## Out of time
- cut 2025-06-25: before 32% (679 of 2124), after 31% (275 of 876). Holds.

## Organisations
- 2272 organisations in the signals, 2272 found as buyers in the corpus (2272 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-24: MUNICIPIUL MOTRU, Result notice with no winner: ACHIZIȚIA DE DOTĂRI PENTRU ȘCOLILE DIN MUNICIPIUL MOTRU ÎN CADRUL PROIECTULUI „DOTAREA CU MOBILIER, MATERIALE DIDACTICE ŞI ECHIPAMENTE DIGITALE A UNITĂŢILOR DE . [source](https://ted.europa.eu/en/notice/-/detail/189007-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-09-20.  
  **Happened** 2025-05-27, 64 days later: MUNICIPIUL MOTRU, ACHIZIȚIA DE DOTĂRI PENTRU ȘCOLILE DIN MUNICIPIUL MOTRU ÎN CADRUL PROIECTULUI „DOTAREA CU MOBILIER, MATERIALE DIDACTICE ŞI ECHIPAMENTE DIGITALE A UNITĂŢILOR DE ÎNVĂŢĂMÂNT PREUNIVERSITAR DIN MUNICIPIUL MOTRU”, COD F-PNRR-DOTARI-2023-5739. [ted:342107-2025](https://ted.europa.eu/en/notice/-/detail/342107-2025)
- **Saw** 2025-05-14: Uniwersytecki Szpital Dziecięcy w Lublinie, Result notice with no winner: Postępowanie o udzielenie zamówienia publicznego prowadzone w trybie z wolnej ręki na dostawę materiałów dla Działu Diagnostyki Genetycznej. [source](https://ted.europa.eu/en/notice/-/detail/308001-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-11-10.  
  **Happened** 2025-09-05, 114 days later: Uniwersytecki Szpital Dziecięcy w Lublinie, Postępowanie o udzielenie zamówienia publicznego w trybie przetargu nieograniczonego na dostawę odczynników dla Działu Diagnostyki Genetycznej w zakresie diagnostyki guzów kości. [ted:581135-2025](https://ted.europa.eu/en/notice/-/detail/581135-2025)
- **Saw** 2025-05-30: Národný ústav tuberkulózy, pľúcnych chorôb a hrudníkovej chirurgie Vyšné Hágy, Result notice with no winner: Diagnostické súpravy - EIA testy. [source](https://ted.europa.eu/en/notice/-/detail/347978-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-11-26.  
  **Happened** 2025-06-02, 3 days later: Národný ústav tuberkulózy, pľúcnych chorôb a hrudníkovej chirurgie Vyšné Hágy, Diagnostické súpravy - EIA testy I. [ted:352002-2025](https://ted.europa.eu/en/notice/-/detail/352002-2025)
- **Saw** 2025-06-13: Liepājas valstspilsētas pašvaldība, Result notice with no winner: Aprīkojuma iegāde ūdenstilpju attīrīšanas tehnikai. [source](https://ted.europa.eu/en/notice/-/detail/383158-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-12-10.  
  **Happened** 2025-07-08, 25 days later: Liepājas valstspilsētas pašvaldība, Aprīkojuma iegāde ūdenstilpju attīrīšanas tehnikai. [ted:442041-2025](https://ted.europa.eu/en/notice/-/detail/442041-2025)
- **Saw** 2025-08-13: Ředitelství silnic a dálnic s. p., Result notice with no winner: Zázemí pro Rychlou Rotu. [source](https://ted.europa.eu/en/notice/-/detail/529051-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-02-09.  
  **Happened** 2025-08-21, 8 days later: Ředitelství silnic a dálnic s. p., Zázemí pro Rychlou Rotu. [ted:546506-2025](https://ted.europa.eu/en/notice/-/detail/546506-2025)

Signals with no tender (false alarms): 2025-01-02 МИНИ МАРИЦА - ИЗТОК ЕАД; 2025-03-14 Smiltenes novada pašvaldība; 2025-06-17 Stadion Śląski w Chorzowie.
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824565-2026](https://ted.europa.eu/en/notice/-/detail/824565-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

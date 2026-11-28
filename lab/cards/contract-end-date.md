# PARTIAL: Contract end date in the award notice, with and without option periods

**Idea.** An award notice says when the contract ends. The buyer has to re-tender before that date, unless the contract can be renewed.
**Rule.** If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) between 12 months before and 3 months after that date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED award notices (eForms): contract start, duration or end date, and maximum number of renewals (fields BT-536, BT-36, BT-537, BT-58)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.18 (95% interval 1.14 to 1.22) over a baseline of 59%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 12000 in the file, 4277 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 70%: 2980 of 4277 (95% interval 68% to 71%) |
| Baseline 1: same organisations, random days away from the signal's own window | 59% (organisation level; after the signal: 70%; n=4263) |
| Baseline 2: matched organisations without the signal | 18% (8647 control organisations) |
| Same organisations, same length of time just before the signal | 68% |
| Lift over random days | 1.18 (95% interval 1.14 to 1.22) |
| Lift over matched organisations | 3.79 (95% interval 3.55 to 4.05) |
| Lead time (signal to tender) | median 153.0 days; middle half 34.0 to 285.0; 77% at least 30 days ahead (n=2980) |
| Real tenders in scope | 541665; caught 35564 (6.6%); missed 506101 |
| Of those in Viran's dataset | 4516 in scope, 293 caught |

## What to tune: which contracts count: only those that state no renewal, or also those that say nothing, or also those with option periods
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["no renewal"] | 2040 | 70% (1432) | 2.2% (11676 of 541665) | 1.21 |
| balanced | ["no renewal", "not stated"] | 4277 | 70% (2980) | 6.6% (35564 of 541665) | 1.18 |
| wide | ["no renewal", "not stated", "renewals allowed"] | 6148 | 60% (3713) | 7.6% (41062 of 541665) | 1.16 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4277 scoreable signals (need 30)
- PASS **hit rate**: 70%, 95% interval 68% to 71% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.18 (95% interval 1.14 to 1.22) over a baseline of 59%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.79 (95% interval 3.55 to 4.05) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 153.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-30: before 72% (2153 of 2994), after 64% (827 of 1283)

## Leakage
- Signals with any linked tender: 7478. Tender on or before the signal (and none after): 861. Same procedure as the signal: 53. Share not ahead: 0.3%.
- Hits inside 7 days: 247 (8.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 12000.

## Out of time
- cut 2025-04-30: before 72% (2153 of 2994), after 64% (827 of 1283). Holds.

## Organisations
- 6082 organisations in the signals, 6082 found as buyers in the corpus (6082 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-15: Samodzielny Publiczny Szpital Kliniczny im. Prof. A. Grucy CMKP, Award notice: Sprzedaż energii elektrycznej dla SPSK. Term 12 months, ends 2025-06-01; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/285096-2024)  
  **Predicted** If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) between 12 months before and 3 months after that date. Window closes 2025-08-30.  
  **Happened** 2025-02-24, 285 days later: Samodzielny Publiczny Szpital Kliniczny im. Prof. A. Grucy CMKP, Sprzedaż energii elektrycznej dla SPSK w Otwocku. [ted:120120-2025](https://ted.europa.eu/en/notice/-/detail/120120-2025)
- **Saw** 2024-09-27: СТОЛИЧНА ОБЩИНА, Award notice: Доставка на специализирана храна (смески и гранули) за екзотични животни за нуждите на ОП "Зоологическа градина - София". Term 12 months, ends 2025-09-25; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/583299-2024)  
  **Predicted** If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) between 12 months before and 3 months after that date. Window closes 2025-12-24.  
  **Happened** 2024-10-31, 34 days later: СТОЛИЧНА ОБЩИНА, Доставка на гранулирана храна за възрастни и малки /до 4 м. възраст/ кучета настанени в обектите на ОП „Екоравновесие“ по две обособени позиции. [ted:664178-2024](https://ted.europa.eu/en/notice/-/detail/664178-2024)
- **Saw** 2025-03-31: Spitalul Clinic de Urgenta Bagdasar-Arseni, Award notice: STIMULATOARE CARDIACE. Term 24 months, ends 2026-08-22; no renewal.. [source](https://ted.europa.eu/en/notice/-/detail/205407-2025)  
  **Predicted** If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) between 12 months before and 3 months after that date. Window closes 2026-11-20.  
  **Happened** 2026-05-06, 401 days later: Spitalul Clinic de Urgenta Bagdasar-Arseni, MATERIALE SPECIFICE PROCEDURILOR DE DIAGNOSTIC ŞI TRATAMENT ÎN CARDIOLOGIA INTERVENŢIONALĂ. [ted:310637-2026](https://ted.europa.eu/en/notice/-/detail/310637-2026)
- **Saw** 2025-04-29: PARCHETUL DE PE LANGA INALTA CURTE DE CASATIE SI JUSTITIE, Award notice: Scannere și multifuncționale A4 şi A3 pentru unităţile de parchet de pe lângă curţile de apel, PÎCCJ, DNA şi DIICOT. Term 5 months, ends 2025-08-31; no renewal.. [source](https://ted.europa.eu/en/notice/-/detail/274861-2025)  
  **Predicted** If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) between 12 months before and 3 months after that date. Window closes 2025-11-29.  
  **Happened** 2025-09-29, 153 days later: PARCHETUL DE PE LANGA INALTA CURTE DE CASATIE SI JUSTITIE, Furnizarea și instalarea echipamentelor pentru infrastructura de comunicații a camerelor tehnice de date cat și relocarea echipamentelor existente/ PÎCCJ. [ted:633117-2025](https://ted.europa.eu/en/notice/-/detail/633117-2025)
- **Saw** 2026-02-05: Inspectoratul pentru Situatii de Urgenta BANAT al Judetului Timis, Award notice: Servicii de  reparare și de întreținere, pentru vehiculele din parcul tehnic al Inspectoratului pentru Situaţii de Urgen. Term 24 months, ends 2026-07-13; no renewal.. [source](https://ted.europa.eu/en/notice/-/detail/83618-2026)  
  **Predicted** If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) between 12 months before and 3 months after that date. Window closes 2026-10-11.  
  **Happened** 2026-02-13, 8 days later: INSPECTORATUL PENTRU SITUATII DE URGENTA "UNIREA" AL JUDETULUI ALBA, Acord cadru de furnizare a produselor tip lot 1: Autospecială / Autovehicul pentru muncă operativ; Lot 2: Autospecială / Autovehicul pentru transport tip 8+1 locuri. [ted:105920-2026](https://ted.europa.eu/en/notice/-/detail/105920-2026)

Signals with no tender (false alarms): 2025-02-14 Szpital Miejski nr 4 w Gliwicach Sp. z o.o.; 2024-09-20 ОБЩИНА ВРАЦА; 2024-06-25 Česká republika - Agentura ochrany přírody a krajiny České republiky.
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824567-2026](https://ted.europa.eu/en/notice/-/detail/824567-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

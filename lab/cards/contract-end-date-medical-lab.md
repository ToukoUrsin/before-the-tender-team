# DEAD: Contract end date, medical and laboratory contracts only

**Idea.** The same end-date rule on what a medical or laboratory supplier sells: CPV 33, 38 and equipment maintenance 5042.
**Rule.** If an award notice for medical or laboratory goods or their maintenance states the contract's end date, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after that date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED award notices (eForms): contract start, duration or end date, and maximum number of renewals (fields BT-536, BT-36, BT-537, BT-58)

**Verdict: DEAD.** these organisations publish such a tender anyway: 79% of random days are followed by one inside the window, so the best possible lift is 1.26 and the measured one is 1.11

| | |
|---|---|
| Signals | 9000 in the file, 4665 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 88%: 4106 of 4665 (95% interval 87% to 89%) |
| Baseline 1: same organisations, random days away from the signal's own window | 79% (organisation level; after the signal: 88%; n=4664) |
| Baseline 2: matched organisations without the signal | 15% (3574 control organisations) |
| Same organisations, same length of time just before the signal | 88% |
| Lift over random days | 1.11 (95% interval 1.09 to 1.13) |
| Lift over matched organisations | 6.02 (95% interval 5.61 to 6.45) |
| Lead time (signal to tender) | median 77.0 days; middle half 17.0 to 259.0; 66% at least 30 days ahead (n=4106) |
| Real tenders in scope | 211040; caught 31578 (15%); missed 179462 |
| Of those in Viran's dataset | 2274 in scope, 381 caught |

## What to tune: which contracts count: only those that state no renewal, or also those that say nothing, or also those with option periods
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["no renewal"] | 876 | 84% (733) | 1.8% (3838 of 211040) | 1.12 |
| balanced | ["no renewal", "not stated"] | 4665 | 88% (4106) | 15% (31578 of 211040) | 1.11 |
| wide | ["no renewal", "not stated", "renewals allowed"] | 4879 | 88% (4269) | 16% (33052 of 211040) | 1.11 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4665 scoreable signals (need 30)
- PASS **hit rate**: 88%, 95% interval 87% to 89% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.11 (95% interval 1.09 to 1.13) over a baseline of 79%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 6.02 (95% interval 5.61 to 6.45) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 77.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-08: before 89% (2922 of 3265), after 85% (1184 of 1400)

## Leakage
- Signals with any linked tender: 8062. Tender on or before the signal (and none after): 411. Same procedure as the signal: 22. Share not ahead: 0.1%.
- Hits inside 7 days: 479 (12%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 9000.

## Out of time
- cut 2025-04-08: before 89% (2922 of 3265), after 85% (1184 of 1400). Holds.

## Organisations
- 1850 organisations in the signals, 1850 found as buyers in the corpus (1850 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-06-24: Masarykův onkologický ústav, Award notice: Ultrazvukový přístroj pro ARO [2024]. Term 24 months, ends 2026-06-15; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/370901-2024)  
  **Predicted** If an award notice for medical or laboratory goods or their maintenance states the contract's end date, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after that date. Window closes 2026-09-13.  
  **Happened** 2025-07-10, 381 days later: Masarykův onkologický ústav, Ultrasonograf pro COS [2025]. [ted:451549-2025](https://ted.europa.eu/en/notice/-/detail/451549-2025)
- **Saw** 2024-10-28: КОМИСИЯ ЗА РЕГУЛИРАНЕ НА СЪОБЩЕНИЯТА, Award notice: „Доставка на измервателна апаратура за лаборатория за електромагнитна съвместимост“. Term 12 months, ends 2025-12-02; no renewal.. [source](https://ted.europa.eu/en/notice/-/detail/654674-2024)  
  **Predicted** If an award notice for medical or laboratory goods or their maintenance states the contract's end date, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after that date. Window closes 2026-03-02.  
  **Happened** 2025-07-14, 259 days later: КОМИСИЯ ЗА РЕГУЛИРАНЕ НА СЪОБЩЕНИЯТА, „Доставка на специализирано оборудване за лаборатория за електромагнитна съвместимост“. [ted:456963-2025](https://ted.europa.eu/en/notice/-/detail/456963-2025)
- **Saw** 2025-02-12: Wojewódzki Szpital Specjalistyczny im. J. Gromkowskiego, Award notice: PN 75/24 - Dostawa środków kontrastowych. Term 12 months, ends 2025-12-20; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/94408-2025)  
  **Predicted** If an award notice for medical or laboratory goods or their maintenance states the contract's end date, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after that date. Window closes 2026-03-20.  
  **Happened** 2025-02-17, 5 days later: Wojewódzki Szpital Specjalistyczny im. J. Gromkowskiego we Wrocławiu, PN 16/25 dostawa leków refundowanych w programach lekowych. [ted:106339-2025](https://ted.europa.eu/en/notice/-/detail/106339-2025)
- **Saw** 2025-07-01: КОМПЛЕКСЕН ОНКОЛОГИЧЕН ЦЕНТЪР - ШУМЕН ЕООД, Award notice: "Доставка на Напълно интегрирани инфузионни комплекти за прецизно контролирани терапии с дистанционно наблюдение, за леч. Term 12 months, ends 2026-05-31; no renewal.. [source](https://ted.europa.eu/en/notice/-/detail/425169-2025)  
  **Predicted** If an award notice for medical or laboratory goods or their maintenance states the contract's end date, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after that date. Window closes 2026-08-29.  
  **Happened** 2025-09-16, 77 days later: КОМПЛЕКСЕН ОНКОЛОГИЧЕН ЦЕНТЪР - ШУМЕН ЕООД, Доставка на медицински изделия и консумативи за нуждите на хирургичната дейност в "КОЦ-Шумен" ЕООД - Част I. [ted:604230-2025](https://ted.europa.eu/en/notice/-/detail/604230-2025)
- **Saw** 2025-08-22: Uniwersytecki Szpital Kliniczny w Białymstoku, Award notice: Dostawa asortymentu jednorazowego użytku do Kliniki Kardiochirurgii. Term 12 months, ends 2026-01-28; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/550751-2025)  
  **Predicted** If an award notice for medical or laboratory goods or their maintenance states the contract's end date, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after that date. Window closes 2026-04-28.  
  **Happened** 2025-09-08, 17 days later: Uniwersytecki Szpital Kliniczny w Białymstoku, Dostawa protez głosowych, specjalistycznych rurek tracheostomijnych oraz ostrzy do wiertarki otolaryngologicznej na potrzeby Kliniki Otolaryngologii. [ted:583226-2025](https://ted.europa.eu/en/notice/-/detail/583226-2025)

Signals with no tender (false alarms): 2025-02-14 Zespół Opieki Zdrowotnej w Dąbrowie Tarnowskiej; 2025-06-13 Agencia de Gestión Agraria y Pesquera de Andalucía; 2025-08-27 SPITALUL MUNICIPAL ORASTIE.
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824552-2026](https://ted.europa.eu/en/notice/-/detail/824552-2026) 2026-11-27; [ted:824600-2026](https://ted.europa.eu/en/notice/-/detail/824600-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

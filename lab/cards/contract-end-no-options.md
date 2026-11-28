# PARTIAL: Contract end date, contracts without option periods

**Idea.** The end date predicts the re-tender; option periods move it. This card isolates one case.
**Rule.** If an award notice states the end date and no renewal, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after that date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED award notices (eForms): contract start, duration or end date, and maximum number of renewals (fields BT-536, BT-36, BT-537, BT-58)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.18 (95% interval 1.14 to 1.23) over a baseline of 60%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 5000 in the file, 2549 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 71%: 1799 of 2549 (95% interval 69% to 72%) |
| Baseline 1: same organisations, random days away from the signal's own window | 60% (organisation level; after the signal: 71%; n=2549) |
| Baseline 2: matched organisations without the signal | 16% (3514 control organisations) |
| Same organisations, same length of time just before the signal | 67% |
| Lift over random days | 1.18 (95% interval 1.14 to 1.23) |
| Lift over matched organisations | 4.35 (95% interval 3.97 to 4.77) |
| Lead time (signal to tender) | median 146.0 days; middle half 30.0 to 278.5; 75% at least 30 days ahead (n=1799) |
| Real tenders in scope | 150267; caught 13367 (8.9%); missed 136900 |
| Of those in Viran's dataset | 1041 in scope, 114 caught |

## What to tune: how far around the end date we look
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-180, 60] | 2761 | 65% (1796) | 6.2% (9357 of 150267) | 1.28 |
| balanced | 90 | 2549 | 71% (1799) | 8.9% (13367 of 150267) | 1.18 |
| wide | [-540, 180] | 1873 | 75% (1404) | 10% (15501 of 150267) | 1.21 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2549 scoreable signals (need 30)
- PASS **hit rate**: 71%, 95% interval 69% to 72% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.18 (95% interval 1.14 to 1.23) over a baseline of 60%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.35 (95% interval 3.97 to 4.77) over a baseline of 16%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 146.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-03: before 72% (1295 of 1788), after 66% (504 of 761)

## Leakage
- Signals with any linked tender: 4344. Tender on or before the signal (and none after): 988. Same procedure as the signal: 12. Share not ahead: 0.1%.
- Hits inside 7 days: 171 (9.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 5000.

## Out of time
- cut 2025-06-03: before 72% (1295 of 1788), after 66% (504 of 761). Holds.

## Organisations
- 1820 organisations in the signals, 1820 found as buyers in the corpus (1820 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-06-12: AB "Klaipėdos vanduo", Award notice: 3-ios vandenvietės energetiškai efektyvesnių drenų siurbliai su pastovaus magneto varikliais. Term 6 months, ends 2024-11-19; no renewal.. [source](https://ted.europa.eu/en/notice/-/detail/346207-2024)  
  **Predicted** If an award notice states the end date and no renewal, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after that date. Window closes 2025-02-17.  
  **Happened** 2024-07-12, 30 days later: AB "Klaipėdos vanduo", Klaipėdos m. 3-čios vandenvietės 2-o kėlimo energetiškai efektyvių siurblių įsigijimas ir sumontavimas. [ted:420095-2024](https://ted.europa.eu/en/notice/-/detail/420095-2024)
- **Saw** 2024-08-14: Universitatea de Stiinte Agronomice si Medicina Veterinara din Bucuresti, Award notice: Furnizare, instalare si punere in funcțiune  Echipamente de monitorizare, detectare si analiză. Term 12 months, ends 2025-08-01; no renewal.. [source](https://ted.europa.eu/en/notice/-/detail/489889-2024)  
  **Predicted** If an award notice states the end date and no renewal, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after that date. Window closes 2025-10-30.  
  **Happened** 2024-08-21, 7 days later: Universitatea de Stiinte Agronomice si Medicina Veterinara din Bucuresti, “Furnizare, instalare și punere în funcțiune produse/echipamente pentru
 Laborator de agricultură digitală”. [ted:500398-2024](https://ted.europa.eu/en/notice/-/detail/500398-2024)
- **Saw** 2024-10-17: ПЪРВА СПЕЦИАЛИЗИРАНА АКУШЕРО-ГИНЕКОЛОГИЧНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ "СВЕТА СОФИЯ" ЕАД, Award notice: "Доставка на лекарствени продукти от групи с АТС код - H, J, L, M, N, R, S, V за нуждите на ПСАГБАЛ "Света София" ЕАД /2. Term 14 months, ends 2025-11-01; no renewal.. [source](https://ted.europa.eu/en/notice/-/detail/629765-2024)  
  **Predicted** If an award notice states the end date and no renewal, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after that date. Window closes 2026-01-30.  
  **Happened** 2025-07-22, 278 days later: ПЪРВА СПЕЦИАЛИЗИРАНА АКУШЕРО-ГИНЕКОЛОГИЧНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ "СВЕТА СОФИЯ ЕАД, „Доставка на лекарствени продукти за нуждите на ПСАГБАЛ Света София ЕАД за периода 2025-2027г“. [ted:477279-2025](https://ted.europa.eu/en/notice/-/detail/477279-2025)
- **Saw** 2025-05-13: MINISTERUL APARARII - U.M.  02192, Award notice: Alimente cu termen lung de conservare. Term 12 months, ends 2026-01-23; no renewal.. [source](https://ted.europa.eu/en/notice/-/detail/307284-2025)  
  **Predicted** If an award notice states the end date and no renewal, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after that date. Window closes 2026-04-23.  
  **Happened** 2025-10-06, 146 days later: MINISTERUL APARARII - U.M.  02192, Alimente cu termen lung de conservare. [ted:652183-2025](https://ted.europa.eu/en/notice/-/detail/652183-2025)
- **Saw** 2025-07-07: Spitalul Clinic Judetean de Urgenta Craiova, Award notice: Software medical de auto-conturare pentru “Dotarea SCJU Craiova cu echipamente pentru diagnosticarea și tratarea canceru. Term 12 months, ends 2026-07-02; no renewal.. [source](https://ted.europa.eu/en/notice/-/detail/440840-2025)  
  **Predicted** If an award notice states the end date and no renewal, expect the same buyer's new call in the same CPV group between 12 months before and 3 months after that date. Window closes 2026-09-30.  
  **Happened** 2026-08-28, 417 days later: Spitalul Clinic Judetean de Urgenta Craiova, Dotarea Unității de Supraveghere și Tratament Avansat al Pacienților Cardiaci Critici (USTACC). [ted:595638-2026](https://ted.europa.eu/en/notice/-/detail/595638-2026)

Signals with no tender (false alarms): 2025-02-14 Szpital Miejski nr 4 w Gliwicach Sp. z o.o.; 2025-06-10 SECTOR 3 AL MUNICIPIULUI BUCURESTI; 2024-09-09 Spitalul Clinic de Pneumoftiziologie Victor Babes Craiova.
Tenders with no signal (misses): [ted:824568-2026](https://ted.europa.eu/en/notice/-/detail/824568-2026) 2026-11-27; [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27; [ted:824629-2026](https://ted.europa.eu/en/notice/-/detail/824629-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

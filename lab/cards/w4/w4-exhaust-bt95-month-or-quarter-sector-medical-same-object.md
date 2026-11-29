# PROVEN: TED next-notice field (day, month or quarter stated), sector medical (same title start)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2519 in the file, 2244 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 43%: 967 of 2244 (95% interval 41% to 45%) |
| Baseline 1: same organisations, random days away from the signal's own window | 28% (organisation level; after the signal: 43%; n=2244) |
| Baseline 2: matched organisations without the signal | 3.1% (1347 control organisations) |
| Same organisations, same length of time just before the signal | 29% |
| Lift over random days | 1.54 (95% interval 1.42 to 1.67) |
| Lift over matched organisations | 13.96 (95% interval 11.02 to 17.69) |
| Lead time (signal to tender) | median 383.0 days; middle half 330.0 to 667.0; 100% at least 30 days ahead (n=967) |
| Real tenders in scope | 63943; caught 1341 (2.1%); missed 62602 |
| Of those in Viran's dataset | 474 in scope, 1 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 2279 | 33% (750) | 1.5% (943 of 63943) | 1.49 |
| balanced | 90 | 2244 | 43% (967) | 2.1% (1341 of 63943) | 1.54 |
| wide | 270 | 2134 | 52% (1110) | 3.0% (1890 of 63943) | 1.27 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2244 scoreable signals (need 30)
- PASS **hit rate**: 43%, 95% interval 41% to 45% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.54 (95% interval 1.42 to 1.67) over a baseline of 28%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 13.96 (95% interval 11.02 to 17.69) over a baseline of 3.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 383.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-14: before 43% (672 of 1572), after 44% (295 of 672)

## Leakage
- Signals with any linked tender: 1239. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (0.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2519.

## Out of time
- cut 2023-03-14: before 43% (672 of 1572), after 44% (295 of 672). Holds.

## Organisations
- 595 organisations in the signals, 595 found as buyers in the corpus (280 exact name, 0 by name inside name, 0 by key words, 315 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-09-24: Centrum Pulmonologii i Torakochirurgii, Dostawa staplerów chirurgicznych oraz ładunków do staplerów, retraktorów oraz materiałów eksploatacyjnych do lasera chirurgicznego dla potrzeb Centrum | Estimated timing for further notices: III Kwartał 2022 r. | parsed window 2022-07-01..2022-09-30 (quarter) (481502-2021). [source](https://ted.europa.eu/en/notice/-/detail/481502-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2022-11-13.  
  **Happened** 2022-10-12, 383 days later: Centrum Pulmonologii i Torakochirurgii, Dostawa staplerów chirurgicznych, ładunków do staplerów,  retraktorów, klipsów oraz materiałów eksploatacyjnych do lasera chirurgicznego dla potrzeb Centrum Pulmonologii i Torakochirurgii w Bystrej,. [ted:558494-2022](https://ted.europa.eu/en/notice/-/detail/558494-2022)
- **Saw** 2021-11-02: Szpital Specjalistyczny w Brzozowie Podkarpacki Ośrodek Onkologiczny im. ks. B. Markiewicza, Dostawa wyrobów medycznych | Estimated timing for further notices: październik 2022r. | parsed window 2022-10-01..2022-10-31 (month) (558170-2021). [source](https://ted.europa.eu/en/notice/-/detail/558170-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2023-01-14.  
  **Happened** 2022-07-29, 269 days later: Szpital Specjalistyczny w Brzozowie Podkarpacki Ośrodek Onkologiczny im. Ks. B. Markiewicza, Dostawa wyrobów medycznych.. [ted:411889-2022](https://ted.europa.eu/en/notice/-/detail/411889-2022)
- **Saw** 2023-02-20: Wielospecjalistyczny Szpital Wojewódzki w Gorzowie Wlkp. Spółka z ograniczoną odpowiedzialnością, Dostawa leków, płynów infuzyjnych, preparatów do żywienia oraz preparatów farmaceutycznych | Estimated timing for further notices: I kwartał 2025r. | parsed window 2025-01-01..2025-03-31 (quarter) (106013-2023). [source](https://ted.europa.eu/en/notice/-/detail/106013-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2025-05-15.  
  **Happened** 2025-03-25, 764 days later: Wielospecjalistyczny Szpital Wojewódzki w Gorzowie Wlkp. Spółka z ograniczoną odpowiedzialnością, Dostawa leków, płynów infuzyjnych, produktów leczniczych, substancji farmaceutycznych oraz leków stosowanych w chemioterapii  i programach lekowych.. [ted:190887-2025](https://ted.europa.eu/en/notice/-/detail/190887-2025)
- **Saw** 2023-06-22: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - Д-Р БРАТАН ШУКЕРОВ АД, „Доставка на медицински изделия за нуждите на Инвазивна кардиология в МБАЛ „Д-р Братан Шукеров“ АД по обособени позиции“ | Estimated timing for further notices: юни 2025 г. | parsed window 2025-06-01..2025-06-30 (month) (372438-2023). [source](https://ted.europa.eu/en/notice/-/detail/372438-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2025-09-13.  
  **Happened** 2025-04-18, 666 days later: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - Д-Р БРАТАН ШУКЕРОВ АД, „Доставка на медицински изделия за нуждите на Инвазивна кардиология в МБАЛ „Д-р Братан Шукеров“ АД“. [ted:254994-2025](https://ted.europa.eu/en/notice/-/detail/254994-2025)
- **Saw** 2023-10-04: ARESZT ŚLEDCZY W BYTOMIU, Dostawa leków | Estimated timing for further notices: III-IV kwartał 2024 r. | parsed window 2024-10-01..2024-12-31 (quarter) (597890-2023). [source](https://ted.europa.eu/en/notice/-/detail/597890-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2025-02-13.  
  **Happened** 2024-08-29, 330 days later: Areszt Śledczy w Bytomiu, Dostawa leków. [ted:517744-2024](https://ted.europa.eu/en/notice/-/detail/517744-2024)

Signals with no tender (false alarms): 2023-01-30 СПЕЦИАЛИЗИРАНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ НА ОНКОЛОГИЧНИ ЗАБОЛЯВАНИЯ Д-Р МАРКО АНТОНОВ МАРКОВ-ВАРНА ЕООД (60270-2023); 2024-01-02 СПЕЦИАЛИЗИРАНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ НА ОНКОЛОГИЧНИ ЗАБОЛЯВАНИЯ Д-Р МАРКО АНТОНОВ МАРКОВ-ВАРНА ЕООД (993-2024); 2021-12-13 Uniwersytet Warmińsko-Mazurski w Olsztynie (634745-2021).
Tenders with no signal (misses): [ted:824574-2026](https://ted.europa.eu/en/notice/-/detail/824574-2026) 2026-11-27; [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27; [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PROVEN: Contract end date as a date: the same object, close to the stated end

**Idea.** An award notice says when the contract ends. The buyer has to re-tender before that date, unless the contract can be renewed.
**Rule.** If an award notice states the contract's end date and no renewal, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 6 months before and 2 months after that date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED award notices (eForms): contract start, duration or end date, and maximum number of renewals (fields BT-536, BT-36, BT-537, BT-58)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2000 in the file, 1119 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 360 of 1119 (95% interval 30% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 32%; n=1119) |
| Baseline 2: matched organisations without the signal | 1.0% (3688 control organisations) |
| Same organisations, same length of time just before the signal | 24% |
| Lift over random days | 1.52 (95% interval 1.32 to 1.75) |
| Lift over matched organisations | 31.35 (95% interval 17.53 to 56.06) |
| Lead time (signal to tender) | median 258.0 days; middle half 188.8 to 327.5; 97% at least 30 days ahead (n=360) |
| Real tenders in scope | 219355; caught 1452 (0.7%); missed 217903 |
| Of those in Viran's dataset | 1403 in scope, 5 caught |

## What to tune: how far around the end date we look
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-120, 30] | 1215 | 27% (328) | 0.5% (1015 of 219355) | 1.71 |
| balanced | 60 | 1119 | 32% (360) | 0.7% (1452 of 219355) | 1.52 |
| wide | [-365, 90] | 1052 | 36% (383) | 1.0% (2222 of 219355) | 1.34 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1119 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 30% to 35% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.52 (95% interval 1.32 to 1.75) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 31.35 (95% interval 17.53 to 56.06) over a baseline of 1.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.7% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 258.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-22: before 34% (267 of 786), after 28% (93 of 333)

## Leakage
- Signals with any linked tender: 882. Tender on or before the signal (and none after): 257. Same procedure as the signal: 8. Share not ahead: 0.7%.
- Hits inside 7 days: 2 (0.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2000.

## Out of time
- cut 2025-05-22: before 34% (267 of 786), after 28% (93 of 333). Holds.

## Organisations
- 1436 organisations in the signals, 1436 found as buyers in the corpus (1436 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-24: УНИВЕРСИТЕТСКА МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ "ЦАРИЦА ЙОАННА-ИСУЛ" ЕАД, Award notice: Доставка на медицински изделия за Хемодиализа и Перитонеална диализа за нуждите на УМБАЛ "Царица Йоанна - ИСУЛ" ЕАД. Term 24 months, ends 2026-05-21; no renewal.. [source](https://ted.europa.eu/en/notice/-/detail/307634-2024)  
  **Predicted** If an award notice states the contract's end date and no renewal, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 6 months before and 2 months after that date. Window closes 2026-07-20.  
  **Happened** 2025-11-25, 550 days later: УНИВЕРСИТЕТСКА МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ "ЦАРИЦА ЙОАННА-ИСУЛ" ЕАД, Доставка на медицински изделия за Клиника по ортопедия и травматология в УМБАЛ "Царица Йоанна-ИСУЛ" ЕАД, подлежащи на частично реимбурсиране от НЗОК. [ted:779978-2025](https://ted.europa.eu/en/notice/-/detail/779978-2025)
- **Saw** 2025-03-13: PGE Dystrybucja S.A., Award notice: Wykonanie usługi wycinki drzew, krzewów, podrostów i gałęzi oraz odtworzenie pasa technologicznego w pobliżu czynnych li. Term 12 months, ends 2026-02-20; no renewal.. [source](https://ted.europa.eu/en/notice/-/detail/163638-2025)  
  **Predicted** If an award notice states the contract's end date and no renewal, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 6 months before and 2 months after that date. Window closes 2026-04-21.  
  **Happened** 2025-09-17, 188 days later: PGE Dystrybucja S.A., Wykonanie usługi wycinki drzew, krzewów, podrostów i gałęzi oraz odtworzenie pasa technologicznego w pobliżu czynnych linii elektroenergetycznych WN lub SN na obszarze działania PGE Dystrybucja S.A. Oddział Lublin. [ted:606089-2025](https://ted.europa.eu/en/notice/-/detail/606089-2025)
- **Saw** 2025-06-04: Narodowy Instytut Onkologii im. Marii Skłodowskiej-Curie - Państwowy Instytut 
Badawczy Oddział w Krakowie, Award notice: Świadczenie usług hotelarskich dla pacjentów poddawanych radioterapii, protonoterapii i chemioterapii oraz dla wyznaczon. Term 12 months, ends 2026-06-02; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/358718-2025)  
  **Predicted** If an award notice states the contract's end date and no renewal, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 6 months before and 2 months after that date. Window closes 2026-08-01.  
  **Happened** 2026-04-27, 327 days later: Narodowy Instytut Onkologii im. Marii Skłodowskiej-Curie - Państwowy Instytut 
Badawczy Oddział w Krakowie, Świadczenie usług hotelarskich dla pacjentów poddawanych radioterapii, protonoterapii i chemioterapii oraz dla osób oddelegowanych przez NIO-PIB Oddział w Krakowie. [ted:285738-2026](https://ted.europa.eu/en/notice/-/detail/285738-2026)
- **Saw** 2025-08-22: DIRECTIA GENERALA DE ASISTENTA SOCIALA SI PROTECTIA COPILULUI VASLUI, Award notice: Acord cadru privind furnizarea pentru D.G.A.S.P.C. Vaslui de combustibili  auto (benzina, motorina), prin intermediul bo. Term 12 months, ends 2026-05-13; no renewal.. [source](https://ted.europa.eu/en/notice/-/detail/548194-2025)  
  **Predicted** If an award notice states the contract's end date and no renewal, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 6 months before and 2 months after that date. Window closes 2026-07-12.  
  **Happened** 2025-12-17, 117 days later: DIRECTIA GENERALA DE ASISTENTA SOCIALA SI PROTECTIA COPILULUI VASLUI, Acord cadru privind furnizarea pentru D.G.A.S.P.C. Vaslui de combustibili  auto (benzina, motorina), prin intermediul cardurilor. [ted:839530-2025](https://ted.europa.eu/en/notice/-/detail/839530-2025)
- **Saw** 2025-08-29: Lasy Państwowe Ośrodek Transportu Leśnego w Świebodzinie, Award notice: Usługi transportowe świadczone na potrzeby budowy dróg leśnych w roku 2025 i 2026 z podziałem na Zadania. Term 12 months, ends 2026-07-30; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/564091-2025)  
  **Predicted** If an award notice states the contract's end date and no renewal, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 6 months before and 2 months after that date. Window closes 2026-09-28.  
  **Happened** 2026-05-13, 257 days later: Lasy Państwowe Ośrodek Transportu Leśnego w Świebodzinie, Usługi transportowe świadczone na potrzeby budowy dróg leśnych w roku 2026 i 2027 z podziałem na Zadania. [ted:326679-2026](https://ted.europa.eu/en/notice/-/detail/326679-2026)

Signals with no tender (false alarms): 2023-08-09 sihtasutus Tartu Ülikooli Kliinikum; 2024-09-27 PENITENCIARUL SATU MARE; 2025-05-12 AGENTIA DE PLATI SI INTERVENTIE PENTRU AGRICULTURA.
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824591-2026](https://ted.europa.eu/en/notice/-/detail/824591-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

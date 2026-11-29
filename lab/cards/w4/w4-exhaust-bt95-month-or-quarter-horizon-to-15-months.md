# PROVEN: TED next-notice field: the buyer names a day, month or quarter (stated date at most 15 months ahead)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states that the next call comes within 15 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 8273 in the file, 8069 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 73%: 5870 of 8069 (95% interval 72% to 74%) |
| Baseline 1: same organisations, random days away from the signal's own window | 44% (organisation level; after the signal: 73%; n=8069) |
| Baseline 2: matched organisations without the signal | 16% (3651 control organisations) |
| Same organisations, same length of time just before the signal | 40% |
| Lift over random days | 1.66 (95% interval 1.62 to 1.71) |
| Lift over matched organisations | 4.67 (95% interval 4.43 to 4.92) |
| Lead time (signal to tender) | median 339.0 days; middle half 276.0 to 369.0; 98% at least 30 days ahead (n=5870) |
| Real tenders in scope | 184277; caught 10464 (5.7%); missed 173813 |
| Of those in Viran's dataset | 690 in scope, 4 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 8113 | 60% (4905) | 4.2% (7757 of 184277) | 1.77 |
| balanced | 90 | 8069 | 73% (5870) | 5.7% (10464 of 184277) | 1.66 |
| wide | 270 | 7991 | 79% (6342) | 7.6% (14083 of 184277) | 1.24 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 8069 scoreable signals (need 30)
- PASS **hit rate**: 73%, 95% interval 72% to 74% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.66 (95% interval 1.62 to 1.71) over a baseline of 44%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.67 (95% interval 4.43 to 4.92) over a baseline of 16%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 339.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-04-12: before 74% (4170 of 5658), after 71% (1700 of 2411)

## Leakage
- Signals with any linked tender: 6775. Tender on or before the signal (and none after): 14. Same procedure as the signal: 14. Share not ahead: 0.1%.
- Hits inside 7 days: 36 (0.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 8273.

## Out of time
- cut 2023-04-12: before 74% (4170 of 5658), after 71% (1700 of 2411). Holds.

## Organisations
- 3204 organisations in the signals, 3204 found as buyers in the corpus (1303 exact name, 3 by name inside name, 1 by key words, 1897 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-30: Samodzielny Publiczny Zakład Opieki Zdrowotnej Szpital Wielospecjalistyczny w Jaworznie, „Dostawa endoprotez i implantów oraz innych materiałów ortopedycznych do SP ZOZ Szpitala Wielospecjalistycznego w Jaworznie” | Estimated timing for further notices: Kwiecień 2022 r. | parsed window 2022-04-01..2022-04-30 (month) (214393-2021). [source](https://ted.europa.eu/en/notice/-/detail/214393-2021)  
  **Predicted** If a buyer's notice states that the next call comes within 15 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-07-14.  
  **Happened** 2022-01-31, 276 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej, Dostawa endoprotez dla SPZOZ w Krotoszynie. [ted:51420-2022](https://ted.europa.eu/en/notice/-/detail/51420-2022)
- **Saw** 2021-05-14: Przedsiębiorstwo Gospodarki Komunalnej Spółka z ograniczoną odpowiedzialnością, „Odbiór, transport i zagospodarowanie odpadów o kodzie 19 12 12 w okresie od dnia następującego po dniu zawarcia umowy do dnia 30 czerwca 2022 r.” | Estimated timing for further notices: Marzec 2022 r. | parsed window 2022-03-01..2022-03-31 (month) (243623-2021). [source](https://ted.europa.eu/en/notice/-/detail/243623-2021)  
  **Predicted** If a buyer's notice states that the next call comes within 15 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-06-14.  
  **Happened** 2022-05-18, 369 days later: PRZEDSIĘBIORSTWO GOSPODARKI KOMUNALNEJ SPÓŁKA Z OGRANICZONĄ ODPOWIEDZIALNOŚCIĄ, „Odbiór, transport i zagospodarowanie odpadów o kodzie 19 12 12 w okresie od dnia następującego po dniu zawarcia umowy do dnia 30.06.2023r.”. [ted:265554-2022](https://ted.europa.eu/en/notice/-/detail/265554-2022)
- **Saw** 2023-04-28: Skarb Państwa, Państwowe Gospodarstwo Leśne Lasy Państwowe, Nadleśnictwo Przasnysz, Wykonanie usług z zakresu pozyskania drewna i zagospodarowania lasu w ramach przygotowania powierzchni pod budowę dojazdów pożarowych w Leśnictwie Gru | Estimated timing for further notices: IV kwartał 2023 roku | parsed window 2023-10-01..2023-12-31 (quarter) (255498-2023). [source](https://ted.europa.eu/en/notice/-/detail/255498-2023)  
  **Predicted** If a buyer's notice states that the next call comes within 15 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-02-13.  
  **Happened** 2023-10-13, 168 days later: Skarb Państwa, Państwowe Gospodarstwo Leśne Lasy Państwowe, Nadleśnictwo Przasnysz, Wykonanie usług z zakresu wycinki krzewów z poboczy dróg leśnych  w Nadleśnictwie Przasnysz. [ted:619142-2023](https://ted.europa.eu/en/notice/-/detail/619142-2023)
- **Saw** 2023-09-29: Wojewódzki Szpital Specjalistyczny im. Św. Rafała w Czerwonej Górze, Dostawa produktów leczniczych | Estimated timing for further notices: Czwarty kwartał 2024 roku | parsed window 2024-10-01..2024-12-31 (quarter) (589474-2023). [source](https://ted.europa.eu/en/notice/-/detail/589474-2023)  
  **Predicted** If a buyer's notice states that the next call comes within 15 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-02-13.  
  **Happened** 2024-10-25, 392 days later: Wojewódzki Szpital Specjalistyczny im. Św. Rafała w Czerwonej Górze, Dostawa produktów leczniczych. [ted:649304-2024](https://ted.europa.eu/en/notice/-/detail/649304-2024)
- **Saw** 2023-11-27: Regionalne Centrum Krwiodawstwa i Krwiolecznictwa w Katowicach, Zakup energii elektrycznej na potrzeby Regionalnego Centrum Krwiodawstwa i Krwiolecznictwa w Katowicach | Estimated timing for further notices: listopad 2024 | parsed window 2024-11-01..2024-11-30 (month) (717351-2023). [source](https://ted.europa.eu/en/notice/-/detail/717351-2023)  
  **Predicted** If a buyer's notice states that the next call comes within 15 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-02-13.  
  **Happened** 2024-10-31, 339 days later: Regionalne Centrum Krwiodawstwa i Krwiolecznictwa w Katowicach, Zakup energii elektrycznej na potrzeby Regionalnego Centrum Krwiodawstwa i Krwiolecznictwa w Katowicach. [ted:665643-2024](https://ted.europa.eu/en/notice/-/detail/665643-2024)

Signals with no tender (false alarms): 2023-01-30 Zakład Karny w Wołowie (60624-2023); 2023-11-17 ehpad La Casa Assolellada (699827-2023); 2022-01-26 ДЪРЖАВНА ПСИХИАТРИЧНА БОЛНИЦА "Д-Р ГЕОРГИ КИСЬОВ" (42846-2022).
Tenders with no signal (misses): [ted:824569-2026](https://ted.europa.eu/en/notice/-/detail/824569-2026) 2026-11-27; [ted:824574-2026](https://ted.europa.eu/en/notice/-/detail/824574-2026) 2026-11-27; [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

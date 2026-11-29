# PROVEN: TED next-notice field (day, month or quarter stated), sector energy

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1957 in the file, 1793 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 56%: 1012 of 1793 (95% interval 54% to 59%) |
| Baseline 1: same organisations, random days away from the signal's own window | 28% (organisation level; after the signal: 56%; n=1793) |
| Baseline 2: matched organisations without the signal | 11% (2599 control organisations) |
| Same organisations, same length of time just before the signal | 29% |
| Lift over random days | 2.00 (95% interval 1.84 to 2.17) |
| Lift over matched organisations | 5.11 (95% interval 4.45 to 5.86) |
| Lead time (signal to tender) | median 364.0 days; middle half 314.0 to 421.0; 100% at least 30 days ahead (n=1012) |
| Real tenders in scope | 94765; caught 1379 (1.5%); missed 93386 |
| Of those in Viran's dataset | 297 in scope, 2 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 1817 | 45% (816) | 1.1% (998 of 94765) | 2.24 |
| balanced | 90 | 1793 | 56% (1012) | 1.5% (1379 of 94765) | 2.00 |
| wide | 270 | 1728 | 65% (1124) | 1.8% (1737 of 94765) | 1.37 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1793 scoreable signals (need 30)
- PASS **hit rate**: 56%, 95% interval 54% to 59% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.00 (95% interval 1.84 to 2.17) over a baseline of 28%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.11 (95% interval 4.45 to 5.86) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 364.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-15: before 55% (696 of 1258), after 59% (316 of 535)

## Leakage
- Signals with any linked tender: 1236. Tender on or before the signal (and none after): 2. Same procedure as the signal: 1. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1957.

## Out of time
- cut 2023-03-15: before 55% (696 of 1258), after 59% (316 of 535). Holds.

## Organisations
- 1218 organisations in the signals, 1218 found as buyers in the corpus (569 exact name, 3 by name inside name, 1 by key words, 645 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-04-02: Miasto Opole, Zakup energii elektrycznej do oświetlenia ulicznego miasta Opola | Estimated timing for further notices: Marzec 2023 r. | parsed window 2023-03-01..2023-03-31 (month) (163292-2021). [source](https://ted.europa.eu/en/notice/-/detail/163292-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-06-14.  
  **Happened** 2023-04-21, 749 days later: Miasto Opole, Zakup energii elektrycznej do oświetlenia ulic, placów i dróg publicznych znajdujących sie na terenie Miasta Opola. [ted:236547-2023](https://ted.europa.eu/en/notice/-/detail/236547-2023)
- **Saw** 2021-09-15: GMINA MIASTA RYPIN, Rypińska Grupa Zakupowa. Dostawa energii elektrycznej w okresie od 01.01.2022 r. do 31.12.2022 r. | Estimated timing for further notices: III kwartał 2022 roku | parsed window 2022-07-01..2022-09-30 (quarter) (465427-2021). [source](https://ted.europa.eu/en/notice/-/detail/465427-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-11-13.  
  **Happened** 2022-09-14, 364 days later: GMINA MIASTA RYPIN, Rypińska Grupa Zakupowa. Dostawa energii elektrycznej w okresie od 01.01.2023 r. do 31.12.2023 r.. [ted:500296-2022](https://ted.europa.eu/en/notice/-/detail/500296-2022)
- **Saw** 2021-10-06: ОБЩИНСКИ ПАЗАРИ ЕООД, Доставка на нетна активна електрическа енергия от изпълнител – координатор на стандартна балансираща група за ниско напрежение на обекти, собственост  | Estimated timing for further notices: август 2022г. | parsed window 2022-08-01..2022-08-31 (month) (504555-2021). [source](https://ted.europa.eu/en/notice/-/detail/504555-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-11-14.  
  **Happened** 2022-08-16, 314 days later: ОБЩИНСКИ ПАЗАРИ ЕООД, Доставка на нетна активна електрическа енергия от изпълнител – координатор на стандартна балансираща група за ниско напрежение на обекти, собственост на „Общински пазари“ ЕООД, град Русе. [ted:446995-2022](https://ted.europa.eu/en/notice/-/detail/446995-2022)
- **Saw** 2023-08-30: POWIAT BIELSKI, Kompleksowy zakup paliwa gazowego do obiektów Zamawiających uczestniczących w grupie zakupowej Powiatu Bielskiego | Estimated timing for further notices: III/IV kwartał 2024r. | parsed window 2024-10-01..2024-12-31 (quarter) (523626-2023). [source](https://ted.europa.eu/en/notice/-/detail/523626-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-02-13.  
  **Happened** 2024-10-24, 421 days later: Powiat Bielski, Kompleksowy zakup paliwa gazowego do obiektów Zamawiających uczestniczących w grupie zakupowej Powiatu Bielskiego. [ted:646510-2024](https://ted.europa.eu/en/notice/-/detail/646510-2024)
- **Saw** 2024-01-10: Zakład Gospodarki Komunalnej Spółka z ograniczoną odpowiedzialnością, „Sukcesywna dostawa paliwa – oleju napędowego do zakładowej stacji paliw” | Estimated timing for further notices: IV kwartał 2024r. | parsed window 2024-10-01..2024-12-31 (quarter) (15255-2024). [source](https://ted.europa.eu/en/notice/-/detail/15255-2024)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-02-13.  
  **Happened** 2024-08-29, 232 days later: "MIEJSKI ZAKŁAD GOSPODARKI KOMUNALNEJ" SPÓŁKA Z OGRANICZONĄ ODPOWIEDZIALNOŚCIĄ W BOLESŁAWCU, -„Zakup i dostawa oleju napędowego ON i benzyny bezołowiowej Pb 98
 dla Miejskiego Zakładu Gospodarki Komunalnej Sp. z o.o. w Bolesławcu”.
Znak sprawy: 03/RZP/SWZ/2024. [ted:518017-2024](https://ted.europa.eu/en/notice/-/detail/518017-2024)

Signals with no tender (false alarms): 2023-01-30 Zakład Karny w Wołowie (60624-2023); 2025-10-22 Miejskie Przedsiębiorstwo Wodociągów i Kanalizacji w m. st. Warszawie S.A. (697175-2025); 2022-05-13 cci metropolitaine bretagne ouest (253831-2022).
Tenders with no signal (misses): [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27; [ted:824705-2026](https://ted.europa.eu/en/notice/-/detail/824705-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

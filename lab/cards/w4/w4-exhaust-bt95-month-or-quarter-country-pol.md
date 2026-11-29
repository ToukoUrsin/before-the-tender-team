# PROVEN: TED next-notice field (day, month or quarter stated), buyers in POL

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 9173 in the file, 8658 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 77%: 6632 of 8658 (95% interval 76% to 77%) |
| Baseline 1: same organisations, random days away from the signal's own window | 46% (organisation level; after the signal: 77%; n=8658) |
| Baseline 2: matched organisations without the signal | 18% (1082 control organisations) |
| Same organisations, same length of time just before the signal | 43% |
| Lift over random days | 1.67 (95% interval 1.63 to 1.72) |
| Lift over matched organisations | 4.21 (95% interval 4.02 to 4.41) |
| Lead time (signal to tender) | median 364.0 days; middle half 306.0 to 531.2; 99% at least 30 days ahead (n=6632) |
| Real tenders in scope | 119861; caught 12383 (10%); missed 107478 |
| Of those in Viran's dataset | 317 in scope, 8 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 8730 | 65% (5662) | 7.9% (9426 of 119861) | 1.77 |
| balanced | 90 | 8658 | 77% (6632) | 10% (12383 of 119861) | 1.67 |
| wide | 270 | 8438 | 82% (6926) | 14% (16206 of 119861) | 1.26 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 8658 scoreable signals (need 30)
- PASS **hit rate**: 77%, 95% interval 76% to 77% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.67 (95% interval 1.63 to 1.72) over a baseline of 46%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.21 (95% interval 4.02 to 4.41) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 364.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-31: before 78% (4717 of 6079), after 74% (1915 of 2579)

## Leakage
- Signals with any linked tender: 7495. Tender on or before the signal (and none after): 4. Same procedure as the signal: 14. Share not ahead: 0.1%.
- Hits inside 7 days: 14 (0.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 9173.

## Out of time
- cut 2023-03-31: before 78% (4717 of 6079), after 74% (1915 of 2579). Holds.

## Organisations
- 3028 organisations in the signals, 3028 found as buyers in the corpus (1261 exact name, 4 by name inside name, 1 by key words, 1762 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-09-22: Gmina Gołdap, Odbioru odpadów komunalnych z terenu Gminy Gołdap | Estimated timing for further notices: wrzesień 2023 roku | parsed window 2023-09-01..2023-09-30 (month) (479152-2021). [source](https://ted.europa.eu/en/notice/-/detail/479152-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-12-14.  
  **Happened** 2023-10-02, 740 days later: Gmina Gołdap, Odbioru i transportu odpadów komunalnych z terenu Gminy Gołdap. [ted:590321-2023](https://ted.europa.eu/en/notice/-/detail/590321-2023)
- **Saw** 2022-03-21: Skarb Państwa Państwowe Gospodarstwo Leśne Lasy Państwowe Nadleśnictwo Janów Lubelski - reprezentowane przez Nadleśniczego Nadleśnictwa Janów Lubelski Pana Waldemara Kuśmierczyka, Wykonywanie usług z zakresu gospodarki leśnej na terenie Nadleśnictwa Janów Lubelski w roku 2022 - przetarg III | Estimated timing for further notices: 4 kwartał 2022 roku | parsed window 2022-10-01..2022-12-31 (quarter) (147038-2022). [source](https://ted.europa.eu/en/notice/-/detail/147038-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-02-13.  
  **Happened** 2022-10-21, 214 days later: Skarb Państwa Państwowe Gospodarstwo Leśne Lasy Państwowe Nadleśnictwo Janów Lubelski - reprezentowane przez Nadleśniczego Nadleśnictwa Janów Lubelski Pana Waldemara Kuśmierczyka, Wykonywanie usług z zakresu gospodarki leśnej na terenie Nadleśnictwa Janów Lubelski w roku 2023.. [ted:580898-2022](https://ted.europa.eu/en/notice/-/detail/580898-2022)
- **Saw** 2022-10-05: Komunalny Związek Gmin Regionu Leszczyńskiego, Utworzenie i prowadzenie Punktów Selektywnego Zbierania Odpadów Komunalnych (PSZOK) wraz z zagospodarowaniem zgromadzonych odpadów | Estimated timing for further notices: Marzec 2024 roku. | parsed window 2024-03-01..2024-03-31 (month) (543968-2022). [source](https://ted.europa.eu/en/notice/-/detail/543968-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-06-14.  
  **Happened** 2024-03-19, 531 days later: Komunalny Związek Gmin Regionu Leszczyńskiego, Odbiór i zagospodarowanie odpadów komunalnych z nieruchomości objętych systemem Komunalnego Związku Gmin Regionu Leszczyńskiego. [ted:164639-2024](https://ted.europa.eu/en/notice/-/detail/164639-2024)
- **Saw** 2022-10-19: Ekologiczny Związek Gmin Działdowszczyzna, Odbieranie i transport odpadów komunalnych od właścicieli nieruchomości zamieszkałych i niezamieszkałych na terenie Ekologicznego Związku Gmin „Działd | Estimated timing for further notices: III/ IV kwartał 2023r. | parsed window 2023-10-01..2023-12-31 (quarter) (575364-2022). [source](https://ted.europa.eu/en/notice/-/detail/575364-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-02-13.  
  **Happened** 2023-08-21, 306 days later: Ekologiczny Związek Gmin Działdowszczyzna, Odbieranie i transport odpadów komunalnych od właścicieli nieruchomości w obrębie sektora IV Miasto Lubawa w okresie od 01.01.2024r. do 31.12.2026 r.. [ted:504056-2023](https://ted.europa.eu/en/notice/-/detail/504056-2023)
- **Saw** 2023-10-18: Państwowe Gospodarstwo Leśne Nadleśnictwo Kościan, „Wykonywanie usług z zakresu gospodarki leśnej na terenie Nadleśnictwa Kościan w roku 2024.” | Estimated timing for further notices: październik 2024 r. | parsed window 2024-10-01..2024-10-31 (month) (632124-2023). [source](https://ted.europa.eu/en/notice/-/detail/632124-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-01-14.  
  **Happened** 2024-10-16, 364 days later: Skarb Państwa Państwowe Gospodarstwo Leśne Lasy Państwowe Nadleśnictwo Kościan, Wykonywanie usług z zakresu gospodarki leśnej na terenie Nadleśnictwa Kościan w roku 2025. [ted:626850-2024](https://ted.europa.eu/en/notice/-/detail/626850-2024)

Signals with no tender (false alarms): 2023-01-30 Zakład Karny w Wołowie (60624-2023); 2023-10-09 Szpital Specjalistyczny w Prabutach Sp. z o.o. (606438-2023); 2022-02-04 Grupowa Oczyszczalnia Ścieków Sp. z o.o (62273-2022).
Tenders with no signal (misses): [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824569-2026](https://ted.europa.eu/en/notice/-/detail/824569-2026) 2026-11-27; [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

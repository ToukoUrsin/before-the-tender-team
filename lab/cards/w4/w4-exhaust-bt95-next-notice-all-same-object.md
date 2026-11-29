# PROVEN: TED next-notice field, all sectors and countries, 2021 to 2026 (same title start)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 49587 in the file, 34572 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 8743 of 34572 (95% interval 25% to 26%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 25%; n=34279) |
| Baseline 2: matched organisations without the signal | 0.9% (8954 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 2.13 (95% interval 2.06 to 2.20) |
| Lift over matched organisations | 29.85 (95% interval 26.60 to 33.51) |
| Lead time (signal to tender) | median 385.0 days; middle half 341.0 to 761.0; 100% at least 30 days ahead (n=8743) |
| Real tenders in scope | 602996; caught 10902 (1.8%); missed 592094 |
| Of those in Viran's dataset | 3108 in scope, 31 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 35734 | 19% (6718) | 1.3% (7611 of 602996) | 2.22 |
| balanced | 90 | 34572 | 25% (8743) | 1.8% (10902 of 602996) | 2.13 |
| wide | 270 | 28089 | 35% (9797) | 2.5% (14828 of 602996) | 1.55 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 34572 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 25% to 26% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.13 (95% interval 2.06 to 2.20) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 29.85 (95% interval 26.60 to 33.51) over a baseline of 0.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 385.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-10-24: before 22% (5278 of 24204), after 33% (3465 of 10368)

## Leakage
- Signals with any linked tender: 11692. Tender on or before the signal (and none after): 10. Same procedure as the signal: 14. Share not ahead: 0.1%.
- Hits inside 7 days: 11 (0.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 49587.

## Out of time
- cut 2022-10-24: before 22% (5278 of 24204), after 33% (3465 of 10368). Holds.

## Organisations
- 13912 organisations in the signals, 13912 found as buyers in the corpus (8049 exact name, 16 by name inside name, 2 by key words, 5845 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-08: Ville de Garges-lès-Gonesse, Acquisition de fournitures scolaires et matériel artistique pour la Ville de Garges-lès-Gonesse | Estimated timing for further notices: Calendrier T4 2024. | parsed window 2024-10-01..2024-12-31 (quarter) (4534-2021). [source](https://ted.europa.eu/en/notice/-/detail/4534-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2025-02-13.  
  **Happened** 2024-11-29, 1421 days later: Mairie de Garges-lès-Gonesse, Acquisition de fournitures scolaires et matériel artistique. [ted:729428-2024](https://ted.europa.eu/en/notice/-/detail/729428-2024)
- **Saw** 2021-11-17: Gmina Namysłów, Gospodarowanie odpadami komunalnymi - odbiór i zagospodarowanie odpadów komunalnych z nieruchomości zamieszkałych i niezamieszkałych z terenu Gminy Na | Estimated timing for further notices: Przewidywany termin publikacji kolejnych ogłoszeń: IV kwartał 2022 r. | parsed window 2022-10-01..2022-12-31  (587150-2021). [source](https://ted.europa.eu/en/notice/-/detail/587150-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2023-02-13.  
  **Happened** 2022-10-24, 341 days later: Gmina Namysłów, Gospodarowanie odpadami komunalnymi - odbiór i zagospodarowanie odpadów komunalnych z nieruchomości zamieszkałych i niezamieszkałych z terenu Gminy Namysłów. [ted:584861-2022](https://ted.europa.eu/en/notice/-/detail/584861-2022)
- **Saw** 2022-07-29: Ginekologiczno-Położniczy Szpital Kliniczny Uniwersytetu Medycznego im. Karola Marcinkowskiego, Dostawa wyrobów medycznych | Estimated timing for further notices: Czerwice 2023 | parsed window 2023-01-01..2023-12-31 (year) (411915-2022). [source](https://ted.europa.eu/en/notice/-/detail/411915-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2023-09-30.  
  **Happened** 2023-04-07, 252 days later: Ginekologiczno-Położniczy Szpital Kliniczny Uniwersytetu Medycznego im. Karola Marcinkowskiego w Poznaniu, dostawę wyrobów medycznych  jednorazowego użytku. [ted:214749-2023](https://ted.europa.eu/en/notice/-/detail/214749-2023)
- **Saw** 2023-01-11: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - Д-Р БРАТАН ШУКЕРОВ АД, „Доставка на медицински газове за нуждите на МБАЛ “Д-р Братан Шукеров”АД по обособени позиции“ | Estimated timing for further notices: октомври - ноември 2024 г. | parsed window 2024-11-01..2024-11-30 (month) (17724-2023). [source](https://ted.europa.eu/en/notice/-/detail/17724-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2025-02-13.  
  **Happened** 2025-02-10, 761 days later: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - Д-Р БРАТАН ШУКЕРОВ АД, „Доставка на медицински газове за нуждите на МБАЛ “Д-р Братан Шукеров”АД“. [ted:88511-2025](https://ted.europa.eu/en/notice/-/detail/88511-2025)
- **Saw** 2023-09-08: Szpitale Pomorskie Sp. z o.o., WYKONYWANIE SUKCESYWNEJ USŁUGI UTYLIZACJI NIEBEZPIECZNYCH ODPADÓW MEDYCZNYCH DLA SZPITALI POMORSKICH SP. Z O.O. | Estimated timing for further notices: Wrzesień 2024 | parsed window 2024-09-01..2024-09-30 (month) (542072-2023). [source](https://ted.europa.eu/en/notice/-/detail/542072-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2024-12-14.  
  **Happened** 2024-09-27, 385 days later: Szpitale Pomorskie Sp. z o.o., WYKONYWANIE SUKCESYWNEJ USŁUGI UTYLIZACJI NIEBEZPIECZNYCH ODPADÓW MEDYCZNYCH DLA SZPITALI POMORSKICH SP. Z O.O.. [ted:582909-2024](https://ted.europa.eu/en/notice/-/detail/582909-2024)

Signals with no tender (false alarms): 2023-01-30 Stichting Xtra (59392-2023); 2021-04-30 Le Mans Métropole — communauté urbaine (216305-2021); 2022-02-01 département du Loiret (54171-2022).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PARTIAL: TED next-notice field (day, month or quarter stated), sector lab (same title start)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 3.29 (95% interval 1.11 to 9.72) over a baseline of 6.3%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 77 in the file, 52 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 23%: 12 of 52 (95% interval 14% to 36%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.3% (organisation level; after the signal: 23%; n=52) |
| Baseline 2: matched organisations without the signal | 0% (259 control organisations) |
| Same organisations, same length of time just before the signal | 12% |
| Lift over random days | 3.29 (95% interval 1.11 to 9.72) |
| Lift over matched organisations | 25.00 (95% interval 1.52 to 411.52) |
| Lead time (signal to tender) | median 513.5 days; middle half 293.2 to 707.8; 100% at least 30 days ahead (n=12) |
| Real tenders in scope | 11193; caught 13 (0.1%); missed 11180 |
| Of those in Viran's dataset | 59 in scope, 0 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 54 | 20% (11) | 0.1% (12 of 11193) | 4.39 |
| balanced | 90 | 52 | 23% (12) | 0.1% (13 of 11193) | 3.29 |
| wide | 270 | 43 | 30% (13) | 0.1% (14 of 11193) | 2.05 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 52 scoreable signals (need 30)
- PASS **hit rate**: 23%, 95% interval 14% to 36% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 3.29 (95% interval 1.11 to 9.72) over a baseline of 6.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 25.00 (95% interval 1.52 to 411.52) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 513.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-09-28: before 19% (7 of 36), after 31% (5 of 16)

## Leakage
- Signals with any linked tender: 15. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 77.

## Out of time
- cut 2022-09-28: before 19% (7 of 36), after 31% (5 of 16). Holds.

## Organisations
- 56 organisations in the signals, 56 found as buyers in the corpus (31 exact name, 0 by name inside name, 0 by key words, 25 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-09-09: Szpital Specjalistyczny w Kościerzynie Sp. z o.o., DZP/24/22 DOSTAWA ODCZYNNIKÓW, TESTÓW I DROBNEGO SPRZĘTU LABORATORYJNEGO | Estimated timing for further notices: wrzesień 2024 | parsed window 2024-09-01..2024-09-30 (month) (489862-2022). [source](https://ted.europa.eu/en/notice/-/detail/489862-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2024-12-14.  
  **Happened** 2024-09-18, 740 days later: Szpital Specjalistyczny w Kościerzynie sp. z o.o., DZP/31/24 DOSTAWA ODCZYNNIKÓW, TESTÓW I DROBNEGO SPRZĘTU LABORATORYJNEGO DLA ZAKŁADU DIAGNOSTYKI LABOLATORYJNEJ I MIKROBIOLOGICZNEJ Z BANKIEM KRWI ORAZ ZAKŁADU PATOMORFOLOGII Z PROSEKTORIUM. [ted:558791-2024](https://ted.europa.eu/en/notice/-/detail/558791-2024)
- **Saw** 2023-07-07: Szpital Specjalistyczny Ducha Świętego, Dzierżawa zintegrowanego systemu biochemiczno – immunologicznego wraz ze stacją wody | Estimated timing for further notices: Lipiec 2025 | parsed window 2025-07-01..2025-07-31 (month) (408298-2023). [source](https://ted.europa.eu/en/notice/-/detail/408298-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2025-10-14.  
  **Happened** 2025-06-03, 697 days later: Szpital Specjalistyczny Ducha Świętego, Dzierżawa zintegrowanego  systemu biochemiczno – immunologicznego wraz ze stacją wody. [ted:356903-2025](https://ted.europa.eu/en/notice/-/detail/356903-2025)
- **Saw** 2023-08-25: AGENCJA MIENIA WOJSKOWEGO, Dostawa wraz z wymianą wodomierzy i ciepłomierzy zainstalowanych w budynkach mieszkalnych znajdujących się w zasobie Oddziału Regionalnego AMW w Pozna | Estimated timing for further notices: II kwartał 2024 | parsed window 2024-04-01..2024-06-30 (quarter) (513408-2023). [source](https://ted.europa.eu/en/notice/-/detail/513408-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2024-08-14.  
  **Happened** 2024-03-25, 213 days later: Agencja Mienia Wojskowego, Dostawa wraz z wymianą wodomierzy i ciepłomierzy zainstalowanych w budynkach mieszkalnych znajdujących się w zasobie Oddziału Regionalnego AMW w Poznaniu. [ted:176154-2024](https://ted.europa.eu/en/notice/-/detail/176154-2024)
- **Saw** 2023-10-09: AGENCJA MIENIA WOJSKOWEGO, Dostawa wraz z wymianą wodomierzy i ciepłomierzy zainstalowanych w budynkach mieszkalnych znajdujących się w zasobie Oddziału Regionalnego AMW w Pozna | Estimated timing for further notices: II kwartał 2024 | parsed window 2024-04-01..2024-06-30 (quarter) (608554-2023). [source](https://ted.europa.eu/en/notice/-/detail/608554-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2024-08-14.  
  **Happened** 2024-03-25, 168 days later: Agencja Mienia Wojskowego, Dostawa wraz z wymianą wodomierzy i ciepłomierzy zainstalowanych w budynkach mieszkalnych znajdujących się w zasobie Oddziału Regionalnego AMW w Poznaniu. [ted:176154-2024](https://ted.europa.eu/en/notice/-/detail/176154-2024)
- **Saw** 2024-04-29: Główny Inspektorat Ochrony Środowiska, Zakup materiałów eksploatacyjnych i zużywalnych do sieci KSPM w podziale na zadania | BT-95: Przewidywany termin publikacji kolejnych ogłoszeń: II kwartał 2025 roku | parsed window 2025-04-01..2025-06-30 (quarter) (252294-2024). [source](https://ted.europa.eu/en/notice/-/detail/252294-2024)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV and the same title start within 90 days either side of the stated date. Window closes 2025-08-14.  
  **Happened** 2025-05-08, 374 days later: Główny Inspektorat Ochrony Środowiska, Zakup materiałów eksploatacyjnych i zużywalnych do sieci KSPM w podziale na zadania. [ted:296655-2025](https://ted.europa.eu/en/notice/-/detail/296655-2025)

Signals with no tender (false alarms): 2023-01-16 Instytut Niskich Temperatur i Badań Strukturalnych im. Włodzimierza Trzebiatowskiego Polskiej Akademii Nauk (26708-2023); 2021-03-08 Métropole d'Aix-Marseille-Provence (114910-2021); 2021-10-12 Magyar Földgáztároló Zártkörűen Működő Részvénytársaság (517585-2021).
Tenders with no signal (misses): [ted:824807-2026](https://ted.europa.eu/en/notice/-/detail/824807-2026) 2026-11-27; [ted:824834-2026](https://ted.europa.eu/en/notice/-/detail/824834-2026) 2026-11-27; [ted:825870-2026](https://ted.europa.eu/en/notice/-/detail/825870-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

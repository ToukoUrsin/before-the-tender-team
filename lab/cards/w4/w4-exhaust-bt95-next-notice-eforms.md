# PROVEN: TED next-notice field, eForms only (2023 to 2026)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3718 in the file, 814 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 66%: 535 of 814 (95% interval 62% to 69%) |
| Baseline 1: same organisations, random days away from the signal's own window | 42% (organisation level; after the signal: 66%; n=814) |
| Baseline 2: matched organisations without the signal | 21% (2768 control organisations) |
| Same organisations, same length of time just before the signal | 39% |
| Lift over random days | 1.58 (95% interval 1.44 to 1.74) |
| Lift over matched organisations | 3.11 (95% interval 2.70 to 3.58) |
| Lead time (signal to tender) | median 362.0 days; middle half 301.0 to 489.5; 99% at least 30 days ahead (n=535) |
| Real tenders in scope | 73814; caught 1027 (1.4%); missed 72787 |
| Of those in Viran's dataset | 623 in scope, 16 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 894 | 53% (470) | 1.0% (750 of 73814) | 1.61 |
| balanced | 90 | 814 | 66% (535) | 1.4% (1027 of 73814) | 1.58 |
| wide | 270 | 540 | 78% (422) | 1.8% (1360 of 73814) | 1.24 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 814 scoreable signals (need 30)
- PASS **hit rate**: 66%, 95% interval 62% to 69% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.58 (95% interval 1.44 to 1.74) over a baseline of 42%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.11 (95% interval 2.70 to 3.58) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.5% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 362.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-08: before 66% (381 of 573), after 64% (154 of 241)

## Leakage
- Signals with any linked tender: 756. Tender on or before the signal (and none after): 4. Same procedure as the signal: 16. Share not ahead: 1.5%.
- Hits inside 7 days: 2 (0.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3718.

## Out of time
- cut 2024-11-08: before 66% (381 of 573), after 64% (154 of 241). Holds.

## Organisations
- 1078 organisations in the signals, 1078 found as buyers in the corpus (442 exact name, 2 by name inside name, 0 by key words, 634 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-05: Szpitale Pomorskie Sp. z o.o., Serwis aparatury medycznej firmy Pentax, BK Medical oraz Quanta System w Szpitalu im. Św. Wincentego a Paulo i w Szpitalu Morskim im. PCK w Gdyni | BT-95: Termin ogłoszenia kolejnego postępowania - styczeń 2026 | parsed window 2026-01-01..2026-01-31 (month) (7852-2024). [source](https://ted.europa.eu/en/notice/-/detail/7852-2024)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-04-16.  
  **Happened** 2025-11-17, 682 days later: Szpitale Pomorskie Sp. z o.o., Serwis aparatury medycznej w Szpitalu im. Św. Wincentego a’ Paulo i w Szpitalu Morskim im. PCK w Gdyni. [ted:761825-2025](https://ted.europa.eu/en/notice/-/detail/761825-2025)
- **Saw** 2024-02-13: Wielospecjalistyczny Szpital - Samodzielny Publiczny Zespół Opieki Zdrowotnej w Zgorzelcu, Sukcesywne dostawy leków do Apteki Szpitalnej (w tym również do realizacji programów leczenia nowotworów). | BT-95: planowane wszczęcie kolejnego postępowania - wrzesień 2024r. | parsed window 2024-09-01..2024-09-30 (month) (91413-2024). [source](https://ted.europa.eu/en/notice/-/detail/91413-2024)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-12-14.  
  **Happened** 2024-09-03, 203 days later: Zespół Opieki Zdrowotnej, Dostawy LEKÓW. [ted:527128-2024](https://ted.europa.eu/en/notice/-/detail/527128-2024)
- **Saw** 2024-04-25: Ville de Levallois, MAINTENANCE DE PHOTOCOPIEURS POUR LA VILLE ET LA CAISSE DES ECOLES DE LEVALLOIS | BT-95: Le présent marché est un lot issu d'une procédure globale antérieure, décomposée en 2 lots : un lot dédié à l'acquisition et la maintenance de photocopieurs neufs, un lot dédié à la maintenance du par | parsed w (247364-2024). [source](https://ted.europa.eu/en/notice/-/detail/247364-2024)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-09-30.  
  **Happened** 2025-08-27, 489 days later: Ville de Levallois, ACQUISITION ET MAINTENANCE DE PHOTOCOPIEURS MULTIFONCTIONS. [ted:560211-2025](https://ted.europa.eu/en/notice/-/detail/560211-2025)
- **Saw** 2024-09-20: „Uzdrowisko Busko-Zdrój” S.A., Dostawa leków, środków farmaceutycznych i produktów leczniczych | BT-95: Kolejne postępowanie przewidziane jest do ogłoszenia we wrześniu 2025 roku. | parsed window 2025-09-01..2025-09-30 (month) (567792-2024). [source](https://ted.europa.eu/en/notice/-/detail/567792-2024)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-12-14.  
  **Happened** 2025-09-17, 362 days later: „Uzdrowisko Busko-Zdrój” S.A., DOSTAWA LEKÓW W RAMACH PROGRAMU LEKOWEGO ORAZ ŚRODKÓW FARMACEUTYCZNYCH. [ted:606989-2025](https://ted.europa.eu/en/notice/-/detail/606989-2025)
- **Saw** 2024-11-20: „Uzdrowisko Busko-Zdrój” S.A., Trzecie postępowanie na dostawę leków, środków farmaceutycznych i produktów leczniczych | BT-95: Kolejne postępowanie przewidziane jest do ogłoszenia we wrześniu 2025 roku. | parsed window 2025-09-01..2025-09-30 (month) (707892-2024). [source](https://ted.europa.eu/en/notice/-/detail/707892-2024)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-12-14.  
  **Happened** 2025-09-17, 301 days later: „Uzdrowisko Busko-Zdrój” S.A., DOSTAWA LEKÓW W RAMACH PROGRAMU LEKOWEGO ORAZ ŚRODKÓW FARMACEUTYCZNYCH. [ted:606989-2025](https://ted.europa.eu/en/notice/-/detail/606989-2025)

Signals with no tender (false alarms): 2023-10-30 Gmina Miejska Piechowice (660240-2023); 2024-04-12 Westfalenhallen Unternehmensgruppe GmbH (217984-2024); 2024-11-19 Département de Mayotte (703167-2024).
Tenders with no signal (misses): [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824604-2026](https://ted.europa.eu/en/notice/-/detail/824604-2026) 2026-11-27; [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PROVEN: TED next-notice field, sector energy

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3025 in the file, 2643 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 49%: 1300 of 2643 (95% interval 47% to 51%) |
| Baseline 1: same organisations, random days away from the signal's own window | 25% (organisation level; after the signal: 49%; n=2643) |
| Baseline 2: matched organisations without the signal | 9.9% (3785 control organisations) |
| Same organisations, same length of time just before the signal | 28% |
| Lift over random days | 1.93 (95% interval 1.79 to 2.08) |
| Lift over matched organisations | 4.97 (95% interval 4.40 to 5.62) |
| Lead time (signal to tender) | median 366.0 days; middle half 312.0 to 499.8; 100% at least 30 days ahead (n=1300) |
| Real tenders in scope | 155870; caught 1731 (1.1%); missed 154139 |
| Of those in Viran's dataset | 498 in scope, 2 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 2677 | 38% (1027) | 0.8% (1240 of 155870) | 2.12 |
| balanced | 90 | 2643 | 49% (1300) | 1.1% (1731 of 155870) | 1.93 |
| wide | 270 | 2438 | 60% (1475) | 1.4% (2249 of 155870) | 1.37 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2643 scoreable signals (need 30)
- PASS **hit rate**: 49%, 95% interval 47% to 51% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.93 (95% interval 1.79 to 2.08) over a baseline of 25%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.97 (95% interval 4.40 to 5.62) over a baseline of 9.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 366.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-02-27: before 47% (874 of 1851), after 54% (426 of 792)

## Leakage
- Signals with any linked tender: 1661. Tender on or before the signal (and none after): 3. Same procedure as the signal: 2. Share not ahead: 0.1%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3025.

## Out of time
- cut 2023-02-27: before 47% (874 of 1851), after 54% (426 of 792). Holds.

## Organisations
- 1894 organisations in the signals, 1894 found as buyers in the corpus (1001 exact name, 4 by name inside name, 1 by key words, 888 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-29: Zarząd Dróg Wojewodzkich w Olsztynie, Dostawa produktów paliwowych i pozapaliwowych dla Rejonu Dróg Wojewódzkich w Kętrzynie z podziałem na 2 części | Estimated timing for further notices: wrzesień-październik 2023 roku. | parsed window 2023-10-01..2023-10-31 (month) (349031-2022). [source](https://ted.europa.eu/en/notice/-/detail/349031-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-01-14.  
  **Happened** 2023-11-10, 499 days later: Województwo  Warmińsko – Mazurskie – Zarząd Dróg Wojewódzkich w Olsztynie, Dostawa produktów paliwowych Zarządowi Dróg Wojewódzkich w Olsztynie.. [ted:684960-2023](https://ted.europa.eu/en/notice/-/detail/684960-2023)
- **Saw** 2023-02-03: Gmina Miejska Iława, Dostawa energii elektrycznej dla potrzeb Gminy Miejskiej Iława i jednostek organizacyjnych Gminy Miejskiej Iława w okresie 01.01.2023r. - 31.12.2025r. | Estimated timing for further notices: lipiec 2025 | parsed window 2025-07-01..2025-07-31 (month) (73821-2023). [source](https://ted.europa.eu/en/notice/-/detail/73821-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-10-14.  
  **Happened** 2025-07-11, 889 days later: Gmina Miejska Iława, Dostawa energii elektrycznej dla potrzeb Gminy Miejskiej Iława oraz jednostek organizacyjnych Gminy Miejskiej Iława w okresie 01.01.2026 r. – 31.12.2027 r.. [ted:454079-2025](https://ted.europa.eu/en/notice/-/detail/454079-2025)
- **Saw** 2023-04-26: Dolnośląskie Centrum Onkologii, Pulmonologii i Hematologii, Dostawa radiofarmaceutyku 18F FDG (fluorodeoxyglukozy) - 250 jednodniowych dostaw aktywności FDG niezbędnej do wykonania badań od 5 do 12 pacjentów dz | Estimated timing for further notices: Rok 2024 | parsed window 2024-01-01..2024-12-31 (year) (247375-2023). [source](https://ted.europa.eu/en/notice/-/detail/247375-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-09-29.  
  **Happened** 2024-04-26, 366 days later: Dolnośląskie Centrum Onkologii, Pulmonologii i Hematologii, Sukcesywna dostawa radiofarmaceutyku 18F FDG (fluorodeoxyglukozy) – 500 jednodniowych dostaw aktywności FDG niezbędnej do wykonania badań od 5 do 12 pacjentów dziennie – łącznie 6.000 dawek. [ted:248921-2024](https://ted.europa.eu/en/notice/-/detail/248921-2024)
- **Saw** 2023-08-25: Gmina Miasto Częstochowa, Dostawa energii elektrycznej w 2024 roku. | Estimated timing for further notices: lipiec-wrzesień 2024 r. | parsed window 2024-09-01..2024-09-30 (month) (513374-2023). [source](https://ted.europa.eu/en/notice/-/detail/513374-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2024-12-14.  
  **Happened** 2024-07-02, 312 days later: Gmina Miasto Częstochowa, Dostawa energii elektrycznej w 2025 roku. [ted:391748-2024](https://ted.europa.eu/en/notice/-/detail/391748-2024)
- **Saw** 2025-10-20: GSI Helmholtzzentrum für Schwerionenforschung GmbH, Stromliefervertrag 2026 | BT-95: Spätestens zu 01.01.2027 wird die Stromlieferung erneut vergeben. Voraussichtlich 05/2026 erfolgt hierzu eine weitere Veröffentlichung | parsed window 2026-05-01..2026-05-31 (month) (690212-2025). [source](https://ted.europa.eu/en/notice/-/detail/690212-2025)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-08-14.  
  **Happened** 2026-06-01, 224 days later: FAIR - Facility for Antiproton and Ion Research in Europe GmbH, Stromlieferung 2027 - FAIR. [ted:370733-2026](https://ted.europa.eu/en/notice/-/detail/370733-2026)

Signals with no tender (false alarms): 2023-01-30 Zakład Karny w Wołowie (60624-2023); 2021-03-22 В и К АД (142459-2021); 2022-05-20 CONSELL COMARCAL DE LA GARROTXA (268014-2022).
Tenders with no signal (misses): [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

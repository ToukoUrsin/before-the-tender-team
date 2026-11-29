# PARTIAL: Poland: KIO orders the tender documents changed

**Idea.** When the chamber orders the tender documents changed, the call continues with a corrected text; test whether buyers restart instead.
**Rule.** If KIO upholds an appeal against the tender documents and orders them changed, test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the ruling becoming public.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Krajowa Izba Odwoławcza rulings, UZP search (orzeczenia.uzp.gov.pl)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.04 (95% interval 0.66 to 1.62) over a baseline of 23%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (37% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2025-11-07: before 25% (21 of 85), after 22% (8 of 36))

| | |
|---|---|
| Signals | 180 in the file, 121 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 29 of 121 (95% interval 17% to 32%) |
| Baseline 1: same organisations, random days away from the signal's own window | 23% (organisation level; after the signal: 24%; n=121) |
| Baseline 2: matched organisations without the signal | 1.3% (488 control organisations) |
| Same organisations, same length of time just before the signal | 35% |
| Lift over random days | 1.04 (95% interval 0.66 to 1.62) |
| Lift over matched organisations | 14.05 (95% interval 3.54 to 55.68) |
| Lead time (signal to tender) | median 79.0 days; middle half 24.0 to 140.0; 72% at least 30 days ahead (n=29) |
| Real tenders in scope | 39286; caught 125 (0.3%); missed 39161 |
| Of those in Viran's dataset | 135 in scope, 2 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 148 | 17% (25) | 0.2% (72 of 39286) | 1.24 |
| balanced | 240 | 121 | 24% (29) | 0.3% (125 of 39286) | 1.04 |
| wide | 365 | 94 | 35% (33) | 0.5% (197 of 39286) | 1.10 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 121 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 17% to 32% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.04 (95% interval 0.66 to 1.62) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 14.05 (95% interval 3.54 to 55.68) over a baseline of 1.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 180 of 180 dates are estimates; scored 5 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 37% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 79.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-11-07: before 25% (21 of 85), after 22% (8 of 36)

## Leakage
- Signals with any linked tender: 81. Tender on or before the signal (and none after): 0. Same procedure as the signal: 38. Share not ahead: 37%.
- Hits inside 7 days: 3 (10%). Signals dated by an archive copy or an estimate: 180. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-11-07: before 25% (21 of 85), after 22% (8 of 36). Does not hold.

## Organisations
- 173 organisations in the signals, 173 found as buyers in the corpus (39 exact name, 0 by name inside name, 0 by key words, 134 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-16: Gmina Długołęka, KIO orders the tender documents changed | challenged notice 795370-2023: Odbiór, transport i zagospodarowanie odpadów komunalnych z terenu Gminy Długołęka (KIO 102/24). [source](https://orzeczenia.uzp.gov.pl/Home/Details/19761)  
  **Predicted** If KIO upholds an appeal against the tender documents and orders them changed, test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the ruling becoming public. Window closes 2024-11-11.  
  **Happened** 2024-06-03, 79 days later: Gmina Długołęka, Odbiór, transport i zagospodarowanie odpadów komunalnych z terenu Gminy Długołęka. [ted:324889-2024](https://ted.europa.eu/en/notice/-/detail/324889-2024)
- **Saw** 2024-12-23: Katowickie Wodociągi S.A., KIO orders the tender documents changed | challenged notice 616373-2024: KOMPLEKSOWE UTRZYMANIE CZYSTOŚCI BASENÓW: BRYNÓW, BUROWIEC, ZADOLE W LATACH 2025 - 2026 (KIO 3876/24). [source](https://orzeczenia.uzp.gov.pl/Home/Details/20934)  
  **Predicted** If KIO upholds an appeal against the tender documents and orders them changed, test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the ruling becoming public. Window closes 2025-08-20.  
  **Happened** 2025-07-11, 200 days later: Katowickie Wodociągi S.A., DOSTAWA ENERGII ELEKTRYCZNEJ DLA OBIEKTÓW KATOWICKICH WODOCIĄGÓW ORAZ BASENÓW W 2026 ROKU. [ted:455048-2025](https://ted.europa.eu/en/notice/-/detail/455048-2025)
- **Saw** 2025-10-03: PKP Polskie Linie Kolejowe S.A., KIO orders the tender documents changed | challenged notice 384701-2025: Świadczenie usługi utrzymania czystości w wybranych lokalizacjach zarządzanych przez PKP Polskie Linie Kolejowe S.A. i PKP S.A. (KIO 2627/25). [source](https://orzeczenia.uzp.gov.pl/Home/Details/30151)  
  **Predicted** If KIO upholds an appeal against the tender documents and orders them changed, test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the ruling becoming public. Window closes 2026-05-31.  
  **Happened** 2025-10-09, 6 days later: PKP Polskie Linie Kolejowe S.A., Świadczenie usługi utrzymania czystości w wybranych lokalizacjach zarządzanych przez PKP Polskie Linie Kolejowe S.A. i PKP S.A. Obszar Tarnowskie Góry.. [ted:662637-2025](https://ted.europa.eu/en/notice/-/detail/662637-2025)
- **Saw** 2025-11-10: Muzeum Wojska Polskiego w Warszawie, KIO orders the tender documents changed | challenged notice 486390-2025: Wykonanie ekspozycji Muzeum Wojska Polskiego w module nr 04 w pawilonie wystawowym na terenie Cytadeli Warszawskiej (KIO 3278/25). [source](https://orzeczenia.uzp.gov.pl/Home/Details/30710)  
  **Predicted** If KIO upholds an appeal against the tender documents and orders them changed, test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the ruling becoming public. Window closes 2026-07-08.  
  **Happened** 2026-03-30, 140 days later: MUZEUM WOJSKA POLSKIEGO, Zaprojektowanie oraz wykonanie stelaży pod zbroje i siodła w ramach ekspozycji Muzeum Wojska Polskiego w modułach nr M4 oraz nr M1 w pawilonie wystawowym na terenie Cytadeli Warszawskiej.. [ted:215708-2026](https://ted.europa.eu/en/notice/-/detail/215708-2026)
- **Saw** 2025-11-14: Gmina Dąbrowa, KIO orders the tender documents changed | challenged notice 526161-2025: Odbiór i zagospodarowanie odpadów komunalnych od właścicieli nieruchomości zamieszkałych z terenu Gminy Dąbrowa w latach 2026 - 2028 (KIO 3560/25). [source](https://orzeczenia.uzp.gov.pl/Home/Details/30773)  
  **Predicted** If KIO upholds an appeal against the tender documents and orders them changed, test whether a new competition notice from the same buyer for the same object (a different procedure) follows within 240 days of the ruling becoming public. Window closes 2026-07-12.  
  **Happened** 2025-12-08, 24 days later: Gmina Dąbrowa, Odbiór i zagospodarowanie odpadów komunalnych od właścicieli nieruchomości zamieszkałych z terenu Gminy Dąbrowa. [ted:812209-2025](https://ted.europa.eu/en/notice/-/detail/812209-2025)

Signals with no tender (false alarms): 2023-03-16 Narodowy Fundusz Zdrowia Centrala (KIO 110/23); 2024-12-15 Gmina Jakubów (KIO 3691/24); 2025-10-11 Centrum Informatyki Resortu Finansów (KIO 2792/25).
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824671-2026](https://ted.europa.eu/en/notice/-/detail/824671-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

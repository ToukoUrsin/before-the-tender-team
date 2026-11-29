# DEAD: Asset age from the buyer's own past award: fire engines, 15 years on

**Idea.** The buyer's own award notice is the birth certificate of the asset: 15 years later it is due for replacement.
**Rule.** If a buyer's TED award notice shows it bought fire engines, expect its call for the same class (same first five CPV digits) within one year either side of the 15th anniversary of that award.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED contract award notices 2006-2023 (Commission TED CSV open data) 

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.02, interval 0.93 to 1.12, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 2295 in the file, 1862 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 670 of 1862 (95% interval 34% to 38%) |
| Baseline 1: same organisations, random days away from the signal's own window | 35% (organisation level; after the signal: 36%; n=1587) |
| Baseline 2: matched organisations without the signal | 44% (556 control organisations) |
| Same organisations, same length of time just before the signal | 34% |
| Lift over random days | 1.02 (95% interval 0.93 to 1.12) |
| Lift over matched organisations | 0.82 (95% interval 0.75 to 0.88) |
| Lead time (signal to tender) | median 214.0 days; middle half 78.2 to 435.5; 89% at least 30 days ahead (n=670) |
| Real tenders in scope | 4417; caught 2114 (48%); missed 2303 |
| Of those in Viran's dataset | 3 in scope, 1 caught |

## What to tune: how far after the anniversary we still wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1862 | 31% (569) | 38% (1699 of 4417) | 0.99 |
| balanced | 365 | 1862 | 36% (670) | 48% (2114 of 4417) | 1.02 |
| wide | 730 | 1342 | 45% (610) | 68% (3015 of 4417) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1862 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 34% to 38% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.02 (95% interval 0.93 to 1.12) over a baseline of 35%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.82 (95% interval 0.75 to 0.88) over a baseline of 44%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 214.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-11-06: before 36% (467 of 1303), after 36% (203 of 559)

## Leakage
- Signals with any linked tender: 891. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 17 (2.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2295.

## Out of time
- cut 2023-11-06: before 36% (467 of 1303), after 36% (203 of 559). Holds.

## Organisations
- 1908 organisations in the signals, 1520 found as buyers in the corpus (1038 exact name, 393 by name inside name, 89 by key words, 0 by national id); 388 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-12-08: Carlow County Council, fire engines (award notice of 2008-12-08, CPV 34144210). [source](https://ted.europa.eu/en/notice/-/detail/318671-2008)  
  **Predicted** If a buyer's TED award notice shows it bought fire engines, expect its call for the same class (same first five CPV digits) within one year either side of the 15th anniversary of that award. Window closes 2024-12-07.  
  **Happened** 2024-08-08, 609 days later: Carlow County Council, Carlow County Council - Supply of Combined Crane Hookloader Vehicle for Carlow County Fire and Rescue Service. [ted:477058-2024](https://ted.europa.eu/en/notice/-/detail/477058-2024)
- **Saw** 2023-02-10: Gemeinde Niedernberg, fire engines (award notice of 2009-02-10, CPV 34144211). [source](https://ted.europa.eu/en/notice/-/detail/40043-2009)  
  **Predicted** If a buyer's TED award notice shows it bought fire engines, expect its call for the same class (same first five CPV digits) within one year either side of the 15th anniversary of that award. Window closes 2025-02-09.  
  **Happened** 2023-09-12, 214 days later: Gemeinde Niedernberg, Beschaffung eines LF20 für die Feuerwehr Niedernberg. [ted:548106-2023](https://ted.europa.eu/en/notice/-/detail/548106-2023)
- **Saw** 2023-07-02: Stadtverwaltung Bingen am Rhein; Zentrale Vergabestelle, fire engines (award notice of 2009-07-01, CPV 34144212). [source](https://ted.europa.eu/en/notice/-/detail/190636-2009)  
  **Predicted** If a buyer's TED award notice shows it bought fire engines, expect its call for the same class (same first five CPV digits) within one year either side of the 15th anniversary of that award. Window closes 2025-07-01.  
  **Happened** 2023-09-18, 78 days later: Zentrale Vergabestelle, Löschgruppenfahrzeug LF 10 - Stadt Schwerte. [ted:559891-2023](https://ted.europa.eu/en/notice/-/detail/559891-2023)
- **Saw** 2023-08-06: Stadt Viersen; Hauptverwaltung; Zentrale Vergabestelle, fire engines (award notice of 2009-08-05, CPV 34144211). [source](https://ted.europa.eu/en/notice/-/detail/219063-2009)  
  **Predicted** If a buyer's TED award notice shows it bought fire engines, expect its call for the same class (same first five CPV digits) within one year either side of the 15th anniversary of that award. Window closes 2025-08-05.  
  **Happened** 2023-09-01, 26 days later: Stadt Viersen, Beschaffung eines HLF 20 für die Hauptwache Viersen. [ted:525248-2023](https://ted.europa.eu/en/notice/-/detail/525248-2023)
- **Saw** 2024-01-05: Landkreis Anhalt-Bitterfeld, fire engines (award notice of 2010-01-04, CPV 34144213). [source](https://ted.europa.eu/en/notice/-/detail/1061-2010)  
  **Predicted** If a buyer's TED award notice shows it bought fire engines, expect its call for the same class (same first five CPV digits) within one year either side of the 15th anniversary of that award. Window closes 2026-01-04.  
  **Happened** 2025-03-14, 434 days later: Landkreis Anhalt-Bitterfeld, Lieferung von einem Gerätewagen Tauchen für den Bereich Katastrophenschutz des Landkreises Anhalt-Bitterfeld. [ted:167166-2025](https://ted.europa.eu/en/notice/-/detail/167166-2025)

Signals with no tender (false alarms): 2021-01-04 Stadt Weil der Stadt; 2022-06-11 Komendant Główny Państwowej Straży Pożarnej; 2023-09-04 Stadtverwaltung Velten.
Tenders with no signal (misses): [ted:825603-2026](https://ted.europa.eu/en/notice/-/detail/825603-2026) 2026-11-27; [ted:820554-2026](https://ted.europa.eu/en/notice/-/detail/820554-2026) 2026-11-26; [ted:824439-2026](https://ted.europa.eu/en/notice/-/detail/824439-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

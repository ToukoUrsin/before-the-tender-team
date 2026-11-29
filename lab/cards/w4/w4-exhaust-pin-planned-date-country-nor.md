# PROVEN: TED prior notices with a planned date: NOR

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3262 in the file, 2569 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 69%: 1774 of 2569 (95% interval 67% to 71%) |
| Baseline 1: same organisations, random days away from the signal's own window | 41% (organisation level; after the signal: 69%; n=2569) |
| Baseline 2: matched organisations without the signal | 10% (355 control organisations) |
| Same organisations, same length of time just before the signal | 50% |
| Lift over random days | 1.69 (95% interval 1.60 to 1.78) |
| Lift over matched organisations | 6.82 (95% interval 6.06 to 7.68) |
| Lead time (signal to tender) | median 60.0 days; middle half 21.0 to 110.0; 70% at least 30 days ahead (n=1774) |
| Real tenders in scope | 19119; caught 4148 (22%); missed 14971 |
| Of those in Viran's dataset | 826 in scope, 251 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 2769 | 56% (1559) | 16% (3127 of 19119) | 1.59 |
| balanced | 90 | 2569 | 69% (1774) | 22% (4148 of 19119) | 1.69 |
| wide | 270 | 2087 | 81% (1699) | 28% (5273 of 19119) | 1.61 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2569 scoreable signals (need 30)
- PASS **hit rate**: 69%, 95% interval 67% to 71% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.69 (95% interval 1.60 to 1.78) over a baseline of 41%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 6.82 (95% interval 6.06 to 7.68) over a baseline of 10%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 60.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-09: before 68% (1234 of 1804), after 71% (540 of 765)

## Leakage
- Signals with any linked tender: 2411. Tender on or before the signal (and none after): 34. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 209 (12%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3262.

## Out of time
- cut 2025-09-09: before 68% (1234 of 1804), after 71% (540 of 765). Holds.

## Organisations
- 468 organisations in the signals, 468 found as buyers in the corpus (175 exact name, 1 by name inside name, 0 by key words, 292 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-11-08: Øvre Romerike Innkjøpssamarbeid, Norway – Health and social work services – Health services in the event of acute events, Ullensaker municipality. | planned date of the contract notice (BT-127): 2023-12-01 | notice type pin-only (678559-2023). [source](https://ted.europa.eu/en/notice/-/detail/678559-2023)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-02-29.  
  **Happened** 2023-11-14, 6 days later: Øvre Romerike Innkjøpssamarbeid, Service concession BPA. [ted:691446-2023](https://ted.europa.eu/en/notice/-/detail/691446-2023)
- **Saw** 2024-05-22: SYKEHUSINNKJØP HF, Norway – Medical equipments – Prior information notice - Radiological consumables for the companies in Helse Sør-Øst, Helse Midt-Norge og Helse Nord | planned date of the contract notice (BT-127): 2024-12-04 | notice type pin-only (298151-2024). [source](https://ted.europa.eu/en/notice/-/detail/298151-2024)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-03-04.  
  **Happened** 2024-09-09, 110 days later: SYKEHUSINNKJØP HF, Sag and drill for the health companies in Helse South-East: large bone with precision saw. [ted:538899-2024](https://ted.europa.eu/en/notice/-/detail/538899-2024)
- **Saw** 2025-05-13: SYKEHUSINNKJØP HF, Norway – Operating tables – Market dialogue: Surgical tables for advanced back surgery Akershus University Hospital. | planned date of the contract notice (BT-127): 2025-08-31 | notice type pin-only (301759-2025). [source](https://ted.europa.eu/en/notice/-/detail/301759-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-11-29.  
  **Happened** 2025-06-03, 21 days later: SYKEHUSINNKJØP HF, Unit refraction eye St. Olavs hospital HF. [ted:355554-2025](https://ted.europa.eu/en/notice/-/detail/355554-2025)
- **Saw** 2025-06-26: Politiets fellestjenester, Norway – Food, beverages, tobacco and related products – Wholesale goods | planned date of the contract notice (BT-127): 2025-08-08 | notice type pin-rtl (412025-2025). [source](https://ted.europa.eu/en/notice/-/detail/412025-2025)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-11-06.  
  **Happened** 2025-08-25, 60 days later: Politiets fellestjenester, Wholesale goods. [ted:552337-2025](https://ted.europa.eu/en/notice/-/detail/552337-2025)
- **Saw** 2026-04-28: SYKEHUSINNKJØP HF, Norway – Furniture (incl. office furniture), furnishings, domestic appliances (excl. lighting) and cleaning products – Changing rooms for Østfold Hospital | planned date of the contract notice (BT-127): 2026-08-15 | notice type pin-only (291878-2026). [source](https://ted.europa.eu/en/notice/-/detail/291878-2026)  
  **Predicted** If a prior information notice states the planned date of the contract notice, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-11-13.  
  **Happened** 2026-10-27, 182 days later: SYKEHUSINNKJØP HF, Medical furniture for the health companies in Norway. [ted:744256-2026](https://ted.europa.eu/en/notice/-/detail/744256-2026)

Signals with no tender (false alarms): 2023-10-27 Miljødirektoratet (658071-2023); 2024-09-03 Helse Sør-Øst RHF (527815-2024); 2025-06-30 LYSE LUX AS (420969-2025).
Tenders with no signal (misses): [ted:824605-2026](https://ted.europa.eu/en/notice/-/detail/824605-2026) 2026-11-27; [ted:824776-2026](https://ted.europa.eu/en/notice/-/detail/824776-2026) 2026-11-27; [ted:824856-2026](https://ted.europa.eu/en/notice/-/detail/824856-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

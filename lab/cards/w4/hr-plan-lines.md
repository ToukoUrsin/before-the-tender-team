# PROVEN: Croatia: procurement plan lines with a public procedure (EOJN RH)

**Idea.** The buyer must publish what it will buy; each plan line is a tender announced in advance.
**Rule.** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type, expect that buyer's tender on EOJN RH linked to that plan line within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** EOJN RH procurement plans (plan nabave), every published version

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2994 in the file, 2376 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 49%: 1161 of 2376 (95% interval 47% to 51%) |
| Baseline 1: same organisations, random days away from the signal's own window | 57% (organisation level; after the signal: 75%; n=2148) |
| Baseline 2: matched organisations without the signal | 28% (292 control organisations) |
| Same organisations, same length of time just before the signal | 56% |
| Lift over random days | 1.32 (95% interval 1.26 to 1.38) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 2.66 (95% interval 2.48 to 2.85) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1 of 1455 codes ever seen in a notice |
| Lead time (signal to tender) | median 64.0 days; middle half 18.0 to 168.0; 67% at least 30 days ahead (n=1161) |
| Real tenders in scope | 8021; caught 1525 (19%); missed 6496 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2921 | 38% (1102) | 15% (1189 of 8021) | 1.42 |
| balanced | 365 | 2376 | 49% (1161) | 19% (1525 of 8021) | 1.32 |
| wide | 540 | 2145 | 47% (1016) | 19% (1529 of 8021) | 1.38 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2376 scoreable signals (need 30)
- PASS **hit rate**: 49%, 95% interval 47% to 51% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 1440 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.32 (95% interval 1.26 to 1.38) over a baseline of 57%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 64.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-16: before 47% (795 of 1685), after 53% (366 of 691)

## Leakage
- Signals with any linked tender: 1440. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0.1%.
- Hits inside 7 days: 99 (8.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 1455; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 15.

## Out of time
- cut 2025-01-16: before 47% (795 of 1685), after 53% (366 of 691). Holds.

## Organisations
- 301 organisations in the signals, 287 found as buyers in the corpus (165 exact name, 0 by name inside name, 2 by key words, 120 by national id); 14 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-12-29: JAVNA USTANOVA NACIONALNI PARK BRIJUNI, Paprina galanterija (evid. broj 110/24; Otvoreni postupak; planned 1. kvartal 2024) (HRPLAN-22808). [source](https://eojn.hr/plan-eo/880)  
  **Predicted** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type, expect that buyer's tender on EOJN RH linked to that plan line within 365 days. Window closes 2024-12-28.  
  **Happened** 2024-09-25, 271 days later: JAVNA USTANOVA NACIONALNI PARK BRIJUNI, Paprina galanterija. [eojn:20807](https://eojn.hr/tender-eo/20807)
- **Saw** 2024-01-10: GRAD BELI MANASTIR, Električna energija (evid. broj NVV 1/24; Otvoreni postupak; planned 1. kvartal 2024) (HRPLAN-47624). [source](https://eojn.hr/plan-eo/571)  
  **Predicted** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type, expect that buyer's tender on EOJN RH linked to that plan line within 365 days. Window closes 2025-01-09.  
  **Happened** 2024-03-14, 64 days later: GRAD BELI MANASTIR, Električna energija. [eojn:4192](https://eojn.hr/tender-eo/4192)
- **Saw** 2024-02-08: OPĆINA KOSTRENA, NABAVA OPREME NARODNE ČITAONICE SVETA LUCIJA (evid. broj B-380/01-2024; Otvoreni postupak; planned 2. kvartal 2024) (HRPLAN-105828). [source](https://eojn.hr/plan-eo/1637)  
  **Predicted** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type, expect that buyer's tender on EOJN RH linked to that plan line within 365 days. Window closes 2025-02-07.  
  **Happened** 2024-07-25, 168 days later: OPĆINA KOSTRENA, NABAVA OPREME NARODNE ČITAONICE SVETA LUCIJA. [eojn:16415](https://eojn.hr/tender-eo/16415)
- **Saw** 2025-01-27: GRAD DONJI MIHOLJAC, Pružanje zaštitarskih usluga (evid. broj 3/25; Otvoreni postupak; planned 2. kvartal 2025) (HRPLAN-278965). [source](https://eojn.hr/plan-eo/8037)  
  **Predicted** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type, expect that buyer's tender on EOJN RH linked to that plan line within 365 days. Window closes 2026-01-27.  
  **Happened** 2025-02-14, 18 days later: GRAD DONJI MIHOLJAC, Pružanje zaštitarskih usluga. [eojn:37343](https://eojn.hr/tender-eo/37343)
- **Saw** 2025-05-16: OŠ Braća Ribar, Energetska obnova rasvjete Osnovne škole Braća Ribar Sisak (evid. broj 22/25; Otvoreni postupak; planned 2. kvartal 2025) (HRPLAN-324212). [source](https://eojn.hr/plan-eo/8014)  
  **Predicted** If a Croatian buyer's published procurement plan (plan nabave) gains a line with a public procedure type, expect that buyer's tender on EOJN RH linked to that plan line within 365 days. Window closes 2026-05-16.  
  **Happened** 2025-05-23, 7 days later: OŠ Braća Ribar, Energetska obnova rasvjete Osnovne škole Braća Ribar Sisak. [eojn:47607](https://eojn.hr/tender-eo/47607)

Signals with no tender (false alarms): 2024-01-10 BRODSKO-POSAVSKA ŽUPANIJA (HRPLAN-45171); 2024-12-31 Ministarstvo financija, Carinska uprava (HRPLAN-210916); 2025-01-10 OPĆINA DUGOPOLJE (HRPLAN-235843).
Tenders with no signal (misses): [eojn:115971](https://eojn.hr/tender-eo/115971) 2026-11-27; [eojn:116094](https://eojn.hr/tender-eo/116094) 2026-11-27; [eojn:116137](https://eojn.hr/tender-eo/116137) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-09-29 to 2026-11-28; plus lab/corpus_extra/w4pe-hr-eojn-tenders.jsonl (62712 tenders). Thresholds: lab/bench.py, top of file.

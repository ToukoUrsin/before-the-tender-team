# PARTIAL: Sweden: Region Skåne procurement plan, device and lab rows

**Idea.** A Swedish region lists in its yearly procurement plan each device it will tender and the planned quarter; the tender for that device follows.
**Rule.** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Region Skåne Upphandlingsplan (procurement plan PDF), medical-technology and laboratory rows

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.50 (95% interval 1.05 to 2.14) over a baseline of 43%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 74 in the file, 56 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 64%: 36 of 56 (95% interval 51% to 76%) |
| Baseline 1: same organisations, random days away from the signal's own window | 43% (organisation level; after the signal: 64%; n=56) |
| Baseline 2: matched organisations without the signal | 32% (5 control organisations) |
| Same organisations, same length of time just before the signal | 41% |
| Lift over random days | 1.50 (95% interval 1.05 to 2.14) |
| Lift over matched organisations | 1.95 (95% interval 1.28 to 2.97) |
| Lead time (signal to tender) | median 200.5 days; middle half 33.0 to 285.0; 78% at least 30 days ahead (n=36) |
| Real tenders in scope | 248; caught 77 (31%); missed 171 |
| Of those in Viran's dataset | 11 in scope, 2 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 56 | 54% (30) | 28% (69 of 248) | 1.59 |
| balanced | 540 | 56 | 64% (36) | 31% (77 of 248) | 1.50 |
| wide | 730 | 30 | 67% (20) | 33% (83 of 248) | 1.19 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 56 scoreable signals (need 30)
- PASS **hit rate**: 64%, 95% interval 51% to 76% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.50 (95% interval 1.05 to 2.14) over a baseline of 43%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.95 (95% interval 1.28 to 2.97) over a baseline of 32%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 200.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-04-25: before 63% (19 of 30), after 65% (17 of 26)

## Leakage
- Signals with any linked tender: 49. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 74. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-04-25: before 63% (19 of 30), after 65% (17 of 26). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-25: Region Skåne, Bärbar sprutpump | plan 2024, category MT, planned Q1. [source](http://web.archive.org/web/20240425110914/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2024.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2025-10-17.  
  **Happened** 2024-05-28, 33 days later: Region Skåne, Koncernstab inköp och ekonomistyrning, Upphandling av bärbar smärtpump. [ted:312270-2024](https://ted.europa.eu/en/notice/-/detail/312270-2024)
- **Saw** 2024-04-25: Region Skåne, Flödescytometer | plan 2024, category Lab, planned Q1. [source](http://web.archive.org/web/20240425110914/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2024.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2025-10-17.  
  **Happened** 2024-05-21, 26 days later: Region Skåne, Koncernstab inköp och ekonomistyrning, Flödescytometer. [ted:296387-2024](https://ted.europa.eu/en/notice/-/detail/296387-2024)
- **Saw** 2025-02-18: Region Skåne, PNA, kontrollmaterial till laboratorieanalyser | plan 2025, category Lab, planned Q2 (carried over from the year before). [source](http://web.archive.org/web/20250218101642/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2025.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2026-08-12.  
  **Happened** 2025-09-02, 196 days later: Region Skåne, Koncernstab inköp och ekonomistyrning, Patientnära analyser. [ted:571038-2025](https://ted.europa.eu/en/notice/-/detail/571038-2025)
- **Saw** 2025-02-18: Region Skåne, Utrustning för automation av preanalys | plan 2025, category Lab, planned Q2. [source](http://web.archive.org/web/20250218101642/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2025.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2026-08-12.  
  **Happened** 2025-11-28, 283 days later: Region Skåne, Koncernstab inköp och ekonomistyrning, Sekvenseringsinstrument för genpanelanalys med integrerad och automatiserad bibliotekspreparation. [ted:792283-2025](https://ted.europa.eu/en/notice/-/detail/792283-2025)
- **Saw** 2025-02-18: Region Skåne, Operationslampor | plan 2025, category NSx MT Lab, planned Q3. [source](http://web.archive.org/web/20250218101642/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2025.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2026-08-12.  
  **Happened** 2026-03-16, 391 days later: Region Skåne, Koncernstab inköp och ekonomistyrning, Operationslampor 2025-O001129. [ted:178751-2026](https://ted.europa.eu/en/notice/-/detail/178751-2026)

Signals with no tender (false alarms): 2024-04-25 Region Skåne; 2024-04-25 Region Skåne; 2025-02-18 Region Skåne.
Tenders with no signal (misses): [ted:816128-2026](https://ted.europa.eu/en/notice/-/detail/816128-2026) 2026-11-24; [ted:807804-2026](https://ted.europa.eu/en/notice/-/detail/807804-2026) 2026-11-20; [ted:802904-2026](https://ted.europa.eu/en/notice/-/detail/802904-2026) 2026-11-18.

## Earlier claim
- {"where": "signals/proof/nordic-device-plans.md Measured numbers; WRITEUP.md section 3 (Swedish region plans 54 to 63%); AUDIT.md section 2", "n_signals": 56, "hit_rate": 0.55, "median_lead_days": 273, "baseline": null, "verdict": "PROVEN", "text": "2024 plan 17 of 30 (57%) hard, 23 of 30 with inferred; 2025 plan 14 of 26 (54%) hard, 18 of 26 with inferred; lead medians 286 days (2024, n=16) and 259.5 (2025, n=14); 2026 plan 4 so far. Hits were hand-confirmed and include one result-only notice; no tender before its plan."}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PARTIAL: Sweden: Region Skåne procurement plan, device and lab rows

**Idea.** A Swedish region lists in its yearly procurement plan each device it will tender and the planned quarter; the tender for that device follows.
**Rule.** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Region Skåne Upphandlingsplan (procurement plan PDF), medical-technology and laboratory rows

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.42 (95% interval 1.14 to 1.77) over a baseline of 40%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 190 in the file, 172 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 58%: 99 of 172 (95% interval 50% to 65%) |
| Baseline 1: same organisations, random days away from the signal's own window | 40% (organisation level; after the signal: 58%; n=172) |
| Baseline 2: matched organisations without the signal | 28% (5 control organisations) |
| Same organisations, same length of time just before the signal | 36% |
| Lift over random days | 1.42 (95% interval 1.14 to 1.77) |
| Lift over matched organisations | 2.06 (95% interval 1.57 to 2.70) |
| Lead time (signal to tender) | median 182.0 days; middle half 60.5 to 295.0; 83% at least 30 days ahead (n=99) |
| Real tenders in scope | 481; caught 334 (69%); missed 147 |
| Of those in Viran's dataset | 11 in scope, 2 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 172 | 47% (81) | 60% (290 of 481) | 1.30 |
| balanced | 540 | 172 | 58% (99) | 69% (334 of 481) | 1.42 |
| wide | 730 | 146 | 62% (91) | 81% (388 of 481) | 1.37 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 172 scoreable signals (need 30)
- PASS **hit rate**: 58%, 95% interval 50% to 65% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.42 (95% interval 1.14 to 1.77) over a baseline of 40%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.06 (95% interval 1.57 to 2.70) over a baseline of 28%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 182.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-04-25: before 56% (82 of 146), after 65% (17 of 26)

## Leakage
- Signals with any linked tender: 130. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 7 (7.1%). Signals dated by an archive copy or an estimate: 190. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-04-25: before 56% (82 of 146), after 65% (17 of 26). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-08: Region Skåne, Patientnära analyser - drogtester | plan 2022, category lab, planned quarter not given. [source](http://web.archive.org/web/20220308111115/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2022.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2023-08-30.  
  **Happened** 2022-09-06, 182 days later: Region Skåne, Koncernstab inköp och ekonomistyrning, Patientnära analystester. [ted:483873-2022](https://ted.europa.eu/en/notice/-/detail/483873-2022)
- **Saw** 2022-03-08: Region Skåne, Antikroppar och analyskit (mikrobiologi) | plan 2022, category lab, planned quarter not given. [source](http://web.archive.org/web/20220308111115/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2022.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2023-08-30.  
  **Happened** 2022-12-28, 295 days later: Region Skåne, Koncernstab inköp och ekonomistyrning, Substrat. [ted:731529-2022](https://ted.europa.eu/en/notice/-/detail/731529-2022)
- **Saw** 2022-03-08: Region Skåne, Sjukvårdsinredning - vikskärmar | plan 2022, category MT, planned quarter not given (carried over from the year before). [source](http://web.archive.org/web/20220308111115/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2022.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2023-08-30.  
  **Happened** 2023-05-02, 420 days later: Region Skåne, Koncernstab inköp och ekonomistyrning, Vikskärmar. [ted:260070-2023](https://ted.europa.eu/en/notice/-/detail/260070-2023)
- **Saw** 2023-03-06: Region Skåne, Vikskärmar | plan 2023, category NSx MT/lab, planned Q1. [source](http://web.archive.org/web/20230306112521/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2023.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2024-08-27.  
  **Happened** 2023-05-02, 57 days later: Region Skåne, Koncernstab inköp och ekonomistyrning, Vikskärmar. [ted:260070-2023](https://ted.europa.eu/en/notice/-/detail/260070-2023)
- **Saw** 2024-04-25: Region Skåne, Autoklaver | plan 2024, category NSx MT Lab, planned Q1. [source](http://web.archive.org/web/20240425110914/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2024.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2025-10-17.  
  **Happened** 2024-05-10, 15 days later: Region Skåne, Koncernstab inköp och ekonomistyrning, Autoklaver. [ted:274505-2024](https://ted.europa.eu/en/notice/-/detail/274505-2024)

Signals with no tender (false alarms): 2021-05-11 Region Skåne; 2021-05-11 Region Skåne; 2023-03-06 Region Skåne.
Tenders with no signal (misses): [ted:816128-2026](https://ted.europa.eu/en/notice/-/detail/816128-2026) 2026-11-24; [ted:807804-2026](https://ted.europa.eu/en/notice/-/detail/807804-2026) 2026-11-20; [ted:802904-2026](https://ted.europa.eu/en/notice/-/detail/802904-2026) 2026-11-18.

## Earlier claim
- {"where": "signals/proof/nordic-device-plans.md Measured numbers; WRITEUP.md section 3 (Swedish region plans 54 to 63%); AUDIT.md section 2", "n_signals": 56, "hit_rate": 0.55, "median_lead_days": 273, "baseline": null, "verdict": "PROVEN", "text": "2024 plan 17 of 30 (57%) hard, 23 of 30 with inferred; 2025 plan 14 of 26 (54%) hard, 18 of 26 with inferred; lead medians 286 days (2024, n=16) and 259.5 (2025, n=14); 2026 plan 4 so far. Hits were hand-confirmed and include one result-only notice; no tender before its plan."}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

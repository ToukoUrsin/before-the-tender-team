# PARTIAL: Sweden: Region Halland procurement plan, device rows

**Idea.** A Swedish region lists in its yearly procurement plan each device it will tender and the planned quarter; the tender for that device follows.
**Rule.** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Region Halland Upphandlingsplan (procurement plan PDF), medical-technology and laboratory rows

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.38 (95% interval 1.08 to 1.77) over a baseline of 35%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.46 (95% interval 1.13 to 1.89) over a baseline of 33%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 335 in the file, 183 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 48%: 88 of 183 (95% interval 41% to 55%) |
| Baseline 1: same organisations, random days away from the signal's own window | 35% (organisation level; after the signal: 48%; n=183) |
| Baseline 2: matched organisations without the signal | 33% (5 control organisations) |
| Same organisations, same length of time just before the signal | 34% |
| Lift over random days | 1.38 (95% interval 1.08 to 1.77) |
| Lift over matched organisations | 1.46 (95% interval 1.13 to 1.89) |
| Lead time (signal to tender) | median 245.5 days; middle half 72.0 to 346.2; 84% at least 30 days ahead (n=88) |
| Real tenders in scope | 225; caught 160 (71%); missed 65 |
| Of those in Viran's dataset | 25 in scope, 25 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 183 | 39% (71) | 65% (146 of 225) | 1.27 |
| balanced | 540 | 183 | 48% (88) | 71% (160 of 225) | 1.38 |
| wide | 730 | 116 | 52% (60) | 81% (183 of 225) | 1.23 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 183 scoreable signals (need 30)
- PASS **hit rate**: 48%, 95% interval 41% to 55% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.38 (95% interval 1.08 to 1.77) over a baseline of 35%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.46 (95% interval 1.13 to 1.89) over a baseline of 33%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 245.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-05-24: before 46% (53 of 116), after 52% (35 of 67)

## Leakage
- Signals with any linked tender: 128. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.1%). Signals dated by an archive copy or an estimate: 49. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-24: before 46% (53 of 116), after 52% (35 of 67). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-02: Region Halland, Nutrition och näringstillskott | plan 2022/23, section 07.06 Nutrition, planned 2023:4. [source](http://web.archive.org/web/20220302185808/https://www.regionhalland.se/app/uploads/2022/01/Upphandlingsplan_2022-23.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2023-08-24.  
  **Happened** 2023-02-08, 343 days later: Region Halland, Hearing Nutrition förbrukningsartiklar. [ted:81964-2023](https://ted.europa.eu/en/notice/-/detail/81964-2023)
- **Saw** 2024-05-24: Region Halland, Disk- och Spoldesinfektorer | plan 2024/25, section MT 10.03 Operation, planned 2025:2. [source](https://www.regionhalland.se/download/18.9b316b518fa43314f345503/1716540104470/Upphandlingsplan_2024-25.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2025-11-15.  
  **Happened** 2025-01-24, 245 days later: Region Halland, Disk- och spoldesinfektorer. [ted:50322-2025](https://ted.europa.eu/en/notice/-/detail/50322-2025)
- **Saw** 2024-05-24: Region Halland, Injektion-, infusion-, transfusion- och punktionsprodukter | plan 2024/25, section MT 07.03 Generella förbrukningsvaror, planned 2025:1. [source](https://www.regionhalland.se/download/18.9b316b518fa43314f345503/1716540104470/Upphandlingsplan_2024-25.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2025-11-15.  
  **Happened** 2024-06-20, 27 days later: Region Halland, Injektions-, infusions-, transfusions- och punktionsprodukter. [ted:365382-2024](https://ted.europa.eu/en/notice/-/detail/365382-2024)
- **Saw** 2025-01-21: Region Halland, Stel endoskopi | plan 2025/26, section MT 10.03 Operation, planned 2026:2. [source](https://www.regionhalland.se/download/18.4f9e503c1948379e6054eb2a/1737453354934/Upphandlingsplan_2025-26.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2026-07-15.  
  **Happened** 2025-04-03, 72 days later: Region Halland, Flexibel Endoskopi. [ted:214855-2025](https://ted.europa.eu/en/notice/-/detail/214855-2025)
- **Saw** 2025-01-21: Region Halland, C-Båge avancerad | plan 2025/26, section MT 10.02 Bild och funktion, planned 2025:4. [source](https://www.regionhalland.se/download/18.4f9e503c1948379e6054eb2a/1737453354934/Upphandlingsplan_2025-26.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2026-07-15.  
  **Happened** 2026-05-05, 469 days later: REGION HALLAND, Avancerad ultraljud röntgen. [ted:307613-2026](https://ted.europa.eu/en/notice/-/detail/307613-2026)

Signals with no tender (false alarms): 2022-03-02 Region Halland; 2024-05-24 Region Halland; 2024-05-24 Region Halland.
Tenders with no signal (misses): [ted:759449-2025](https://ted.europa.eu/en/notice/-/detail/759449-2025) 2025-11-17; [ted:308537-2024](https://ted.europa.eu/en/notice/-/detail/308537-2024) 2024-05-24; [ted:299880-2024](https://ted.europa.eu/en/notice/-/detail/299880-2024) 2024-05-22.

## Earlier claim
- {"where": "signals/proof/nordic-device-plans.md Measured numbers; signals_summary.csv row nordic-device-plans (22%); AUDIT.md section 2", "n_signals": 55, "hit_rate": 0.22, "median_lead_days": 292.5, "baseline": null, "verdict": "PROVEN", "text": "2024/25 plan: 12 of 55 section-10 rows (22%) reached TED; lead medians 292.5 days (2024/25, n=14), 248 (2025/26, n=9), 116 (2026/27, n=8, still running); many rows are below the EU threshold and go to Swedish portals only"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

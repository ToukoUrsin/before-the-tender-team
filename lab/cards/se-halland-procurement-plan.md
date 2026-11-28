# PARTIAL: Sweden: Region Halland procurement plan, device rows

**Idea.** A Swedish region lists in its yearly procurement plan each device it will tender and the planned quarter; the tender for that device follows.
**Rule.** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Region Halland Upphandlingsplan (procurement plan PDF), medical-technology and laboratory rows

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.46 (95% interval 1.08 to 1.97) over a baseline of 33%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.39 (95% interval 1.04 to 1.86) over a baseline of 34%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 210 in the file, 134 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 48%: 64 of 134 (95% interval 39% to 56%) |
| Baseline 1: same organisations, random days away from the signal's own window | 33% (organisation level; after the signal: 48%; n=134) |
| Baseline 2: matched organisations without the signal | 34% (5 control organisations) |
| Same organisations, same length of time just before the signal | 34% |
| Lift over random days | 1.46 (95% interval 1.08 to 1.97) |
| Lift over matched organisations | 1.39 (95% interval 1.04 to 1.86) |
| Lead time (signal to tender) | median 246.0 days; middle half 68.0 to 363.0; 78% at least 30 days ahead (n=64) |
| Real tenders in scope | 134; caught 133 (99%); missed 1 |
| Of those in Viran's dataset | 25 in scope, 25 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 134 | 37% (50) | 93% (125 of 134) | 1.38 |
| balanced | 540 | 134 | 48% (64) | 99% (133 of 134) | 1.46 |
| wide | 730 | 67 | 48% (32) | 100% (134 of 134) | 1.19 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 134 scoreable signals (need 30)
- PASS **hit rate**: 48%, 95% interval 39% to 56% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.46 (95% interval 1.08 to 1.97) over a baseline of 33%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.39 (95% interval 1.04 to 1.86) over a baseline of 34%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 246.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-05-24: before 43% (29 of 67), after 52% (35 of 67)

## Leakage
- Signals with any linked tender: 98. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.6%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-24: before 43% (29 of 67), after 52% (35 of 67). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-24: Region Halland, Rullande material | plan 2024/25, section MT 07.01 Medicinsk grundutrustning, planned 2024:2. [source](https://www.regionhalland.se/download/18.9b316b518fa43314f345503/1716540104470/Upphandlingsplan_2024-25.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2025-11-15.  
  **Happened** 2024-06-20, 27 days later: Region Halland, Injektions-, infusions-, transfusions- och punktionsprodukter. [ted:365382-2024](https://ted.europa.eu/en/notice/-/detail/365382-2024)
- **Saw** 2025-01-21: Region Halland, Läkemdelsvagnar och POC-vagnar | plan 2025/26, section MT 10.04 Terapi och diagnostik, planned 2025:3. [source](https://www.regionhalland.se/download/18.4f9e503c1948379e6054eb2a/1737453354934/Upphandlingsplan_2025-26.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2026-07-15.  
  **Happened** 2025-09-24, 246 days later: REGION HALLAND, Läkemedelsvagnar. [ted:625187-2025](https://ted.europa.eu/en/notice/-/detail/625187-2025)
- **Saw** 2025-01-21: Region Halland, Sjukhussängar o Madrasser, Sängbord och tillbehör | plan 2025/26, section MT 07.01 Medicinsk grundutrustning, planned 2026:2. [source](https://www.regionhalland.se/download/18.4f9e503c1948379e6054eb2a/1737453354934/Upphandlingsplan_2025-26.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2026-07-15.  
  **Happened** 2025-03-18, 56 days later: Region Halland, Sjukhussängar, madrasser, kuddar och sängbord. [ted:173592-2025](https://ted.europa.eu/en/notice/-/detail/173592-2025)
- **Saw** 2025-01-21: Region Halland, Dentala förbrukningsprodukter | plan 2025/26, section MT 07.09 Tandvårdsutrustning och förbrukningsvaror, planned 2026:3. [source](https://www.regionhalland.se/download/18.4f9e503c1948379e6054eb2a/1737453354934/Upphandlingsplan_2025-26.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2026-07-15.  
  **Happened** 2026-01-19, 363 days later: REGION HALLAND, Dentala implantatsystem. [ted:36718-2026](https://ted.europa.eu/en/notice/-/detail/36718-2026)
- **Saw** 2025-01-21: Region Halland, Sjukvårdsprodukter och Instrument | plan 2025/26, section MT 07.03 Generella förbrukningsvaror, planned 2026:4. [source](https://www.regionhalland.se/download/18.4f9e503c1948379e6054eb2a/1737453354934/Upphandlingsplan_2025-26.pdf)  
  **Predicted** If the region's procurement plan lists a device row, expect a TED contract notice (CPV 33 or 38) from the region naming that device within 540 days of the plan being public. Window closes 2026-07-15.  
  **Happened** 2026-05-08, 472 days later: REGION HALLAND, Sjukvårdsprodukter och instrument. [ted:318873-2026](https://ted.europa.eu/en/notice/-/detail/318873-2026)

Signals with no tender (false alarms): 2024-05-24 Region Halland; 2024-05-24 Region Halland; 2025-01-21 Region Halland.
Tenders with no signal (misses): [ted:759449-2025](https://ted.europa.eu/en/notice/-/detail/759449-2025) 2025-11-17.

## Earlier claim
- {"where": "signals/proof/nordic-device-plans.md Measured numbers; signals_summary.csv row nordic-device-plans (22%); AUDIT.md section 2", "n_signals": 55, "hit_rate": 0.22, "median_lead_days": 292.5, "baseline": null, "verdict": "PROVEN", "text": "2024/25 plan: 12 of 55 section-10 rows (22%) reached TED; lead medians 292.5 days (2024/25, n=14), 248 (2025/26, n=9), 116 (2026/27, n=8, still running); many rows are below the EU threshold and go to Swedish portals only"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PARTIAL: Estonia: a procedure ends with no winner in any lot

**Idea.** The buyer still needs the thing: after a result notice with no winner, the same buyer publishes a near-identical call, usually within weeks.
**Rule.** If an Estonian procedure ends with no winner in any lot, expect a new call from the same buyer with the same title words within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Estonian public procurement register (riigihanked.riik.ee) open data: monthly eForms XML of result notices; national below-threshold procedures included

**Verdict: PARTIAL.** fails: lead time (median 13.0 days (need 30))

| | |
|---|---|
| Signals | 2422 in the file, 2416 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 864 of 2416 (95% interval 34% to 38%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.3% (organisation level; after the signal: 36%; n=2416) |
| Baseline 2: matched organisations without the signal | 0.1% (119 control organisations) |
| Same organisations, same length of time just before the signal | 28% |
| Lift over random days | 5.64 (95% interval 4.79 to 6.63) |
| Lift over matched organisations | 508.53 (95% interval 113.05 to 2287.45) |
| Lead time (signal to tender) | median 13.0 days; middle half 4.0 to 38.0; 31% at least 30 days ahead (n=864) |
| Real tenders in scope | 32241; caught 1184 (3.7%); missed 31057 |
| Of those in Viran's dataset | 330 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 2416 | 25% (605) | 2.2% (719 of 32241) | 12.32 |
| balanced | 180 | 2416 | 36% (864) | 3.7% (1184 of 32241) | 5.64 |
| wide | 365 | 2416 | 39% (945) | 4.3% (1394 of 32241) | 3.47 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2416 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 34% to 38% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.64 (95% interval 4.79 to 6.63) over a baseline of 6.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 508.53 (95% interval 113.05 to 2287.45) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 13.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-05: before 36% (601 of 1691), after 36% (263 of 725)

## Leakage
- Signals with any linked tender: 965. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 291 (34%). Signals dated by an archive copy or an estimate: 2422. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-05-05: before 36% (601 of 1691), after 36% (263 of 725). Holds.

## Organisations
- 556 organisations in the signals, 550 found as buyers in the corpus (332 exact name, 0 by name inside name, 0 by key words, 218 by national id); 6 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-25: Tallinna Keskkonna- ja Kommunaalamet, Result notice: no winner in any lot (all-rej): Pirita Kose lasteaia (Kose tee 58) välisvalgustuse rekonstrueerimine. [source](https://riigihanked.riik.ee/rhr-web/#/procurement-ref/274162)  
  **Predicted** If an Estonian procedure ends with no winner in any lot, expect a new call from the same buyer with the same title words within 365 days. Window closes 2024-09-21.  
  **Happened** 2024-05-02, 38 days later: Tallinna Keskkonna- ja Kommunaalamet, Pirita Kose lasteaia (Kose tee 58) välisvalgustuse rekonstrueerimine. [eerhr:061409fb-6e0a-476e-824d-b357bef02865](https://riigihanked.riik.ee/rhr-web/#/procurement-ref/278578)
- **Saw** 2024-05-16: Sihtasutus Viljandi Haigla, Result notice: no winner in any lot (no-rece): Siemens kompuutertomograafi ja röntgenseadme kolimine. [source](https://riigihanked.riik.ee/rhr-web/#/procurement-ref/278119)  
  **Predicted** If an Estonian procedure ends with no winner in any lot, expect a new call from the same buyer with the same title words within 365 days. Window closes 2024-11-12.  
  **Happened** 2024-08-19, 95 days later: Sihtasutus Viljandi Haigla, Siemens kompuutertomograafi ja röntgenseadme kolimine. [eerhr:52ab85e6-15b4-4d18-8881-aa58a4488c15](https://riigihanked.riik.ee/rhr-web/#/procurement-ref/283349)
- **Saw** 2025-01-17: Tallinna Vangla, Result notice: no winner in any lot (chan-need): Venitatud võrgudetailide ostmine Tallinna Vanglale. [source](https://riigihanked.riik.ee/rhr-web/#/procurement-ref/287847)  
  **Predicted** If an Estonian procedure ends with no winner in any lot, expect a new call from the same buyer with the same title words within 365 days. Window closes 2025-07-16.  
  **Happened** 2025-01-21, 4 days later: Tallinna Vangla, Venitatud võrgudetailide ostmine Tallinna Vanglale. [eerhr:ec20c923-36e3-4493-bebb-3e9d2d1067e4](https://riigihanked.riik.ee/rhr-web/#/procurement-ref/289529)
- **Saw** 2025-07-11: Lääne-Harju Vallavalitsus, Result notice: no winner in any lot (all-rej): Lustipesa Lasteaia Kurepesa maja ruumide osaline renoveerimine. [source](https://riigihanked.riik.ee/rhr-web/#/procurement-ref/297024-0000)  
  **Predicted** If an Estonian procedure ends with no winner in any lot, expect a new call from the same buyer with the same title words within 365 days. Window closes 2026-01-07.  
  **Happened** 2025-07-24, 13 days later: Lääne-Harju Vallavalitsus, Lustipesa Lasteaia Kurepesa maja ruumide osaline renoveerimine. [eerhr:7c22c8a0-dad6-4df7-8786-b37b6438cfec](https://riigihanked.riik.ee/rhr-web/#/procurement-ref/298402-0000)
- **Saw** 2025-08-11: Aktsiaselts Ida-Tallinna Keskhaigla, Result notice: no winner in any lot (no-rece): Trabektediin. [source](https://riigihanked.riik.ee/rhr-web/#/procurement-ref/298898-0000)  
  **Predicted** If an Estonian procedure ends with no winner in any lot, expect a new call from the same buyer with the same title words within 365 days. Window closes 2026-02-07.  
  **Happened** 2025-08-12, 1 days later: Aktsiaselts Ida-Tallinna Keskhaigla, Trabektediin. [eerhr:3c479f81-64f1-4dbc-8273-8542f24d539c](https://riigihanked.riik.ee/rhr-web/#/procurement-ref/298986-0000)

Signals with no tender (false alarms): 2024-01-02 Enefit Green AS; 2024-07-24 Kohila Vallavalitsus; 2025-04-14 ARU Põllumajanduse Osaühing.
Tenders with no signal (misses): [ted:824658-2026](https://ted.europa.eu/en/notice/-/detail/824658-2026) 2026-11-27; [ted:824785-2026](https://ted.europa.eu/en/notice/-/detail/824785-2026) 2026-11-27; [ted:825044-2026](https://ted.europa.eu/en/notice/-/detail/825044-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2023-05-14 to 2026-11-27; plus lab/corpus_extra/w4cd-baltbg-ee-calls.jsonl (30131 tenders). Thresholds: lab/bench.py, top of file.

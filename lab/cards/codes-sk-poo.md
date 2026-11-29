# PARTIAL: Slovakia: recovery-plan project code in the Central Register of Contracts

**Idea.** When the funding contract of a recovery-plan project is published in the contracts register, the recipient will soon tender with the same project code.
**Rule.** If a Slovak recovery-plan funding contract with a project code is published in the Central Register of Contracts, expect a TED tender from the recipient quoting the same code within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Centrálny register zmlúv (crz.gov.sk)

**Verdict: PARTIAL.** fails: hit rate (4.7%, 95% interval 3.3% to 6.6% (lower end must reach 10%)); fails: holds after the cut date (cut 2024-09-27: before 5.3% (29 of 547), after 1.8% (2 of 110))

| | |
|---|---|
| Signals | 879 in the file, 657 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 4.7%: 31 of 657 (95% interval 3.3% to 6.6%) |
| Baseline 1: same organisations, random days away from the signal's own window | 82% (organisation level; after the signal: 90%; n=497) |
| Baseline 2: matched organisations without the signal | 91% (157 control organisations) |
| Same organisations, same length of time just before the signal | 86% |
| Lift over random days | 1.10 (95% interval 1.04 to 1.16) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 0.98 (95% interval 0.94 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1 of 108 codes ever seen in a notice |
| Lead time (signal to tender) | median 400.0 days; middle half 270.0 to 517.0; 100% at least 30 days ahead (n=31) |
| Real tenders in scope | 1499; caught 48 (3.2%); missed 1451 |
| Of those in Viran's dataset | 23 in scope, 1 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 878 | 2.5% (22) | 2.3% (35 of 1499) | 1.09 |
| balanced | 730 | 657 | 4.7% (31) | 3.2% (48 of 1499) | 1.10 |
| wide | 1095 | 37 | 2.7% (1) | 3.2% (48 of 1499) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 657 scoreable signals (need 30)
- FAIL **hit rate**: 4.7%, 95% interval 3.3% to 6.6% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 42 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.10 (95% interval 1.04 to 1.16) over a baseline of 82%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 400.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-09-27: before 5.3% (29 of 547), after 1.8% (2 of 110)

## Leakage
- Signals with any linked tender: 42. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 108; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 66.

## Out of time
- cut 2024-09-27: before 5.3% (29 of 547), after 1.8% (2 of 110). Does not hold.

## Organisations
- 265 organisations in the signals, 117 found as buyers in the corpus (75 exact name, 16 by name inside name, 26 by key words, 0 by national id); 148 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-07-25: Univerzita Pavla Jozefa Šafárika v Košiciach, ZMLUVA O POSKYTNUTÍ PROSTRIEDKOV MECHANIZMU NA PODPORU OBNOVY A ODOLNOSTI (call 09I03-03-V03) (09I03-03-V03-00034). [source](https://www.crz.gov.sk/zmluva/9547498/)  
  **Predicted** If a Slovak recovery-plan funding contract with a project code is published in the Central Register of Contracts, expect a TED tender from the recipient quoting the same code within 730 days. Window closes 2026-07-25.  
  **Happened** 2025-08-29, 400 days later: Univerzita Pavla Jozefa Šafárika v Košiciach, XANES-EXAFS Spektrometer a 400 MHz NMR Spektrometer. [ted:565035-2025](https://ted.europa.eu/en/notice/-/detail/565035-2025)
- **Saw** 2024-07-29: Slovenská technická univerzita v Bratislave, ZMLUVA O POSKYTNUTÍ PROSTRIEDKOV MECHANIZMU NA PODPORU OBNOVY A ODOLNOSTI (call 09I01-03-V04) (09I01-03-V04-00034). [source](https://www.crz.gov.sk/zmluva/9557343/)  
  **Predicted** If a Slovak recovery-plan funding contract with a project code is published in the Central Register of Contracts, expect a TED tender from the recipient quoting the same code within 730 days. Window closes 2026-07-29.  
  **Happened** 2025-12-12, 501 days later: Slovenská technická univerzita v Bratislave, Dodávka technológií pre projekty STEPHANIK a Matching granty. [ted:827424-2025](https://ted.europa.eu/en/notice/-/detail/827424-2025)
- **Saw** 2024-08-06: Univerzita Konštantína Filozofa v Nitre, ZMLUVA O POSKYTNUTÍ PROSTRIEDKOV MECHANIZMU NA PODPORU OBNOVY A ODOLNOSTI (call 09I03-03-V03) (09I03-03-V03-00085). [source](https://www.crz.gov.sk/zmluva/9589589/)  
  **Predicted** If a Slovak recovery-plan funding contract with a project code is published in the Central Register of Contracts, expect a TED tender from the recipient quoting the same code within 730 days. Window closes 2026-08-06.  
  **Happened** 2026-03-19, 590 days later: Univerzita Konštantína Filozofa v Nitre, NZ 1/2026 „Nákup výpočtovej techniky a príslušenstva pre UKF v Nitre“. [ted:189719-2026](https://ted.europa.eu/en/notice/-/detail/189719-2026)
- **Saw** 2024-08-26: Technická univerzita vo Zvolene, ZMLUVA O POSKYTNUTÍ PROSTRIEDKOV MECHANIZMU NA PODPORU OBNOVY A ODOLNOSTI (call 09I03-03-V06) (09I03-03-V06-00027). [source](https://www.crz.gov.sk/zmluva/9670154/)  
  **Predicted** If a Slovak recovery-plan funding contract with a project code is published in the Central Register of Contracts, expect a TED tender from the recipient quoting the same code within 730 days. Window closes 2026-08-26.  
  **Happened** 2025-05-20, 267 days later: Technická univerzita vo Zvolene, Nákup IKT pre projekty financované z                          európskych fondov. [ted:325023-2025](https://ted.europa.eu/en/notice/-/detail/325023-2025)
- **Saw** 2024-09-27: Technická univerzita vo Zvolene, ZMLUVA O POSKYTNUTÍ PROSTRIEDKOV MECHANIZMU NA PODPORU OBNOVY A ODOLNOSTI (call 09I03-03-V04) (09I03-03-V04-00340). [source](https://www.crz.gov.sk/zmluva/9822827/)  
  **Predicted** If a Slovak recovery-plan funding contract with a project code is published in the Central Register of Contracts, expect a TED tender from the recipient quoting the same code within 730 days. Window closes 2026-09-27.  
  **Happened** 2025-05-20, 235 days later: Technická univerzita vo Zvolene, Nákup IKT pre projekty financované z                          európskych fondov. [ted:325023-2025](https://ted.europa.eu/en/notice/-/detail/325023-2025)

Signals with no tender (false alarms): 2023-01-17 Biomedicínske centrum SAV, v. v. i. (09I03-03-V01-00068); 2024-08-19 PE-ES, n.o. (13I01-22-V02-00149); 2024-09-27 Ústav výskumu sociálnej komunikácie Slovenskej akadémie vied, v. v. i. (09I03-03-V04-00423).
Tenders with no signal (misses): [ted:821319-2026](https://ted.europa.eu/en/notice/-/detail/821319-2026) 2026-11-26; [ted:821377-2026](https://ted.europa.eu/en/notice/-/detail/821377-2026) 2026-11-26; [ted:822374-2026](https://ted.europa.eu/en/notice/-/detail/822374-2026) 2026-11-26.

## Earlier claim
- {"where": "signals/proof/w3-codes-wide.md, section Slovakia recovery-plan project codes", "n_signals": 876, "hit_rate": 0.048, "median_lead_days": 363, "baseline": null, "verdict": "WORKS", "text": "42 of 876 codes published by 2025-06-30 followed by a TED competition notice quoting the code"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

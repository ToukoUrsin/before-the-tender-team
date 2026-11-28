# PARTIAL: Finland: wellbeing-county investment plans naming a device (matched pairs only)

**Idea.** When a wellbeing county's adopted investment plan names a device line with a year, the county tenders that device around that year.
**Rule.** If an adopted county investment plan names a device line, expect a TED notice (contract notice or direct-award notice, CPV 33) from that county naming the device within 730 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** investment plans and board papers of Varha, Pirha and Pohde

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: enough signals (13 scoreable signals (need 30)); fails: hit rate (100%, 95% interval 77% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 1.38 (95% interval 0.89 to 2.15) over a baseline of 71%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.36 (95% interval 0.96 to 1.94) over a baseline of 72%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-11-11: before 100% (10 of 10), after 100% (3 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 16 in the file, 13 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 100%: 13 of 13 (95% interval 77% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 71% (organisation level; after the signal: 100%; n=9) |
| Baseline 2: matched organisations without the signal | 72% (9 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.38 (95% interval 0.89 to 2.15) |
| Lift over matched organisations | 1.36 (95% interval 0.96 to 1.94) |
| Lead time (signal to tender) | median 69.0 days; middle half 9.0 to 199.0; 69% at least 30 days ahead (n=13) |
| Real tenders in scope | 857; caught 60 (7.0%); missed 797 |
| Of those in Viran's dataset | 73 in scope, 13 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 14 | 93% (13) | 3.7% (32 of 857) | 1.86 |
| balanced | 730 | 13 | 100% (13) | 7.0% (60 of 857) | 1.38 |
| wide | 1095 | 4 | 100% (4) | 7.7% (66 of 857) | n/a |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 13 scoreable signals (need 30)
- FAIL **hit rate**: 100%, 95% interval 77% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 1.38 (95% interval 0.89 to 2.15) over a baseline of 71%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.36 (95% interval 0.96 to 1.94) over a baseline of 72%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 69.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-11-11: before 100% (10 of 10), after 100% (3 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 16. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-11: before 100% (10 of 10), after 100% (3 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 3 organisations in the signals, 3 found as buyers in the corpus (3 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-12-27: Varsinais-Suomen hyvinvointialue, MRI K141 (TKS) replacement, 2024 (TA2023: Ingenia 1.5T K141/TKS) | IP 2024-27. [source](https://www.varha.fi/sites/default/files/2022-12/Investointisuunnitelma%202024-2027.pdf)  
  **Predicted** If an adopted county investment plan names a device line, expect a TED notice (contract notice or direct-award notice, CPV 33) from that county naming the device within 730 days. Window closes 2024-12-26.  
  **Happened** 2023-03-06, 69 days later: Varsinais-Suomen hyvinvointialue, Magneettikuvauslaite. [ted:135562-2023](https://ted.europa.eu/en/notice/-/detail/135562-2023)
- **Saw** 2024-04-29: Pirkanmaan hyvinvointialue, Magneetti 1,5T (TA209), 2025, EUR 2.0m | IP 2025-28, board 29.4.2024. [source](https://pirha.cloudnc.fi/download/noname/%7B70509f36-72b8-4f84-a047-f182dc3a7c17%7D/54331)  
  **Predicted** If an adopted county investment plan names a device line, expect a TED notice (contract notice or direct-award notice, CPV 33) from that county naming the device within 730 days. Window closes 2026-04-29.  
  **Happened** 2024-11-14, 199 days later: Pirkanmaan hyvinvointialue, Laserablaatiolaitteisto INV/9791/24. [ted:695354-2024](https://ted.europa.eu/en/notice/-/detail/695354-2024)
- **Saw** 2024-04-29: Pirkanmaan hyvinvointialue, CT-laitteiston sekä magneettikuvantamislaitteiston päivitys (TA203 radiotherapy), 2026, EUR 0.8m | IP 2025-28, board 29.4.2024. [source](https://pirha.cloudnc.fi/download/noname/%7B70509f36-72b8-4f84-a047-f182dc3a7c17%7D/54331)  
  **Predicted** If an adopted county investment plan names a device line, expect a TED notice (contract notice or direct-award notice, CPV 33) from that county naming the device within 730 days. Window closes 2026-04-29.  
  **Happened** 2024-11-14, 199 days later: Pirkanmaan hyvinvointialue, Laserablaatiolaitteisto INV/9791/24. [ted:695354-2024](https://ted.europa.eu/en/notice/-/detail/695354-2024)
- **Saw** 2024-11-26: Varsinais-Suomen hyvinvointialue, 250353 PET/MR-kamera päivitystä, 2026, EUR 1.0m | IP 2025-28 in board proposal 19.11.2024. [source](https://varha-julkaisu.triplancloud.fi/ktwebscr/fileshow?doctype=3&docid=478661&version=3)  
  **Predicted** If an adopted county investment plan names a device line, expect a TED notice (contract notice or direct-award notice, CPV 33) from that county naming the device within 730 days. Window closes 2026-11-26.  
  **Happened** 2024-12-05, 9 days later: Varsinais-Suomen hyvinvointialue, KTE95/24 EnCor Enspire vakuumibiopsialaite ja sen kulutustarvikkeet. [ted:742114-2024](https://ted.europa.eu/en/notice/-/detail/742114-2024)
- **Saw** 2024-11-26: Varsinais-Suomen hyvinvointialue, 250093 MRI K940 Skyra fit 3T, 2025, EUR 2.2m (TA2023 names K940 = AD2) | IP 2025-28 in board proposal 19.11.2024. [source](https://varha-julkaisu.triplancloud.fi/ktwebscr/fileshow?doctype=3&docid=478661&version=3)  
  **Predicted** If an adopted county investment plan names a device line, expect a TED notice (contract notice or direct-award notice, CPV 33) from that county naming the device within 730 days. Window closes 2026-11-26.  
  **Happened** 2024-12-05, 9 days later: Varsinais-Suomen hyvinvointialue, KTE95/24 EnCor Enspire vakuumibiopsialaite ja sen kulutustarvikkeet. [ted:742114-2024](https://ted.europa.eu/en/notice/-/detail/742114-2024)
Tenders with no signal (misses): [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:824976-2026](https://ted.europa.eu/en/notice/-/detail/824976-2026) 2026-11-27; [ted:819373-2026](https://ted.europa.eu/en/notice/-/detail/819373-2026) 2026-11-25.

## Earlier claim
- {"where": "signals/proof/fi-device-investments.md; signals_summary.csv row fi-device-investments", "n_signals": 16, "hit_rate": null, "median_lead_days": 400, "baseline": null, "verdict": "PROVEN (3 counties)", "text": "16 dated plan-line to tender pairs, median lead 400 days (range 30 to 660); \"about half of itemised lines turn into a TED notice\" was an impression, not a count over a full list"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

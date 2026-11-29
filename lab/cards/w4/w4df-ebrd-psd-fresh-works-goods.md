# PROVEN: EBRD: project summary document of a project with no notice yet -> first works or goods tender on ECEPP with the same project number

**Idea.** When the EBRD publishes the summary of a public-sector project that has not started buying, the client will tender the works or goods on the EBRD client portal and quote the project number.
**Rule.** If the EBRD discloses a project summary document for a state-sector project and no ECEPP notice quotes that project number yet, expect the first works or goods tender notice quoting it on ECEPP within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** EBRD project summary documents (PSD), full export projectsData.csv

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 431 in the file, 330 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 84 of 330 (95% interval 21% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | 26% (organisation level; after the signal: 58%; n=303) |
| Baseline 2: matched organisations without the signal | 45% (466 control organisations) |
| Same organisations, same length of time just before the signal | 23% |
| Lift over random days | 2.23 (95% interval 1.81 to 2.75) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.31 (95% interval 1.12 to 1.53) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 215 codes ever seen in a notice |
| Lead time (signal to tender) | median 367.5 days; middle half 189.0 to 570.0; 96% at least 30 days ahead (n=84) |
| Real tenders in scope | 4069; caught 164 (4.0%); missed 3905 |
| Of those in Viran's dataset | 19 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 385 | 13% (50) | 1.9% (78 of 4069) | 2.16 |
| balanced | 730 | 330 | 25% (84) | 4.0% (164 of 4069) | 2.23 |
| wide | 1095 | 272 | 37% (101) | 6.3% (256 of 4069) | 2.27 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 330 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 21% to 30% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 157 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.23 (95% interval 1.81 to 2.75) over a baseline of 26%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 367.5 days (need 30)
- PASS **holds after the cut date**: cut 2022-11-24: before 28% (64 of 232), after 20% (20 of 98)

## Leakage
- Signals with any linked tender: 157. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 215; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 58.

## Out of time
- cut 2022-11-24: before 28% (64 of 232), after 20% (20 of 98). Holds.

## Organisations
- 375 organisations in the signals, 327 found as buyers in the corpus (194 exact name, 4 by name inside name, 129 by key words, 0 by national id); 48 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2019-07-23: Tbilservice Group Ltd, GrCF - Tbilisi Solid Waste [Municipal Infrastructure; status Repaying; total cost ] (EBRD-47582-WG). [source](https://www.ebrd.com/home/work-with-us/projects/psd/47582.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project and no ECEPP notice quotes that project number yet, expect the first works or goods tender notice quoting it on ECEPP within 730 days. Window closes 2021-07-22.  
  **Happened** 2020-07-22, 365 days later: Tbilservice Group Ltd, Georgia: Operation and maintenance vehicles and machinery (slice and package). [ecepp:12342429](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=12342429)
- **Saw** 2020-06-30: Municipal Services, GrCF2 W2- Ankara Bus Project [Municipal Infrastructure; status Repaying; total cost EUR 62,700,000.00] (EBRD-51474-WG). [source](https://www.ebrd.com/home/work-with-us/projects/psd/51474.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project and no ECEPP notice quotes that project number yet, expect the first works or goods tender notice quoting it on ECEPP within 730 days. Window closes 2022-06-30.  
  **Happened** 2020-12-21, 174 days later: Municipal Services, Turkey: Procurement of buses and related services. [ecepp:12528250](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=12528250)
- **Saw** 2022-07-06: Province of Vojvodina, Vojvodina Public Buildings [Municipal Infrastructure; status Repaying; total cost EUR 14,000,000.00] (EBRD-52862-WG). [source](https://www.ebrd.com/home/work-with-us/projects/psd/52862.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project and no ECEPP notice quotes that project number yet, expect the first works or goods tender notice quoting it on ECEPP within 730 days. Window closes 2024-07-05.  
  **Happened** 2024-05-07, 671 days later: Province of Vojvodina, Serbia: Energy Efficiency Rehabilitation of public buildings (Phase 1). [ecepp:29827933](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=29827933)
- **Saw** 2022-07-12: City of Samarkand, GrCF2 W2 E2 - Samarkand E-Bus Project [Municipal Infrastructure; status Repaying; total cost USD 56,270,000.00] (EBRD-52947-WG). [source](https://www.ebrd.com/home/work-with-us/projects/psd/52947.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project and no ECEPP notice quotes that project number yet, expect the first works or goods tender notice quoting it on ECEPP within 730 days. Window closes 2024-07-11.  
  **Happened** 2022-09-30, 80 days later: City of Samarkand, Uzbekistan: Supply of e-buses. [ecepp:23265566](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=23265566)
- **Saw** 2024-05-13: CEDIS, Crnogorski Elektrodistributivni Sistem, CEDIS SCADA [Energy; status Signed; total cost EUR 35,000,000.00] (EBRD-53660-WG). [source](https://www.ebrd.com/home/work-with-us/projects/psd/53660.html)  
  **Predicted** If the EBRD discloses a project summary document for a state-sector project and no ECEPP notice quotes that project number yet, expect the first works or goods tender notice quoting it on ECEPP within 730 days. Window closes 2026-05-13.  
  **Happened** 2025-12-04, 570 days later: CEDIS, Crnogorski Elektrodistributivni Sistem, Montenegro: SCADA/ADMS (phase 1). [ecepp:36161953](https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=36161953)

Signals with no tender (false alarms): 2024-10-24 Ministry of Health of Mongolia (EBRD-55677-WG); 2022-11-21 EBRD client, project 52256 (EBRD-52256-WG); 2020-09-22 EBRD client, project 52188 (EBRD-52188-WG).
Tenders with no signal (misses): [ted:825748-2026](https://ted.europa.eu/en/notice/-/detail/825748-2026) 2026-11-27; [ted:826730-2026](https://ted.europa.eu/en/notice/-/detail/826730-2026) 2026-11-27; [ted:820792-2026](https://ted.europa.eu/en/notice/-/detail/820792-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-07-27 to 2026-11-27; plus lab/corpus_extra/w4df-ecepp.jsonl (4166 tenders). Thresholds: lab/bench.py, top of file.

# PARTIAL: Wisconsin: the Bureau of Aeronautics' tentative letting schedule -> its bid advertisement for the same airport project

**Idea.** A state that lets airport contracts itself publishes a dated list of the projects it intends to advertise, with quantities, weeks to months before each advertisement.
**Rule.** When the WisDOT Bureau of Aeronautics' tentative letting schedule lists an airport project whose advertisement is not yet due, expect the Bureau's bid advertisement for that project at that airport within 240 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** WisDOT Bureau of Aeronautics, Tentative letting schedule and major quantities (PDF; five revisions kept by the Internet Archive)

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: hit rate (71%, 95% interval 61% to 79% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: holds after the cut date (cut 2021-03-19: before 78% (61 of 78), after 38% (6 of 16))

| | |
|---|---|
| Signals | 100 in the file, 94 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 71%: 67 of 94 (95% interval 61% to 79%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.9% (organisation level; after the signal: 71%; n=94) |
| Baseline 2: matched organisations without the signal | 1.9% (38 control organisations) |
| Same organisations, same length of time just before the signal | 7.4% |
| Lift over random days | 9.68 (95% interval 4.68 to 19.99) |
| Lift over matched organisations | 29.35 (95% interval 8.13 to 105.88) |
| Lead time (signal to tender) | median 59.0 days; middle half 39.0 to 120.0; 87% at least 30 days ahead (n=67) |
| Real tenders in scope | 359; caught 69 (19%); missed 290 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the advertisement
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 94 | 53% (50) | 14% (51 of 359) | 13.32 |
| balanced | 240 | 94 | 71% (67) | 19% (69 of 359) | 9.68 |
| wide | 365 | 94 | 74% (70) | 22% (80 of 359) | 8.08 |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 94 scoreable signals (need 30)
- FAIL **hit rate**: 71%, 95% interval 61% to 79% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- PASS **beats the same organisations on random days**: lift 9.68 (95% interval 4.68 to 19.99) over a baseline of 6.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 29.35 (95% interval 8.13 to 105.88) over a baseline of 1.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 59.0 days (need 30)
- FAIL **holds after the cut date**: cut 2021-03-19: before 78% (61 of 78), after 38% (6 of 16)

## Leakage
- Signals with any linked tender: 76. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (6.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2021-03-19: before 78% (61 of 78), after 38% (6 of 16). Does not hold.

## Organisations
- 49 organisations in the signals, 47 found as buyers in the corpus (47 exact name, 0 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2016-02-02: WIAV-RHINELANDER: Rhinelander-Oneida County Airport (airport owner; contract let by the WisDOT Bureau of Aeronautics), Rhinelander: Rhinelander-Oneida Co-Remodel Snow Removal Equipment Building-AIP38 (anticipated bid date 2016-07-21) (WI20160202-38). [source](https://web.archive.org/web/20160501054849/https://wisconsindot.gov/Documents/doing-bus/aeronautics/airports/letsc-majorq.pdf)  
  **Predicted** When the WisDOT Bureau of Aeronautics' tentative letting schedule lists an airport project whose advertisement is not yet due, expect the Bureau's bid advertisement for that project at that airport within 240 days. Window closes 2016-09-29.  
  **Happened** 2016-05-30, 118 days later: WIAV-RHINELANDER: Rhinelander-Oneida County Airport (airport owner; contract let by the WisDOT Bureau of Aeronautics), AIP-38 Renovate snow removal equipment maintenance building. [wiboa:rhinelander:2016-06-23:37](https://web.archive.org/web/20160623124330/https://wisconsindot.gov/Pages/doing-bus/aeronautics/airports/bidads.aspx)
- **Saw** 2016-02-02: WIAV-OCONTO: Oconto-J. Douglas Bake Airport (airport owner; contract let by the WisDOT Bureau of Aeronautics), Oconto: Oconto - Rehab Rwy 11/29 - AIP13 (anticipated bid date 2016-08-18) (WI20160202-42). [source](https://web.archive.org/web/20160501054849/https://wisconsindot.gov/Documents/doing-bus/aeronautics/airports/letsc-majorq.pdf)  
  **Predicted** When the WisDOT Bureau of Aeronautics' tentative letting schedule lists an airport project whose advertisement is not yet due, expect the Bureau's bid advertisement for that project at that airport within 240 days. Window closes 2016-09-29.  
  **Happened** 2016-07-25, 174 days later: WIAV-OCONTO: Oconto-J. Douglas Bake Airport (airport owner; contract let by the WisDOT Bureau of Aeronautics), AIP-13 Contract 1 Rehabilitate runway 11/29 and taxiways A and B. [wiboa:oconto:2016-08-18:50](https://web.archive.org/web/20160730235620/https://wisconsindot.gov/Pages/doing-bus/aeronautics/airports/bidads.aspx)
- **Saw** 2019-04-25: WIAV-RHINELANDER: Rhinelander-Oneida County Airport (airport owner; contract let by the WisDOT Bureau of Aeronautics), Rhinelander - Oneida County: Terminal Building Rehabilitation (anticipated bid date 2019-06-20) (WI20190425-58). [source](https://web.archive.org/web/20190501034815/https://wisconsindot.gov/Documents/doing-bus/aeronautics/airports/letsc-majorq.pdf)  
  **Predicted** When the WisDOT Bureau of Aeronautics' tentative letting schedule lists an airport project whose advertisement is not yet due, expect the Bureau's bid advertisement for that project at that airport within 240 days. Window closes 2019-12-21.  
  **Happened** 2019-06-03, 39 days later: WIAV-RHINELANDER: Rhinelander-Oneida County Airport (airport owner; contract let by the WisDOT Bureau of Aeronautics), RHI1004C1 Terminal Building Modifications (5,500 SF) and Deicing Facility Rehabilitation including: demolition, architectural, mechanical, plumbing, electrical, security, and deicing structure fabric replacement. [wiboa:rhinelander:2019-06-27:177](https://web.archive.org/web/20190730203034/https://wisconsindot.gov/Pages/doing-bus/aeronautics/airports/arpt-applow.aspx)
- **Saw** 2019-04-25: WIAV-RHINELANDER: Rhinelander-Oneida County Airport (airport owner; contract let by the WisDOT Bureau of Aeronautics), Rhinelander - Oneida County: Power Vacuum/Sweeper Vehicle (anticipated bid date 2019-06-20) (WI20190425-59). [source](https://web.archive.org/web/20190501034815/https://wisconsindot.gov/Documents/doing-bus/aeronautics/airports/letsc-majorq.pdf)  
  **Predicted** When the WisDOT Bureau of Aeronautics' tentative letting schedule lists an airport project whose advertisement is not yet due, expect the Bureau's bid advertisement for that project at that airport within 240 days. Window closes 2019-12-21.  
  **Happened** 2019-05-09, 14 days later: WIAV-RHINELANDER: Rhinelander-Oneida County Airport (airport owner; contract let by the WisDOT Bureau of Aeronautics), RHI1004C2 Acquire FOD sweeper vehicle (advertisement date estimated from the award date). [wiboa:rhinelander:2019-07-08:169](https://web.archive.org/web/20190730203036/https://wisconsindot.gov/Pages/doing-bus/aeronautics/airports/bidtabs.aspx)
- **Saw** 2021-03-19: WIAV-DANE: Dane County Regional Airport (airport owner; contract let by the WisDOT Bureau of Aeronautics), Dane County: Rehab Rwy 18/36 Shoulders (anticipated bid date 2021-06-10) (WI20210319-84). [source](https://web.archive.org/web/20210502073402/https://wisconsindot.gov/Documents/doing-bus/aeronautics/airports/letsc-majorq.pdf)  
  **Predicted** When the WisDOT Bureau of Aeronautics' tentative letting schedule lists an airport project whose advertisement is not yet due, expect the Bureau's bid advertisement for that project at that airport within 240 days. Window closes 2021-11-14.  
  **Happened** 2021-05-17, 59 days later: WIAV-DANE: Dane County Regional Airport (airport owner; contract let by the WisDOT Bureau of Aeronautics), MSN1013 - Rehabilitate runway 18/36 shoulders. [wiboa:dane:2021-06-10:264](https://web.archive.org/web/20210731104831/https://wisconsindot.gov/Pages/doing-bus/aeronautics/airports/arpt-applow.aspx)

Signals with no tender (false alarms): 2016-02-02 WIAV-RUSK: Rusk County Airport (airport owner; contract let by the WisDOT Bureau of Aeronautics) (WI20160202-1); 2016-02-02 WIAV-WISRAPIDS: Alexander Field-South Wood County Airport (airport owner; contract let by the WisDOT Bureau of Aeronautics) (WI20160202-32); 2024-01-26 WIAV-EPHRAIM: Ephraim-Gibraltar Airport (airport owner; contract let by the WisDOT Bureau of Aeronautics) (WI20240126-91).
Tenders with no signal (misses): [wiboa:dane:2026-02-26:498](https://web.archive.org/web/20260211114523/https://wisconsindot.gov/Pages/doing-bus/aeronautics/airports/bidads.aspx) 2026-02-02; [wiboa:dane:2026-02-26:499](https://web.archive.org/web/20260211114523/https://wisconsindot.gov/Pages/doing-bus/aeronautics/airports/bidads.aspx) 2026-02-02; [wiboa:dane:2026-02-26:500](https://web.archive.org/web/20260211114523/https://wisconsindot.gov/Pages/doing-bus/aeronautics/airports/bidads.aspx) 2026-02-02.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-05-15 to 2026-02-02; plus lab/corpus_extra/w4us-wi-boa-lettings.jsonl (509 tenders). Thresholds: lab/bench.py, top of file.

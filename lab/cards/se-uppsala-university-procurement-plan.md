# PARTIAL: Uppsala University's published procurement plan

**Idea.** A buyer's own procurement plan lists what it will tender and in which half-year.
**Rule.** If Uppsala University's procurement plan lists an area, expect its competition notice naming that area within 365 days of the plan being seen.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Uppsala universitet, Upphandlingsplan (web page; Wayback Machine captures of 2025-10-14 and 2026-04-20 plus the live page on 2026-11-28)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 0.89 (95% interval 0.50 to 1.58) over a baseline of 36%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.91 (95% interval 0.51 to 1.63) over a baseline of 35%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2025-10-14: before 32% (14 of 44), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 61 in the file, 44 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 14 of 44 (95% interval 20% to 47%) |
| Baseline 1: same organisations, random days away from the signal's own window | 36% (organisation level; after the signal: 32%; n=44) |
| Baseline 2: matched organisations without the signal | 35% (5 control organisations) |
| Same organisations, same length of time just before the signal | 20% |
| Lift over random days | 0.89 (95% interval 0.50 to 1.58) |
| Lift over matched organisations | 0.91 (95% interval 0.51 to 1.63) |
| Lead time (signal to tender) | median 151.0 days; middle half 86.8 to 333.8; 93% at least 30 days ahead (n=14) |
| Real tenders in scope | 33; caught 22 (67%); missed 11 |
| Of those in Viran's dataset | 6 in scope, 6 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 61 | 20% (12) | 36% (12 of 33) | 0.81 |
| balanced | 365 | 44 | 32% (14) | 67% (22 of 33) | 0.89 |
| wide | 540 | 0 | n/a (0) | 73% (24 of 33) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 44 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 20% to 47% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.89 (95% interval 0.50 to 1.58) over a baseline of 36%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.91 (95% interval 0.51 to 1.63) over a baseline of 35%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 151.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-10-14: before 32% (14 of 44), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 17. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 61. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-10-14: before 32% (14 of 44), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-10-14: Uppsala universitet, Procurement plan row: Restauratör – Rudbecklaboratoriet; planned start of procurement Våren 2026; planned contract start 270110. [source](https://www.uu.se/medarbetare/stod-och-verktyg/inkop-och-upphandling)  
  **Predicted** If Uppsala University's procurement plan lists an area, expect its competition notice naming that area within 365 days of the plan being seen. Window closes 2026-10-14.  
  **Happened** 2026-02-25, 134 days later: Uppsala universitet, Restauratör till Carolina Rediviva. [ted:131968-2026](https://ted.europa.eu/en/notice/-/detail/131968-2026)
- **Saw** 2025-10-14: Uppsala universitet, Procurement plan row: Programvara MatLab; planned start of procurement Våren 2026; planned contract start 261101. [source](https://www.uu.se/medarbetare/stod-och-verktyg/inkop-och-upphandling)  
  **Predicted** If Uppsala University's procurement plan lists an area, expect its competition notice naming that area within 365 days of the plan being seen. Window closes 2026-10-14.  
  **Happened** 2025-12-24, 71 days later: Uppsala universitet, Utbildningshandledning på psykolog- och psykoterapeutprogrammet och komplettanter. [ted:861448-2025](https://ted.europa.eu/en/notice/-/detail/861448-2025)
- **Saw** 2025-10-14: Uppsala universitet, Procurement plan row: Fotografitjänster; planned start of procurement Våren 2026; planned contract start 261201. [source](https://www.uu.se/medarbetare/stod-och-verktyg/inkop-och-upphandling)  
  **Predicted** If Uppsala University's procurement plan lists an area, expect its competition notice naming that area within 365 days of the plan being seen. Window closes 2026-10-14.  
  **Happened** 2026-08-31, 321 days later: Uppsala universitet, Fotograftjänster. [ted:596937-2026](https://ted.europa.eu/en/notice/-/detail/596937-2026)
- **Saw** 2025-10-14: Uppsala universitet, Procurement plan row: Rekryteringsstödstjänster för chefer; planned start of procurement Hösten 2026; planned contract start 270215. [source](https://www.uu.se/medarbetare/stod-och-verktyg/inkop-och-upphandling)  
  **Predicted** If Uppsala University's procurement plan lists an area, expect its competition notice naming that area within 365 days of the plan being seen. Window closes 2026-10-14.  
  **Happened** 2025-11-19, 36 days later: Uppsala universitet, Rekryteringssystem. [ted:765751-2025](https://ted.europa.eu/en/notice/-/detail/765751-2025)
- **Saw** 2025-10-14: Uppsala universitet, Procurement plan row: Bussresor; planned start of procurement Våren 2026; planned contract start 261101. [source](https://www.uu.se/medarbetare/stod-och-verktyg/inkop-och-upphandling)  
  **Predicted** If Uppsala University's procurement plan lists an area, expect its competition notice naming that area within 365 days of the plan being seen. Window closes 2026-10-14.  
  **Happened** 2026-09-28, 349 days later: Uppsala universitet, Bussresor med förare. [ted:665614-2026](https://ted.europa.eu/en/notice/-/detail/665614-2026)

Signals with no tender (false alarms): 2025-10-14 Uppsala universitet; 2025-10-14 Uppsala universitet; 2025-10-14 Uppsala universitet.
Tenders with no signal (misses): [ted:772177-2026](https://ted.europa.eu/en/notice/-/detail/772177-2026) 2026-11-06; [ted:763694-2026](https://ted.europa.eu/en/notice/-/detail/763694-2026) 2026-11-03; [ted:738137-2026](https://ted.europa.eu/en/notice/-/detail/738137-2026) 2026-10-26.

## Earlier claim
- {"where": "signals/proof/portal-lag-exhaust.md; uppsala_pairs.json", "n_signals": 45, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": "PARTIAL", "text": "6 dated pairs at Uppsala (134 to 358 days after the first capture, exact row-to-title links); calendars in general 'PROVEN with 69 dated pairs at three buyers'; no rate over all rows was given"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

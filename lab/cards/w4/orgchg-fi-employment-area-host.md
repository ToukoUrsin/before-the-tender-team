# PARTIAL: Finland: employment services move from the state to 45 municipal employment areas -> the host municipality's call

**Idea.** When a law hands a state service to municipalities on a fixed day, the state stops tendering it and the new owners start: watch the host municipality of each new service area.
**Rule.** If a law moves a service from the state to municipal service areas on a fixed date (employment services, 1 Jan 2025), expect the host municipality's call for those services between 6 months before and 12 months after that date.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Ministry of Economic Affairs and Employment, list of employment areas (act 380/2023 published 27 March 2023; areas decided by 22 Feb 2024)

**Verdict: PARTIAL.** fails: beats matched organisations without the signal (lift 1.06 (95% interval 0.78 to 1.46) over a baseline of 62%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-03-12: before 66% (29 of 44), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 45 in the file, 44 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 66%: 29 of 44 (95% interval 51% to 78%) |
| Baseline 1: same organisations, random days away from the signal's own window | 16% (organisation level; after the signal: 66%; n=44) |
| Baseline 2: matched organisations without the signal | 62% (23 control organisations) |
| Same organisations, same length of time just before the signal | 16% |
| Lift over random days | 3.88 (95% interval 1.96 to 7.68) |
| Lift over matched organisations | 1.06 (95% interval 0.78 to 1.46) |
| Lead time (signal to tender) | median 246.0 days; middle half 155.0 to 316.0; 100% at least 30 days ahead (n=29) |
| Real tenders in scope | 131; caught 79 (60%); missed 52 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the takeover date we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 44 | 61% (27) | 43% (56 of 131) | 3.14 |
| balanced | 365 | 44 | 66% (29) | 60% (79 of 131) | 3.88 |
| wide | 695 | 44 | 70% (31) | 98% (129 of 131) | 3.53 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 44 scoreable signals (need 30)
- PASS **hit rate**: 66%, 95% interval 51% to 78% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.88 (95% interval 1.96 to 7.68) over a baseline of 16%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.06 (95% interval 0.78 to 1.46) over a baseline of 62%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 246.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-03-12: before 66% (29 of 44), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 31. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 45. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-12: before 66% (29 of 44), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 45 organisations in the signals, 44 found as buyers in the corpus (44 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-12: Seinäjoen kaupunki, Host of employment area TyöLakeus (3 municipalities): employment services move from the state to this area on 1 Jan 2025. [source](https://web.archive.org/web/20240312123451/https://tem.fi/en/employment-areas)  
  **Predicted** If a law moves a service from the state to municipal service areas on a fixed date (employment services, 1 Jan 2025), expect the host municipality's call for those services between 6 months before and 12 months after that date. Window closes 2026-01-01.  
  **Happened** 2024-11-13, 246 days later: Seinäjoen kaupunki, Aikuisten maahanmuuttajien kotoutumiskoulutus TyöLakeuden työllisyysalueella vuosina 2025-2026. [ted:691649-2024](https://ted.europa.eu/en/notice/-/detail/691649-2024)
- **Saw** 2024-03-12: Vantaan kaupunki, Host of employment area Vantaa (1 municipalities): employment services move from the state to this area on 1 Jan 2025. [source](https://web.archive.org/web/20240312123451/https://tem.fi/en/employment-areas)  
  **Predicted** If a law moves a service from the state to municipal service areas on a fixed date (employment services, 1 Jan 2025), expect the host municipality's call for those services between 6 months before and 12 months after that date. Window closes 2026-01-01.  
  **Happened** 2024-08-14, 155 days later: Vantaan kaupunki, Tikkurilan osaamiskampus, kilpailutus 2. [ted:489206-2024](https://ted.europa.eu/en/notice/-/detail/489206-2024)
- **Saw** 2024-03-12: Rovaniemen kaupunki, Host of employment area Rovaseutu (2 municipalities): employment services move from the state to this area on 1 Jan 2025. [source](https://web.archive.org/web/20240312123451/https://tem.fi/en/employment-areas)  
  **Predicted** If a law moves a service from the state to municipal service areas on a fixed date (employment services, 1 Jan 2025), expect the host municipality's call for those services between 6 months before and 12 months after that date. Window closes 2026-01-01.  
  **Happened** 2025-01-22, 316 days later: Rovaniemen kaupunki, Kotoutumiskoulutus Rovaniemi ja Ranua, alkumoduulit 1 ja 2. [ted:46207-2025](https://ted.europa.eu/en/notice/-/detail/46207-2025)
- **Saw** 2024-03-12: Kirkkonummen kunta, Host of employment area Kirkkonummi-Vihti-Siuntio (3 municipalities): employment services move from the state to this area on 1 Jan 2025. [source](https://web.archive.org/web/20240312123451/https://tem.fi/en/employment-areas)  
  **Predicted** If a law moves a service from the state to municipal service areas on a fixed date (employment services, 1 Jan 2025), expect the host municipality's call for those services between 6 months before and 12 months after that date. Window closes 2026-01-01.  
  **Happened** 2024-07-05, 115 days later: Kirkkonummen kunta, Kotoutumiskoulutuksen hankinta/ Kirkkonummen kunnan, Lohjan kaupungin sekä Raaseporin kaupungin hallinnoimat työllisyysalueet. [ted:401666-2024](https://ted.europa.eu/en/notice/-/detail/401666-2024)
- **Saw** 2024-03-12: Kouvolan kaupunki, Host of employment area Kouvola (1 municipalities): employment services move from the state to this area on 1 Jan 2025. [source](https://web.archive.org/web/20240312123451/https://tem.fi/en/employment-areas)  
  **Predicted** If a law moves a service from the state to municipal service areas on a fixed date (employment services, 1 Jan 2025), expect the host municipality's call for those services between 6 months before and 12 months after that date. Window closes 2026-01-01.  
  **Happened** 2025-06-05, 450 days later: Kouvolan kaupunki, Maahanmuuttajien kotoutumiskoulutus Kouvola 2025 - 2027. [ted:362434-2025](https://ted.europa.eu/en/notice/-/detail/362434-2025)

Signals with no tender (false alarms): 2024-03-12 Kotkan kaupunki; 2024-03-12 Kokkolan kaupunki; 2024-03-12 Sodankylän kunta.
Tenders with no signal (misses): [ted:791206-2026](https://ted.europa.eu/en/notice/-/detail/791206-2026) 2026-11-13; [ted:780919-2026](https://ted.europa.eu/en/notice/-/detail/780919-2026) 2026-11-10; [ted:757648-2026](https://ted.europa.eu/en/notice/-/detail/757648-2026) 2026-11-02.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

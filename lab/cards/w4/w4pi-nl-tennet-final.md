# PARTIAL: NL: Staatscourant notice of the ministry for a TenneT grid project, step "final"

**Idea.** When the ministry announces in the Staatscourant that the final decisions for a named high-voltage link, substation or offshore grid connection are made available (appeal period starts), a works call for tenders from the grid operator that names the project follows.
**Rule.** If the ministry announces in the Staatscourant that the final decisions for a named high-voltage link, substation or offshore grid connection are made available (appeal period starts), expect a works call for tenders (CPV starting 45) from TenneT that names the project within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Staatscourant (officielebekendmakingen.nl), open SRU interface, no key

**Verdict: PARTIAL.** fails: enough signals (19 scoreable signals (need 30)); fails: hit rate (11%, 95% interval 2.9% to 31% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.67 (95% interval 0.25 to 11.25) over a baseline of 6.2%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 5.00 (95% interval 0.26 to 97.70) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-03-16: before 7.7% (1 of 13), after 17% (1 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 22 in the file, 19 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 2 of 19 (95% interval 2.9% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.2% (organisation level; after the signal: 12%; n=16) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 12% |
| Lift over random days | 1.67 (95% interval 0.25 to 11.25) |
| Lift over matched organisations | 5.00 (95% interval 0.26 to 97.70) |
| Lead time (signal to tender) | median 279.5 days; middle half 164.8 to 394.2; 100% at least 30 days ahead (n=2) |
| Real tenders in scope | 45; caught 2 (4.4%); missed 43 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 21 | 4.8% (1) | 2.2% (1 of 45) | 1.52 |
| balanced | 730 | 19 | 11% (2) | 4.4% (2 of 45) | 1.67 |
| wide | 1095 | 16 | 6.2% (1) | 4.4% (2 of 45) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 19 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 2.9% to 31% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.67 (95% interval 0.25 to 11.25) over a baseline of 6.2%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 5.00 (95% interval 0.26 to 97.70) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 279.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-03-16: before 7.7% (1 of 13), after 17% (1 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 2. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-03-16: before 7.7% (1 of 13), after 17% (1 of 6); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-09: TenneT TSO B.V., final: Net op zee IJmuiden Ver Alpha - Kennisgeving terinzagelegging besluiten Net op zee IJmuiden Ver Alpha, Ministerie van Economische Zaken en Klimaat (STCRT-2022-15343). [source](https://zoek.officielebekendmakingen.nl/stcrt-2022-15343.html)  
  **Predicted** If the ministry announces in the Staatscourant that the final decisions for a named high-voltage link, substation or offshore grid connection are made available (appeal period starts), expect a works call for tenders (CPV starting 45) from TenneT that names the project within 730 days. Window closes 2024-06-08.  
  **Happened** 2022-07-29, 50 days later: TenneT TSO B.V., Ophogen en voorbelasten bouwterrein landstation - IJVER - Alpha[Locatie Borsele]. [ted:415964-2022](https://ted.europa.eu/en/notice/-/detail/415964-2022)
- **Saw** 2024-05-02: TenneT TSO B.V., final: Net op zee Nederwiek 2 - Net op zee Nederwiek 2, Ministerie van Economische Zaken en Klimaat (STCRT-2024-14413). [source](https://zoek.officielebekendmakingen.nl/stcrt-2024-14413.html)  
  **Predicted** If the ministry announces in the Staatscourant that the final decisions for a named high-voltage link, substation or offshore grid connection are made available (appeal period starts), expect a works call for tenders (CPV starting 45) from TenneT that names the project within 730 days. Window closes 2026-05-02.  
  **Happened** 2025-09-23, 509 days later: TenneT TSO B.V., Bouwrijp maken bouwterrein landstation Nederwiek 2. [ted:621072-2025](https://ted.europa.eu/en/notice/-/detail/621072-2025)

Signals with no tender (false alarms): 2021-02-04 TenneT TSO B.V. (STCRT-2021-5146); 2022-02-10 TenneT TSO B.V. (STCRT-2022-4170); 2023-03-16 TenneT TSO B.V. (STCRT-2023-8269).
Tenders with no signal (misses): [ted:809741-2026](https://ted.europa.eu/en/notice/-/detail/809741-2026) 2026-11-20; [ted:619098-2026](https://ted.europa.eu/en/notice/-/detail/619098-2026) 2026-09-08; [ted:589512-2026](https://ted.europa.eu/en/notice/-/detail/589512-2026) 2026-08-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

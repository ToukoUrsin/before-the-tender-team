# DEAD: Finland: a new county takes over on a fixed date -> IT, construction and transport calls in quarters +4 to +7

**Idea.** A merger gives no wave at the start. IT calls peak, and construction and transport calls return, 4 to 7 quarters after the takeover date.
**Rule.** If a law moves services to a new body on a fixed date (1 Jan 2023), expect that body to be quiet in IT, construction and transport in its first year and to call in the given CPV division 12 to 24 months after the takeover date.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Finlex statute book: act 616/2021 (implementation act of the health, social and rescue reform), sections 5 and 7

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.12, interval 0.97 to 1.28, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 72% of random days are followed by one inside the window, so the best possible lift is 1.39 and the measured one is 1.12

| | |
|---|---|
| Signals | 126 in the file, 126 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 80%: 101 of 126 (95% interval 72% to 86%) |
| Baseline 1: same organisations, random days away from the signal's own window | 72% (organisation level; after the signal: 80%; n=126) |
| Baseline 2: matched organisations without the signal | 22% (6 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | 1.12 (95% interval 0.97 to 1.28) |
| Lift over matched organisations | 3.54 (95% interval 2.53 to 4.94) |
| Lead time (signal to tender) | median 985.0 days; middle half 951.0 to 1056.0; 100% at least 30 days ahead (n=101) |
| Real tenders in scope | 6588; caught 345 (5.2%); missed 6243 |
| Of those in Viran's dataset | 280 in scope, 3 caught |

## What to tune: how long after the takeover date we wait (the window starts 12 months after it)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 550 | 126 | 65% (82) | 2.9% (189 of 6588) | 1.07 |
| balanced | 730 | 126 | 80% (101) | 5.2% (345 of 6588) | 1.12 |
| wide | 1095 | 126 | 94% (119) | 12% (784 of 6588) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 126 scoreable signals (need 30)
- PASS **hit rate**: 80%, 95% interval 72% to 86% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.12 (95% interval 0.97 to 1.28) over a baseline of 72%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.54 (95% interval 2.53 to 4.94) over a baseline of 22%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 985.0 days (need 30)
- FAIL **holds after the cut date**: cut 2021-06-30: before 80% (101 of 126), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 121. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2021-06-30: before 80% (101 of 126), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 21 organisations in the signals, 21 found as buyers in the corpus (11 exact name, 0 by name inside name, 0 by key words, 10 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-30: Itä-Uudenmaan hyvinvointialue, Takes over health, social and rescue services from municipalities and joint authorities on 1 Jan 2023: expect the calls to come back 4 to 7 quarters after the start in CPV division 71 (architecture and engineering). [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2021/616)  
  **Predicted** If a law moves services to a new body on a fixed date (1 Jan 2023), expect that body to be quiet in IT, construction and transport in its first year and to call in the given CPV division 12 to 24 months after the takeover date. Window closes 2024-12-31.  
  **Happened** 2024-03-11, 985 days later: Vantaan kaupunki, Vantaan Ratikan allianssihanke, suunnittelija. [ted:146020-2024](https://ted.europa.eu/en/notice/-/detail/146020-2024)
- **Saw** 2021-06-30: Vantaan ja Keravan hyvinvointialue, Takes over health, social and rescue services from municipalities and joint authorities on 1 Jan 2023: expect the calls to come back 4 to 7 quarters after the start in CPV division 34 (vehicles). [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2021/616)  
  **Predicted** If a law moves services to a new body on a fixed date (1 Jan 2023), expect that body to be quiet in IT, construction and transport in its first year and to call in the given CPV division 12 to 24 months after the takeover date. Window closes 2024-12-31.  
  **Happened** 2024-02-06, 951 days later: Vantaan kaupunki, Kahden kunnossapitokuorma-auton hankinta Vantaan kaupungille. [ted:78436-2024](https://ted.europa.eu/en/notice/-/detail/78436-2024)
- **Saw** 2021-06-30: Kanta-Hämeen hyvinvointialue, Takes over health, social and rescue services from municipalities and joint authorities on 1 Jan 2023: expect the calls to come back 4 to 7 quarters after the start in CPV division 71 (architecture and engineering). [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2021/616)  
  **Predicted** If a law moves services to a new body on a fixed date (1 Jan 2023), expect that body to be quiet in IT, construction and transport in its first year and to call in the given CPV division 12 to 24 months after the takeover date. Window closes 2024-12-31.  
  **Happened** 2024-05-21, 1056 days later: Kanta-Hämeen hyvinvointialue, Rakentamiseen liittyvien asiantuntijoiden ja konsulttien hankinta. [ted:295986-2024](https://ted.europa.eu/en/notice/-/detail/295986-2024)
- **Saw** 2021-06-30: Lapin hyvinvointialue, Takes over health, social and rescue services from municipalities and joint authorities on 1 Jan 2023: expect the calls to come back 4 to 7 quarters after the start in CPV division 34 (vehicles). [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2021/616)  
  **Predicted** If a law moves services to a new body on a fixed date (1 Jan 2023), expect that body to be quiet in IT, construction and transport in its first year and to call in the given CPV division 12 to 24 months after the takeover date. Window closes 2024-12-31.  
  **Happened** 2024-01-24, 938 days later: Lapin hyvinvointialue, Kevyet ajoneuvot DPS 2024-2027. [ted:48801-2024](https://ted.europa.eu/en/notice/-/detail/48801-2024)
- **Saw** 2021-06-30: Pohjois-Karjalan hyvinvointialue, Takes over health, social and rescue services from municipalities and joint authorities on 1 Jan 2023: expect the calls to come back 4 to 7 quarters after the start in CPV division 71 (architecture and engineering). [source](https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2021/616)  
  **Predicted** If a law moves services to a new body on a fixed date (1 Jan 2023), expect that body to be quiet in IT, construction and transport in its first year and to call in the given CPV division 12 to 24 months after the takeover date. Window closes 2024-12-31.  
  **Happened** 2024-09-30, 1188 days later: Pohjois-Karjalan hyvinvointialue, Puitesopimusjärjestely 1.12.2024 - 30.11.2027, Arkkitehtisuunnittelu. [ted:584166-2024](https://ted.europa.eu/en/notice/-/detail/584166-2024)

Signals with no tender (false alarms): 2021-06-30 Kanta-Hämeen hyvinvointialue; 2021-06-30 Pohjanmaan hyvinvointialue; 2021-06-30 Kainuun hyvinvointialue.
Tenders with no signal (misses): [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27; [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:825213-2026](https://ted.europa.eu/en/notice/-/detail/825213-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

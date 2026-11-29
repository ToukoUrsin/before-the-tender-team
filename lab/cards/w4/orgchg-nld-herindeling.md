# PARTIAL: Netherlands: a merger law founds a new municipality -> calls in the new name

**Idea.** When municipalities merge, the new municipality needs one accountant, one insurance, one HR system, one waste and green contract: these calls appear in the new name around the merger date, some even before it.
**Rule.** If a law founding a new municipality by merger is published in the Staatsblad, expect a call for tenders in the new municipality's own name within 365 days of the merger date.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Staatsblad (officielebekendmakingen.nl), SRU search on titles with samenvoeging / herindeling / splitsing

**Verdict: PARTIAL.** fails: enough signals (4 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.00 (95% interval 0.66 to 1.51) over a baseline of 100%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.00 (95% interval 0.66 to 1.51) over a baseline of 100%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2021-07-22: before 100% (3 of 3), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 5 in the file, 4 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 100%: 4 of 4 (95% interval 51% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=4) |
| Baseline 2: matched organisations without the signal | 100% (22 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 1.00 (95% interval 0.66 to 1.51) |
| Lift over matched organisations | 1.00 (95% interval 0.66 to 1.51) |
| Lead time (signal to tender) | median 185.0 days; middle half 144.2 to 206.8; 100% at least 30 days ahead (n=4) |
| Real tenders in scope | 449; caught 43 (9.6%); missed 406 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the merger date we wait for the first call in the new name
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 182 | 4 | 100% (4) | 3.6% (16 of 449) | 1.02 |
| balanced | 365 | 4 | 100% (4) | 9.6% (43 of 449) | 1.00 |
| wide | 730 | 4 | 100% (4) | 26% (119 of 449) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 4 scoreable signals (need 30)
- PASS **hit rate**: 100%, 95% interval 51% to 100% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.66 to 1.51) over a baseline of 100%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.00 (95% interval 0.66 to 1.51) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 185.0 days (need 30)
- FAIL **holds after the cut date**: cut 2021-07-22: before 100% (3 of 3), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 5. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2021-07-22: before 100% (3 of 3), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 5 organisations in the signals, 5 found as buyers in the corpus (5 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-22: Gemeente Dijk en Waard, Wet van 14 juli 2021 tot samenvoeging van de gemeenten Heerhugowaard en Langedijk: new municipality Dijk en Waard from 2022-01-01. [source](https://zoek.officielebekendmakingen.nl/stb-2021-372.html)  
  **Predicted** If a law founding a new municipality by merger is published in the Staatsblad, expect a call for tenders in the new municipality's own name within 365 days of the merger date. Window closes 2023-01-01.  
  **Happened** 2022-01-11, 173 days later: Gemeente Dijk en Waard, Onkruidbestrijding Openbaar Groen 2022-2025 Dijk en Waard. [ted:13933-2022](https://ted.europa.eu/en/notice/-/detail/13933-2022)
- **Saw** 2021-07-22: Gemeente Land van Cuijk, Wet van 14 juli 2021 tot samenvoeging van de gemeenten Boxmeer, Cuijk, Mill en Sint Hubert en Sint Anthonis: new municipality Land van Cuijk from 2022-01-01. [source](https://zoek.officielebekendmakingen.nl/stb-2021-375.html)  
  **Predicted** If a law founding a new municipality by merger is published in the Staatsblad, expect a call for tenders in the new municipality's own name within 365 days of the merger date. Window closes 2023-01-01.  
  **Happened** 2022-02-04, 197 days later: Gemeente Land van Cuijk, Leerlingenvervoer 2022-2023 e.v. voor gemeente Land van Cuijk. [ted:62700-2022](https://ted.europa.eu/en/notice/-/detail/62700-2022)
- **Saw** 2021-07-22: Gemeente Maashorst, Wet van 14 juli 2021 tot samenvoeging van de gemeenten Landerd en Uden: new municipality Maashorst from 2022-01-01. [source](https://zoek.officielebekendmakingen.nl/stb-2021-373.html)  
  **Predicted** If a law founding a new municipality by merger is published in the Staatsblad, expect a call for tenders in the new municipality's own name within 365 days of the merger date. Window closes 2023-01-01.  
  **Happened** 2022-03-15, 236 days later: Gemeente Maashorst, Accountancy gemeente Maashorst 2022-2027. [ted:135581-2022](https://ted.europa.eu/en/notice/-/detail/135581-2022)
- **Saw** 2022-07-18: Gemeente Voorne aan Zee, Wet van 14 juli 2022, houdende samenvoeging van de gemeenten Brielle, Hellevoetsluis en Westvoorne: new municipality Voorne aan Zee from 2023-01-01. [source](https://zoek.officielebekendmakingen.nl/stb-2022-307.html)  
  **Predicted** If a law founding a new municipality by merger is published in the Staatsblad, expect a call for tenders in the new municipality's own name within 365 days of the merger date. Window closes 2024-01-01.  
  **Happened** 2022-09-14, 58 days later: Gemeente Voorne aan Zee, Brandverzekering t.n.v. de Gemeente Voorne aan Zee. [ted:501570-2022](https://ted.europa.eu/en/notice/-/detail/501570-2022)
Tenders with no signal (misses): [ted:799694-2026](https://ted.europa.eu/en/notice/-/detail/799694-2026) 2026-11-17; [ted:795692-2026](https://ted.europa.eu/en/notice/-/detail/795692-2026) 2026-11-16; [ted:791573-2026](https://ted.europa.eu/en/notice/-/detail/791573-2026) 2026-11-13.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

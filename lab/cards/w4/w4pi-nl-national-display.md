# PARTIAL: NL: infrastructure ministry / Rijkswaterstaat, route decision, step "on display" (Staatscourant)

**Idea.** When a Dutch infrastructure ministry / Rijkswaterstaat announces in the Staatscourant that a route decision (tracébesluit) or project decision (projectbesluit) reaches the step where the draft is put on public display (ontwerp, ter inzage), a works call for tenders from the body that builds it, naming the same project, follows.
**Rule.** If a Dutch infrastructure ministry / Rijkswaterstaat announces that a route decision reaches the step where the draft is put on public display (ontwerp, ter inzage), expect a works call for tenders from the building body naming the same project within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Officiele bekendmakingen (Staatscourant), search service SRU of the national repository, open, no key

**Verdict: PARTIAL.** fails: enough signals (7 scoreable signals (need 30)); fails: hit rate (29%, 95% interval 8.2% to 64% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.67 (95% interval 0.29 to 9.42) over a baseline of 17%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 5.00 (95% interval 0.28 to 88.53) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-11-07: before 20% (1 of 5), after 50% (1 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 16 in the file, 7 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 2 of 7 (95% interval 8.2% to 64%) |
| Baseline 1: same organisations, random days away from the signal's own window | 17% (organisation level; after the signal: 33%; n=6) |
| Baseline 2: matched organisations without the signal | 0% (6 control organisations) |
| Same organisations, same length of time just before the signal | 33% |
| Lift over random days | 1.67 (95% interval 0.29 to 9.42) |
| Lift over matched organisations | 5.00 (95% interval 0.28 to 88.53) |
| Lead time (signal to tender) | median 339.0 days; middle half 222.5 to 455.5; 100% at least 30 days ahead (n=2) |
| Real tenders in scope | 462; caught 5 (1.1%); missed 457 |
| Of those in Viran's dataset | 4 in scope, 0 caught |

## What to tune: how long we wait for the works tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 16 | 12% (2) | 0.9% (4 of 462) | 2.14 |
| balanced | 730 | 7 | 29% (2) | 1.1% (5 of 462) | 1.67 |
| wide | 1095 | 5 | 20% (1) | 1.1% (5 of 462) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 7 scoreable signals (need 30)
- FAIL **hit rate**: 29%, 95% interval 8.2% to 64% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.67 (95% interval 0.29 to 9.42) over a baseline of 17%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 5.00 (95% interval 0.28 to 88.53) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 339.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-11-07: before 20% (1 of 5), after 50% (1 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 3. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-11-07: before 20% (1 of 5), after 50% (1 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 2 organisations in the signals, 2 found as buyers in the corpus (2 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-30: ProRail, display: Kennisgeving ontwerptracébesluit Programma Hoogfrequent Spoorvervoer Nijmegen en westentree, Ministerie van Infrastructuur en Waterstaat (STCRT-2021-32896). [source](https://zoek.officielebekendmakingen.nl/stcrt-2021-32896.html)  
  **Predicted** If a Dutch infrastructure ministry / Rijkswaterstaat announces that a route decision reaches the step where the draft is put on public display (ontwerp, ter inzage), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2023-06-30.  
  **Happened** 2023-01-23, 572 days later: ProRail B.V., PHS Nijmegen. [ted:44315-2023](https://ted.europa.eu/en/notice/-/detail/44315-2023)
- **Saw** 2023-12-12: ProRail, display: Kennisgeving ontwerptracébesluit Programma Hoogfrequent Spoorvervoer (PHS) Amsterdam Centraal (wijziging 2023) (STCRT-2023-33797). [source](https://zoek.officielebekendmakingen.nl/stcrt-2023-33797.html)  
  **Predicted** If a Dutch infrastructure ministry / Rijkswaterstaat announces that a route decision reaches the step where the draft is put on public display (ontwerp, ter inzage), expect a works call for tenders from the building body naming the same project within 730 days. Window closes 2025-12-11.  
  **Happened** 2024-03-27, 106 days later: ProRail B.V., Amsterdam - PHS - Onderbouw IJ-Viaduct. [ted:184979-2024](https://ted.europa.eu/en/notice/-/detail/184979-2024)

Signals with no tender (false alarms): 2021-03-02 ProRail (STCRT-2021-10055); 2021-05-26 ProRail (STCRT-2021-26210); 2022-11-29 ProRail (STCRT-2022-29823).
Tenders with no signal (misses): [ted:821451-2026](https://ted.europa.eu/en/notice/-/detail/821451-2026) 2026-11-26; [ted:808040-2026](https://ted.europa.eu/en/notice/-/detail/808040-2026) 2026-11-20; [ted:806406-2026](https://ted.europa.eu/en/notice/-/detail/806406-2026) 2026-11-19.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

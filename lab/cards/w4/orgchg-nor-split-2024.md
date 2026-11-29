# PARTIAL: Norway: county and municipal splits decided by the Storting (June 2022, in force 1 Jan 2024) -> re-tender wave of the new bodies

**Idea.** When parliament decides to split a county or municipality, the body buys less from the decision until about half a year after the start (on the full Doffin list: index 0.62 in the first half-year after the decision and 0.78 in the first half-year after the start, against counties that were not split). A catch-up in the third and fourth quarter after the start showed in two of the four families (Vestfold og Telemark, Ålesund/Haram), not in Viken, and not in the 2020 merger reform (49 merged bodies).
**Rule.** If the Storting decides to split a county or municipality, expect fewer calls from the decision until about half a year after the start date, and the calls of each new body to come back between 180 and 545 days after its start date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Stortinget, case 89366 (Prop. 113 LS (2021-2022), Innst. 452 S), decisions 785-788; vote time in the open data API data.stortinget.no

**Verdict: PARTIAL.** fails: enough signals (9 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.32 (95% interval 0.87 to 2.00) over a baseline of 74%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.02 (95% interval 0.82 to 1.27) over a baseline of 98%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2022-06-14: before 100% (9 of 9), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 9 in the file, 9 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 100%: 9 of 9 (95% interval 70% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 74% (organisation level; after the signal: 100%; n=9) |
| Baseline 2: matched organisations without the signal | 98% (38 control organisations) |
| Same organisations, same length of time just before the signal | 44% |
| Lift over random days | 1.32 (95% interval 0.87 to 2.00) |
| Lift over matched organisations | 1.02 (95% interval 0.82 to 1.27) |
| Lead time (signal to tender) | median 750.0 days; middle half 748.0 to 755.0; 100% at least 30 days ahead (n=9) |
| Real tenders in scope | 979; caught 324 (33%); missed 655 |
| Of those in Viran's dataset | 57 in scope, 13 caught |

## What to tune: how long after the start date we wait for the re-tender wave
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 9 | 100% (9) | 15% (143 of 979) | 1.31 |
| balanced | 545 | 9 | 100% (9) | 33% (324 of 979) | 1.32 |
| wide | 730 | 9 | 100% (9) | 44% (428 of 979) | 1.48 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 9 scoreable signals (need 30)
- PASS **hit rate**: 100%, 95% interval 70% to 100% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.32 (95% interval 0.87 to 2.00) over a baseline of 74%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.02 (95% interval 0.82 to 1.27) over a baseline of 98%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 750.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-06-14: before 100% (9 of 9), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 9. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-06-14: before 100% (9 of 9), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 9 organisations in the signals, 9 found as buyers in the corpus (2 exact name, 0 by name inside name, 0 by key words, 7 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-14: Buskerud fylkeskommune, Storting decision of 14 June 2022: Viken is split from 1 January 2024; Buskerud fylkeskommune is one of the new bodies (930580260). [source](https://www.stortinget.no/no/Saker-og-publikasjoner/Saker/Sak/Voteringsoversikt/?p=89668&dnid=1)  
  **Predicted** If the Storting decides to split a county or municipality, expect fewer calls from the decision until about half a year after the start date, and the calls of each new body to come back between 180 and 545 days after its start date. Window closes 2025-06-29.  
  **Happened** 2024-07-03, 750 days later: Anskaffelser i Akershus, Buskerud og Østfold KO, Fixed mats in maths zones - Framework agreement. [ted:395732-2024](https://ted.europa.eu/en/notice/-/detail/395732-2024)
- **Saw** 2022-06-14: Finnmark fylkeskommune, Storting decision of 14 June 2022: Troms og Finnmark is split from 1 January 2024; Finnmark fylkeskommune is one of the new bodies (830090282). [source](https://www.stortinget.no/no/Saker-og-publikasjoner/Saker/Sak/Voteringsoversikt/?p=89366&dnid=1)  
  **Predicted** If the Storting decides to split a county or municipality, expect fewer calls from the decision until about half a year after the start date, and the calls of each new body to come back between 180 and 545 days after its start date. Window closes 2025-06-29.  
  **Happened** 2024-07-01, 748 days later: FINNMARK FYLKESKOMMUNE, Open tender contest - County road 8026 Klokkarøy- Kjerringholmen ferry quays. [ted:390532-2024](https://ted.europa.eu/en/notice/-/detail/390532-2024)
- **Saw** 2022-06-14: Haram kommune, Storting decision of 14 June 2022: Ålesund is split from 1 January 2024; Haram kommune is one of the new bodies (829912252). [source](https://www.stortinget.no/no/Saker-og-publikasjoner/Saker/Sak/Voteringsoversikt/?p=89366&dnid=1)  
  **Predicted** If the Storting decides to split a county or municipality, expect fewer calls from the decision until about half a year after the start date, and the calls of each new body to come back between 180 and 545 days after its start date. Window closes 2025-06-29.  
  **Happened** 2024-07-08, 755 days later: Haram kommune, Framework agreement ventilation work. [ted:404046-2024](https://ted.europa.eu/en/notice/-/detail/404046-2024)
- **Saw** 2022-06-14: Vestfold fylkeskommune, Storting decision of 14 June 2022: Vestfold og Telemark is split from 1 January 2024; Vestfold fylkeskommune is one of the new bodies (929882385). [source](https://www.stortinget.no/no/Saker-og-publikasjoner/Saker/Sak/Voteringsoversikt/?p=89366&dnid=1)  
  **Predicted** If the Storting decides to split a county or municipality, expect fewer calls from the decision until about half a year after the start date, and the calls of each new body to come back between 180 and 545 days after its start date. Window closes 2025-06-29.  
  **Happened** 2024-07-01, 748 days later: Troms fylkeskommune, Competition for public transport services by bus in Nord-Troms. [ted:387996-2024](https://ted.europa.eu/en/notice/-/detail/387996-2024)
- **Saw** 2022-06-14: Telemark fylkeskommune, Storting decision of 14 June 2022: Vestfold og Telemark is split from 1 January 2024; Telemark fylkeskommune is one of the new bodies (929882989). [source](https://www.stortinget.no/no/Saker-og-publikasjoner/Saker/Sak/Voteringsoversikt/?p=89366&dnid=1)  
  **Predicted** If the Storting decides to split a county or municipality, expect fewer calls from the decision until about half a year after the start date, and the calls of each new body to come back between 180 and 545 days after its start date. Window closes 2025-06-29.  
  **Happened** 2024-07-09, 756 days later: Vestfold fylkeskommune, Library System. [ted:410111-2024](https://ted.europa.eu/en/notice/-/detail/410111-2024)
Tenders with no signal (misses): [ted:826837-2026](https://ted.europa.eu/en/notice/-/detail/826837-2026) 2026-11-27; [ted:821921-2026](https://ted.europa.eu/en/notice/-/detail/821921-2026) 2026-11-26; [ted:822144-2026](https://ted.europa.eu/en/notice/-/detail/822144-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PARTIAL: Denmark: health reform law (11 June 2025) -> tenders for the coming Region Østdanmark

**Idea.** Once the law merging two Danish regions is passed, the two regions start tendering jointly for the new region well before it legally exists.
**Rule.** If the law merging two regions is passed, expect calls for tenders from the merging regions that name the new region (Østdanmark) within 540 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Indenrigs- og Sundhedsministeriet press release on the Folketing vote; Folketinget

**Verdict: PARTIAL.** fails: enough signals (3 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 5.00 (95% interval 0.34 to 74.52) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.67 (95% interval 0.38 to 7.29) over a baseline of 33%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2025-06-11: before 67% (2 of 3), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 3 in the file, 3 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 67%: 2 of 3 (95% interval 21% to 94%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0% (organisation level; after the signal: 67%; n=3) |
| Baseline 2: matched organisations without the signal | 33% (10 control organisations) |
| Same organisations, same length of time just before the signal | 0% |
| Lift over random days | 5.00 (95% interval 0.34 to 74.52) |
| Lift over matched organisations | 1.67 (95% interval 0.38 to 7.29) |
| Lead time (signal to tender) | median 131.5 days; middle half 122.8 to 140.2; 100% at least 30 days ahead (n=2) |
| Real tenders in scope | 21; caught 3 (14%); missed 18 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the law we wait for the first tender naming the new region
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3 | 67% (2) | 9.5% (2 of 21) | 3.00 |
| balanced | 365 | 3 | 67% (2) | 14% (3 of 21) | 5.00 |
| wide | 540 | 0 | n/a (0) | 100% (21 of 21) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 3 scoreable signals (need 30)
- PASS **hit rate**: 67%, 95% interval 21% to 94% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 5.00 (95% interval 0.34 to 74.52) over a baseline of 0%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.67 (95% interval 0.38 to 7.29) over a baseline of 33%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 131.5 days (need 30)
- FAIL **holds after the cut date**: cut 2025-06-11: before 67% (2 of 3), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 3. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-06-11: before 67% (2 of 3), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 3 organisations in the signals, 3 found as buyers in the corpus (2 exact name, 0 by name inside name, 0 by key words, 1 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-06-11: Region Hovedstaden, Folketinget passed the first law package of the health reform on 11 June 2025: Region Hovedstaden and Region Sjælland become Region Østdanmark on 1 January 2027 (29190623). [source](https://www.ism.dk/nyheder/2025/juni/folketinget-vedtager-lovpakke-om-den-stoerste-reform-af-sundhedsvaesnet-i-20-aar)  
  **Predicted** If the law merging two regions is passed, expect calls for tenders from the merging regions that name the new region (Østdanmark) within 540 days. Window closes 2026-06-11.  
  **Happened** 2025-10-03, 114 days later: Region Hovedstaden, Udbud af kontrakt om drift og udvikling af netværksinfrastruktur. [ted:650493-2025](https://ted.europa.eu/en/notice/-/detail/650493-2025)
- **Saw** 2025-06-11: Region Sjælland, Folketinget passed the first law package of the health reform on 11 June 2025: Region Hovedstaden and Region Sjælland become Region Østdanmark on 1 January 2027 (29190658). [source](https://www.ism.dk/nyheder/2025/juni/folketinget-vedtager-lovpakke-om-den-stoerste-reform-af-sundhedsvaesnet-i-20-aar)  
  **Predicted** If the law merging two regions is passed, expect calls for tenders from the merging regions that name the new region (Østdanmark) within 540 days. Window closes 2026-06-11.  
  **Happened** 2025-11-07, 149 days later: Region Hovedstaden, Bruger- og Adgangsstyring. [ted:740163-2025](https://ted.europa.eu/en/notice/-/detail/740163-2025)

Signals with no tender (false alarms): 2025-06-11 Det forberedende Regionsråd for Region Østdanmark (45778290).
Tenders with no signal (misses): [ted:825567-2026](https://ted.europa.eu/en/notice/-/detail/825567-2026) 2026-11-27; [ted:823483-2026](https://ted.europa.eu/en/notice/-/detail/823483-2026) 2026-11-26; [ted:790080-2026](https://ted.europa.eu/en/notice/-/detail/790080-2026) 2026-11-13.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

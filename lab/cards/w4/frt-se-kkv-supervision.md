# PARTIAL: Sweden: Konkurrensverket supervisory decision without a fine (control class)

**Idea.** Control: the authority criticises a purchase but does not fine.
**Rule.** If Konkurrensverket closes a procurement supervision case with a decision but no fine, a call from the same buyer for the same object 14 to 365 days later (control).
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Konkurrensverket (Swedish Competition Authority): procurement supervision cases and decisions

**Verdict: PARTIAL.** fails: hit rate (4.3%, 95% interval 1.2% to 15% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 0.76 (95% interval 0.15 to 3.73) over a baseline of 6.1%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 2.27 (95% interval 0.25 to 20.63) over a baseline of 1.3%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 53 in the file, 46 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 4.3%: 2 of 46 (95% interval 1.2% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.1% (organisation level; after the signal: 4.3%; n=46) |
| Baseline 2: matched organisations without the signal | 1.3% (164 control organisations) |
| Same organisations, same length of time just before the signal | 6.5% |
| Lift over random days | 0.76 (95% interval 0.15 to 3.73) |
| Lift over matched organisations | 2.27 (95% interval 0.25 to 20.63) |
| Lead time (signal to tender) | median 288.5 days; middle half 281.8 to 295.2; 100% at least 30 days ahead (n=2) |
| Real tenders in scope | 5456; caught 2 (0.0%); missed 5454 |
| Of those in Viran's dataset | 122 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 47 | 0% (0) | 0% (0 of 5456) | 0.28 |
| balanced | 365 | 46 | 4.3% (2) | 0.0% (2 of 5456) | 0.76 |
| wide | 540 | 44 | 4.5% (2) | 0.1% (3 of 5456) | 0.67 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 46 scoreable signals (need 30)
- FAIL **hit rate**: 4.3%, 95% interval 1.2% to 15% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.76 (95% interval 0.15 to 3.73) over a baseline of 6.1%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 2.27 (95% interval 0.25 to 20.63) over a baseline of 1.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 288.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-11-27: before 2.8% (1 of 36), after 10% (1 of 10)

## Leakage
- Signals with any linked tender: 4. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-11-27: before 2.8% (1 of 36), after 10% (1 of 10). Holds.

## Organisations
- 48 organisations in the signals, 45 found as buyers in the corpus (11 exact name, 1 by name inside name, 1 by key words, 32 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-11-27: Karolinska universitetssjukhuset, supervisory decision: bemanningstjänster inom hälso- och sjukvården (SLL1912) som ägde rum i december 2021 (KKV DNR 121/2022). [source](https://www.konkurrensverket.se/upphandling/tillsyn-arenden-och-beslut/arenden-och-beslut/karolinska-universitetssjukhuset7/)  
  **Predicted** If Konkurrensverket closes a procurement supervision case with a decision but no fine, a call from the same buyer for the same object 14 to 365 days later (control). Window closes 2024-11-26.  
  **Happened** 2024-08-28, 275 days later: Karolinska Universitetssjukhuset, Datortomograf till DT33. [ted:515825-2024](https://ted.europa.eu/en/notice/-/detail/515825-2024)
- **Saw** 2024-12-19: Skurups kommun, supervisory decision: möbler och inredning till Shieffendorfs förskola (KKV DNR 628/2024). [source](https://www.konkurrensverket.se/upphandling/tillsyn-arenden-och-beslut/arenden-och-beslut/skurups-kommun3/)  
  **Predicted** If Konkurrensverket closes a procurement supervision case with a decision but no fine, a call from the same buyer for the same object 14 to 365 days later (control). Window closes 2025-12-19.  
  **Happened** 2025-10-17, 302 days later: Skurups kommun, Ramavtal för arkitekttjänster. [ted:684910-2025](https://ted.europa.eu/en/notice/-/detail/684910-2025)

Signals with no tender (false alarms): 2025-10-08 Stockholms Hamn AB (KKV DNR 67/2025); 2023-09-18 Universeum AB (KKV DNR 469/2020); 2022-11-02 Region Uppsala (KKV DNR 233/2022).
Tenders with no signal (misses): [ted:825650-2026](https://ted.europa.eu/en/notice/-/detail/825650-2026) 2026-11-27; [ted:825726-2026](https://ted.europa.eu/en/notice/-/detail/825726-2026) 2026-11-27; [ted:826659-2026](https://ted.europa.eu/en/notice/-/detail/826659-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

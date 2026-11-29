# PARTIAL: Sweden: Konkurrensverket fines a buyer for an illegal direct award

**Idea.** A buyer bought without a call and the authority fines it: the need is real and must now be put out to tender.
**Rule.** If Konkurrensverket decides or applies for a procurement fine (upphandlingsskadeavgift) against a Swedish buyer, expect that buyer to publish a call for the same object (its distinctive words) 14 to 365 days later.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** Konkurrensverket (Swedish Competition Authority): procurement supervision cases and decisions

**Verdict: PARTIAL.** fails: hit rate (10%, 95% interval 5.1% to 20% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 0.87 (95% interval 0.35 to 2.18) over a baseline of 12%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.60 (95% interval 0.53 to 4.81) over a baseline of 6.3%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-06-14: before 11% (5 of 47), after 10% (2 of 20))

| | |
|---|---|
| Signals | 88 in the file, 67 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 10%: 7 of 67 (95% interval 5.1% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 10%; n=67) |
| Baseline 2: matched organisations without the signal | 6.3% (207 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 0.87 (95% interval 0.35 to 2.18) |
| Lift over matched organisations | 1.60 (95% interval 0.53 to 4.81) |
| Lead time (signal to tender) | median 208.0 days; middle half 147.0 to 257.0; 86% at least 30 days ahead (n=7) |
| Real tenders in scope | 14920; caught 14 (0.1%); missed 14906 |
| Of those in Viran's dataset | 338 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 77 | 2.6% (2) | 0.0% (2 of 14920) | 0.55 |
| balanced | 365 | 67 | 10% (7) | 0.1% (14 of 14920) | 0.87 |
| wide | 540 | 61 | 15% (9) | 0.2% (26 of 14920) | 0.91 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 67 scoreable signals (need 30)
- FAIL **hit rate**: 10%, 95% interval 5.1% to 20% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.87 (95% interval 0.35 to 2.18) over a baseline of 12%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.60 (95% interval 0.53 to 4.81) over a baseline of 6.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 208.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-06-14: before 11% (5 of 47), after 10% (2 of 20)

## Leakage
- Signals with any linked tender: 13. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-06-14: before 11% (5 of 47), after 10% (2 of 20). Does not hold.

## Organisations
- 71 organisations in the signals, 66 found as buyers in the corpus (19 exact name, 0 by name inside name, 2 by key words, 45 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-10: Polismyndigheten, fine for an illegal direct award (own-initiative case): bärgningstjänst (KKV DNR 342/2020). [source](https://www.konkurrensverket.se/upphandling/tillsyn-arenden-och-beslut/arenden-och-beslut/polismyndigheten4/)  
  **Predicted** If Konkurrensverket decides or applies for a procurement fine (upphandlingsskadeavgift) against a Swedish buyer, expect that buyer to publish a call for the same object (its distinctive words) 14 to 365 days later. Window closes 2022-06-10.  
  **Happened** 2021-10-01, 113 days later: Polismyndigheten, Upphandling av Bärgningstjänster och destruktion till Region Öst. [ted:496524-2021](https://ted.europa.eu/en/notice/-/detail/496524-2021)
- **Saw** 2023-04-06: Stockholms läns sjukvårdsområde, fine for an illegal direct award (own-initiative case): kliniska psykologtester och bedömningsverktyg (KKV DNR 262/2023). [source](https://www.konkurrensverket.se/upphandling/tillsyn-arenden-och-beslut/arenden-och-beslut/stockholms-lans-sjukvardsomrade/)  
  **Predicted** If Konkurrensverket decides or applies for a procurement fine (upphandlingsskadeavgift) against a Swedish buyer, expect that buyer to publish a call for the same object (its distinctive words) 14 to 365 days later. Window closes 2024-04-05.  
  **Happened** 2023-04-26, 20 days later: Stockholms läns sjukvårdsområde, Kliniska psykologtester. [ted:249521-2023](https://ted.europa.eu/en/notice/-/detail/249521-2023)
- **Saw** 2023-07-04: Polismyndigheten, fine for an illegal direct award (own-initiative case): medicinska tjänster (KKV DNR 615/2022). [source](https://www.konkurrensverket.se/upphandling/tillsyn-arenden-och-beslut/arenden-och-beslut/polismyndigheten6/)  
  **Predicted** If Konkurrensverket decides or applies for a procurement fine (upphandlingsskadeavgift) against a Swedish buyer, expect that buyer to publish a call for the same object (its distinctive words) 14 to 365 days later. Window closes 2024-07-03.  
  **Happened** 2024-03-18, 258 days later: Polismyndigheten, Upphandling av medicinska tjänster arresten i Malmö. [ted:160073-2024](https://ted.europa.eu/en/notice/-/detail/160073-2024)
- **Saw** 2024-05-13: Kristianstads kommun, fine for an illegal direct award (own-initiative case): ombyggnad och hyra av lokaler för anpassad skola (KKV DNR 362/2024). [source](https://www.konkurrensverket.se/upphandling/tillsyn-arenden-och-beslut/arenden-och-beslut/kristianstads-kommun2/)  
  **Predicted** If Konkurrensverket decides or applies for a procurement fine (upphandlingsskadeavgift) against a Swedish buyer, expect that buyer to publish a call for the same object (its distinctive words) 14 to 365 days later. Window closes 2025-05-13.  
  **Happened** 2025-01-24, 256 days later: Kristianstads kommun, Skolskjuts  för elever inom anpassad skola 2025. [ted:51123-2025](https://ted.europa.eu/en/notice/-/detail/51123-2025)
- **Saw** 2025-05-21: Robertsfors kommun, fine for an illegal direct award (own-initiative case): skolskjuts (KKV DNR 765/2024). [source](https://www.konkurrensverket.se/upphandling/tillsyn-arenden-och-beslut/arenden-och-beslut/robertsfors-kommun/)  
  **Predicted** If Konkurrensverket decides or applies for a procurement fine (upphandlingsskadeavgift) against a Swedish buyer, expect that buyer to publish a call for the same object (its distinctive words) 14 to 365 days later. Window closes 2026-05-21.  
  **Happened** 2025-12-15, 208 days later: Robertsfors kommun, Skolskjutsar Robertsfors Kommun. [ted:829013-2025](https://ted.europa.eu/en/notice/-/detail/829013-2025)

Signals with no tender (false alarms): 2024-10-17 Västerås stad (KKV DNR 810/2024); 2024-05-16 Söderköpings kommun (KKV DNR 370/2024); 2022-11-29 Region Stockholm (KKV DNR 773/2022).
Tenders with no signal (misses): [ted:824955-2026](https://ted.europa.eu/en/notice/-/detail/824955-2026) 2026-11-27; [ted:825286-2026](https://ted.europa.eu/en/notice/-/detail/825286-2026) 2026-11-27; [ted:825726-2026](https://ted.europa.eu/en/notice/-/detail/825726-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PARTIAL: Czechia: self-propelled work machines reaching their usual exit age in a public buyer's fleet (national vehicle register, open data)

**Idea.** The Czech vehicle register lists every vehicle with its first-registration date and its operator's registration number. For every vehicle kind we measured the age at which vehicles leave public fleets. When a group of 2 or more vehicles of one kind, registered in the same year and operated by one public buyer, reaches that age, the buyer should publish a purchase tender for that kind.
**Rule.** If 2 or more self-propelled work machines, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for self-propelled work machines (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Registr silničních vozidel, otevřená data (Ministry of Transport CZ): Vozidla - technické údaje + Vlastník a provozovatel vozidla

**Verdict: PARTIAL.** fails: enough signals (7 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.00 (95% interval 0.17 to 5.98) over a baseline of 33%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 3.18 (95% interval 0.47 to 21.38) over a baseline of 8.6%; need 1.5 with the lower end above 1.2); fails: lead time (median 4.0 days (need 30)); fails: holds after the cut date (cut 2024-02-05: before 50% (3 of 6), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 104 in the file, 7 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 43%: 3 of 7 (95% interval 16% to 75%) |
| Baseline 1: same organisations, random days away from the signal's own window | 33% (organisation level; after the signal: 33%; n=3) |
| Baseline 2: matched organisations without the signal | 8.6% (89 control organisations) |
| Same organisations, same length of time just before the signal | 43% |
| Lift over random days | 1.00 (95% interval 0.17 to 5.98) |
| Lift over matched organisations | 3.18 (95% interval 0.47 to 21.38) |
| Lead time (signal to tender) | median 4.0 days; middle half 4.0 to 4.0; 0% at least 30 days ahead (n=3) |
| Real tenders in scope | 397; caught 27 (6.8%); missed 370 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: minimum cohort size (confidence = vehicles in the cohort / 10, capped at 1): 10+, 5+, 2+
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 1 | 100% (1) | 2.3% (9 of 397) | 1.00 |
| balanced | 0.5 | 7 | 43% (3) | 6.8% (27 of 397) | 1.00 |
| wide | 0.0 | 72 | 19% (14) | 14% (54 of 397) | 1.21 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 7 scoreable signals (need 30)
- PASS **hit rate**: 43%, 95% interval 16% to 75% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.17 to 5.98) over a baseline of 33%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 3.18 (95% interval 0.47 to 21.38) over a baseline of 8.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 4.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-02-05: before 50% (3 of 6), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 24. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (100%). Signals dated by an archive copy or an estimate: 104. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-05: before 50% (3 of 6), after 0% (0 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 77 organisations in the signals, 77 found as buyers in the corpus (10 exact name, 0 by name inside name, 0 by key words, 67 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-05: Krajská správa a údržba silnic Vysočiny, příspěvková organizace, 11 vehicles of kind 'work machine' first registered 2012 (DIECI ZEUS 37.7 NA) operated by Krajská správa a údržba silnic Vysočiny, příspěvková organizace; they reach age 13 in 2025 (CZ-WORKMACHINE-00090450-2012). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more self-propelled work machines, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for self-propelled work machines (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2025-10-29.  
  **Happened** 2024-02-09, 4 days later: Ředitelství silnic a dálnic s. p., Mechanizace zimní údržby - Manipulátor. [ted:85718-2024](https://ted.europa.eu/en/notice/-/detail/85718-2024)
- **Saw** 2024-02-05: Krajská správa a údržba silnic Vysočiny, příspěvková organizace, 9 vehicles of kind 'work machine' first registered 2011 (NEW HOLLAND .) operated by Krajská správa a údržba silnic Vysočiny, příspěvková organizace; they reach age 13 in 2024 (CZ-WORKMACHINE-00090450-2011). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more self-propelled work machines, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for self-propelled work machines (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2024-10-29.  
  **Happened** 2024-02-09, 4 days later: Ředitelství silnic a dálnic s. p., Mechanizace zimní údržby - Manipulátor. [ted:85718-2024](https://ted.europa.eu/en/notice/-/detail/85718-2024)
- **Saw** 2024-02-05: Správa silnic Moravskoslezského kraje, příspěvková organizace, 5 vehicles of kind 'work machine' first registered 2011 (AHLMANN AS 90 TELE) operated by Správa silnic Moravskoslezského kraje, příspěvková organizace; they reach age 13 in 2024 (CZ-WORKMACHINE-00095711-2011). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more self-propelled work machines, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for self-propelled work machines (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2024-10-29.  
  **Happened** 2024-02-09, 4 days later: Ředitelství silnic a dálnic s. p., Mechanizace zimní údržby - Manipulátor. [ted:85718-2024](https://ted.europa.eu/en/notice/-/detail/85718-2024)

Signals with no tender (false alarms): 2024-02-05 Revitrans, a.s. (CZ-WORKMACHINE-25028197-2012); 2024-07-12 Revitrans, a.s. (CZ-WORKMACHINE-25028197-2013); 2024-02-05 SWIETELSKY stavební s.r.o. (CZ-WORKMACHINE-48035599-2011).
Tenders with no signal (misses): [ted:821543-2026](https://ted.europa.eu/en/notice/-/detail/821543-2026) 2026-11-26; [ted:820145-2026](https://ted.europa.eu/en/notice/-/detail/820145-2026) 2026-11-25; [ted:808257-2026](https://ted.europa.eu/en/notice/-/detail/808257-2026) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

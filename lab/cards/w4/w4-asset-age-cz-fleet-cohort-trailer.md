# PARTIAL: Czechia: trailers reaching their usual exit age in a public buyer's fleet (national vehicle register, open data)

**Idea.** The Czech vehicle register lists every vehicle with its first-registration date and its operator's registration number. For every vehicle kind we measured the age at which vehicles leave public fleets. When a group of 2 or more vehicles of one kind, registered in the same year and operated by one public buyer, reaches that age, the buyer should publish a purchase tender for that kind.
**Rule.** If 2 or more trailers, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for trailers (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Registr silničních vozidel, otevřená data (Ministry of Transport CZ): Vozidla - technické údaje + Vlastník a provozovatel vozidla

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 2.85 (95% interval 1.01 to 8.01) over a baseline of 10%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 307 in the file, 73 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 18 of 73 (95% interval 16% to 36%) |
| Baseline 1: same organisations, random days away from the signal's own window | 10% (organisation level; after the signal: 31%; n=35) |
| Baseline 2: matched organisations without the signal | 5.2% (107 control organisations) |
| Same organisations, same length of time just before the signal | 6.9% |
| Lift over random days | 2.85 (95% interval 1.01 to 8.01) |
| Lift over matched organisations | 4.30 (95% interval 1.58 to 11.68) |
| Lead time (signal to tender) | median 176.0 days; middle half 83.8 to 199.2; 83% at least 30 days ahead (n=18) |
| Real tenders in scope | 898; caught 17 (1.9%); missed 881 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: minimum cohort size (confidence = vehicles in the cohort / 10, capped at 1): 10+, 5+, 2+
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 23 | 43% (10) | 1.0% (9 of 898) | 1.91 |
| balanced | 0.5 | 73 | 25% (18) | 1.9% (17 of 898) | 2.85 |
| wide | 0.0 | 234 | 12% (29) | 2.9% (26 of 898) | 4.07 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 73 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 16% to 36% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.85 (95% interval 1.01 to 8.01) over a baseline of 10%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.30 (95% interval 1.58 to 11.68) over a baseline of 5.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 176.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-05: before 24% (13 of 54), after 26% (5 of 19)

## Leakage
- Signals with any linked tender: 40. Tender on or before the signal (and none after): 3. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 307. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-05: before 24% (13 of 54), after 26% (5 of 19). Holds.

## Organisations
- 171 organisations in the signals, 171 found as buyers in the corpus (22 exact name, 0 by name inside name, 0 by key words, 149 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-05: Správa silnic Moravskoslezského kraje, příspěvková organizace, 5 vehicles of kind 'trailer' first registered 2007 (PARAGAN GAPA) operated by Správa silnic Moravskoslezského kraje, příspěvková organizace; they reach age 18 in 2025 (CZ-TRAILER-00095711-2007). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more trailers, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for trailers (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2025-10-29.  
  **Happened** 2024-07-30, 176 days later: Ředitelství silnic a dálnic s. p., Celoroční údržba Borek - Nízkoložné přívěsy. [ted:456185-2024](https://ted.europa.eu/en/notice/-/detail/456185-2024)
- **Saw** 2024-02-05: Vojenské lesy a statky ČR, s.p., 12 vehicles of kind 'trailer' first registered 2007 (PRONAR) operated by Vojenské lesy a statky ČR, s.p.; they reach age 18 in 2025 (CZ-TRAILER-00000205-2007). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more trailers, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for trailers (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2025-10-29.  
  **Happened** 2024-03-29, 53 days later: Vojenské lesy a statky ČR, s.p., Rámcová dohoda - Dodávka přípojných vozidel 2024-2025. [ted:190265-2024](https://ted.europa.eu/en/notice/-/detail/190265-2024)
- **Saw** 2024-02-05: Ředitelství silnic a dálnic s. p., 43 vehicles of kind 'trailer' first registered 2007 (KOBIT SZ SPRINT) operated by Ředitelství silnic a dálnic s. p.; they reach age 18 in 2025 (CZ-TRAILER-65993390-2007). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more trailers, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for trailers (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2025-10-29.  
  **Happened** 2024-07-30, 176 days later: Ředitelství silnic a dálnic s. p., Celoroční údržba Borek - Nízkoložné přívěsy. [ted:456185-2024](https://ted.europa.eu/en/notice/-/detail/456185-2024)
- **Saw** 2024-07-12: Ředitelství silnic a dálnic s. p., 27 vehicles of kind 'trailer' first registered 2008 (KOBIT SZ SIGNAL) operated by Ředitelství silnic a dálnic s. p.; they reach age 18 in 2026 (CZ-TRAILER-65993390-2008). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more trailers, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for trailers (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2024-07-30, 18 days later: Ředitelství silnic a dálnic s. p., Celoroční údržba Borek - Nízkoložné přívěsy. [ted:456185-2024](https://ted.europa.eu/en/notice/-/detail/456185-2024)
- **Saw** 2024-07-12: DIAMO, státní podnik, 5 vehicles of kind 'trailer' first registered 2008 (PARAGAN GAPA) operated by DIAMO, státní podnik; they reach age 18 in 2026 (CZ-TRAILER-00002739-2008). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more trailers, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for trailers (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2025-10-01, 446 days later: DIAMO, státní podnik, Traktor a příslušenství k traktoru. [ted:641635-2025](https://ted.europa.eu/en/notice/-/detail/641635-2025)

Signals with no tender (false alarms): 2024-02-05 Ústřední kontrolní a zkušební ústav zemědělský (CZ-TRAILER-00020338-2006); 2024-02-05 Údržba silnic Karlovarského kraje, a.s. (CZ-TRAILER-26402068-2007); 2024-02-05 Hasičský záchranný sbor Středočeského kraje (CZ-TRAILER-70885371-2007).
Tenders with no signal (misses): [ted:828116-2026](https://ted.europa.eu/en/notice/-/detail/828116-2026) 2026-11-27; [ted:821117-2026](https://ted.europa.eu/en/notice/-/detail/821117-2026) 2026-11-26; [ted:821543-2026](https://ted.europa.eu/en/notice/-/detail/821543-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

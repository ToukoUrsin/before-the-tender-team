# PARTIAL: Czechia: winter-maintenance / road / refuse vehicles reaching replacement age in a public buyer's fleet (national vehicle register, open data)

**Idea.** The Czech vehicle register lists every vehicle with its first-registration date and, for organisations, the owner's registration number; when a group of winter-maintenance / road / refuse vehicles registered in the same year reaches the age at which such vehicles usually leave a public fleet (14 years, measured), that buyer should publish a replacement tender.
**Rule.** If winter-maintenance / road / refuse vehicles operated by a Czech public buyer reach age 14 (first registration + 14 years), expect that buyer's winter, road-maintenance or refuse vehicle tender (CPV 34143*, 341444*, 341445*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Registr silničních vozidel, otevřená data (Ministry of Transport CZ): Vozidla - technické údaje + Vlastník a provozovatel vozidla

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.61 (95% interval 0.74 to 3.54) over a baseline of 23%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.79 (95% interval 0.46 to 1.36) over a baseline of 33%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 111 in the file, 62 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 26%: 16 of 62 (95% interval 17% to 38%) |
| Baseline 1: same organisations, random days away from the signal's own window | 23% (organisation level; after the signal: 38%; n=29) |
| Baseline 2: matched organisations without the signal | 33% (32 control organisations) |
| Same organisations, same length of time just before the signal | 37% |
| Lift over random days | 1.61 (95% interval 0.74 to 3.54) |
| Lift over matched organisations | 0.79 (95% interval 0.46 to 1.36) |
| Lead time (signal to tender) | median 165.0 days; middle half 87.8 to 326.5; 88% at least 30 days ahead (n=16) |
| Real tenders in scope | 95; caught 53 (56%); missed 42 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: minimum cohort size (confidence = vehicles in the cohort / 4, capped at 1)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.5 | 10 | 40% (4) | 32% (30 of 95) | 5.00 |
| balanced | 0.25 | 62 | 26% (16) | 56% (53 of 95) | 1.61 |
| wide | 0.0 | 62 | 26% (16) | 56% (53 of 95) | 1.61 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 62 scoreable signals (need 30)
- PASS **hit rate**: 26%, 95% interval 17% to 38% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.61 (95% interval 0.74 to 3.54) over a baseline of 23%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.79 (95% interval 0.46 to 1.36) over a baseline of 33%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 165.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-05: before 24% (11 of 45), after 29% (5 of 17)

## Leakage
- Signals with any linked tender: 32. Tender on or before the signal (and none after): 7. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 111. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-05: before 24% (11 of 45), after 29% (5 of 17). Holds.

## Organisations
- 85 organisations in the signals, 85 found as buyers in the corpus (3 exact name, 0 by name inside name, 0 by key words, 82 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-05: Pražské služby, a.s., 5 winter-maintenance / road / refuse vehicles first registered 2010 (MERCEDES-BENZ ATEGO 1324 LKO) operated by Pražské služby, a.s.; they reach age 14 in 2024 (CZ-MUNICIPAL-60194120-2010). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If winter-maintenance / road / refuse vehicles operated by a Czech public buyer reach age 14 (first registration + 14 years), expect that buyer's winter, road-maintenance or refuse vehicle tender (CPV 34143*, 341444*, 341445*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2024-10-29.  
  **Happened** 2024-07-19, 165 days later: Pražské služby, a.s., Speciální vozidla pro komunální údržbu. [ted:435908-2024](https://ted.europa.eu/en/notice/-/detail/435908-2024)
- **Saw** 2024-02-05: Technické služby města Nového Jičína, příspěvková organizace, 1 winter-maintenance / road / refuse vehicles first registered 2011 (MAN TGM 18.250 4X2 BL) operated by Technické služby města Nového Jičína, příspěvková organizace; they reach age 14 in 2025 (CZ-MUNICIPAL-00417688-2011). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If winter-maintenance / road / refuse vehicles operated by a Czech public buyer reach age 14 (first registration + 14 years), expect that buyer's winter, road-maintenance or refuse vehicle tender (CPV 34143*, 341444*, 341445*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2025-10-29.  
  **Happened** 2024-04-23, 78 days later: Technické služby města Nového Jičína, příspěvková organizace, Vozidla pro Technické služby města Nového Jičína, příspěvkovou organizaci. [ted:238613-2024](https://ted.europa.eu/en/notice/-/detail/238613-2024)
- **Saw** 2024-02-05: Technické služby Zlín, s.r.o., 1 winter-maintenance / road / refuse vehicles first registered 2011 (MERCEDES-BENZ ACTROS 2532 L 6X2) operated by Technické služby Zlín, s.r.o.; they reach age 14 in 2025 (CZ-MUNICIPAL-60711086-2011). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If winter-maintenance / road / refuse vehicles operated by a Czech public buyer reach age 14 (first registration + 14 years), expect that buyer's winter, road-maintenance or refuse vehicle tender (CPV 34143*, 341444*, 341445*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2025-10-29.  
  **Happened** 2024-12-16, 315 days later: Technické služby Zlín, s.r.o., Vozidlo s pohonem 4 x 4 s vybavením pro ZÚ - 2 kusy. [ted:769806-2024](https://ted.europa.eu/en/notice/-/detail/769806-2024)
- **Saw** 2024-02-05: SmP - Odpady a.s., 1 winter-maintenance / road / refuse vehicles first registered 2010 (MERCEDES-BENZ AXOR 1833 L) operated by SmP - Odpady a.s.; they reach age 14 in 2024 (CZ-MUNICIPAL-27547230-2010). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If winter-maintenance / road / refuse vehicles operated by a Czech public buyer reach age 14 (first registration + 14 years), expect that buyer's winter, road-maintenance or refuse vehicle tender (CPV 34143*, 341444*, 341445*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2024-10-29.  
  **Happened** 2024-02-23, 18 days later: SmP - Odpady a.s., Svozové vozidlo 2024. [ted:115045-2024](https://ted.europa.eu/en/notice/-/detail/115045-2024)
- **Saw** 2024-02-05: Ředitelství silnic a dálnic s. p., 1 winter-maintenance / road / refuse vehicles first registered 2011 (PAUS .) operated by Ředitelství silnic a dálnic s. p.; they reach age 14 in 2025 (CZ-MUNICIPAL-65993390-2011). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If winter-maintenance / road / refuse vehicles operated by a Czech public buyer reach age 14 (first registration + 14 years), expect that buyer's winter, road-maintenance or refuse vehicle tender (CPV 34143*, 341444*, 341445*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2025-10-29.  
  **Happened** 2025-01-31, 361 days later: Ředitelství silnic a dálnic s. p., Nákup techniky pro vykonávání zimní údržby (Sypače). [ted:67008-2025](https://ted.europa.eu/en/notice/-/detail/67008-2025)

Signals with no tender (false alarms): 2024-07-12 Dopravní podnik hl. m. Prahy, akciová společnost (CZ-MUNICIPAL-00005886-2012); 2024-02-05 Technické služby města Duchcova, s.r.o. (CZ-MUNICIPAL-25410784-2011); 2024-02-05 Vodovody a kanalizace Pardubice, a.s. (CZ-MUNICIPAL-60108631-2010).
Tenders with no signal (misses): [ted:818087-2026](https://ted.europa.eu/en/notice/-/detail/818087-2026) 2026-11-25; [ted:808257-2026](https://ted.europa.eu/en/notice/-/detail/808257-2026) 2026-11-20; [ted:774648-2026](https://ted.europa.eu/en/notice/-/detail/774648-2026) 2026-11-06.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

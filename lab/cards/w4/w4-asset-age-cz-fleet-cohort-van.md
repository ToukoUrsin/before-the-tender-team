# PARTIAL: Czechia: vans reaching their usual exit age in a public buyer's fleet (national vehicle register, open data)

**Idea.** The Czech vehicle register lists every vehicle with its first-registration date and its operator's registration number. For every vehicle kind we measured the age at which vehicles leave public fleets. When a group of 2 or more vehicles of one kind, registered in the same year and operated by one public buyer, reaches that age, the buyer should publish a purchase tender for that kind.
**Rule.** If 2 or more vans, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for vans (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Registr silničních vozidel, otevřená data (Ministry of Transport CZ): Vozidla - technické údaje + Vlastník a provozovatel vozidla

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.55 (95% interval 0.82 to 2.92) over a baseline of 30%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.99 (95% interval 1.03 to 3.85) over a baseline of 16%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 355 in the file, 61 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 20 of 61 (95% interval 22% to 45%) |
| Baseline 1: same organisations, random days away from the signal's own window | 30% (organisation level; after the signal: 47%; n=32) |
| Baseline 2: matched organisations without the signal | 16% (115 control organisations) |
| Same organisations, same length of time just before the signal | 31% |
| Lift over random days | 1.55 (95% interval 0.82 to 2.92) |
| Lift over matched organisations | 1.99 (95% interval 1.03 to 3.85) |
| Lead time (signal to tender) | median 247.5 days; middle half 65.0 to 356.5; 75% at least 30 days ahead (n=20) |
| Real tenders in scope | 1044; caught 74 (7.1%); missed 970 |
| Of those in Viran's dataset | 4 in scope, 0 caught |

## What to tune: minimum cohort size (confidence = vehicles in the cohort / 10, capped at 1): 10+, 5+, 2+
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 20 | 55% (11) | 5.6% (58 of 1044) | 1.31 |
| balanced | 0.5 | 61 | 33% (20) | 7.1% (74 of 1044) | 1.55 |
| wide | 0.0 | 246 | 16% (40) | 15% (154 of 1044) | 1.54 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 61 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 22% to 45% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.55 (95% interval 0.82 to 2.92) over a baseline of 30%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.99 (95% interval 1.03 to 3.85) over a baseline of 16%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 247.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-05: before 27% (11 of 41), after 45% (9 of 20)

## Leakage
- Signals with any linked tender: 67. Tender on or before the signal (and none after): 6. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 355. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-05: before 27% (11 of 41), after 45% (9 of 20). Holds.

## Organisations
- 207 organisations in the signals, 207 found as buyers in the corpus (21 exact name, 0 by name inside name, 0 by key words, 186 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-05: Pražské služby, a.s., 9 vehicles of kind 'van' first registered 2013 (MERCEDES-BENZ SPRINTER 313 CDI/S FG) operated by Pražské služby, a.s.; they reach age 12 in 2025 (CZ-VAN-60194120-2013). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more vans, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for vans (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2025-10-29.  
  **Happened** 2024-10-02, 240 days later: Pražské služby, a.s., Dodávka užitkových a nákladních vozidel. [ted:593660-2024](https://ted.europa.eu/en/notice/-/detail/593660-2024)
- **Saw** 2024-02-05: ČEZ Distribuce, a. s., 11 vehicles of kind 'van' first registered 2012 (MERCEDES-BENZ G 300 CDI) operated by ČEZ Distribuce, a. s.; they reach age 12 in 2024 (CZ-VAN-24729035-2012). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more vans, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for vans (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2024-10-29.  
  **Happened** 2024-02-29, 24 days later: ČEZ, a. s., Montážní plošiny. [ted:126127-2024](https://ted.europa.eu/en/notice/-/detail/126127-2024)
- **Saw** 2024-07-12: Letiště Praha, a. s., 6 vehicles of kind 'van' first registered 2014 (RENAULT MASTER) operated by Letiště Praha, a. s.; they reach age 12 in 2026 (CZ-VAN-28244532-2014). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more vans, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for vans (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2024-08-07, 26 days later: Správa železnic, státní organizace, Pořízení užitkových vozidel 2024 - 2025. [ted:474347-2024](https://ted.europa.eu/en/notice/-/detail/474347-2024)
- **Saw** 2024-07-12: Správa a údržba silnic Jihočeského kraje, 7 vehicles of kind 'van' first registered 2014 (ŠKODA PRAKTIK) operated by Správa a údržba silnic Jihočeského kraje; they reach age 12 in 2026 (CZ-VAN-70971641-2014). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more vans, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for vans (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2025-05-28, 320 days later: Správa a údržba silnic Jihočeského kraje, Dodávka lehkých nákladních automobilů. [ted:343169-2025](https://ted.europa.eu/en/notice/-/detail/343169-2025)
- **Saw** 2024-07-12: Revitrans, a.s., 15 vehicles of kind 'van' first registered 2014 (VOLKSWAGEN AMAROK) operated by Revitrans, a.s.; they reach age 12 in 2026 (CZ-VAN-25028197-2014). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more vans, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for vans (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2026-03-18, 614 days later: Revitrans, a.s., NÁKUP KOLOVÝCH VOZIDEL NÁKLADNÍCH.. [ted:187401-2026](https://ted.europa.eu/en/notice/-/detail/187401-2026)

Signals with no tender (false alarms): 2024-02-05 TŘINECKÉ ŽELEZÁRNY, a. s. (CZ-VAN-18050646-2012); 2024-02-05 Brněnské vodárny a kanalizace, a.s. (CZ-VAN-46347275-2013); 2024-02-05 ČEPRO, a.s. (CZ-VAN-60193531-2012).
Tenders with no signal (misses): [ted:828116-2026](https://ted.europa.eu/en/notice/-/detail/828116-2026) 2026-11-27; [ted:820650-2026](https://ted.europa.eu/en/notice/-/detail/820650-2026) 2026-11-26; [ted:821117-2026](https://ted.europa.eu/en/notice/-/detail/821117-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

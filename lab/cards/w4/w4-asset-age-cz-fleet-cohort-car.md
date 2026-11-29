# PARTIAL: Czechia: passenger cars reaching their usual exit age in a public buyer's fleet (national vehicle register, open data)

**Idea.** The Czech vehicle register lists every vehicle with its first-registration date and its operator's registration number. For every vehicle kind we measured the age at which vehicles leave public fleets. When a group of 2 or more vehicles of one kind, registered in the same year and operated by one public buyer, reaches that age, the buyer should publish a purchase tender for that kind.
**Rule.** If 2 or more passenger cars, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for passenger cars (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Registr silničních vozidel, otevřená data (Ministry of Transport CZ): Vozidla - technické údaje + Vlastník a provozovatel vozidla

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.22 (95% interval 0.90 to 1.67) over a baseline of 26%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.32 (95% interval 0.99 to 1.75) over a baseline of 20%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 1498 in the file, 318 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 26%: 84 of 318 (95% interval 22% to 32%) |
| Baseline 1: same organisations, random days away from the signal's own window | 26% (organisation level; after the signal: 32%; n=198) |
| Baseline 2: matched organisations without the signal | 20% (79 control organisations) |
| Same organisations, same length of time just before the signal | 26% |
| Lift over random days | 1.22 (95% interval 0.90 to 1.67) |
| Lift over matched organisations | 1.32 (95% interval 0.99 to 1.75) |
| Lead time (signal to tender) | median 97.0 days; middle half 35.0 to 356.2; 95% at least 30 days ahead (n=84) |
| Real tenders in scope | 1543; caught 265 (17%); missed 1278 |
| Of those in Viran's dataset | 6 in scope, 0 caught |

## What to tune: minimum cohort size (confidence = vehicles in the cohort / 10, capped at 1): 10+, 5+, 2+
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 106 | 37% (39) | 11% (177 of 1543) | 1.34 |
| balanced | 0.5 | 318 | 26% (84) | 17% (265 of 1543) | 1.22 |
| wide | 0.0 | 1057 | 15% (161) | 22% (339 of 1543) | 1.13 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 318 scoreable signals (need 30)
- PASS **hit rate**: 26%, 95% interval 22% to 32% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.22 (95% interval 0.90 to 1.67) over a baseline of 26%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.32 (95% interval 0.99 to 1.75) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 97.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-05: before 26% (49 of 189), after 27% (35 of 129)

## Leakage
- Signals with any linked tender: 242. Tender on or before the signal (and none after): 31. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 1498. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-05: before 26% (49 of 189), after 27% (35 of 129). Holds.

## Organisations
- 788 organisations in the signals, 788 found as buyers in the corpus (60 exact name, 0 by name inside name, 0 by key words, 728 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-05: Správa železnic, státní organizace, 15 vehicles of kind 'car' first registered 2014 (ŠKODA FABIA) operated by Správa železnic, státní organizace; they reach age 10 in 2024 (CZ-CAR-70994234-2014). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more passenger cars, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for passenger cars (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2024-10-29.  
  **Happened** 2024-03-11, 35 days later: Výzkumný ústav lesního hospodářství a myslivosti, v. v. i., Centrální nákup osobních vozidel - kategorie 4A nafta automat. [ted:146113-2024](https://ted.europa.eu/en/notice/-/detail/146113-2024)
- **Saw** 2024-02-05: Česká republika - Kancelář Poslanecké sněmovny, 6 vehicles of kind 'car' first registered 2015 (ŠKODA OCTAVIA) operated by Česká republika - Kancelář Poslanecké sněmovny; they reach age 10 in 2025 (CZ-CAR-00006572-2015). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more passenger cars, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for passenger cars (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2025-10-29.  
  **Happened** 2024-03-08, 32 days later: Ředitelství silnic a dálnic s. p., Centrální nákup osobních vozidel – kategorie 3B nafta automat. [ted:141781-2024](https://ted.europa.eu/en/notice/-/detail/141781-2024)
- **Saw** 2024-07-12: Dopravní podnik hl. m. Prahy, akciová společnost, 27 vehicles of kind 'car' first registered 2016 (ŠKODA RAPID) operated by Dopravní podnik hl. m. Prahy, akciová společnost; they reach age 10 in 2026 (CZ-CAR-00005886-2016). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more passenger cars, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for passenger cars (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2024-10-14, 94 days later: Dopravní podnik hl. m. Prahy, akciová společnost, Dodávky osobních vozidel. [ted:618871-2024](https://ted.europa.eu/en/notice/-/detail/618871-2024)
- **Saw** 2024-07-12: Hasičský záchranný sbor Středočeského kraje, 14 vehicles of kind 'car' first registered 2016 (ŠKODA OCTAVIA) operated by Hasičský záchranný sbor Středočeského kraje; they reach age 10 in 2026 (CZ-CAR-70885371-2016). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more passenger cars, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for passenger cars (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2025-07-02, 355 days later: Hasičský záchranný sbor Středočeského kraje, Vozidla pro ZPP a ŠSCHL Kamenice (6 ks). [ted:429108-2025](https://ted.europa.eu/en/notice/-/detail/429108-2025)
- **Saw** 2024-07-12: SATT a.s., 5 vehicles of kind 'car' first registered 2016 (ŠKODA YETI) operated by SATT a.s.; they reach age 10 in 2026 (CZ-CAR-60749105-2016). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more passenger cars, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for passenger cars (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2026-03-17, 613 days later: SATT a.s., Pořízení elektromobilů. [ted:182078-2026](https://ted.europa.eu/en/notice/-/detail/182078-2026)

Signals with no tender (false alarms): 2024-07-12 VOP CZ, s.p. (CZ-CAR-00000493-2016); 2024-02-05 DEK a.s. (CZ-CAR-27636801-2015); 2024-02-05 SIGMA GROUP a.s. (CZ-CAR-60702001-2014).
Tenders with no signal (misses): [ted:825887-2026](https://ted.europa.eu/en/notice/-/detail/825887-2026) 2026-11-27; [ted:828116-2026](https://ted.europa.eu/en/notice/-/detail/828116-2026) 2026-11-27; [ted:820650-2026](https://ted.europa.eu/en/notice/-/detail/820650-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PARTIAL: Czechia: any vehicle kind reaching its usual exit age in a public buyer's fleet (national vehicle register, open data)

**Idea.** The Czech vehicle register lists every vehicle with its first-registration date and its operator's registration number. For every vehicle kind we measured the age at which vehicles leave public fleets. When a group of 2 or more vehicles of one kind, registered in the same year and operated by one public buyer, reaches that age, the buyer should publish a purchase tender for that kind.
**Rule.** If 2 or more vehicles of one kind, registered in the same year and operated by a Czech public buyer, reach that kind's usual exit age, expect the buyer's purchase tender for that kind (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Registr silničních vozidel, otevřená data (Ministry of Transport CZ): Vozidla - technické údaje + Vlastník a provozovatel vozidla

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.35 (95% interval 1.08 to 1.68) over a baseline of 28%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 2718 in the file, 552 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 183 of 552 (95% interval 29% to 37%) |
| Baseline 1: same organisations, random days away from the signal's own window | 28% (organisation level; after the signal: 38%; n=327) |
| Baseline 2: matched organisations without the signal | 20% (68 control organisations) |
| Same organisations, same length of time just before the signal | 29% |
| Lift over random days | 1.35 (95% interval 1.08 to 1.68) |
| Lift over matched organisations | 1.65 (95% interval 1.35 to 2.03) |
| Lead time (signal to tender) | median 165.0 days; middle half 35.0 to 339.0; 85% at least 30 days ahead (n=183) |
| Real tenders in scope | 1729; caught 614 (36%); missed 1115 |
| Of those in Viran's dataset | 8 in scope, 2 caught |

## What to tune: minimum cohort size (confidence = vehicles in the cohort / 10, capped at 1): 10+, 5+, 2+
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 178 | 45% (80) | 22% (374 of 1729) | 1.43 |
| balanced | 0.5 | 552 | 33% (183) | 36% (614 of 1729) | 1.35 |
| wide | 0.0 | 1925 | 19% (374) | 51% (886 of 1729) | 1.29 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 552 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 29% to 37% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.35 (95% interval 1.08 to 1.68) over a baseline of 28%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.65 (95% interval 1.35 to 2.03) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 165.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-05: before 31% (108 of 346), after 36% (75 of 206)

## Leakage
- Signals with any linked tender: 582. Tender on or before the signal (and none after): 62. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 10 (5.5%). Signals dated by an archive copy or an estimate: 2718. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-05: before 31% (108 of 346), after 36% (75 of 206). Holds.

## Organisations
- 925 organisations in the signals, 925 found as buyers in the corpus (64 exact name, 0 by name inside name, 0 by key words, 861 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-05: Pražské služby, a.s., 11 vehicles of kind 'municipal' first registered 2011 (BUCHER .) operated by Pražské služby, a.s.; they reach age 14 in 2025 (CZ-MUNICIPAL-60194120-2011). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more vehicles of one kind, registered in the same year and operated by a Czech public buyer, reach that kind's usual exit age, expect the buyer's purchase tender for that kind (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2025-10-29.  
  **Happened** 2024-07-19, 165 days later: Pražské služby, a.s., Nákladní vozidla pro komunální údržbu. [ted:434267-2024](https://ted.europa.eu/en/notice/-/detail/434267-2024)
- **Saw** 2024-02-05: Povodí Odry, státní podnik, 10 vehicles of kind 'car' first registered 2015 (ŠKODA YETI) operated by Povodí Odry, státní podnik; they reach age 10 in 2025 (CZ-CAR-70890021-2015). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more vehicles of one kind, registered in the same year and operated by a Czech public buyer, reach that kind's usual exit age, expect the buyer's purchase tender for that kind (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2025-10-29.  
  **Happened** 2024-03-11, 35 days later: Ředitelství silnic a dálnic s. p., Centrální nákup osobních vozidel – kategorie 1C nafta manuál. [ted:146336-2024](https://ted.europa.eu/en/notice/-/detail/146336-2024)
- **Saw** 2024-02-05: Správa a údržba silnic Jihočeského kraje, 17 vehicles of kind 'lorry' first registered 2006 (TATRA T815-280R45 19 270 4X4.2) operated by Správa a údržba silnic Jihočeského kraje; they reach age 19 in 2025 (CZ-LORRY-70971641-2006). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more vehicles of one kind, registered in the same year and operated by a Czech public buyer, reach that kind's usual exit age, expect the buyer's purchase tender for that kind (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2025-10-29.  
  **Happened** 2025-01-08, 338 days later: Správa a údržba silnic Jihočeského kraje, Dodávka automobilové techniky pro údržbu komunikací. [ted:9634-2025](https://ted.europa.eu/en/notice/-/detail/9634-2025)
- **Saw** 2024-07-12: Ministerstvo vnitra, 11 vehicles of kind 'car' first registered 2016 (ŠKODA OCTAVIA) operated by Ministerstvo vnitra; they reach age 10 in 2026 (CZ-CAR-00007064-2016). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more vehicles of one kind, registered in the same year and operated by a Czech public buyer, reach that kind's usual exit age, expect the buyer's purchase tender for that kind (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2024-07-31, 19 days later: Ministerstvo vnitra, „Rámcová dohoda na dodávky osobních silničních vozidel s hybridním pohonem“ – část 1, část 2 a část 3. [ted:460822-2024](https://ted.europa.eu/en/notice/-/detail/460822-2024)
- **Saw** 2024-07-12: Transdev Slezsko a.s., 7 vehicles of kind 'bus' first registered 2011 (IRISBUS CROSSWAY LOW ENTRY) operated by Transdev Slezsko a.s.; they reach age 15 in 2026 (CZ-BUS-45192081-2011). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more vehicles of one kind, registered in the same year and operated by a Czech public buyer, reach that kind's usual exit age, expect the buyer's purchase tender for that kind (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2025-12-30, 536 days later: Transdev Slezsko a.s., Nákup elektrobusů pro MHD Frýdek-Místek a Karviná. [ted:867798-2025](https://ted.europa.eu/en/notice/-/detail/867798-2025)

Signals with no tender (false alarms): 2024-07-12 VOP CZ, s.p. (CZ-CAR-00000493-2016); 2024-02-05 DEK a.s. (CZ-TRAILER-27636801-2006); 2024-02-05 LST a.s. (CZ-CAR-60706805-2015).
Tenders with no signal (misses): [ted:828116-2026](https://ted.europa.eu/en/notice/-/detail/828116-2026) 2026-11-27; [ted:820650-2026](https://ted.europa.eu/en/notice/-/detail/820650-2026) 2026-11-26; [ted:821543-2026](https://ted.europa.eu/en/notice/-/detail/821543-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

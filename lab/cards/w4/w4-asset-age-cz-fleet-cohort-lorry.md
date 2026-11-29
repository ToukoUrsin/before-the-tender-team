# PARTIAL: Czechia: lorries reaching their usual exit age in a public buyer's fleet (national vehicle register, open data)

**Idea.** The Czech vehicle register lists every vehicle with its first-registration date and its operator's registration number. For every vehicle kind we measured the age at which vehicles leave public fleets. When a group of 2 or more vehicles of one kind, registered in the same year and operated by one public buyer, reaches that age, the buyer should publish a purchase tender for that kind.
**Rule.** If 2 or more lorries, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for lorries (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Registr silničních vozidel, otevřená data (Ministry of Transport CZ): Vozidla - technické údaje + Vlastník a provozovatel vozidla

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.39 (95% interval 0.83 to 2.35) over a baseline of 44%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 204 in the file, 41 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 56%: 23 of 41 (95% interval 41% to 70%) |
| Baseline 1: same organisations, random days away from the signal's own window | 44% (organisation level; after the signal: 62%; n=26) |
| Baseline 2: matched organisations without the signal | 12% (101 control organisations) |
| Same organisations, same length of time just before the signal | 49% |
| Lift over random days | 1.39 (95% interval 0.83 to 2.35) |
| Lift over matched organisations | 4.43 (95% interval 1.91 to 10.27) |
| Lead time (signal to tender) | median 131.0 days; middle half 19.5 to 284.5; 74% at least 30 days ahead (n=23) |
| Real tenders in scope | 733; caught 96 (13%); missed 637 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: minimum cohort size (confidence = vehicles in the cohort / 10, capped at 1): 10+, 5+, 2+
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 14 | 50% (7) | 6.6% (48 of 733) | 1.55 |
| balanced | 0.5 | 41 | 56% (23) | 13% (96 of 733) | 1.39 |
| wide | 0.0 | 145 | 33% (48) | 22% (164 of 733) | 1.21 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 41 scoreable signals (need 30)
- PASS **hit rate**: 56%, 95% interval 41% to 70% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.39 (95% interval 0.83 to 2.35) over a baseline of 44%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.43 (95% interval 1.91 to 10.27) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 131.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-05: before 54% (13 of 24), after 59% (10 of 17)

## Leakage
- Signals with any linked tender: 71. Tender on or before the signal (and none after): 5. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (22%). Signals dated by an archive copy or an estimate: 204. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-05: before 54% (13 of 24), after 59% (10 of 17). Holds.

## Organisations
- 111 organisations in the signals, 111 found as buyers in the corpus (11 exact name, 0 by name inside name, 0 by key words, 100 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-05: EUROVIA CZ a.s., 8 vehicles of kind 'lorry' first registered 2006 (MERCEDES-BENZ ACTROS 3344 AK) operated by EUROVIA CZ a.s.; they reach age 19 in 2025 (CZ-LORRY-45274924-2006). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more lorries, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for lorries (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2025-10-29.  
  **Happened** 2024-02-09, 4 days later: Ředitelství silnic a dálnic s. p., Mechanizace zimní údržby - Manipulátor. [ted:85718-2024](https://ted.europa.eu/en/notice/-/detail/85718-2024)
- **Saw** 2024-07-12: Správa silnic Moravskoslezského kraje, příspěvková organizace, 8 vehicles of kind 'lorry' first registered 2007 (TATRA T815-220R45 19 280 4X4.2) operated by Správa silnic Moravskoslezského kraje, příspěvková organizace; they reach age 19 in 2026 (CZ-LORRY-00095711-2007). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more lorries, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for lorries (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2024-11-20, 131 days later: Správa silnic Moravskoslezského kraje, příspěvková organizace, Technologická vozidla Br a NJ. [ted:707527-2024](https://ted.europa.eu/en/notice/-/detail/707527-2024)
- **Saw** 2024-07-12: Pražské služby, a.s., 16 vehicles of kind 'lorry' first registered 2007 (MULTICAR FUMO) operated by Pražské služby, a.s.; they reach age 19 in 2026 (CZ-LORRY-60194120-2007). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more lorries, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for lorries (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2024-07-19, 7 days later: Pražské služby, a.s., Speciální vozidla pro komunální údržbu. [ted:435908-2024](https://ted.europa.eu/en/notice/-/detail/435908-2024)
- **Saw** 2024-07-12: Správa a údržba silnic Plzeňského kraje, příspěvková organizace, 8 vehicles of kind 'lorry' first registered 2007 (MERCEDES-BENZ VARIO 813 D DK) operated by Správa a údržba silnic Plzeňského kraje, příspěvková organizace; they reach age 19 in 2026 (CZ-LORRY-72053119-2007). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more lorries, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for lorries (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2025-02-28, 231 days later: Správa a údržba silnic Plzeňského kraje, příspěvková organizace, Nákladní automobily - nosiče výměnných nástaveb pro SÚSPK (2025). [ted:133848-2025](https://ted.europa.eu/en/notice/-/detail/133848-2025)
- **Saw** 2024-07-12: EUROVIA CZ a.s., 20 vehicles of kind 'lorry' first registered 2007 (TATRA T815-230R25 28 325 6X6.2) operated by EUROVIA CZ a.s.; they reach age 19 in 2026 (CZ-LORRY-45274924-2007). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If 2 or more lorries, registered in the same year and operated by a Czech public buyer, reach their usual exit age, expect the buyer's purchase tender for lorries (vehicle CPV 341*, 342*, 3441*, 34622*, 167* and the kind named in the text) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2025-09-19, 434 days later: Ředitelství silnic a dálnic s. p., Nákladní automobily SSÚD Poruba, SSÚD Lubenec. [ted:613918-2025](https://ted.europa.eu/en/notice/-/detail/613918-2025)

Signals with no tender (false alarms): 2024-02-05 Vězeňská služba České republiky (CZ-LORRY-00212423-2005); 2024-02-05 Sev.en Inntech a.s. (CZ-LORRY-28727932-2006); 2024-02-05 MADETA a. s. (CZ-LORRY-63275635-2006).
Tenders with no signal (misses): [ted:821117-2026](https://ted.europa.eu/en/notice/-/detail/821117-2026) 2026-11-26; [ted:821543-2026](https://ted.europa.eu/en/notice/-/detail/821543-2026) 2026-11-26; [ted:820145-2026](https://ted.europa.eu/en/notice/-/detail/820145-2026) 2026-11-25.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

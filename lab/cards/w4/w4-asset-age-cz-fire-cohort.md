# PARTIAL: Czechia: fire engines reaching replacement age in a public buyer's fleet (national vehicle register, open data)

**Idea.** The Czech vehicle register lists every vehicle with its first-registration date and, for organisations, the owner's registration number; when a group of fire engines registered in the same year reaches the age at which such vehicles usually leave a public fleet (18 years, measured), that buyer should publish a replacement tender.
**Rule.** If fire engines operated by a Czech public buyer reach age 18 (first registration + 18 years), expect that buyer's fire-fighting vehicle tender (CPV 341442*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Registr silničních vozidel, otevřená data (Ministry of Transport CZ): Vozidla - technické údaje + Vlastník a provozovatel vozidla

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.47 (95% interval 0.83 to 2.62) over a baseline of 15%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.93 (95% interval 0.62 to 1.42) over a baseline of 20%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 246 in the file, 183 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 34 of 183 (95% interval 14% to 25%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 22%; n=104) |
| Baseline 2: matched organisations without the signal | 20% (28 control organisations) |
| Same organisations, same length of time just before the signal | 17% |
| Lift over random days | 1.47 (95% interval 0.83 to 2.62) |
| Lift over matched organisations | 0.93 (95% interval 0.62 to 1.42) |
| Lead time (signal to tender) | median 115.0 days; middle half 71.8 to 252.0; 85% at least 30 days ahead (n=34) |
| Real tenders in scope | 62; caught 57 (92%); missed 5 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: minimum cohort size (confidence = vehicles in the cohort / 4, capped at 1)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.5 | 34 | 35% (12) | 37% (23 of 62) | 1.39 |
| balanced | 0.25 | 183 | 19% (34) | 92% (57 of 62) | 1.47 |
| wide | 0.0 | 183 | 19% (34) | 92% (57 of 62) | 1.47 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 183 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 14% to 25% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.47 (95% interval 0.83 to 2.62) over a baseline of 15%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.93 (95% interval 0.62 to 1.42) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 115.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-05: before 19% (23 of 124), after 19% (11 of 59)

## Leakage
- Signals with any linked tender: 53. Tender on or before the signal (and none after): 7. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (8.8%). Signals dated by an archive copy or an estimate: 246. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-05: before 19% (23 of 124), after 19% (11 of 59). Holds.

## Organisations
- 191 organisations in the signals, 191 found as buyers in the corpus (12 exact name, 0 by name inside name, 0 by key words, 179 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-05: Město Mohelnice, 1 fire engines first registered 2007 (TATRA T815-230R55 19 325 4X4.2) operated by Město Mohelnice; they reach age 18 in 2025 (CZ-FIRE-00303038-2007). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If fire engines operated by a Czech public buyer reach age 18 (first registration + 18 years), expect that buyer's fire-fighting vehicle tender (CPV 341442*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2025-10-29.  
  **Happened** 2024-04-15, 70 days later: Město Mohelnice, Cisternová automobilová stříkačka pro JPO II Mohelnice. [ted:219373-2024](https://ted.europa.eu/en/notice/-/detail/219373-2024)
- **Saw** 2024-02-05: Hasičský záchranný sbor Kraje Vysočina, 1 fire engines first registered 2006 (TATRA T815-290R55 18 300 4X4.2) operated by Hasičský záchranný sbor Kraje Vysočina; they reach age 18 in 2024 (CZ-FIRE-70885184-2006). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If fire engines operated by a Czech public buyer reach age 18 (first registration + 18 years), expect that buyer's fire-fighting vehicle tender (CPV 341442*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2024-10-29.  
  **Happened** 2024-10-14, 252 days later: Hasičský záchranný sbor Plzeňského kraje, Vyprošťovací automobily hmotnostní kategorie S. [ted:620281-2024](https://ted.europa.eu/en/notice/-/detail/620281-2024)
- **Saw** 2024-07-12: Městská část Praha 17, 1 fire engines first registered 2008 (MAN TGM 18.330 4X4 BB) operated by Městská část Praha 17; they reach age 18 in 2026 (CZ-FIRE-00231223-2008). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If fire engines operated by a Czech public buyer reach age 18 (first registration + 18 years), expect that buyer's fire-fighting vehicle tender (CPV 341442*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2024-10-28, 108 days later: Městská část Praha 17, Dodávka cisternové automobilové stříkačky pro Městskou část Praha 17. [ted:652969-2024](https://ted.europa.eu/en/notice/-/detail/652969-2024)
- **Saw** 2024-07-12: Městská část Praha 13, 2 fire engines first registered 2008 (MAN TGM 18.330 4X4 BB) operated by Městská část Praha 13; they reach age 18 in 2026 (CZ-FIRE-00241687-2008). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If fire engines operated by a Czech public buyer reach age 18 (first registration + 18 years), expect that buyer's fire-fighting vehicle tender (CPV 341442*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2024-08-01, 20 days later: Městská část Praha 13, Dodávka hasičského vozidla CAS 20. [ted:462174-2024](https://ted.europa.eu/en/notice/-/detail/462174-2024)
- **Saw** 2024-07-12: STATUTÁRNÍ MĚSTO LIBEREC, 1 fire engines first registered 2008 (TATRA T815-230R55 19 325 4X4.2) operated by STATUTÁRNÍ MĚSTO LIBEREC; they reach age 18 in 2026 (CZ-FIRE-00262978-2008). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If fire engines operated by a Czech public buyer reach age 18 (first registration + 18 years), expect that buyer's fire-fighting vehicle tender (CPV 341442*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2025-08-07, 391 days later: STATUTÁRNÍ MĚSTO LIBEREC, Dodávka cisternové automobilové stříkačky pro JSDH Krásná Studánka. [ted:518612-2025](https://ted.europa.eu/en/notice/-/detail/518612-2025)

Signals with no tender (false alarms): 2024-07-12 Statutární město Plzeň (CZ-FIRE-00075370-2008); 2024-02-05 Město Frýdlant (CZ-FIRE-00262781-2006); 2024-02-05 Obec Staré Hamry (CZ-FIRE-00297241-2007).
Tenders with no signal (misses): [ted:393463-2025](https://ted.europa.eu/en/notice/-/detail/393463-2025) 2025-06-18; [ted:243523-2025](https://ted.europa.eu/en/notice/-/detail/243523-2025) 2025-04-15; [ted:755277-2024](https://ted.europa.eu/en/notice/-/detail/755277-2024) 2024-12-11.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

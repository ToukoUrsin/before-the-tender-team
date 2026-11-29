# DEAD: Czechia: ambulances reaching replacement age in a public buyer's fleet (national vehicle register, open data)

**Idea.** The Czech vehicle register lists every vehicle with its first-registration date and, for organisations, the owner's registration number; when a group of ambulances registered in the same year reaches the age at which such vehicles usually leave a public fleet (12 years, measured), that buyer should publish a replacement tender.
**Rule.** If ambulances operated by a Czech public buyer reach age 12 (first registration + 12 years), expect that buyer's ambulance / emergency vehicle tender (CPV 341141*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Registr silničních vozidel, otevřená data (Ministry of Transport CZ): Vozidla - technické údaje + Vlastník a provozovatel vozidla

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.00, interval 0.75 to 1.34, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 128 in the file, 10 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 90%: 9 of 10 (95% interval 60% to 98%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=6) |
| Baseline 2: matched organisations without the signal | 72% (17 control organisations) |
| Same organisations, same length of time just before the signal | 90% |
| Lift over random days | 1.00 (95% interval 0.75 to 1.34) |
| Lift over matched organisations | 1.23 (95% interval 0.78 to 1.94) |
| Lead time (signal to tender) | median 187.0 days; middle half 97.0 to 263.0; 78% at least 30 days ahead (n=9) |
| Real tenders in scope | 123; caught 47 (38%); missed 76 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: minimum cohort size (confidence = vehicles in the cohort / 20, capped at 1)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.5 | 3 | 67% (2) | 21% (26 of 123) | 1.00 |
| balanced | 0.25 | 10 | 90% (9) | 38% (47 of 123) | 1.00 |
| wide | 0.0 | 92 | 39% (36) | 85% (105 of 123) | 1.20 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 10 scoreable signals (need 30)
- PASS **hit rate**: 90%, 95% interval 60% to 98% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.75 to 1.34) over a baseline of 100%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.23 (95% interval 0.78 to 1.94) over a baseline of 72%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 187.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-07-12: before 90% (9 of 10), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 62. Tender on or before the signal (and none after): 9. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 128. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-07-12: before 90% (9 of 10), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 71 organisations in the signals, 71 found as buyers in the corpus (6 exact name, 0 by name inside name, 0 by key words, 65 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-05: Zdravotnická záchranná služba hlavního města Prahy, 6 ambulances first registered 2012 (MERCEDES-BENZ SPRINTER 519 CDI) operated by Zdravotnická záchranná služba hlavního města Prahy; they reach age 12 in 2024 (CZ-AMBULANCE-00638927-2012). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If ambulances operated by a Czech public buyer reach age 12 (first registration + 12 years), expect that buyer's ambulance / emergency vehicle tender (CPV 341141*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2024-10-29.  
  **Happened** 2024-02-13, 8 days later: Zdravotnická záchranná služba hl. m. Prahy, Sanitní vozidla RZP. [ted:92265-2024](https://ted.europa.eu/en/notice/-/detail/92265-2024)
- **Saw** 2024-07-12: Zdravotnická záchranná služba Moravskoslezského kraje, příspěvková organizace, 7 ambulances first registered 2014 (VOLKSWAGEN TRANSPORTER) operated by Zdravotnická záchranná služba Moravskoslezského kraje, příspěvková organizace; they reach age 12 in 2026 (CZ-AMBULANCE-48804525-2014). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If ambulances operated by a Czech public buyer reach age 12 (first registration + 12 years), expect that buyer's ambulance / emergency vehicle tender (CPV 341141*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2025-01-15, 187 days later: Zdravotnická záchranná služba Moravskoslezského kraje, příspěvková organizace, Dodání sanitních vozidel. [ted:28430-2025](https://ted.europa.eu/en/notice/-/detail/28430-2025)
- **Saw** 2024-07-12: Zdravotnická záchranná služba Zlínského kraje, příspěvková organizace, 6 ambulances first registered 2014 (VOLKSWAGEN FD SERVIS AMBULANCE) operated by Zdravotnická záchranná služba Zlínského kraje, příspěvková organizace; they reach age 12 in 2026 (CZ-AMBULANCE-62182137-2014). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If ambulances operated by a Czech public buyer reach age 12 (first registration + 12 years), expect that buyer's ambulance / emergency vehicle tender (CPV 341141*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2024-10-17, 97 days later: Zdravotnická záchranná služba Zlínského kraje, příspěvková organizace, ZZS ZK – sanitní vozidla 2024. [ted:629520-2024](https://ted.europa.eu/en/notice/-/detail/629520-2024)
- **Saw** 2024-07-12: Zdravotnická záchranná služba Pardubického kraje, 5 ambulances first registered 2014 (VOLKSWAGEN TRANSPORTER) operated by Zdravotnická záchranná služba Pardubického kraje; they reach age 12 in 2026 (CZ-AMBULANCE-69172196-2014). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If ambulances operated by a Czech public buyer reach age 12 (first registration + 12 years), expect that buyer's ambulance / emergency vehicle tender (CPV 341141*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2025-04-01, 263 days later: Zdravotnická záchranná služba Pardubického kraje, ZZS Pardubického kraje – Speciální sanitní vozidlo typ C 2025. [ted:209444-2025](https://ted.europa.eu/en/notice/-/detail/209444-2025)
- **Saw** 2024-07-12: Zdravotnická záchranná služba Plzeňského kraje, příspěvková organizace, 6 ambulances first registered 2014 (VOLKSWAGEN TRANSPORTER D.3 SERVIS AMBULANCE) operated by Zdravotnická záchranná služba Plzeňského kraje, příspěvková organizace; they reach age 12 in 2026 (CZ-AMBULANCE-45333009-2014). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If ambulances operated by a Czech public buyer reach age 12 (first registration + 12 years), expect that buyer's ambulance / emergency vehicle tender (CPV 341141*) between 24 months before and 4 months after that date. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-10-29.  
  **Happened** 2025-04-17, 279 days later: Zdravotnická záchranná služba Plzeňského kraje, příspěvková organizace, Vozidla pro ZZS PK 2025. [ted:252831-2025](https://ted.europa.eu/en/notice/-/detail/252831-2025)

Signals with no tender (false alarms): 2024-02-05 Vězeňská služba České republiky (CZ-AMBULANCE-00212423-2012).
Tenders with no signal (misses): [ted:777663-2026](https://ted.europa.eu/en/notice/-/detail/777663-2026) 2026-11-09; [ted:765262-2026](https://ted.europa.eu/en/notice/-/detail/765262-2026) 2026-11-04; [ted:671308-2026](https://ted.europa.eu/en/notice/-/detail/671308-2026) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

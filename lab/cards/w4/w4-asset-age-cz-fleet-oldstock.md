# PARTIAL: Czechia: public buyers ranked by number of vehicles older than the usual exit age, any vehicle kind (national vehicle register, open data)

**Idea.** For each public buyer and vehicle kind the register gives the number of vehicles that are already older than the age at which such vehicles usually leave public fleets. Buyers with many such vehicles should publish a purchase tender for that kind within a year; buyers with few should not.
**Rule.** If a Czech public buyer has 20 or more vehicles of one kind older than that kind's usual exit age, expect its purchase tender for that kind within 12 months. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Registr silničních vozidel, otevřená data (Ministry of Transport CZ): Vozidla - technické údaje + Vlastník a provozovatel vozidla

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.31 (95% interval 1.13 to 1.52) over a baseline of 12%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 5602 in the file, 2304 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 349 of 2304 (95% interval 14% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 15%; n=2304) |
| Baseline 2: matched organisations without the signal | 6.3% (53 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 1.31 (95% interval 1.13 to 1.52) |
| Lift over matched organisations | 2.40 (95% interval 2.00 to 2.89) |
| Lead time (signal to tender) | median 127.0 days; middle half 50.0 to 226.0; 86% at least 30 days ahead (n=349) |
| Real tenders in scope | 1967; caught 988 (50%); missed 979 |
| Of those in Viran's dataset | 8 in scope, 4 caught |

## What to tune: number of vehicles older than the exit age (confidence = that number / 20, capped at 1): 20+, 5+, any
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 557 | 27% (152) | 27% (532 of 1967) | 1.36 |
| balanced | 0.25 | 2304 | 15% (349) | 50% (988 of 1967) | 1.31 |
| wide | 0.0 | 3718 | 13% (485) | 63% (1230 of 1967) | 1.21 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2304 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 14% to 17% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.31 (95% interval 1.13 to 1.52) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.40 (95% interval 2.00 to 2.89) over a baseline of 6.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 127.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-05: before 16% (179 of 1141), after 15% (170 of 1163)

## Leakage
- Signals with any linked tender: 672. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 17 (4.9%). Signals dated by an archive copy or an estimate: 5602. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-02-05: before 16% (179 of 1141), after 15% (170 of 1163). Holds.

## Organisations
- 990 organisations in the signals, 990 found as buyers in the corpus (68 exact name, 0 by name inside name, 0 by key words, 922 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-05: Olomoucký kraj, 11 of 39 vehicles of kind 'car' operated by Olomoucký kraj are older than 10 years on 2024-02-05 (CZ-OLD-CAR-60609460-2024). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If a Czech public buyer has 20 or more vehicles of one kind older than that kind's usual exit age, expect its purchase tender for that kind within 12 months. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2025-02-04.  
  **Happened** 2024-03-26, 50 days later: Olomoucký kraj, Nákup motorových vozidel pro KÚOK. [ted:180202-2024](https://ted.europa.eu/en/notice/-/detail/180202-2024)
- **Saw** 2024-02-05: Dopravní podnik Ostrava a.s., 5 of 28 vehicles of kind 'lorry' operated by Dopravní podnik Ostrava a.s. are older than 19 years on 2024-02-05 (CZ-OLD-LORRY-61974757-2024). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If a Czech public buyer has 20 or more vehicles of one kind older than that kind's usual exit age, expect its purchase tender for that kind within 12 months. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2025-02-04.  
  **Happened** 2024-11-20, 289 days later: Správa silnic Moravskoslezského kraje, příspěvková organizace, Technologická vozidla Br a NJ. [ted:707527-2024](https://ted.europa.eu/en/notice/-/detail/707527-2024)
- **Saw** 2025-02-05: Dopravní podnik města Brna, a.s., 9 of 347 vehicles of kind 'bus' operated by Dopravní podnik města Brna, a.s. are older than 15 years on 2025-02-05 (CZ-OLD-BUS-25508881-2025). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If a Czech public buyer has 20 or more vehicles of one kind older than that kind's usual exit age, expect its purchase tender for that kind within 12 months. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-02-05.  
  **Happened** 2025-06-12, 127 days later: Dopravní podnik města Brna, a.s., Dodávka 37 ks kloubových nízkopodlažních autobusů. [ted:378924-2025](https://ted.europa.eu/en/notice/-/detail/378924-2025)
- **Saw** 2025-02-05: Ředitelství silnic a dálnic s. p., 108 of 556 vehicles of kind 'lorry' operated by Ředitelství silnic a dálnic s. p. are older than 19 years on 2025-02-05 (CZ-OLD-LORRY-65993390-2025). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If a Czech public buyer has 20 or more vehicles of one kind older than that kind's usual exit age, expect its purchase tender for that kind within 12 months. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-02-05.  
  **Happened** 2025-09-19, 226 days later: Ředitelství silnic a dálnic s. p., Nákladní automobily SSÚD Poruba, SSÚD Lubenec. [ted:613918-2025](https://ted.europa.eu/en/notice/-/detail/613918-2025)
- **Saw** 2025-02-05: Dopravní podnik Ostrava a.s., 23 of 48 vehicles of kind 'car' operated by Dopravní podnik Ostrava a.s. are older than 10 years on 2025-02-05 (CZ-OLD-CAR-61974757-2025). [source](https://download.dataovozidlech.cz/vypiszregistru/vlastnikprovozovatelvozidla)  
  **Predicted** If a Czech public buyer has 20 or more vehicles of one kind older than that kind's usual exit age, expect its purchase tender for that kind within 12 months. Back-test on fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04. Window closes 2026-02-05.  
  **Happened** 2025-02-26, 21 days later: Správa silnic Moravskoslezského kraje, příspěvková organizace, Osobní automobily. [ted:127071-2025](https://ted.europa.eu/en/notice/-/detail/127071-2025)

Signals with no tender (false alarms): 2025-02-05 Vojenské lesy a statky ČR, s.p. (CZ-OLD-TRAILER-00000205-2025); 2025-02-05 Služby města Pardubic a.s. (CZ-OLD-LORRY-25262572-2025); 2025-02-05 Nemocnice AGEL Třinec-Podlesí a.s. (CZ-OLD-CAR-48401129-2025).
Tenders with no signal (misses): [ted:828116-2026](https://ted.europa.eu/en/notice/-/detail/828116-2026) 2026-11-27; [ted:820650-2026](https://ted.europa.eu/en/notice/-/detail/820650-2026) 2026-11-26; [ted:821543-2026](https://ted.europa.eu/en/notice/-/detail/821543-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

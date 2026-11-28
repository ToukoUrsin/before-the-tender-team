# DEAD: Finland: Research Council research grants of EUR 300k+ (not infrastructure grants), then a lab-equipment tender

**Idea.** A Finnish university group that has just won a large Research Council grant will need instruments, so the university tenders laboratory equipment within a year and a half.
**Rule.** If a Finnish university, research institute or hospital receives a Research Council of Finland research grant with its own share of EUR 500,000 or more, expect that organisation to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) 30 to 540 days after the decision.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** research.fi funding API, funder Research Council of Finland (Suomen Akatemia), all funding types except 80 "Research infrastructure"

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.02, interval 0.99 to 1.04, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 95% of random days are followed by one inside the window, so the best possible lift is 1.05 and the measured one is 1.02

| | |
|---|---|
| Signals | 1756 in the file, 669 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 97%: 647 of 669 (95% interval 95% to 98%) |
| Baseline 1: same organisations, random days away from the signal's own window | 95% (organisation level; after the signal: 97%; n=669) |
| Baseline 2: matched organisations without the signal | 50% (70 control organisations) |
| Same organisations, same length of time just before the signal | 96% |
| Lift over random days | 1.02 (95% interval 0.99 to 1.04) |
| Lift over matched organisations | 1.94 (95% interval 1.80 to 2.10) |
| Lead time (signal to tender) | median 83.0 days; middle half 58.0 to 125.0; 100% at least 30 days ahead (n=647) |
| Real tenders in scope | 1844; caught 836 (45%); missed 1008 |
| Of those in Viran's dataset | 240 in scope, 185 caught |

## What to tune: smallest grant share we act on (EUR)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1000000 | 71 | 97% (69) | 15% (278 of 1844) | 1.02 |
| balanced | 500000 | 669 | 97% (647) | 45% (836 of 1844) | 1.02 |
| wide | 300000 | 1131 | 96% (1082) | 78% (1447 of 1844) | 1.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 669 scoreable signals (need 30)
- PASS **hit rate**: 97%, 95% interval 95% to 98% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.02 (95% interval 0.99 to 1.04) over a baseline of 95%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 1.94 (95% interval 1.80 to 2.10) over a baseline of 50%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 83.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-13: before 97% (598 of 616), after 92% (49 of 53)

## Leakage
- Signals with any linked tender: 1669. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-06-13: before 97% (598 of 616), after 92% (49 of 53). Holds.

## Organisations
- 53 organisations in the signals, 40 found as buyers in the corpus (36 exact name, 3 by name inside name, 1 by key words, 0 by national id); 13 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-05-03: Helsingin yliopisto, Research Council of Finland, Academy research fellows: Long Live the King! Ageing, sedentarity and fasting: what can King penguins tell us? (RCF-354649). [source](https://research.fi/en/results/funding/77826)  
  **Predicted** If a Finnish university, research institute or hospital receives a Research Council of Finland research grant with its own share of EUR 500,000 or more, expect that organisation to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) 30 to 540 days after the decision. Window closes 2024-10-24.  
  **Happened** 2023-06-30, 58 days later: Helsingin yliopisto, Laboratoriotarvikkeiden, kemikaalien ja eläinsairaalan tarvikkeiden puitejärjestely. [ted:394605-2023](https://ted.europa.eu/en/notice/-/detail/394605-2023)
- **Saw** 2023-05-10: Jyväskylän yliopisto, Research Council of Finland, Academy research fellows: Data representations and the rise of workplace surveillance and monitoring. (RCF-356143). [source](https://research.fi/en/results/funding/77863)  
  **Predicted** If a Finnish university, research institute or hospital receives a Research Council of Finland research grant with its own share of EUR 500,000 or more, expect that organisation to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) 30 to 540 days after the decision. Window closes 2024-10-31.  
  **Happened** 2023-12-20, 224 days later: Jyväskylän yliopisto, High-resolution mass spectrometer (MS/MS) equipped with electrospray ion source and ultra high-performance liquid chromatographic (UHPLC) inlet. [ted:773833-2023](https://ted.europa.eu/en/notice/-/detail/773833-2023)
- **Saw** 2023-09-11: Helsingin yliopisto, Research Council of Finland, Strategic Research Funding: Pathways out of Energy Crises to a Resilient and Just Energy System – PHOENIX (RCF-358972). [source](https://research.fi/en/results/funding/78835)  
  **Predicted** If a Finnish university, research institute or hospital receives a Research Council of Finland research grant with its own share of EUR 500,000 or more, expect that organisation to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) 30 to 540 days after the decision. Window closes 2025-03-04.  
  **Happened** 2023-10-16, 35 days later: University of Helsinki, GC-MS/dFPD and GC-MS/MS. [ted:626077-2023](https://ted.europa.eu/en/notice/-/detail/626077-2023)
- **Saw** 2024-06-13: Ilmatieteen laitos, Research Council of Finland, Academy research fellows: Enhanced monitoring of arctic and boreal soils using remote sensing methods in support of carbon cycle science (RCF-364034). [source](https://research.fi/en/results/funding/81515)  
  **Predicted** If a Finnish university, research institute or hospital receives a Research Council of Finland research grant with its own share of EUR 500,000 or more, expect that organisation to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) 30 to 540 days after the decision. Window closes 2025-12-05.  
  **Happened** 2024-09-04, 83 days later: Ilmatieteen laitos, Analysaattori vuomittauksiin oheislaitteineen. [ted:529685-2024](https://ted.europa.eu/en/notice/-/detail/529685-2024)
- **Saw** 2024-06-13: Oulun yliopisto, Research Council of Finland, Academy projects: Mechanisms of normalising friendship violence of young peo-ple (RCF-361431). [source](https://research.fi/en/results/funding/81302)  
  **Predicted** If a Finnish university, research institute or hospital receives a Research Council of Finland research grant with its own share of EUR 500,000 or more, expect that organisation to publish a competition for laboratory, scientific or medical equipment (CPV 38 or 33) 30 to 540 days after the decision. Window closes 2025-12-05.  
  **Happened** 2024-10-16, 125 days later: Oulun yliopisto, 120 keV Transmission Electron Microscope. [ted:625915-2024](https://ted.europa.eu/en/notice/-/detail/625915-2024)

Signals with no tender (false alarms): 2023-05-31 Lapin yliopisto (RCF-354885); 2023-06-12 Suomen ympäristökeskus (RCF-358276); 2024-06-13 Taideyliopisto (RCF-363604).
Tenders with no signal (misses): [ted:330963-2026](https://ted.europa.eu/en/notice/-/detail/330963-2026) 2026-05-15; [v:hilma:FI:49092_20260515](https://www.hankintailmoitukset.fi/fi/public/procedure/32680/enotice/49092/) 2026-05-15.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

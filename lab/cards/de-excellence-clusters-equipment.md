# DEAD: Germany: Clusters of Excellence selected on 22 May 2025, then an instrument tender by the university

**Idea.** A German university that has just won a Cluster of Excellence (several million euros a year for seven years) will be buying research instruments in the following year and a half.
**Rule.** If a German university is an applicant university of a Cluster of Excellence selected on 22 May 2025, expect that university to publish a competition for laboratory, optical or precision equipment (CPV 38) 30 to 540 days after the decision.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** DFG and Wissenschaftsrat: full list of the Clusters of Excellence selected by the Excellence Commission on 22 May 2025

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.06, interval 0.97 to 1.16, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 91% of random days are followed by one inside the window, so the best possible lift is 1.10 and the measured one is 1.06

| | |
|---|---|
| Signals | 106 in the file, 79 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 96%: 76 of 79 (95% interval 89% to 99%) |
| Baseline 1: same organisations, random days away from the signal's own window | 91% (organisation level; after the signal: 96%; n=79) |
| Baseline 2: matched organisations without the signal | 81% (64 control organisations) |
| Same organisations, same length of time just before the signal | 89% |
| Lift over random days | 1.06 (95% interval 0.97 to 1.16) |
| Lift over matched organisations | 1.19 (95% interval 1.05 to 1.33) |
| Lead time (signal to tender) | median 97.0 days; middle half 48.0 to 121.0; 100% at least 30 days ahead (n=76) |
| Real tenders in scope | 408; caught 307 (75%); missed 101 |
| Of those in Viran's dataset | 10 in scope, 6 caught |

## What to tune: how many universities share the cluster
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["1 university"] | 43 | 95% (41) | 63% (256 of 408) | 1.04 |
| balanced | ["1 university", "2 universities"] | 79 | 96% (76) | 75% (307 of 408) | 1.06 |
| wide | ["1 university", "2 universities", "3 universities"] | 106 | 96% (102) | 89% (362 of 408) | 1.05 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 79 scoreable signals (need 30)
- PASS **hit rate**: 96%, 95% interval 89% to 99% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.06 (95% interval 0.97 to 1.16) over a baseline of 91%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.19 (95% interval 1.05 to 1.33) over a baseline of 81%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 97.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-05-22: before 96% (76 of 79), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 102. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-05-22: before 96% (76 of 79), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 43 organisations in the signals, 43 found as buyers in the corpus (43 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-05-22: Ruhr-Universität Bochum, Cluster of Excellence selected 22 May 2025 (funding from 1 Jan 2026, seven years): RESOLV (Ruhr Explores Solvation) – Verständnis und Design lösungsmittelabhängiger Prozesse (EXC2025-47/1). [source](https://www.dfg.de/resource/blob/357306/250522-exstra-liste-karte-exc.pdf)  
  **Predicted** If a German university is an applicant university of a Cluster of Excellence selected on 22 May 2025, expect that university to publish a competition for laboratory, optical or precision equipment (CPV 38) 30 to 540 days after the decision. Window closes 2026-11-13.  
  **Happened** 2025-08-19, 89 days later: Ruhr-Universität Bochum, Automatisierte kombinatorische Sputteranlage zur Herstellung multinärer Schicht-Materialbibliotheken. [ted:538065-2025](https://ted.europa.eu/en/notice/-/detail/538065-2025)
- **Saw** 2025-05-22: Rheinisch-Westfälische Technische Hochschule Aachen, Cluster of Excellence selected 22 May 2025 (funding from 1 Jan 2026, seven years): The Integrated Fuel & Chemical Science Center – Adaptive Umwandlungssysteme für erneuerbare Energieträger und Chemikalien (EXC2025-01/1). [source](https://www.dfg.de/resource/blob/357306/250522-exstra-liste-karte-exc.pdf)  
  **Predicted** If a German university is an applicant university of a Cluster of Excellence selected on 22 May 2025, expect that university to publish a competition for laboratory, optical or precision equipment (CPV 38) 30 to 540 days after the decision. Window closes 2026-11-13.  
  **Happened** 2025-07-09, 48 days later: RWTH Aachen University, MAix CAVE. [ted:446420-2025](https://ted.europa.eu/en/notice/-/detail/446420-2025)
- **Saw** 2025-05-22: Ludwig-Maximilians-Universität München, Cluster of Excellence selected 22 May 2025 (funding from 1 Jan 2026, seven years): ORIGINS: Vom Ursprung des Universums bis zu den ersten Bausteinen des Lebens (EXC2025-61/1). [source](https://www.dfg.de/resource/blob/357306/250522-exstra-liste-karte-exc.pdf)  
  **Predicted** If a German university is an applicant university of a Cluster of Excellence selected on 22 May 2025, expect that university to publish a competition for laboratory, optical or precision equipment (CPV 38) 30 to 540 days after the decision. Window closes 2026-11-13.  
  **Happened** 2025-09-17, 118 days later: Ludwig-Maximilians-Universität München, Tieftemperatur-Rastertunnelmikroskop für Quantenmaterialforschung. [ted:608472-2025](https://ted.europa.eu/en/notice/-/detail/608472-2025)
- **Saw** 2025-05-22: Technische Universität München, Cluster of Excellence selected 22 May 2025 (funding from 1 Jan 2026, seven years): ORIGINS: Vom Ursprung des Universums bis zu den ersten Bausteinen des Lebens (EXC2025-61/2). [source](https://www.dfg.de/resource/blob/357306/250522-exstra-liste-karte-exc.pdf)  
  **Predicted** If a German university is an applicant university of a Cluster of Excellence selected on 22 May 2025, expect that university to publish a competition for laboratory, optical or precision equipment (CPV 38) 30 to 540 days after the decision. Window closes 2026-11-13.  
  **Happened** 2025-06-26, 35 days later: Technische Universität München, aberrationskorrigiertes Transmissionselektronenmikroskop. [ted:414094-2025](https://ted.europa.eu/en/notice/-/detail/414094-2025)
- **Saw** 2025-05-22: Justus-Liebig-Universität Gießen, Cluster of Excellence selected 22 May 2025 (funding from 1 Jan 2026, seven years): Cardio-Pulmonary Institute (CPI) (EXC2025-54/2). [source](https://www.dfg.de/resource/blob/357306/250522-exstra-liste-karte-exc.pdf)  
  **Predicted** If a German university is an applicant university of a Cluster of Excellence selected on 22 May 2025, expect that university to publish a competition for laboratory, optical or precision equipment (CPV 38) 30 to 540 days after the decision. Window closes 2026-11-13.  
  **Happened** 2026-01-08, 231 days later: Justus-Liebig-Universität Gießen, Beschaffung eines Hochauflösendes LC-MS-System. [ted:9184-2026](https://ted.europa.eu/en/notice/-/detail/9184-2026)

Signals with no tender (false alarms): 2025-05-22 Goethe-Universität Frankfurt am Main (EXC2025-15/1); 2025-05-22 Medizinische Hochschule Hannover (EXC2025-24/1); 2025-05-22 Goethe-Universität Frankfurt am Main (EXC2025-54/1).
Tenders with no signal (misses): [ted:826777-2026](https://ted.europa.eu/en/notice/-/detail/826777-2026) 2026-11-27; [ted:821217-2026](https://ted.europa.eu/en/notice/-/detail/821217-2026) 2026-11-26; [ted:822335-2026](https://ted.europa.eu/en/notice/-/detail/822335-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

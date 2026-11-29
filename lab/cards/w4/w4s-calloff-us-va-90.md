# DEAD: USA (Veterans Affairs): orders under a framework contract reach 90% of its ceiling early

**Idea.** Every order under a US federal framework contract (IDIQ or blanket purchase agreement) is published with its date and amount. Add them up: when the total reaches 90% of the stated ceiling more than 6 months before the ordering period ends, the buyer may have to re-compete early.
**Rule.** If the published orders under a VA framework contract reach 90% of its stated ceiling more than 6 months before the ordering period ends, expect a new solicitation from the same contracting office with the same product or service code and the same two object words within 12 months.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** USAspending.gov award data archive (FPDS contract actions), Department of Veterans Affairs, fiscal years 2018 to 2026; public domain

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.12, interval 0.95 to 1.32, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 2453 in the file, 2135 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 269 of 2135 (95% interval 11% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 13%; n=2135) |
| Baseline 2: matched organisations without the signal | 0.0% (21 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 1.12 (95% interval 0.95 to 1.32) |
| Lift over matched organisations | 299.44 (95% interval 37.84 to 2369.72) |
| Lead time (signal to tender) | median 166.0 days; middle half 64.0 to 279.0; 86% at least 30 days ahead (n=269) |
| Real tenders in scope | 69398; caught 801 (1.1%); missed 68597 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the new solicitation (the threshold itself is the second knob: files -70, -80, -90)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2337 | 6.8% (158) | 0.6% (388 of 69398) | 0.95 |
| balanced | 365 | 2135 | 13% (269) | 1.1% (801 of 69398) | 1.12 |
| wide | 540 | 1922 | 16% (312) | 1.5% (1013 of 69398) | 1.21 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2135 scoreable signals (need 30)
- PASS **hit rate**: 13%, 95% interval 11% to 14% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.12 (95% interval 0.95 to 1.32) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 299.44 (95% interval 37.84 to 2369.72) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 166.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-10: before 12% (186 of 1494), after 13% (83 of 641)

## Leakage
- Signals with any linked tender: 409. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 11 (4.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-06-10: before 12% (186 of 1494), after 13% (83 of 641). Holds.

## Organisations
- 49 organisations in the signals, 49 found as buyers in the corpus (44 exact name, 5 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-31: US Department of Veterans Affairs contracting office 36C245, IDC 36C24523D0056 (HOME OXYGEN SERVICES): orders reached 100% of the ceiling of USD 595,050 with order 36C24523N0428 of 2023-03-29; ordering period ends 2023-09-30 (36C24523D0056). [source](https://www.usaspending.gov/award/CONT_IDV_36C24523D0056_3600/)  
  **Predicted** If the published orders under a VA framework contract reach 90% of its stated ceiling more than 6 months before the ordering period ends, expect a new solicitation from the same contracting office with the same product or service code and the same two object words within 12 months. Window closes 2024-03-30.  
  **Happened** 2024-01-04, 279 days later: US Department of Veterans Affairs contracting office 36C245, Clarksburg Home Oxygen Services. [sam:fc2436fd05cb4ed595fbd37f93e03524](https://sam.gov/opp/fc2436fd05cb4ed595fbd37f93e03524/view)
- **Saw** 2023-10-01: US Department of Veterans Affairs contracting office 36C242, IDC 36C24219D0104 (MILK AND DAIRY REQUIREMENTS): orders reached 100% of the ceiling of USD 127,162 with order 36C24224N0119 of 2023-10-01; ordering period ends 2024-09-30 (36C24219D0104). [source](https://www.usaspending.gov/award/CONT_IDV_36C24219D0104_3600/)  
  **Predicted** If the published orders under a VA framework contract reach 90% of its stated ceiling more than 6 months before the ordering period ends, expect a new solicitation from the same contracting office with the same product or service code and the same two object words within 12 months. Window closes 2024-09-30.  
  **Happened** 2024-08-26, 330 days later: US Department of Veterans Affairs contracting office 36C242, 8910--Milk and Dairy Requirements FY25 - FY27 Five (5) Department of Veterans Affairs Medical Centers in New York State. [sam:3b4b8da929264bf98c9bd845c18aee69](https://sam.gov/opp/3b4b8da929264bf98c9bd845c18aee69/view)
- **Saw** 2024-03-31: US Department of Veterans Affairs contracting office 36C246, IDC 36C24622D0050 (WHEELCHAIR VAN SERVICES): orders reached 101% of the ceiling of USD 7,146,333 with order 36C24624N0643 of 2024-03-31; ordering period ends 2024-09-30 (36C24622D0050). [source](https://www.usaspending.gov/award/CONT_IDV_36C24622D0050_3600/)  
  **Predicted** If the published orders under a VA framework contract reach 90% of its stated ceiling more than 6 months before the ordering period ends, expect a new solicitation from the same contracting office with the same product or service code and the same two object words within 12 months. Window closes 2025-03-31.  
  **Happened** 2024-09-13, 166 days later: US Department of Veterans Affairs contracting office 36C246, V212--Richmond VAMC Wheelchair Van Service. [sam:9e0b713ab6bc4cc4996e1a548f14311f](https://sam.gov/opp/9e0b713ab6bc4cc4996e1a548f14311f/view)
- **Saw** 2024-04-22: US Department of Veterans Affairs contracting office 36C249, IDC 36C24923D0090 (IDIQ CONTRACT FOR NURSING HOME SERVICES): orders reached 93% of the ceiling of USD 216,529 with order 36C24924K0122 of 2024-03-01; ordering period ends 2028-08-31 (36C24923D0090). [source](https://www.usaspending.gov/award/CONT_IDV_36C24923D0090_3600/)  
  **Predicted** If the published orders under a VA framework contract reach 90% of its stated ceiling more than 6 months before the ordering period ends, expect a new solicitation from the same contracting office with the same product or service code and the same two object words within 12 months. Window closes 2025-04-22.  
  **Happened** 2024-06-25, 64 days later: US Department of Veterans Affairs contracting office 36C249, Q402--Community Nursing Homes Lexington, KY catchment. [sam:36a22d0c933d47e7a0cac95a270d3720](https://sam.gov/opp/36a22d0c933d47e7a0cac95a270d3720/view)
- **Saw** 2025-02-17: US Department of Veterans Affairs contracting office 36C786, IDC 36C78621D0054 (JANITORIAL SERVICES): orders reached 99% of the ceiling of USD 1,456,232 with order 36C78625N0264 of 2025-02-17; ordering period ends 2025-12-31 (36C78621D0054). [source](https://www.usaspending.gov/award/CONT_IDV_36C78621D0054_3600/)  
  **Predicted** If the published orders under a VA framework contract reach 90% of its stated ceiling more than 6 months before the ordering period ends, expect a new solicitation from the same contracting office with the same product or service code and the same two object words within 12 months. Window closes 2026-02-17.  
  **Happened** 2025-03-04, 15 days later: US Department of Veterans Affairs contracting office 36C786, Massachusetts National Cemetery Janitorial Services Base and Four, One Year Options -- S201. [sam:c607a6bc15a945628ee9c739f83e19bc](https://sam.gov/opp/c607a6bc15a945628ee9c739f83e19bc/view)

Signals with no tender (false alarms): 2019-10-01 US Department of Veterans Affairs contracting office 36C242 (36C24218D0013); 2022-05-19 US Department of Veterans Affairs contracting office 36C24E (36C24E20D0018); 2024-03-29 US Department of Veterans Affairs contracting office 36C245 (36C24520D0066).
Tenders with no signal (misses): [sam:387e13e547a74445b9679abe7d29f0c4](https://sam.gov/opp/387e13e547a74445b9679abe7d29f0c4/view) 2026-11-27; [sam:60c9d873b4b54d9e9c96b74e093f16d6](https://sam.gov/opp/60c9d873b4b54d9e9c96b74e093f16d6/view) 2026-11-27; [sam:cd2dc3bddd2947348e4db0b049f17d56](https://sam.gov/opp/cd2dc3bddd2947348e4db0b049f17d56/view) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-10-01 to 2026-11-27; plus lab/corpus_extra/w4s-us-sam-va.jsonl (192060 tenders). Thresholds: lab/bench.py, top of file.

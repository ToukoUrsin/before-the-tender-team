# DEAD: USA (Veterans Affairs): orders under a framework contract reach 70% of its ceiling early

**Idea.** Every order under a US federal framework contract (IDIQ or blanket purchase agreement) is published with its date and amount. Add them up: when the total reaches 70% of the stated ceiling more than 6 months before the ordering period ends, the buyer may have to re-compete early.
**Rule.** If the published orders under a VA framework contract reach 70% of its stated ceiling more than 6 months before the ordering period ends, expect a new solicitation from the same contracting office with the same product or service code and the same two object words within 12 months.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** USAspending.gov award data archive (FPDS contract actions), Department of Veterans Affairs, fiscal years 2018 to 2026; public domain

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.05, interval 0.92 to 1.20, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 3889 in the file, 3408 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 391 of 3408 (95% interval 10% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 11%; n=3408) |
| Baseline 2: matched organisations without the signal | 0.0% (20 control organisations) |
| Same organisations, same length of time just before the signal | 12% |
| Lift over random days | 1.05 (95% interval 0.92 to 1.20) |
| Lift over matched organisations | 206.05 (95% interval 49.58 to 856.39) |
| Lead time (signal to tender) | median 167.0 days; middle half 60.5 to 264.5; 86% at least 30 days ahead (n=391) |
| Real tenders in scope | 69525; caught 1135 (1.6%); missed 68390 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the new solicitation (the threshold itself is the second knob: files -70, -80, -90)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3702 | 6.3% (233) | 0.9% (608 of 69525) | 0.91 |
| balanced | 365 | 3408 | 11% (391) | 1.6% (1135 of 69525) | 1.05 |
| wide | 540 | 3066 | 15% (454) | 2.0% (1382 of 69525) | 1.08 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3408 scoreable signals (need 30)
- PASS **hit rate**: 11%, 95% interval 10% to 13% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.05 (95% interval 0.92 to 1.20) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 206.05 (95% interval 49.58 to 856.39) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 167.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-05-23: before 12% (282 of 2385), after 11% (109 of 1023)

## Leakage
- Signals with any linked tender: 609. Tender on or before the signal (and none after): 0. Same procedure as the signal: 1. Share not ahead: 0.2%.
- Hits inside 7 days: 13 (3.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-05-23: before 12% (282 of 2385), after 11% (109 of 1023). Does not hold.

## Organisations
- 51 organisations in the signals, 51 found as buyers in the corpus (45 exact name, 6 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-12-20: US Department of Veterans Affairs contracting office 36C256, IDC 36C25621D0021 (CONTRACT NURSING HOME): orders reached 72% of the ceiling of USD 7,542,354 with order 36C25622N0298 of 2021-12-20; ordering period ends 2023-12-31 (36C25621D0021). [source](https://www.usaspending.gov/award/CONT_IDV_36C25621D0021_3600/)  
  **Predicted** If the published orders under a VA framework contract reach 70% of its stated ceiling more than 6 months before the ordering period ends, expect a new solicitation from the same contracting office with the same product or service code and the same two object words within 12 months. Window closes 2022-12-20.  
  **Happened** 2022-02-17, 59 days later: US Department of Veterans Affairs contracting office 36C256, Q402--Community Nursing Home Services Shreveport, LA and Alexandria, LA VA Catchment Areas Multiple Award IDC(s) Projected. [sam:720db37c051645fb97135886128119c4](https://sam.gov/opp/720db37c051645fb97135886128119c4/view)
- **Saw** 2022-06-16: US Department of Veterans Affairs contracting office 36C261, IDC 36C26120D0097 (COMMUNITY NURSING HOME): orders reached 93% of the ceiling of USD 6,500,000 with order 36C26122K0322 of 2022-06-16; ordering period ends 2025-07-31 (36C26120D0097). [source](https://www.usaspending.gov/award/CONT_IDV_36C26120D0097_3600/)  
  **Predicted** If the published orders under a VA framework contract reach 70% of its stated ceiling more than 6 months before the ordering period ends, expect a new solicitation from the same contracting office with the same product or service code and the same two object words within 12 months. Window closes 2023-06-16.  
  **Happened** 2022-11-30, 167 days later: US Department of Veterans Affairs contracting office 36C261, Community Nursing Home Services. [sam:f14c01d911c544a9a1288c6ca4480a87](https://sam.gov/opp/f14c01d911c544a9a1288c6ca4480a87/view)
- **Saw** 2022-10-17: US Department of Veterans Affairs contracting office 36C246, IDC 36C24619D0033 (LABORATORY COURIER SERVICES): orders reached 75% of the ceiling of USD 662,154 with order 36C24623N0115 of 2022-10-17; ordering period ends 2023-10-31 (36C24619D0033). [source](https://www.usaspending.gov/award/CONT_IDV_36C24619D0033_3600/)  
  **Predicted** If the published orders under a VA framework contract reach 70% of its stated ceiling more than 6 months before the ordering period ends, expect a new solicitation from the same contracting office with the same product or service code and the same two object words within 12 months. Window closes 2023-10-17.  
  **Happened** 2023-09-13, 331 days later: US Department of Veterans Affairs contracting office 36C246, R602--Laboratory Courier Service. [sam:d6b47f543ed34e9db6ffc44e7106620a](https://sam.gov/opp/d6b47f543ed34e9db6ffc44e7106620a/view)
- **Saw** 2023-10-24: US Department of Veterans Affairs contracting office 36C256, IDC 36C25624D0007 (CONWAY COMMUNITY NURSING HOME SERVICES): orders reached 100% of the ceiling of USD 4,150,554 with order 36C25624N0301 of 2023-10-24; ordering period ends 2024-10-31 (36C25624D0007). [source](https://www.usaspending.gov/award/CONT_IDV_36C25624D0007_3600/)  
  **Predicted** If the published orders under a VA framework contract reach 70% of its stated ceiling more than 6 months before the ordering period ends, expect a new solicitation from the same contracting office with the same product or service code and the same two object words within 12 months. Window closes 2024-10-23.  
  **Happened** 2023-11-14, 21 days later: US Department of Veterans Affairs contracting office 36C256, RFQ- Community Nursing Home Services. [sam:2ce8db38734b4927b6a1223c4621c6ba](https://sam.gov/opp/2ce8db38734b4927b6a1223c4621c6ba/view)
- **Saw** 2024-06-30: US Department of Veterans Affairs contracting office 36C262, IDC 36C26224D0064 (TRANSPORTATION): orders reached 100% of the ceiling of USD 3,100,000 with order 36C26224N0829 of 2024-06-30; ordering period ends 2024-12-31 (36C26224D0064). [source](https://www.usaspending.gov/award/CONT_IDV_36C26224D0064_3600/)  
  **Predicted** If the published orders under a VA framework contract reach 70% of its stated ceiling more than 6 months before the ordering period ends, expect a new solicitation from the same contracting office with the same product or service code and the same two object words within 12 months. Window closes 2025-06-30.  
  **Happened** 2025-03-21, 264 days later: US Department of Veterans Affairs contracting office 36C262, V212--Non-Emergent Medical Transportation. [sam:2aa1af0b884c4cb09e5242edf8978b08](https://sam.gov/opp/2aa1af0b884c4cb09e5242edf8978b08/view)

Signals with no tender (false alarms): 2019-10-01 US Department of Veterans Affairs contracting office 36C242 (36C24218D0013); 2022-05-19 US Department of Veterans Affairs contracting office 36C242 (36C24218D0064); 2024-03-13 US Department of Veterans Affairs contracting office 36C263 (36C26322D0080).
Tenders with no signal (misses): [sam:387e13e547a74445b9679abe7d29f0c4](https://sam.gov/opp/387e13e547a74445b9679abe7d29f0c4/view) 2026-11-27; [sam:60c9d873b4b54d9e9c96b74e093f16d6](https://sam.gov/opp/60c9d873b4b54d9e9c96b74e093f16d6/view) 2026-11-27; [sam:cd2dc3bddd2947348e4db0b049f17d56](https://sam.gov/opp/cd2dc3bddd2947348e4db0b049f17d56/view) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-10-01 to 2026-11-27; plus lab/corpus_extra/w4s-us-sam-va.jsonl (192060 tenders). Thresholds: lab/bench.py, top of file.

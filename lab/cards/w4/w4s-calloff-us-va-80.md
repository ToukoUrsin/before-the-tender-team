# DEAD: USA (Veterans Affairs): orders under a framework contract reach 80% of its ceiling early

**Idea.** Every order under a US federal framework contract (IDIQ or blanket purchase agreement) is published with its date and amount. Add them up: when the total reaches 80% of the stated ceiling more than 6 months before the ordering period ends, the buyer may have to re-compete early.
**Rule.** If the published orders under a VA framework contract reach 80% of its stated ceiling more than 6 months before the ordering period ends, expect a new solicitation from the same contracting office with the same product or service code and the same two object words within 12 months.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** USAspending.gov award data archive (FPDS contract actions), Department of Veterans Affairs, fiscal years 2018 to 2026; public domain

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.11, interval 0.96 to 1.28, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 3180 in the file, 2772 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 339 of 2772 (95% interval 11% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 12%; n=2772) |
| Baseline 2: matched organisations without the signal | 0.0% (20 control organisations) |
| Same organisations, same length of time just before the signal | 12% |
| Lift over random days | 1.11 (95% interval 0.96 to 1.28) |
| Lift over matched organisations | 308.64 (95% interval 47.52 to 2004.67) |
| Lead time (signal to tender) | median 167.0 days; middle half 62.5 to 263.0; 84% at least 30 days ahead (n=339) |
| Real tenders in scope | 69525; caught 945 (1.4%); missed 68580 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the new solicitation (the threshold itself is the second knob: files -70, -80, -90)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3021 | 6.6% (199) | 0.7% (456 of 69525) | 0.96 |
| balanced | 365 | 2772 | 12% (339) | 1.4% (945 of 69525) | 1.11 |
| wide | 540 | 2486 | 16% (396) | 1.7% (1147 of 69525) | 1.18 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2772 scoreable signals (need 30)
- PASS **hit rate**: 12%, 95% interval 11% to 14% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.11 (95% interval 0.96 to 1.28) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 308.64 (95% interval 47.52 to 2004.67) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 167.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-06-12: before 12% (238 of 1941), after 12% (101 of 831)

## Leakage
- Signals with any linked tender: 517. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 10 (2.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-06-12: before 12% (238 of 1941), after 12% (101 of 831). Does not hold.

## Organisations
- 50 organisations in the signals, 50 found as buyers in the corpus (45 exact name, 5 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-16: US Department of Veterans Affairs contracting office 36C261, IDC 36C26120D0097 (COMMUNITY NURSING HOME): orders reached 93% of the ceiling of USD 6,500,000 with order 36C26122K0322 of 2022-06-16; ordering period ends 2025-07-31 (36C26120D0097). [source](https://www.usaspending.gov/award/CONT_IDV_36C26120D0097_3600/)  
  **Predicted** If the published orders under a VA framework contract reach 80% of its stated ceiling more than 6 months before the ordering period ends, expect a new solicitation from the same contracting office with the same product or service code and the same two object words within 12 months. Window closes 2023-06-16.  
  **Happened** 2022-11-30, 167 days later: US Department of Veterans Affairs contracting office 36C261, Community Nursing Home Services. [sam:f14c01d911c544a9a1288c6ca4480a87](https://sam.gov/opp/f14c01d911c544a9a1288c6ca4480a87/view)
- **Saw** 2023-06-04: US Department of Veterans Affairs contracting office 36C256, IDC 36C25620D0043 (COMMUNITY NURSING HOME SERVICES): orders reached 140% of the ceiling of USD 3,439,866 with order 36C25623N0867 of 2023-06-01; ordering period ends 2025-05-31 (36C25620D0043). [source](https://www.usaspending.gov/award/CONT_IDV_36C25620D0043_3600/)  
  **Predicted** If the published orders under a VA framework contract reach 80% of its stated ceiling more than 6 months before the ordering period ends, expect a new solicitation from the same contracting office with the same product or service code and the same two object words within 12 months. Window closes 2024-06-03.  
  **Happened** 2023-06-20, 16 days later: US Department of Veterans Affairs contracting office 36C256, Community Nursing Home (CNH) Services - Arkansas. [sam:1cd676749eb444d6af1b457dcf4326a5](https://sam.gov/opp/1cd676749eb444d6af1b457dcf4326a5/view)
- **Saw** 2023-10-02: US Department of Veterans Affairs contracting office 36C242, IDC 36C24219D0105 (BREAD AND BAKERY REQUIREMENTS): orders reached 85% of the ceiling of USD 114,115 with order 36C24224N0052 of 2023-10-02; ordering period ends 2024-09-30 (36C24219D0105). [source](https://www.usaspending.gov/award/CONT_IDV_36C24219D0105_3600/)  
  **Predicted** If the published orders under a VA framework contract reach 80% of its stated ceiling more than 6 months before the ordering period ends, expect a new solicitation from the same contracting office with the same product or service code and the same two object words within 12 months. Window closes 2024-10-01.  
  **Happened** 2024-08-26, 329 days later: US Department of Veterans Affairs contracting office 36C242, 8920--Bread and Bakery Products FY25 - FY27 Five (5) Department of Veterans Affairs Medical Centers in New York State. [sam:78f66a01592448b3ad0b994ac086f034](https://sam.gov/opp/78f66a01592448b3ad0b994ac086f034/view)
- **Saw** 2025-01-14: US Department of Veterans Affairs contracting office 36H797, IDC 36H79724D0005 (RADIATION THERAPY EQUIPMENT/ SYSTEMS): orders reached 101% of the ceiling of USD 22,000,000 with order 36A79725N0138 of 2025-01-14; ordering period ends 2025-09-05 (36H79724D0005). [source](https://www.usaspending.gov/award/CONT_IDV_36H79724D0005_3600/)  
  **Predicted** If the published orders under a VA framework contract reach 80% of its stated ceiling more than 6 months before the ordering period ends, expect a new solicitation from the same contracting office with the same product or service code and the same two object words within 12 months. Window closes 2026-01-14.  
  **Happened** 2025-03-17, 62 days later: US Department of Veterans Affairs contracting office 36H797, 6525--Copy of Radiation Therapy Recompete 10 year contract. [sam:38a34e86269446e8bc027d0db6962ca6](https://sam.gov/opp/38a34e86269446e8bc027d0db6962ca6/view)
- **Saw** 2025-03-31: US Department of Veterans Affairs contracting office 36C252, IDC 36C25225D0037 (10-MONTH IDC FOR SOLID WASTE COLLECTION AND DISPOSAL SERVICES AT THE HINES VA HOSPITAL IN): orders reached 100% of the ceiling of USD 633,400 with order 36C25225N0353 of 2025-03-31; ordering period ends 2026-01-31 (36C25225D0037). [source](https://www.usaspending.gov/award/CONT_IDV_36C25225D0037_3600/)  
  **Predicted** If the published orders under a VA framework contract reach 80% of its stated ceiling more than 6 months before the ordering period ends, expect a new solicitation from the same contracting office with the same product or service code and the same two object words within 12 months. Window closes 2026-03-31.  
  **Happened** 2025-12-18, 262 days later: US Department of Veterans Affairs contracting office 36C252, S205--New: 5-Year Ordering Period (02/01/2026 - 01/31/2031) Solid Waste & Recyclables Collection/Disposal Services for the Edward Hines Jr VA Hospital (Hines, IL) and the Joliet CBOC.. [sam:acda3e5557ad497c98f4a5f9b5c9ab11](https://sam.gov/opp/acda3e5557ad497c98f4a5f9b5c9ab11/view)

Signals with no tender (false alarms): 2019-10-01 US Department of Veterans Affairs contracting office 36C242 (36C24218D0013); 2022-06-14 US Department of Veterans Affairs contracting office 36C244 (36C24418D0066); 2024-03-28 US Department of Veterans Affairs contracting office 36C252 (36C25223D0051).
Tenders with no signal (misses): [sam:387e13e547a74445b9679abe7d29f0c4](https://sam.gov/opp/387e13e547a74445b9679abe7d29f0c4/view) 2026-11-27; [sam:60c9d873b4b54d9e9c96b74e093f16d6](https://sam.gov/opp/60c9d873b4b54d9e9c96b74e093f16d6/view) 2026-11-27; [sam:cd2dc3bddd2947348e4db0b049f17d56](https://sam.gov/opp/cd2dc3bddd2947348e4db0b049f17d56/view) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-10-01 to 2026-11-27; plus lab/corpus_extra/w4s-us-sam-va.jsonl (192060 tenders). Thresholds: lab/bench.py, top of file.

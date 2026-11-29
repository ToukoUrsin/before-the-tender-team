# PARTIAL: United States: SAM.gov presolicitation notice, then the solicitation with the same number

**Idea.** When a federal office posts the presolicitation synopsis, the solicitation with the same number follows, usually within weeks.
**Rule.** If a US federal contracting office posts a Presolicitation notice on SAM.gov, expect the solicitation (Solicitation or Combined Synopsis/Solicitation) with the same solicitation number within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** SAM.gov Contract Opportunities, public bulk files (active file + yearly archives FY2023 to FY2027)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (5429 of 20056 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.02 (95% interval 1.02 to 1.02) over a baseline of 97%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (27% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: lead time (median 19.0 days (need 30))

| | |
|---|---|
| Signals | 36426 in the file, 28829 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 12071 of 28829 (95% interval 41% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 97% (organisation level; after the signal: 99%; n=20786) |
| Baseline 2: matched organisations without the signal | 98% (155 control organisations) |
| Same organisations, same length of time just before the signal | 98% |
| Lift over random days | 1.02 (95% interval 1.02 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.02 (95% interval 1.01 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 5435 of 20065 codes ever seen in a notice |
| Lead time (signal to tender) | median 19.0 days; middle half 12.0 to 35.0; 30% at least 30 days ahead (n=12071) |
| Real tenders in scope | 93914; caught 14572 (16%); missed 79342 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the solicitation
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 35041 | 39% (13555) | 15% (13758 of 93914) | 1.07 |
| balanced | 365 | 28829 | 42% (12071) | 16% (14572 of 93914) | 1.02 |
| wide | 730 | 20783 | 41% (8616) | 16% (14602 of 93914) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 28829 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 41% to 42% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 5429 of 20056 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.02 (95% interval 1.02 to 1.02) over a baseline of 97%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 27% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 19.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-29: before 41% (8355 of 20203), after 43% (3716 of 8626)

## Leakage
- Signals with any linked tender: 20056. Tender on or before the signal (and none after): 5427. Same procedure as the signal: 0. Share not ahead: 27%.
- Hits inside 7 days: 2253 (19%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 20065; already in a notice on or before the signal date: 5435; only ever in awards, direct awards or prior notices (no call): 9.

## Out of time
- cut 2024-10-29: before 41% (8355 of 20203), after 43% (3716 of 8626). Holds.

## Organisations
- 1296 organisations in the signals, 1244 found as buyers in the corpus (1211 exact name, 10 by name inside name, 23 by key words, 0 by national id); 52 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-18: DEPARTMENT OF DEFENSE, DEPT OF THE ARMY, W6QM MICC FT MCCOY (RC), Repair Drainage and Electrical at Range 100 - FT. McCoy, WI | NAICS 238990 | PSC Z1AZ | set-aside: Small Business Set Aside - Total | solicitation no. W911SA23B2008 | magnitude USD 1,000,000 to 5,000,000 (W911SA23B2008). [source](https://sam.gov/opp/58c3f760a8c04cd0bd4331d36593e9c2/view)  
  **Predicted** If a US federal contracting office posts a Presolicitation notice on SAM.gov, expect the solicitation (Solicitation or Combined Synopsis/Solicitation) with the same solicitation number within 365 days. Window closes 2024-01-18.  
  **Happened** 2023-01-30, 12 days later: DEPARTMENT OF DEFENSE, DEPT OF THE ARMY, W6QM MICC FT MCCOY (RC), Repair Drainage and Electrical at Range 100 - FT. McCoy, WI. [sam:5b78c267c63c41869a4a7822b738f525](https://sam.gov/opp/5b78c267c63c41869a4a7822b738f525/view)
- **Saw** 2024-06-07: DEPARTMENT OF JUSTICE, FEDERAL PRISON SYSTEM / BUREAU OF PRISONS, FCI SAFFORD, Replace Roofing Staff Housing - FCI Safford | NAICS 238160 | PSC 5650 | solicitation no. 15B60924Q00000008 | magnitude USD 25,000 to 100,000 (15B60924Q00000008). [source](https://sam.gov/opp/1513a3d4bc9f4df5944eee7897e41de8/view)  
  **Predicted** If a US federal contracting office posts a Presolicitation notice on SAM.gov, expect the solicitation (Solicitation or Combined Synopsis/Solicitation) with the same solicitation number within 365 days. Window closes 2025-06-07.  
  **Happened** 2024-06-26, 19 days later: DEPARTMENT OF JUSTICE, FEDERAL PRISON SYSTEM / BUREAU OF PRISONS, FCI SAFFORD, Replace Roofing Staff Housing - FCI Safford. [sam:6a324500f87d431898ba64dfa411a5bd](https://sam.gov/opp/6a324500f87d431898ba64dfa411a5bd/view)
- **Saw** 2024-06-24: DEPARTMENT OF DEFENSE, DEPT OF THE ARMY, W076 ENDIST GALVESTON, Sabine-Neches Waterway Channel Improvement Project (SNWWCIP), TX Sabine Extension Channel to Sabine Pass Outer Bar, Jetty Channel, Sabine Pass, Hopper | NAICS 237990 | PSC Z1KB | solicitation no. W912HY24B0021 (W912HY24B0021). [source](https://sam.gov/opp/d60a97ccb5db4586ad89fdcdf95db98f/view)  
  **Predicted** If a US federal contracting office posts a Presolicitation notice on SAM.gov, expect the solicitation (Solicitation or Combined Synopsis/Solicitation) with the same solicitation number within 365 days. Window closes 2025-06-24.  
  **Happened** 2024-07-29, 35 days later: DEPARTMENT OF DEFENSE, DEPT OF THE ARMY, W076 ENDIST GALVESTON, Sabine-Neches Waterway Channel Improvement Project (SNWWCIP), TX Sabine Extension Channel to Sabine Pass Outer Bar, Jetty Channel, Sabine Pass, Hopper Dredging, in Jefferson County, Texas. [sam:c3157e18b8044f908fac996181d57e57](https://sam.gov/opp/c3157e18b8044f908fac996181d57e57/view)
- **Saw** 2024-08-11: DEPARTMENT OF DEFENSE, DEPT OF THE NAVY, NAVSUP FLT LOG CTR PUGET SOUND, ANNUAL RANGEFORCE LICENSES | NAICS - | PSC DG10 | solicitation no. N0040624Q0843 (N0040624Q0843). [source](https://sam.gov/opp/e2b58026768a4542b49f06b0789eb4c2/view)  
  **Predicted** If a US federal contracting office posts a Presolicitation notice on SAM.gov, expect the solicitation (Solicitation or Combined Synopsis/Solicitation) with the same solicitation number within 365 days. Window closes 2025-08-11.  
  **Happened** 2024-08-13, 2 days later: DEPARTMENT OF DEFENSE, DEPT OF THE NAVY, NAVSUP FLT LOG CTR PUGET SOUND, ANNUAL RANGEFORCE LICENSES. [sam:f7a98f8e14b8418a979a8a4f121d69ed](https://sam.gov/opp/f7a98f8e14b8418a979a8a4f121d69ed/view)
- **Saw** 2025-01-16: DEPARTMENT OF DEFENSE, DEPT OF THE ARMY, W2SD ENDIST NORFOLK, W9123625R4000 New Laundry Facility at HSAAP | NAICS 236220 | PSC Y1EZ | solicitation no. W9123625R4000 (W9123625R4000). [source](https://sam.gov/opp/72b3fb1f76e04d8a87c6a41c3091eda3/view)  
  **Predicted** If a US federal contracting office posts a Presolicitation notice on SAM.gov, expect the solicitation (Solicitation or Combined Synopsis/Solicitation) with the same solicitation number within 365 days. Window closes 2026-01-16.  
  **Happened** 2025-03-25, 68 days later: DEPARTMENT OF DEFENSE, DEPT OF THE ARMY, W2SD ENDIST NORFOLK, New Laundry Facility at Holston Army Ammunition Plant. [sam:4fb1b9fcfaff4f41b95fc0e184e23139](https://sam.gov/opp/4fb1b9fcfaff4f41b95fc0e184e23139/view)

Signals with no tender (false alarms): 2022-10-03 DEPARTMENT OF VETERANS AFFAIRS, 242-NETWORK CONTRACT OFFICE 02 (36C242) (36C24223Q0018); 2023-08-29 DEPARTMENT OF VETERANS AFFAIRS, 246-NETWORK CONTRACTING OFFICE 6 (36C246) (36C24624Q0005); 2024-08-28 DEPARTMENT OF HEALTH AND HUMAN SERVICES, NATIONAL INSTITUTES OF HEALTH, NATIONAL INSTITUTES OF HEALTH NIAID (NOINIAID242230426).
Tenders with no signal (misses): [sam:24170e7d51ca4cf39f963b79d85a2541](https://sam.gov/opp/24170e7d51ca4cf39f963b79d85a2541/view) 2026-11-27; [sam:25167cab36ad489a8c8ae4ec7b508517](https://sam.gov/opp/25167cab36ad489a8c8ae4ec7b508517/view) 2026-11-27; [sam:387e13e547a74445b9679abe7d29f0c4](https://sam.gov/opp/387e13e547a74445b9679abe7d29f0c4/view) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/w3-us-patient-zero.md section 11", "n_signals": 49173, "hit_rate": 0.51, "median_lead_days": 16, "baseline": null, "verdict": "MEASURED", "text": "Presolicitation: 49,173 signals Oct 2023 to Sep 2025 (all sectors), 25,016 (51%) followed by a solicitation with the same number, median 16 days; medical and lab 1,538 of 4,374 (35%), median 14 days"}

Corpus: 4,720,359 notices (2,120,847 calls), 2022-10-01 to 2026-11-27; plus ../../../bulk2/runs/prompthack-viran/work/w4-forecast/corpus_extra/us-sam-solicitations.jsonl (98928 tenders). Thresholds: lab/bench.py, top of file.

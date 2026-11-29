# PROVEN: United States: SAM.gov sources-sought notice, then the solicitation with the same number

**Idea.** When a federal office asks the market who could supply (sources sought), a solicitation with the same number follows in a minority of cases, about a month or more later.
**Rule.** If a US federal contracting office posts a Sources Sought notice on SAM.gov, expect the solicitation (Solicitation or Combined Synopsis/Solicitation) with the same solicitation number within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** SAM.gov Contract Opportunities, public bulk files (active file + yearly archives FY2023 to FY2027)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 50029 in the file, 39322 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 5492 of 39322 (95% interval 14% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 97% (organisation level; after the signal: 98%; n=28485) |
| Baseline 2: matched organisations without the signal | 97% (177 control organisations) |
| Same organisations, same length of time just before the signal | 98% |
| Lift over random days | 1.01 (95% interval 1.01 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.02 (95% interval 1.01 to 1.02) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 307 of 7050 codes ever seen in a notice |
| Lead time (signal to tender) | median 40.0 days; middle half 21.0 to 80.0; 61% at least 30 days ahead (n=5492) |
| Real tenders in scope | 93256; caught 6673 (7.2%); missed 86583 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the solicitation
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 48115 | 11% (5265) | 5.7% (5317 of 93256) | 1.04 |
| balanced | 365 | 39322 | 14% (5492) | 7.2% (6673 of 93256) | 1.01 |
| wide | 730 | 28381 | 15% (4172) | 7.2% (6720 of 93256) | 0.99 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 39322 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 14% to 14% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 305 of 7046 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.01 (95% interval 1.01 to 1.02) over a baseline of 97%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 4.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 40.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-04: before 15% (4044 of 27539), after 12% (1448 of 11783)

## Leakage
- Signals with any linked tender: 7046. Tender on or before the signal (and none after): 303. Same procedure as the signal: 0. Share not ahead: 4.3%.
- Hits inside 7 days: 120 (2.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 7050; already in a notice on or before the signal date: 307; only ever in awards, direct awards or prior notices (no call): 4.

## Out of time
- cut 2024-11-04: before 15% (4044 of 27539), after 12% (1448 of 11783). Holds.

## Organisations
- 1381 organisations in the signals, 1233 found as buyers in the corpus (1158 exact name, 16 by name inside name, 59 by key words, 0 by national id); 148 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-20: DEPARTMENT OF HEALTH AND HUMAN SERVICES, INDIAN HEALTH SERVICE, BILLINGS AREA INDIAN HEALTH SVC, SOURCES SOUGHT BPA NUTRITION SUPPLEMENT SUPPLIER for the Crow Service Unit | NAICS 311999 | PSC 8940 | set-aside: Buy Indian Set-Aside (specific to Department of Health and H | solicitation no. 75H709-CR23Q-013 (75H709CR23Q013). [source](https://sam.gov/opp/10a54ea2f92343f98f3934504690614c/view)  
  **Predicted** If a US federal contracting office posts a Sources Sought notice on SAM.gov, expect the solicitation (Solicitation or Combined Synopsis/Solicitation) with the same solicitation number within 365 days. Window closes 2024-01-20.  
  **Happened** 2023-03-01, 40 days later: DEPARTMENT OF HEALTH AND HUMAN SERVICES, INDIAN HEALTH SERVICE, BILLINGS AREA INDIAN HEALTH SVC, BPA NUTRITION SUPPLEMENT SUPPLIER for the Crow Service Unit. [sam:6daefd359efc4523ac812e34eb0d3cb2](https://sam.gov/opp/6daefd359efc4523ac812e34eb0d3cb2/view)
- **Saw** 2023-05-09: DEPARTMENT OF HEALTH AND HUMAN SERVICES, NATIONAL INSTITUTES OF HEALTH, NATIONAL INSTITUTES OF HEALTH NIDA, Tecan Fluent 1080 (brand name or equal), Infinite Microplate Reader, and a Te-VacS ™ | NAICS 423450 | PSC J066 | solicitation no. 75N95023Q00295 (75N95023Q00295). [source](https://sam.gov/opp/f31596df7b2a4ce08d0db0fe4a6dd02f/view)  
  **Predicted** If a US federal contracting office posts a Sources Sought notice on SAM.gov, expect the solicitation (Solicitation or Combined Synopsis/Solicitation) with the same solicitation number within 365 days. Window closes 2024-05-08.  
  **Happened** 2023-07-28, 80 days later: DEPARTMENT OF HEALTH AND HUMAN SERVICES, NATIONAL INSTITUTES OF HEALTH, NATIONAL INSTITUTES OF HEALTH NIDA, Tecan Fluent 1080 (brand name or equal), Infinite Microplate Reader, and a Te-VacS ™ Vaccuum Control. [sam:f0a2f1e6414a44d38895cd48dec04609](https://sam.gov/opp/f0a2f1e6414a44d38895cd48dec04609/view)
- **Saw** 2023-12-01: DEPARTMENT OF VETERANS AFFAIRS, 248-NETWORK CONTRACT OFFICE 8 (36C248), U099--Online Drug Information Database | NAICS 513210 | PSC U099 | solicitation no. 36C24824Q0286 (36C24824Q0286). [source](https://sam.gov/opp/fc708f67b9eb4596961d7ea4a72cc5bb/view)  
  **Predicted** If a US federal contracting office posts a Sources Sought notice on SAM.gov, expect the solicitation (Solicitation or Combined Synopsis/Solicitation) with the same solicitation number within 365 days. Window closes 2024-11-30.  
  **Happened** 2023-12-22, 21 days later: DEPARTMENT OF VETERANS AFFAIRS, 248-NETWORK CONTRACT OFFICE 8 (36C248), U099--VISN 8 Online Drug Information Database. [sam:cb55fac5ec1d420d81dd538767e09266](https://sam.gov/opp/cb55fac5ec1d420d81dd538767e09266/view)
- **Saw** 2024-02-29: DEPARTMENT OF DEFENSE, DEPT OF THE NAVY, NSWC INDIAN HEAD DIVISION, Carpentry BOA | NAICS 238130 | PSC J056 | solicitation no. N0017424SN0057 (N0017424SN0057). [source](https://sam.gov/opp/9ddf82a631c64fea8e78127ebff0bdf5/view)  
  **Predicted** If a US federal contracting office posts a Sources Sought notice on SAM.gov, expect the solicitation (Solicitation or Combined Synopsis/Solicitation) with the same solicitation number within 365 days. Window closes 2025-02-28.  
  **Happened** 2024-07-31, 153 days later: DEPARTMENT OF DEFENSE, DEPT OF THE NAVY, NSWC INDIAN HEAD DIVISION, Carpentry BOA. [sam:7f1639dba354465ba342758536efd746](https://sam.gov/opp/7f1639dba354465ba342758536efd746/view)
- **Saw** 2025-07-02: DEPARTMENT OF HEALTH AND HUMAN SERVICES, INDIAN HEALTH SERVICE, PHOENIX AREA INDIAN HEALTH SVC, IV Poles | NAICS 339112 | PSC 6515 | set-aside: Indian Small Business Economic Enterprise | solicitation no. IHS1515045 (IHS1515045). [source](https://sam.gov/opp/cf1678cf6ab1401c944ec37e688d134d/view)  
  **Predicted** If a US federal contracting office posts a Sources Sought notice on SAM.gov, expect the solicitation (Solicitation or Combined Synopsis/Solicitation) with the same solicitation number within 365 days. Window closes 2026-07-02.  
  **Happened** 2025-07-14, 12 days later: DEPARTMENT OF HEALTH AND HUMAN SERVICES, INDIAN HEALTH SERVICE, PHOENIX AREA INDIAN HEALTH SVC, IV Poles - 60 each. [sam:b063bc7c553a4749b87bf864230a3739](https://sam.gov/opp/b063bc7c553a4749b87bf864230a3739/view)

Signals with no tender (false alarms): 2022-10-01 DEPARTMENT OF VETERANS AFFAIRS, 242-NETWORK CONTRACT OFFICE 02 (36C242) (36C24222Q1250); 2023-09-07 DEPARTMENT OF DEFENSE, DEPT OF THE ARMY, W075 ENDIST SAN FRAN (W912P723SXX14); 2024-09-23 DEPARTMENT OF INTERIOR, NATIONAL PARK SERVICE, DSC CONTRACTING SERVICES DIVISION (140P2024R0189).
Tenders with no signal (misses): [sam:25167cab36ad489a8c8ae4ec7b508517](https://sam.gov/opp/25167cab36ad489a8c8ae4ec7b508517/view) 2026-11-27; [sam:387e13e547a74445b9679abe7d29f0c4](https://sam.gov/opp/387e13e547a74445b9679abe7d29f0c4/view) 2026-11-27; [sam:60c9d873b4b54d9e9c96b74e093f16d6](https://sam.gov/opp/60c9d873b4b54d9e9c96b74e093f16d6/view) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/w3-us-patient-zero.md section 11", "n_signals": 50843, "hit_rate": 0.15, "median_lead_days": 39, "baseline": null, "verdict": "MEASURED", "text": "Sources Sought: 50,843 signals Oct 2023 to Sep 2025 (all sectors), 7,470 (15%) followed by a solicitation with the same number, median 39 days; medical and lab 950 of 6,121 (16%), median 28 days"}

Corpus: 4,720,359 notices (2,120,847 calls), 2022-10-01 to 2026-11-27; plus ../../../bulk2/runs/prompthack-viran/work/w4-forecast/corpus_extra/us-sam-solicitations.jsonl (98928 tenders). Thresholds: lab/bench.py, top of file.

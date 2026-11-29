# PROVEN: United States: SAM.gov sources-sought notice, then a solicitation of the same office whose title has the same two rare words

**Idea.** Offices often change the solicitation number between market research and the tender; the same office and the two rarest words of the title still find it.
**Rule.** If a US federal contracting office posts a Sources Sought notice on SAM.gov, expect within 365 days a solicitation (Solicitation or Combined Synopsis/Solicitation) from the same office whose title carries the same two rare words as the notice.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** SAM.gov Contract Opportunities, public bulk files (active file + yearly archives FY2023 to FY2027)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 50029 in the file, 39242 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 29%: 11522 of 39242 (95% interval 29% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.1% (organisation level; after the signal: 29%; n=28539) |
| Baseline 2: matched organisations without the signal | 0.0% (177 control organisations) |
| Same organisations, same length of time just before the signal | 5.0% |
| Lift over random days | 7.16 (95% interval 6.75 to 7.59) |
| Lift over matched organisations | 2679.65 (95% interval 1041.25 to 6896.10) |
| Lead time (signal to tender) | median 48.0 days; middle half 22.0 to 105.0; 66% at least 30 days ahead (n=11522) |
| Real tenders in scope | 93256; caught 15840 (17%); missed 77416 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the solicitation
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 47984 | 21% (10173) | 12% (11082 of 93256) | 11.35 |
| balanced | 365 | 39242 | 29% (11522) | 17% (15840 of 93256) | 7.16 |
| wide | 730 | 28304 | 31% (8795) | 18% (16913 of 93256) | 7.19 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 39242 scoreable signals (need 30)
- PASS **hit rate**: 29%, 95% interval 29% to 30% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.16 (95% interval 6.75 to 7.59) over a baseline of 4.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2679.65 (95% interval 1041.25 to 6896.10) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 48.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-04: before 29% (8057 of 27469), after 29% (3465 of 11773)

## Leakage
- Signals with any linked tender: 15067. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 211 (1.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-04: before 29% (8057 of 27469), after 29% (3465 of 11773). Holds.

## Organisations
- 1381 organisations in the signals, 1233 found as buyers in the corpus (1158 exact name, 16 by name inside name, 59 by key words, 0 by national id); 148 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-11-09: DEPARTMENT OF VETERANS AFFAIRS, 245-NETWORK CONTRACT OFFICE 5 (36C245), 6640--Cytation 5 multi-mode Plate Reader | NAICS 334516 | PSC 6640 | solicitation no. 36C24523Q0115 (36C24523Q0115). [source](https://sam.gov/opp/0a1622f278a046b697a4511b75fa7de3/view)  
  **Predicted** If a US federal contracting office posts a Sources Sought notice on SAM.gov, expect within 365 days a solicitation (Solicitation or Combined Synopsis/Solicitation) from the same office whose title carries the same two rare words as the notice. Window closes 2023-11-09.  
  **Happened** 2022-12-27, 48 days later: DEPARTMENT OF VETERANS AFFAIRS, 245-NETWORK CONTRACT OFFICE 5 (36C245), 6515--Cytation 5 multi-mode Plate Reader (Brand name or Equal). [sam:867fdead011346b88e4349a893d6d78c](https://sam.gov/opp/867fdead011346b88e4349a893d6d78c/view)
- **Saw** 2023-01-23: DEPARTMENT OF VETERANS AFFAIRS, 261-NETWORK CONTRACT OFFICE 21 (36C261), Z1DA--VISN 21 MACC Group 2, Source Sources Sought Notice Project #662-23-120 Replace Xeriscaping Northeast Portion of Campus | NAICS 236220 | PSC Z1DA | set-aside: Service-Disabled Veteran-Owned Small Business (SDVOSB) Set-A | solicitation no. 36C26123R0038 | magnitude USD 250,000 to 500,000 (36C26123R0038). [source](https://sam.gov/opp/3b0ad04967664cb3bc697d866b2abf0c/view)  
  **Predicted** If a US federal contracting office posts a Sources Sought notice on SAM.gov, expect within 365 days a solicitation (Solicitation or Combined Synopsis/Solicitation) from the same office whose title carries the same two rare words as the notice. Window closes 2024-01-23.  
  **Happened** 2023-05-08, 105 days later: DEPARTMENT OF VETERANS AFFAIRS, 261-NETWORK CONTRACT OFFICE 21 (36C261), Z1DA--VISN 21 Project 662-23-120, Replace Xeriscaping Northeast Portion of Campus. [sam:aef36ba4ebff4b7bbd8302970d10a084](https://sam.gov/opp/aef36ba4ebff4b7bbd8302970d10a084/view)
- **Saw** 2023-12-22: DEPARTMENT OF DEFENSE, DEPT OF THE AIR FORCE, FA8903  772 ESS PK, MATOC for Architect-Engineering (A/E) Services for FSRM and MILCON Title I and Title II projects at Andersen AFB | NAICS 541330 | PSC C211 | set-aside: Small Business Set Aside - Total | solicitation no. FA8903-GUAM-AEIDIQ (FA8903GUAMAEIDIQ). [source](https://sam.gov/opp/3ce7b85254b8414baeb164c862c62784/view)  
  **Predicted** If a US federal contracting office posts a Sources Sought notice on SAM.gov, expect within 365 days a solicitation (Solicitation or Combined Synopsis/Solicitation) from the same office whose title carries the same two rare words as the notice. Window closes 2024-12-21.  
  **Happened** 2024-07-01, 192 days later: DEPARTMENT OF DEFENSE, DEPT OF THE AIR FORCE, FA8903  772 ESS PK, MATOC for Architect-Engineering (A/E) Services for FSRM and MILCON Title I and Title II projects at Andersen AFB. [sam:9d2d12015da34210b82e1bd053625d92](https://sam.gov/opp/9d2d12015da34210b82e1bd053625d92/view)
- **Saw** 2025-01-02: DEPARTMENT OF VETERANS AFFAIRS, 260-NETWORK CONTRACT OFFICE 20 (36C260), Puget Sound VAHCS Garage Security Gate Repair | NAICS 561210 | PSC - | solicitation no. 36C26025Q0160 (36C26025Q0160). [source](https://sam.gov/opp/630ca0a6bdea426082a2f4bab6aa1bf9/view)  
  **Predicted** If a US federal contracting office posts a Sources Sought notice on SAM.gov, expect within 365 days a solicitation (Solicitation or Combined Synopsis/Solicitation) from the same office whose title carries the same two rare words as the notice. Window closes 2026-01-02.  
  **Happened** 2025-01-15, 13 days later: DEPARTMENT OF VETERANS AFFAIRS, 260-NETWORK CONTRACT OFFICE 20 (36C260), Puget Sound VAHCS HySecurity StrongArm M30 Barrier repair. [sam:ed84a8d22d3b4973bddbd5522ee04e85](https://sam.gov/opp/ed84a8d22d3b4973bddbd5522ee04e85/view)
- **Saw** 2025-11-04: DEPARTMENT OF VETERANS AFFAIRS, 262-NETWORK CONTRACT OFFICE 22 (36C262), J065--Install Intercom Speakers in Onyx Clinic | NAICS 238210 | PSC J065 | set-aside: Service-Disabled Veteran-Owned Small Business (SDVOSB) Set-A | solicitation no. 36C26226Q0080 (36C26226Q0080). [source](https://sam.gov/opp/e7b6671df8c94329af461072352c45b5/view)  
  **Predicted** If a US federal contracting office posts a Sources Sought notice on SAM.gov, expect within 365 days a solicitation (Solicitation or Combined Synopsis/Solicitation) from the same office whose title carries the same two rare words as the notice. Window closes 2026-11-04.  
  **Happened** 2025-11-26, 22 days later: DEPARTMENT OF VETERANS AFFAIRS, 262-NETWORK CONTRACT OFFICE 22 (36C262), J063--Install Intercom Speakers in Onyx Clinic -w/wd Fitara Not Required POP 12/21/2025-9/30/2026. [sam:c9c60fdffe6e4a84a338dd47c31aa9d1](https://sam.gov/opp/c9c60fdffe6e4a84a338dd47c31aa9d1/view)

Signals with no tender (false alarms): 2022-10-01 DEPARTMENT OF VETERANS AFFAIRS, 242-NETWORK CONTRACT OFFICE 02 (36C242) (36C24222Q1250); 2023-09-05 DEPARTMENT OF DEFENSE, DEPT OF THE NAVY, COMMANDER (M0026423Q2777); 2024-09-12 DEPARTMENT OF DEFENSE, DEPT OF THE NAVY, NAVFACSYSCOM SOUTHWEST (N6247324R0048).
Tenders with no signal (misses): [sam:24170e7d51ca4cf39f963b79d85a2541](https://sam.gov/opp/24170e7d51ca4cf39f963b79d85a2541/view) 2026-11-27; [sam:25167cab36ad489a8c8ae4ec7b508517](https://sam.gov/opp/25167cab36ad489a8c8ae4ec7b508517/view) 2026-11-27; [sam:387e13e547a74445b9679abe7d29f0c4](https://sam.gov/opp/387e13e547a74445b9679abe7d29f0c4/view) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/w3-us-patient-zero.md section 11", "n_signals": 50843, "hit_rate": 0.37, "median_lead_days": null, "baseline": 0.057, "verdict": "MEASURED", "text": "Sources Sought: 15% by number, 37% with the same-office title rule; title rule in the year before the notice: 5.7%"}

Corpus: 4,720,359 notices (2,120,847 calls), 2022-10-01 to 2026-11-27; plus ../../../bulk2/runs/prompthack-viran/work/w4-forecast/corpus_extra/us-sam-solicitations.jsonl (98928 tenders). Thresholds: lab/bench.py, top of file.

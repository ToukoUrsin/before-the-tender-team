# DEAD: Canada (Québec): Canada Foundation for Innovation decision sheets (tender title names the foundation)

**Idea.** When the federal innovation foundation funds an instrument at a Québec university, the university or its teaching hospital buys that instrument through the provincial tender register.
**Rule.** If the foundation funds a project at an institution, expect a notice in Québec's tender register from the same institution or its teaching hospital whose title names the foundation (FCI / CFI) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Canada Foundation for Innovation, decision sheets per round for Québec (John R. Evans Leaders Fund 2022, 2024, 2025, 2026)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.00, interval 0.88 to 1.13, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 350 in the file, 266 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 65%: 173 of 266 (95% interval 59% to 71%) |
| Baseline 1: same organisations, random days away from the signal's own window | 65% (organisation level; after the signal: 65%; n=266) |
| Baseline 2: matched organisations without the signal | 29% (10 control organisations) |
| Same organisations, same length of time just before the signal | 61% |
| Lift over random days | 1.00 (95% interval 0.88 to 1.13) |
| Lift over matched organisations | 2.20 (95% interval 1.80 to 2.71) |
| Lead time (signal to tender) | median 39.0 days; middle half 32.0 to 230.0; 80% at least 30 days ahead (n=173) |
| Real tenders in scope | 91; caught 71 (78%); missed 20 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 266 | 44% (118) | 55% (50 of 91) | 0.85 |
| balanced | 365 | 266 | 65% (173) | 78% (71 of 91) | 1.00 |
| wide | 540 | 148 | 62% (92) | 87% (79 of 91) | 0.77 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 266 scoreable signals (need 30)
- PASS **hit rate**: 65%, 95% interval 59% to 71% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.88 to 1.13) over a baseline of 65%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.20 (95% interval 1.80 to 2.71) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 73 of 350 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 39.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-13: before 51% (75 of 148), after 83% (98 of 118)

## Leakage
- Signals with any linked tender: 215. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 73. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-13: before 51% (75 of 148), after 83% (98 of 118). Holds.

## Organisations
- 20 organisations in the signals, 20 found as buyers in the corpus (20 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-30: Université de Montréal, Création d'un Laboratoire de recherche sur les maladies cornéennes complexes associés à la neuropathie périphérique | CFI decision sheet 2022-09 | max contribution CAD 109131. [source](https://www.innovation.ca/sites/default/files/2022-09/FCI-JELF-2022-Decisions-Quebec.pdf)  
  **Predicted** If the foundation funds a project at an institution, expect a notice in Québec's tender register from the same institution or its teaching hospital whose title names the foundation (FCI / CFI) within 365 days. Window closes 2023-10-30.  
  **Happened** 2022-12-08, 39 days later: Université de Montréal - Direction des immeubles, 55770_Rmng Lab FCI Nejur FAM_563 - Pavillon de la Faculté de l'aménagement. [seao:1671114](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=eab497a6-165a-4721-96f7-8ffb1cf77f05)
- **Saw** 2022-10-30: McGill University, Platforms to Monitor DNA Damage Repair in Cellulo and Identify Clinically Relevant Biomarkers | CFI decision sheet 2022-09 | max contribution CAD 799793. [source](https://www.innovation.ca/sites/default/files/2022-09/FCI-JELF-2022-Decisions-Quebec.pdf)  
  **Predicted** If the foundation funds a project at an institution, expect a notice in Québec's tender register from the same institution or its teaching hospital whose title names the foundation (FCI / CFI) within 365 days. Window closes 2023-10-30.  
  **Happened** 2022-11-11, 12 days later: Université McGill, Olfactometer for CFI Line item 13-2. Vendor CFI In. [seao:1662282](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=56bdb2c2-0ff6-4e70-80c0-bf4351fb3e31)
- **Saw** 2024-09-13: Université de Montréal, LAVIA: un laboratoire vivant sur l'innovation et l'apprentissage en enseignement supérieur | CFI decision sheet 2024-09 | max contribution CAD 591086. [source](https://www.innovation.ca/sites/default/files/2024-09/Qu%C3%A9bec.pdf)  
  **Predicted** If the foundation funds a project at an institution, expect a notice in Québec's tender register from the same institution or its teaching hospital whose title names the foundation (FCI / CFI) within 365 days. Window closes 2025-09-13.  
  **Happened** 2024-10-15, 32 days later: Université de Montréal - Direction des immeubles, 56104 - FCI Poellhuber Amng Lab A-325 / 555. [seao:20024288](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=0f08f9ff-3aad-46db-8e50-f4fe2379fc4e)
- **Saw** 2025-10-10: McGill University, Long-term health consequences of E-cigarette use | CFI decision sheet 2025-10 | max contribution CAD 210000. [source](https://www.innovation.ca/sites/default/files/2025-10/Qu%C3%A9bec.pdf)  
  **Predicted** If the foundation funds a project at an institution, expect a notice in Québec's tender register from the same institution or its teaching hospital whose title names the foundation (FCI / CFI) within 365 days. Window closes 2026-10-10.  
  **Happened** 2026-05-28, 230 days later: Université McGill, VWR Quote #:CFI-860295763177574-232CABINET CLSII B. [seao:20149130](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=22c4cacd-2cc0-420f-b84d-9450ed425f46)
- **Saw** 2025-10-10: Université de Sherbrooke, Biodiversity dynamics of plant-insect food webs | CFI decision sheet 2025-10 | max contribution CAD 124239. [source](https://www.innovation.ca/sites/default/files/2025-10/Qu%C3%A9bec.pdf)  
  **Predicted** If the foundation funds a project at an institution, expect a notice in Québec's tender register from the same institution or its teaching hospital whose title names the foundation (FCI / CFI) within 365 days. Window closes 2026-10-10.  
  **Happened** 2026-06-04, 237 days later: Université de Sherbrooke -Service des ressources financières-  Section de l'approvisionnement, Travaux d'insonorisation d'installation d'une fenêtre d'observation (Projet FCI AP).. [seao:20150848](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=0b5890a2-a91c-468c-b12a-6f2ee26c0ff7)

Signals with no tender (false alarms): 2022-10-30 Bishop’s University; 2022-10-30 Université Laval; 2024-09-13 Université Laval.
Tenders with no signal (misses): [seao:20106389](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=02e4e28b-f465-4570-899f-fba831958af3) 2025-11-19; [seao:20089348](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=33a7e90c-2433-46ae-a70e-7689bed05d2d) 2025-08-14; [seao:20019074](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=5c9ad6ee-bf82-4bb6-8882-f24c82a43538) 2024-09-16.

## Earlier claim
- {"where": "signals/proof/grant-registers-world.md; signals_summary.csv row grant-registers-world", "n_signals": 350, "hit_rate": null, "median_lead_days": 55, "baseline": null, "verdict": "PARTIAL", "text": "Québec PROVEN on a small sample: 14 hand-confirmed dated pairs, median 55 days (12 positive pairs median 117 days; 2 purchases published 1 and 4 days before the announcement); most are direct contracts"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-03-01 to 2026-11-22; plus lab/corpus_extra/ca-seao-notices-full.jsonl (343576 tenders). Thresholds: lab/bench.py, top of file.

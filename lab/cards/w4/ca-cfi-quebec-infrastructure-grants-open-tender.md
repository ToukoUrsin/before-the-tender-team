# PARTIAL: Canada (Québec): Canada Foundation for Innovation decision sheets (open tender calls only)

**Idea.** When the federal innovation foundation funds an instrument at a Québec university, the university or its teaching hospital buys that instrument through the provincial tender register.
**Rule.** If the foundation funds a project whose title names an instrument class, expect an open or invited call for tenders in Québec's register from the same institution or its teaching hospital naming that instrument class within 365 days (direct contracts and contract results are not counted).
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Canada Foundation for Innovation, decision sheets per round for Québec (John R. Evans Leaders Fund 2022, 2024, 2025, 2026)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.06 (95% interval 0.71 to 1.58) over a baseline of 49%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-09-13: before 71% (15 of 21), after 36% (9 of 25))

| | |
|---|---|
| Signals | 350 in the file, 46 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 52%: 24 of 46 (95% interval 38% to 66%) |
| Baseline 1: same organisations, random days away from the signal's own window | 49% (organisation level; after the signal: 52%; n=46) |
| Baseline 2: matched organisations without the signal | 12% (32 control organisations) |
| Same organisations, same length of time just before the signal | 50% |
| Lift over random days | 1.06 (95% interval 0.71 to 1.58) |
| Lift over matched organisations | 4.02 (95% interval 1.82 to 8.84) |
| Lead time (signal to tender) | median 169.5 days; middle half 112.5 to 237.5; 92% at least 30 days ahead (n=24) |
| Real tenders in scope | 4246; caught 47 (1.1%); missed 4199 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which projects count: only those whose title names an instrument class, or every funded project
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["instrument class named"] | 46 | 52% (24) | 1.1% (47 of 4246) | 1.06 |
| balanced | ["instrument class named"] | 46 | 52% (24) | 1.1% (47 of 4246) | 1.06 |
| wide | ["instrument class named", "no instrument class named"] | 266 | 37% (98) | 11% (486 of 4246) | 0.97 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 46 scoreable signals (need 30)
- PASS **hit rate**: 52%, 95% interval 38% to 66% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.06 (95% interval 0.71 to 1.58) over a baseline of 49%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.02 (95% interval 1.82 to 8.84) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 73 of 350 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 169.5 days (need 30)
- FAIL **holds after the cut date**: cut 2024-09-13: before 71% (15 of 21), after 36% (9 of 25)

## Leakage
- Signals with any linked tender: 114. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 73. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-13: before 71% (15 of 21), after 36% (9 of 25). Does not hold.

## Organisations
- 20 organisations in the signals, 20 found as buyers in the corpus (20 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-30: McGill University, An Automated High Content Platform for the Rapid Imaging of 3D Brain Organoids | CFI decision sheet 2022-09 | max contribution CAD 788188. [source](https://www.innovation.ca/sites/default/files/2022-09/FCI-JELF-2022-Decisions-Quebec.pdf)  
  **Predicted** If the foundation funds a project whose title names an instrument class, expect an open or invited call for tenders in Québec's register from the same institution or its teaching hospital naming that instrument class within 365 days (direct contracts and contract results are not counted). Window closes 2023-10-30.  
  **Happened** 2023-01-19, 81 days later: Centre universitaire de santé McGill., Acquisition de quatre (04) tables d'imagerie (fluoroscopie) et accessoires complets. [seao:1682747](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=73c6361d-dd64-4ef8-9ec9-a5062f49ab30)
- **Saw** 2022-10-30: Université de Sherbrooke, Electron Microscopy Platform to Study Kidney Pathologies, Chronic Pain and Nanoparticule Structure | CFI decision sheet 2022-09 | max contribution CAD 404699. [source](https://www.innovation.ca/sites/default/files/2022-09/FCI-JELF-2022-Decisions-Quebec.pdf)  
  **Predicted** If the foundation funds a project whose title names an instrument class, expect an open or invited call for tenders in Québec's register from the same institution or its teaching hospital naming that instrument class within 365 days (direct contracts and contract results are not counted). Window closes 2023-10-30.  
  **Happened** 2022-12-09, 40 days later: Université de Sherbrooke -Service des ressources financières-  Section de l'approvisionnement, Agrandissement du 3IT pour un microscope électronique et pour les développements futurs de la recherche. [seao:1669756](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=2acae6cb-d143-45ab-8653-ec632e86199b)
- **Saw** 2024-09-13: Université Laval, A Neuro-computational Approach to Understand and Quantify Pain Perception | CFI decision sheet 2024-09 | max contribution CAD 120529. [source](https://www.innovation.ca/sites/default/files/2024-09/Qu%C3%A9bec.pdf)  
  **Predicted** If the foundation funds a project whose title names an instrument class, expect an open or invited call for tenders in Québec's register from the same institution or its teaching hospital naming that instrument class within 365 days (direct contracts and contract results are not counted). Window closes 2025-09-13.  
  **Happened** 2025-02-28, 168 days later: Université Laval, ACQUISITION DE TROIS (3) SERVEURS PHYSIQUES BLUECAT ET ABONNEMENT ANNUEL AUX LICENCES D’UTILISATION DNS/DHCP. [seao:20052902](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=37f64fa0-1bf1-483c-83ea-56be9267f49d)
- **Saw** 2025-10-10: Université Laval, Single-cell high-throughput proteomics to pioneer tailored immunotherapy strategies in pediatric oncology | CFI decision sheet 2025-10 | max contribution CAD 175533. [source](https://www.innovation.ca/sites/default/files/2025-10/Qu%C3%A9bec.pdf)  
  **Predicted** If the foundation funds a project whose title names an instrument class, expect an open or invited call for tenders in Québec's register from the same institution or its teaching hospital naming that instrument class within 365 days (direct contracts and contract results are not counted). Window closes 2026-10-10.  
  **Happened** 2026-06-03, 236 days later: CHU de Québec-Université Laval, Spectromètre de masse en tandem à chromatographe liquide (LC-MS/MS)). [seao:20150416](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=c3ca30d7-49db-46c5-aea0-f0895f9752e8)
- **Saw** 2025-10-10: Université de Montréal, Automated and fast-imaging platform for thick samples to study the brain and the retina | CFI decision sheet 2025-10 | max contribution CAD 322970. [source](https://www.innovation.ca/sites/default/files/2025-10/Qu%C3%A9bec.pdf)  
  **Predicted** If the foundation funds a project whose title names an instrument class, expect an open or invited call for tenders in Québec's register from the same institution or its teaching hospital naming that instrument class within 365 days (direct contracts and contract results are not counted). Window closes 2026-10-10.  
  **Happened** 2026-07-07, 270 days later: Université de Montréal, Acquisition d’un appareil d’échocardiographie pour grands animaux de dernière génération. [seao:20158002](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=1f05775a-af95-4515-ba3e-69d5cc10031c)

Signals with no tender (false alarms): 2022-10-30 McGill University; 2025-10-10 McGill University; 2025-10-10 Université de Montréal.
Tenders with no signal (misses): [seao:20184993](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=52bca1dc-e718-4278-af51-bdbf0bd50218) 2026-11-22; [seao:20182921](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=9c07dd1e-5d66-48d1-91da-a3b401578105) 2026-11-20; [seao:20184345](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=242dc588-1eaf-4a9a-b43d-95df23e59c91) 2026-11-20.

## Earlier claim
- {"where": "signals/proof/grant-registers-world.md; signals_summary.csv row grant-registers-world", "n_signals": 350, "hit_rate": null, "median_lead_days": 55, "baseline": null, "verdict": "PARTIAL", "text": "Québec PROVEN on a small sample: 14 hand-confirmed dated pairs, median 55 days (12 positive pairs median 117 days; 2 purchases published 1 and 4 days before the announcement); most are direct contracts"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-03-01 to 2026-11-22; plus lab/corpus_extra/ca-seao-notices-full.jsonl (343576 tenders). Thresholds: lab/bench.py, top of file.

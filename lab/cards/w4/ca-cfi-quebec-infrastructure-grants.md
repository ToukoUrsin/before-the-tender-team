# DEAD: Canada (Québec): Canada Foundation for Innovation decision sheets

**Idea.** When the federal innovation foundation funds an instrument at a Québec university, the university or its teaching hospital buys that instrument through the provincial tender register.
**Rule.** If the foundation funds a project whose title names an instrument class, expect a notice in Québec's tender register (open tender, invitation contract or direct contract) from the same institution or its teaching hospital naming that instrument class within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Canada Foundation for Innovation, decision sheets per round for Québec (John R. Evans Leaders Fund 2022, 2024, 2025, 2026)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.06, interval 0.91 to 1.24, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 86% of random days are followed by one inside the window, so the best possible lift is 1.17 and the measured one is 1.06

| | |
|---|---|
| Signals | 350 in the file, 46 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 91%: 42 of 46 (95% interval 80% to 97%) |
| Baseline 1: same organisations, random days away from the signal's own window | 86% (organisation level; after the signal: 91%; n=46) |
| Baseline 2: matched organisations without the signal | 35% (28 control organisations) |
| Same organisations, same length of time just before the signal | 87% |
| Lift over random days | 1.06 (95% interval 0.91 to 1.24) |
| Lift over matched organisations | 2.58 (95% interval 1.73 to 3.84) |
| Lead time (signal to tender) | median 64.0 days; middle half 24.0 to 109.5; 71% at least 30 days ahead (n=42) |
| Real tenders in scope | 26604; caught 267 (1.0%); missed 26337 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which projects count: only those whose title names an instrument class, or every funded project
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["instrument class named"] | 46 | 91% (42) | 1.0% (267 of 26604) | 1.06 |
| balanced | ["instrument class named"] | 46 | 91% (42) | 1.0% (267 of 26604) | 1.06 |
| wide | ["instrument class named", "no instrument class named"] | 266 | 69% (184) | 13% (3429 of 26604) | 1.05 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 46 scoreable signals (need 30)
- PASS **hit rate**: 91%, 95% interval 80% to 97% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.06 (95% interval 0.91 to 1.24) over a baseline of 86%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.58 (95% interval 1.73 to 3.84) over a baseline of 35%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 73 of 350 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 64.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-13: before 90% (19 of 21), after 92% (23 of 25)

## Leakage
- Signals with any linked tender: 215. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 73. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-13: before 90% (19 of 21), after 92% (23 of 25). Holds.

## Organisations
- 20 organisations in the signals, 20 found as buyers in the corpus (20 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-30: Université de Montréal, Electron Microscopy Infrastructure for Advanced Imaging and Structural Biology Applications | CFI decision sheet 2022-09 | max contribution CAD 798843. [source](https://www.innovation.ca/sites/default/files/2022-09/FCI-JELF-2022-Decisions-Quebec.pdf)  
  **Predicted** If the foundation funds a project whose title names an instrument class, expect a notice in Québec's tender register (open tender, invitation contract or direct contract) from the same institution or its teaching hospital naming that instrument class within 365 days. Window closes 2023-10-30.  
  **Happened** 2022-11-22, 23 days later: Université de Montréal., Microscope confocal. [seao:1665010](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=90c95d8a-df5b-4d3c-b875-2046c8b953f3)
- **Saw** 2022-10-30: Université du Québec - Institut national de la recherche scientifique, Characterization of Rock and Geochronometer Deformation with Electron Backscatter Diffraction (EBSD) | CFI decision sheet 2022-09 | max contribution CAD 125080. [source](https://www.innovation.ca/sites/default/files/2022-09/FCI-JELF-2022-Decisions-Quebec.pdf)  
  **Predicted** If the foundation funds a project whose title names an instrument class, expect a notice in Québec's tender register (open tender, invitation contract or direct contract) from the same institution or its teaching hospital naming that instrument class within 365 days. Window closes 2023-10-30.  
  **Happened** 2023-04-03, 155 days later: Institut national de la recherche scientifique (INRS), Achat d'un diffractomètre avec tube à l’argent et miroir concentrateur. [seao:1710251](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=cce71a12-9149-479a-9b2b-cab2707b6d74)
- **Saw** 2024-09-13: Université de Montréal, NEUROsciences and Cortical ORganoid (NEUROCOR) Lab | CFI decision sheet 2024-09 | max contribution CAD 250000. [source](https://www.innovation.ca/sites/default/files/2024-09/Qu%C3%A9bec.pdf)  
  **Predicted** If the foundation funds a project whose title names an instrument class, expect a notice in Québec's tender register (open tender, invitation contract or direct contract) from the same institution or its teaching hospital naming that instrument class within 365 days. Window closes 2025-09-13.  
  **Happened** 2024-09-30, 17 days later: Université de Montréal., Acquisition d'un système d'imagerie de cellules vivantes multicanaux. [seao:20021675](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=7dab0f43-2b4a-497c-880c-c6002b5f7856)
- **Saw** 2025-10-10: McGill University, Long-term health consequences of E-cigarette use | CFI decision sheet 2025-10 | max contribution CAD 210000. [source](https://www.innovation.ca/sites/default/files/2025-10/Qu%C3%A9bec.pdf)  
  **Predicted** If the foundation funds a project whose title names an instrument class, expect a notice in Québec's tender register (open tender, invitation contract or direct contract) from the same institution or its teaching hospital naming that instrument class within 365 days. Window closes 2026-10-10.  
  **Happened** 2025-12-13, 64 days later: Institut de recherche du centre Universitaire de santé McGill., solution de séquençage multiomique. [seao:20111500](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=32dfbcd7-9fd8-4ba6-8caa-9795395a7ca9)
- **Saw** 2025-10-10: Université Laval, Single-cell high-throughput proteomics to pioneer tailored immunotherapy strategies in pediatric oncology | CFI decision sheet 2025-10 | max contribution CAD 175533. [source](https://www.innovation.ca/sites/default/files/2025-10/Qu%C3%A9bec.pdf)  
  **Predicted** If the foundation funds a project whose title names an instrument class, expect a notice in Québec's tender register (open tender, invitation contract or direct contract) from the same institution or its teaching hospital naming that instrument class within 365 days. Window closes 2026-10-10.  
  **Happened** 2026-01-26, 108 days later: Santé Québec - CHU de Québec - Université Laval , Contrat de serv.: Entretien préventif spectromètre de masse série 20410167. [seao:20119006](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=9e15803d-04d5-4ab9-b2ab-16fa0567bc74)

Signals with no tender (false alarms): 2022-10-30 McGill University; 2022-10-30 Université du Québec à Montréal; 2025-10-10 McGill University.
Tenders with no signal (misses): [seao:20184993](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=52bca1dc-e718-4278-af51-bdbf0bd50218) 2026-11-22; [seao:20144843](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=08c15df5-28cb-4fc8-bd08-7a8b2051874b) 2026-11-20; [seao:20181363](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=c6082b04-9aab-4a3e-9eb9-cf306c03582e) 2026-11-20.

## Earlier claim
- {"where": "signals/proof/grant-registers-world.md; signals_summary.csv row grant-registers-world", "n_signals": 350, "hit_rate": null, "median_lead_days": 55, "baseline": null, "verdict": "PARTIAL", "text": "Québec PROVEN on a small sample: 14 hand-confirmed dated pairs, median 55 days (12 positive pairs median 117 days; 2 purchases published 1 and 4 days before the announcement); most are direct contracts"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-03-01 to 2026-11-22; plus lab/corpus_extra/ca-seao-notices-full.jsonl (343576 tenders). Thresholds: lab/bench.py, top of file.

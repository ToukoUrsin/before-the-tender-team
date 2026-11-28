# PARTIAL: Canada (Québec): Canada Foundation for Innovation decision sheets

**Idea.** When the federal innovation foundation funds an instrument at a Québec university, the university or its teaching hospital buys that instrument through the provincial tender register.
**Rule.** If the foundation funds a project whose title names an instrument class, expect a notice in Québec's tender register (open tender, invitation contract or direct contract) from the same institution or its teaching hospital naming that instrument class within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Canada Foundation for Innovation, decision sheets per round for Québec (John R. Evans Leaders Fund 2022, 2024, 2025, 2026)

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: beats matched organisations without the signal (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 350 in the file, 46 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 89%: 41 of 46 (95% interval 77% to 95%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Lead time (signal to tender) | median 101.0 days; middle half 59.0 to 174.0; 80% at least 30 days ahead (n=41) |
| Real tenders in scope | 332; caught 153 (46%); missed 179 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which projects count: only those whose title names an instrument class, or every funded project
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["instrument class named"] | 46 | 89% (41) | 46% (153 of 332) | n/a |
| balanced | ["instrument class named"] | 46 | 89% (41) | 46% (153 of 332) | n/a |
| wide | ["instrument class named", "no instrument class named"] | 248 | 23% (56) | 49% (162 of 332) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 46 scoreable signals (need 30)
- PASS **hit rate**: 89%, 95% interval 77% to 95% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- FAIL **beats matched organisations without the signal**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 73 of 350 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 101.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-13: before 90% (19 of 21), after 88% (22 of 25)

## Leakage
- Signals with any linked tender: 62. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 73. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-13: before 90% (19 of 21), after 88% (22 of 25). Holds.

## Organisations
- 20 organisations in the signals, 11 found as buyers in the corpus (11 exact name, 0 by name inside name, 0 by key words, 0 by national id); 9 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-09-13: Université Laval, A Neuro-computational Approach to Understand and Quantify Pain Perception | CFI decision sheet 2024-09 | max contribution CAD 120529. [source](https://www.innovation.ca/sites/default/files/2024-09/Qu%C3%A9bec.pdf)  
  **Predicted** If the foundation funds a project whose title names an instrument class, expect a notice in Québec's tender register (open tender, invitation contract or direct contract) from the same institution or its teaching hospital naming that instrument class within 365 days. Window closes 2025-09-13.  
  **Happened** 2024-11-11, 59 days later: Santé Québec - CHU de Québec - Université Laval, Remplacement serveur Syngovia. [SEAO-58e6838c-0b13-4fae-8d1e-7c4ff13adb1e](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=58e6838c-0b13-4fae-8d1e-7c4ff13adb1e)
- **Saw** 2025-10-10: Université de Montréal, Spinning disc microscopy infrastructure for advanced imaging and structural biology applications | CFI decision sheet 2025-10 | max contribution CAD 171600. [source](https://www.innovation.ca/sites/default/files/2025-10/Qu%C3%A9bec.pdf)  
  **Predicted** If the foundation funds a project whose title names an instrument class, expect a notice in Québec's tender register (open tender, invitation contract or direct contract) from the same institution or its teaching hospital naming that instrument class within 365 days. Window closes 2026-10-10.  
  **Happened** 2026-01-19, 101 days later: Université de Montréal, Acquisition d'objectifs de microscopes. [SEAO-f2f5f6e5-e4be-48dd-957e-c8655c421b81](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=f2f5f6e5-e4be-48dd-957e-c8655c421b81)
- **Saw** 2025-10-10: Polytechnique Montréal, Infrastructure for autonomous robot-assisted in-situ subsurface prospecting of critical minerals | CFI decision sheet 2025-10 | max contribution CAD 175000. [source](https://www.innovation.ca/sites/default/files/2025-10/Qu%C3%A9bec.pdf)  
  **Predicted** If the foundation funds a project whose title names an instrument class, expect a notice in Québec's tender register (open tender, invitation contract or direct contract) from the same institution or its teaching hospital naming that instrument class within 365 days. Window closes 2026-10-10.  
  **Happened** 2026-04-02, 174 days later: École Polytechnique, Acquisition d'une infrastructure de laboratoire de robotique lunaire et d'environnements extrêmes.. [SEAO-2c957d65-e897-4646-9031-9e02f86d4b00](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=2c957d65-e897-4646-9031-9e02f86d4b00)
- **Saw** 2025-10-10: Université de Montréal, Coherent terahertz spectroscopy facility for quantum materials discovery | CFI decision sheet 2025-10 | max contribution CAD 373909. [source](https://www.innovation.ca/sites/default/files/2025-10/Qu%C3%A9bec.pdf)  
  **Predicted** If the foundation funds a project whose title names an instrument class, expect a notice in Québec's tender register (open tender, invitation contract or direct contract) from the same institution or its teaching hospital naming that instrument class within 365 days. Window closes 2026-10-10.  
  **Happened** 2025-10-27, 17 days later: Université de Montréal, Kit portable d'acquisition par spectroscopie 8 canaux avec logiciel et accessoires. [SEAO-f40fdeff-8489-4e15-aa73-75878ca48369](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=f40fdeff-8489-4e15-aa73-75878ca48369)
- **Saw** 2025-10-10: McGill University, Long-term health consequences of E-cigarette use | CFI decision sheet 2025-10 | max contribution CAD 210000. [source](https://www.innovation.ca/sites/default/files/2025-10/Qu%C3%A9bec.pdf)  
  **Predicted** If the foundation funds a project whose title names an instrument class, expect a notice in Québec's tender register (open tender, invitation contract or direct contract) from the same institution or its teaching hospital naming that instrument class within 365 days. Window closes 2026-10-10.  
  **Happened** 2026-07-07, 270 days later: Université McGill, Système de séquençage (MiSeq i100 Plus)/ Sequencing System (MiSeq i100 Plus). [SEAO-13c1a26e-6921-4381-95b5-ef0639311856](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=13c1a26e-6921-4381-95b5-ef0639311856)

Signals with no tender (false alarms): 2022-10-30 McGill University; 2022-10-30 Université du Québec à Montréal; 2025-10-10 McGill University.
Tenders with no signal (misses): [SEAO-e3083a80-38be-4252-a9c4-59f531f525b1](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=e3083a80-38be-4252-a9c4-59f531f525b1) 2026-11-20; [SEAO-a972e458-d7f0-40f5-ac1b-fa1e3395cd85](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=a972e458-d7f0-40f5-ac1b-fa1e3395cd85) 2026-11-20; [SEAO-1033976b-9f32-4f87-b2de-57a502960511](https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=1033976b-9f32-4f87-b2de-57a502960511) 2026-11-19.

## Earlier claim
- {"where": "signals/proof/grant-registers-world.md; signals_summary.csv row grant-registers-world", "n_signals": 350, "hit_rate": null, "median_lead_days": 55, "baseline": null, "verdict": "PARTIAL", "text": "Québec PROVEN on a small sample: 14 hand-confirmed dated pairs, median 55 days (12 positive pairs median 117 days; 2 purchases published 1 and 4 days before the announcement); most are direct contracts"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/ca-seao-notices-matched-cfi.jsonl (333 tenders). Thresholds: lab/bench.py, top of file.

# PARTIAL: France: France 2030 research projects (ANR decision code) quoted in a later tender

**Idea.** A French lab that wins a France 2030 equipment or programme grant gets a public ANR code; when it buys an instrument with the money, the tender quotes that code.
**Rule.** If a France 2030 project starts, expect a TED contract notice that quotes its ANR code within 1,095 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** ANR open data "ANR_02 Projets ANR DGPIE" (France 2030 / PIA projects), data.gouv.fr

**Verdict: PARTIAL.** fails: hit rate (0.5%, 95% interval 0.1% to 1.8% (lower end must reach 10%)); fails: holds after the cut date (cut 2023-05-31: before 0.7% (2 of 288), after 0% (0 of 104))

| | |
|---|---|
| Signals | 2414 in the file, 392 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 0.5%: 2 of 392 (95% interval 0.1% to 1.8%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 92% (5 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.08 (95% interval 1.05 to 1.12) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 4 codes ever seen in a notice |
| Lead time (signal to tender) | median 773.0 days; middle half 728.5 to 817.5; 100% at least 30 days ahead (n=2) |
| Real tenders in scope | 326563; caught 2 (0%); missed 326561 |
| Of those in Viran's dataset | 909 in scope, 0 caught |

## What to tune: which funding actions count: only equipment actions, or also research programmes, or every France 2030 action
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["equipment action"] | 54 | 1.8% (1) | 0% (1 of 326563) | n/a |
| balanced | ["equipment action", "priority research programme"] | 392 | 0.5% (2) | 0% (2 of 326563) | n/a |
| wide | ["equipment action", "other France 2030 action", "priority research programme"] | 690 | 0.3% (2) | 0% (3 of 326563) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 392 scoreable signals (need 30)
- FAIL **hit rate**: 0.5%, 95% interval 0.1% to 1.8% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 3 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 2403 of 2414 dates are estimates; scored 30 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 773.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-05-31: before 0.7% (2 of 288), after 0% (0 of 104)

## Leakage
- Signals with any linked tender: 3. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 2403. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 4; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 1.

## Out of time
- cut 2023-05-31: before 0.7% (2 of 288), after 0% (0 of 104). Does not hold.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (0 exact name, 1 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-10-31: Agence nationale de la recherche (funder; the project file does not name the coordinator), ALADIN | Activ Learning to Accelerate Biocatalyst Development For Industrial biotechnology | action ESRE 2021 (ANR-21-ESRE-0021). [source](https://anr.fr/Projet-ANR-21-ESRE-0021)  
  **Predicted** If a France 2030 project starts, expect a TED contract notice that quotes its ANR code within 1,095 days. Window closes 2024-10-30.  
  **Happened** 2023-09-15, 684 days later: insa de Toulouse, marche 2023-020 : fourniture, installation et mise en service D'Un automate pour L'Analyse des biomolecules. [ted:555156-2023](https://ted.europa.eu/en/notice/-/detail/555156-2023)
- **Saw** 2022-02-02: Agence nationale de la recherche (funder; the project file does not name the coordinator), CISAM+ | Cité de l'Innovation et des Savoirs Aix Marseille + | action EXES 2021 (ANR-21-EXES-0001). [source](https://anr.fr/Projet-ANR-21-EXES-0001)  
  **Predicted** If a France 2030 project starts, expect a TED contract notice that quotes its ANR code within 1,095 days. Window closes 2025-02-01.  
  **Happened** 2024-06-13, 862 days later: Université d'aix marseille, Acquisition d'un réacteur de dégradation par voie d'oxydation avancée pour l'épuration des eaux résiduaires, de surface et souterraines dans le cadre du projet REACTISS. [ted:349787-2024](https://ted.europa.eu/en/notice/-/detail/349787-2024)

Signals with no tender (false alarms): 2021-03-17 Agence nationale de la recherche (funder; the project file does not name the coordinator) (ANR-21-ESRE-0008); 2022-12-01 Agence nationale de la recherche (funder; the project file does not name the coordinator) (ANR-22-PEXD-0009); 2023-05-31 Agence nationale de la recherche (funder; the project file does not name the coordinator) (ANR-22-PESN-0010).
Tenders with no signal (misses): [ted:824546-2026](https://ted.europa.eu/en/notice/-/detail/824546-2026) 2026-11-27; [ted:824561-2026](https://ted.europa.eu/en/notice/-/detail/824561-2026) 2026-11-27; [ted:824628-2026](https://ted.europa.eu/en/notice/-/detail/824628-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/fr-anr-equipex.md; signals_summary.csv row fr-anr-equipex", "n_signals": null, "hit_rate": null, "median_lead_days": 1020, "baseline": null, "verdict": "PARTIAL", "text": "tenders quote ANR codes or name the EquipEx+/PEPR project; EquipEx+ median 1,020 days from the winner list to the tender (n=13); fewer than one French tender in a thousand quotes a code; a watchlist of funded labs, not a timing signal"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

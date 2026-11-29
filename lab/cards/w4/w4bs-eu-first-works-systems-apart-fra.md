# PARTIAL: France: first works call for a named building without installation lots, then the building-systems call

**Idea.** Same rule, one country.
**Rule.** If a buyer in France publishes the first works call naming a building and that procedure has no building installation lot (CPV 453), expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (first works call for a building named earlier in a design contest or architect call)

**Verdict: PARTIAL.** fails: hit rate (12%, 95% interval 8.8% to 15% (lower end must reach 10%))

| | |
|---|---|
| Signals | 471 in the file, 377 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 44 of 377 (95% interval 8.8% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.0% (organisation level; after the signal: 12%; n=377) |
| Baseline 2: matched organisations without the signal | 0.2% (304 control organisations) |
| Same organisations, same length of time just before the signal | 0.8% |
| Lift over random days | 10.32 (95% interval 3.88 to 27.44) |
| Lift over matched organisations | 40.45 (95% interval 6.13 to 266.81) |
| Lead time (signal to tender) | median 95.0 days; middle half 44.0 to 221.0; 91% at least 30 days ahead (n=44) |
| Real tenders in scope | 3776; caught 58 (1.5%); missed 3718 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long after the first works call we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 413 | 8.2% (34) | 1.0% (39 of 3776) | 8.64 |
| balanced | 365 | 377 | 12% (44) | 1.5% (58 of 3776) | 10.32 |
| wide | 730 | 248 | 12% (30) | 1.8% (70 of 3776) | 9.80 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 377 scoreable signals (need 30)
- FAIL **hit rate**: 12%, 95% interval 8.8% to 15% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 10.32 (95% interval 3.88 to 27.44) over a baseline of 1.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 40.45 (95% interval 6.13 to 266.81) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 95.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-09: before 11% (30 of 264), after 12% (14 of 113)

## Leakage
- Signals with any linked tender: 58. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (4.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 471.

## Out of time
- cut 2025-01-09: before 11% (30 of 264), after 12% (14 of 113). Holds.

## Organisations
- 335 organisations in the signals, 335 found as buyers in the corpus (335 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-01-10: Département de l'Ain, extension et réhabilitation du collège "Le Paruthiol" à Péron (01360) -  lot no1 : terrassements, soutènements, VRD (lot anticipé). [source](https://ted.europa.eu/en/notice/-/detail/10479-2022)  
  **Predicted** If a buyer in France publishes the first works call naming a building and that procedure has no building installation lot (CPV 453), expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days. Window closes 2023-01-10.  
  **Happened** 2022-02-11, 32 days later: departement de l ain, extension et réhabilitation du collège &quot;Le Paruthiol&quot; à Péron (01360).. [ted:73241-2022](https://ted.europa.eu/en/notice/-/detail/73241-2022)
- **Saw** 2024-03-01: Département du Lot, Unification par restructuration du collège &amp;quot;les Sept Tours&amp;quot; à MARTEL - LOT N°1 : DEMOLITION / CURAGE / DESAMIANTAGE. [source](https://ted.europa.eu/en/notice/-/detail/129045-2024)  
  **Predicted** If a buyer in France publishes the first works call naming a building and that procedure has no building installation lot (CPV 453), expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days. Window closes 2025-03-01.  
  **Happened** 2024-10-08, 221 days later: DEPARTEMENT DU LOT, Unification par restructuration du collège &amp;quot;les 7 Tours&amp;quot; à MARTEL. [ted:604871-2024](https://ted.europa.eu/en/notice/-/detail/604871-2024)
- **Saw** 2024-12-24: résidence Abbé Lefrançois - eHPAD, Marché de concession de travaux et de service portant sur la réalisation et l'exploitation d'une solution de production de chaleur pour l'EHPAD de Steenwerck. [source](https://ted.europa.eu/en/notice/-/detail/792921-2024)  
  **Predicted** If a buyer in France publishes the first works call naming a building and that procedure has no building installation lot (CPV 453), expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days. Window closes 2025-12-24.  
  **Happened** 2025-02-03, 41 days later: Résidence Abbé Lefrançois - EHPAD, Marché Public de Travaux pour la réhabilitation de l'Ehpad de Steenwerck avec intégration de micro-crèche à Steenwerck. [ted:73990-2025](https://ted.europa.eu/en/notice/-/detail/73990-2025)
- **Saw** 2025-03-04: SPL de l'ARTOIS, 200006-Réhabilitation du groupe scolaire Brassens Kergomard à OIGNIES - Travaux de curage et de désamiantage. [source](https://ted.europa.eu/en/notice/-/detail/142444-2025)  
  **Predicted** If a buyer in France publishes the first works call naming a building and that procedure has no building installation lot (CPV 453), expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days. Window closes 2026-03-04.  
  **Happened** 2025-05-28, 85 days later: SPL DE L'ARTOIS, 20006-Réhabilitation du groupe scolaire Brassens Kergomard à OIGNIES. [ted:344017-2025](https://ted.europa.eu/en/notice/-/detail/344017-2025)
- **Saw** 2025-07-18: Partenord Habitat, Marchés de travaux de bâtiment en corps d'état séparés pour la construction de 22 logements individuels et la réhabilitation de 28 logements individuels, Cité Billion à SAINT QUENTIN. [source](https://ted.europa.eu/en/notice/-/detail/469751-2025)  
  **Predicted** If a buyer in France publishes the first works call naming a building and that procedure has no building installation lot (CPV 453), expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days. Window closes 2026-07-18.  
  **Happened** 2026-03-25, 250 days later: Partenord Habitat, Marchés de travaux de construction de 22 logements individuels et de réhabilitation de 28 logements individuels, rue Emile Billion, Berthelot et place Chamberlain à SAINT QUENTIN - Relance des lots 4 et 5 et Ajout des lots 7, 8 et 9. [ted:204816-2026](https://ted.europa.eu/en/notice/-/detail/204816-2026)

Signals with no tender (false alarms): 2021-06-01 Communauté agglo Albigeois; 2023-07-05 commune de bastia; 2025-04-01 regie immobiliere de la ville de paris.
Tenders with no signal (misses): [ted:826061-2026](https://ted.europa.eu/en/notice/-/detail/826061-2026) 2026-11-27; [ted:827333-2026](https://ted.europa.eu/en/notice/-/detail/827333-2026) 2026-11-27; [ted:822623-2026](https://ted.europa.eu/en/notice/-/detail/822623-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

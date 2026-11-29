# DEAD: EU: architect call for a named building not yet seen in any works call, then the works call

**Idea.** The design call names a building no works call of the buyer has named before.
**Rule.** If a buyer publishes a call for architectural design services naming a building that none of its works calls since 2017 has named, expect a works call from the same buyer naming it within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design contest notices; architectural service notices, CPV 712)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.09, interval 0.96 to 1.23, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 16898 in the file, 10973 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.8%: 854 of 10973 (95% interval 7.3% to 8.3%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.3% (organisation level; after the signal: 7.9%; n=6061) |
| Baseline 2: matched organisations without the signal | 0.5% (4849 control organisations) |
| Same organisations, same length of time just before the signal | 1.6% |
| Lift over random days | 1.09 (95% interval 0.96 to 1.23) |
| Lift over matched organisations | 15.51 (95% interval 11.83 to 20.34) |
| Lead time (signal to tender) | median 497.0 days; middle half 318.2 to 623.0; 95% at least 30 days ahead (n=854) |
| Real tenders in scope | 183643; caught 3332 (1.8%); missed 180311 |
| Of those in Viran's dataset | 525 in scope, 13 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 13904 | 3.1% (427) | 0.7% (1247 of 183643) | 0.63 |
| balanced | 730 | 10973 | 7.8% (854) | 1.8% (3332 of 183643) | 1.09 |
| wide | 1095 | 7896 | 11% (891) | 3.2% (5939 of 183643) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 10973 scoreable signals (need 30)
- FAIL **hit rate**: 7.8%, 95% interval 7.3% to 8.3% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.09 (95% interval 0.96 to 1.23) over a baseline of 7.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 15.51 (95% interval 11.83 to 20.34) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.4% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 497.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-10-31: before 5.0% (387 of 7692), after 14% (467 of 3281)

## Leakage
- Signals with any linked tender: 2617. Tender on or before the signal (and none after): 0. Same procedure as the signal: 14. Share not ahead: 0.4%.
- Hits inside 7 days: 13 (1.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 16887.

## Out of time
- cut 2023-10-31: before 5.0% (387 of 7692), after 14% (467 of 3281). Holds.

## Organisations
- 8138 organisations in the signals, 8138 found as buyers in the corpus (8138 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-11: Gemeinde Allershausen, Objektplanung für den Neubau eines kommunalen Wohnbaus, Eggenberger Feld Süd, Allershausen.. [source](https://ted.europa.eu/en/notice/-/detail/128812-2022)  
  **Predicted** If a buyer publishes a call for architectural design services naming a building that none of its works calls since 2017 has named, expect a works call from the same buyer naming it within 730 days. Window closes 2024-03-10.  
  **Happened** 2023-11-24, 623 days later: Gemeinde Allershausen, Aussenanlagen. [ted:716324-2023](https://ted.europa.eu/en/notice/-/detail/716324-2023)
- **Saw** 2022-12-07: Société Nationale des Chemins de Fer Luxembourgeois, Maîtrise d’oeuvre globale pour la conception et la construction d’un bâtiment administratif rue de la Déportation // Phase candidature. [source](https://ted.europa.eu/en/notice/-/detail/680925-2022)  
  **Predicted** If a buyer publishes a call for architectural design services naming a building that none of its works calls since 2017 has named, expect a works call from the same buyer naming it within 730 days. Window closes 2024-12-06.  
  **Happened** 2024-10-25, 688 days later: Société Nationale des Chemins de Fer Luxembourgeois, Macro-lot Terrassement – Blindage pour le nouveau centre de formation des CFL // Phase Candidature. [ted:649568-2024](https://ted.europa.eu/en/notice/-/detail/649568-2024)
- **Saw** 2023-11-22: Régie Immobilière de la Ville de Paris, Mission complète de maîtrise d'oeuvre relative à la réhabilitation d'un immeuble datant du 20ème situé au 112 rue de Meaux dans le 19ème arrondissement. [source](https://ted.europa.eu/en/notice/-/detail/708582-2023)  
  **Predicted** If a buyer publishes a call for architectural design services naming a building that none of its works calls since 2017 has named, expect a works call from the same buyer naming it within 730 days. Window closes 2025-11-21.  
  **Happened** 2025-04-02, 497 days later: Régie Immobilière de la Ville de Paris, Réhabilitation Plan Climat en milieu occupé  MOUFFETARD CALVIN 84-86-88-92-94-94-96-98-100 rue Mouffetard 2 - 2bis rue Jean Calvin 75005 PARIS. [ted:209989-2025](https://ted.europa.eu/en/notice/-/detail/209989-2025)
- **Saw** 2024-05-27: Šakių rajono savivaldybės administracija, Zyplių dvaro sodybos antrojo svirno (u.k. KVR 24746) Beržų g. 3, Tūbelių k., Lukšių sen., Šakių raj. projektinių pasiūlymų parengimo paslaugos. [source](https://ted.europa.eu/en/notice/-/detail/311381-2024)  
  **Predicted** If a buyer publishes a call for architectural design services naming a building that none of its works calls since 2017 has named, expect a works call from the same buyer naming it within 730 days. Window closes 2026-05-27.  
  **Happened** 2024-09-30, 126 days later: Šakių rajono savivaldybės administracija, Šakių rajono vietinės reikšmės kelių ir gatvių, aikštelių, pėsčiųjų takų dangų remonto darbai. [ted:585737-2024](https://ted.europa.eu/en/notice/-/detail/585737-2024)
- **Saw** 2024-08-06: APRR., Marché de prestation de services Aires de services réseau APRR 
Rénovation de l'offre sanitaires Concept hello. [source](https://ted.europa.eu/en/notice/-/detail/473926-2024)  
  **Predicted** If a buyer publishes a call for architectural design services naming a building that none of its works calls since 2017 has named, expect a works call from the same buyer naming it within 730 days. Window closes 2026-08-06.  
  **Happened** 2025-06-20, 318 days later: APRR., Déploiement du concept hello sur les aires de services du Creux Moreau, La Ferté, Toul Dommartin et Bourg Teyssonge &
Rénovation du concept hello sur l'aire de services de Dracé
Travaux de réaménagement de l'offre sanitaires du bâtiment commercial pour déploiement du concept hello. [ted:401182-2025](https://ted.europa.eu/en/notice/-/detail/401182-2025)

Signals with no tender (false alarms): 2021-01-04 Servizo Galego de Saúde (Sergas) — Dirección General de Recursos Económicos — Subdirección General de Inversiones; 2022-04-26 commune de bandrele; 2023-08-11 Ajuntament de Sant Julià de Vilatorta.
Tenders with no signal (misses): [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27; [ted:824597-2026](https://ted.europa.eu/en/notice/-/detail/824597-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

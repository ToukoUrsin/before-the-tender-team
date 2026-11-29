# PARTIAL: EU: first works call for a named building, then the interior-finishing lot

**Idea.** Once the first works lot is out, the building completion lots (floors, joinery, painting, plastering) follow.
**Rule.** If a buyer publishes the first works call naming a building, expect a separate later call for building completion work (CPV 454) from the same buyer naming the same building within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (first works call for a building named earlier in a design contest or architect call)

**Verdict: PARTIAL.** fails: signal really ahead of the tender (20% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 3381 in the file, 2519 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 391 of 2519 (95% interval 14% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.9% (organisation level; after the signal: 16%; n=2519) |
| Baseline 2: matched organisations without the signal | 0.2% (1800 control organisations) |
| Same organisations, same length of time just before the signal | 0.8% |
| Lift over random days | 5.35 (95% interval 4.20 to 6.83) |
| Lift over matched organisations | 64.18 (95% interval 28.90 to 142.53) |
| Lead time (signal to tender) | median 126.0 days; middle half 66.0 to 221.0; 90% at least 30 days ahead (n=391) |
| Real tenders in scope | 23991; caught 997 (4.2%); missed 22994 |
| Of those in Viran's dataset | 33 in scope, 0 caught |

## What to tune: how long after the first works call we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2908 | 11% (311) | 2.3% (555 of 23991) | 4.37 |
| balanced | 365 | 2519 | 16% (391) | 4.2% (997 of 23991) | 5.35 |
| wide | 730 | 1692 | 21% (355) | 7.0% (1683 of 23991) | 7.50 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2519 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 14% to 17% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.35 (95% interval 4.20 to 6.83) over a baseline of 2.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 64.18 (95% interval 28.90 to 142.53) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 20% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 126.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-30: before 16% (277 of 1765), after 15% (114 of 754)

## Leakage
- Signals with any linked tender: 771. Tender on or before the signal (and none after): 0. Same procedure as the signal: 188. Share not ahead: 20%.
- Hits inside 7 days: 15 (3.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3381.

## Out of time
- cut 2024-12-30: before 16% (277 of 1765), after 15% (114 of 754). Holds.

## Organisations
- 1913 organisations in the signals, 1913 found as buyers in the corpus (1913 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-11-29: Gemeinde Allershausen, Elektrotechnische Ausrüstung. [source](https://ted.europa.eu/en/notice/-/detail/662435-2022)  
  **Predicted** If a buyer publishes the first works call naming a building, expect a separate later call for building completion work (CPV 454) from the same buyer naming the same building within 365 days. Window closes 2023-11-29.  
  **Happened** 2023-04-04, 126 days later: Gemeinde Allershausen, Schreiner Innentüren. [ted:200703-2023](https://ted.europa.eu/en/notice/-/detail/200703-2023)
- **Saw** 2024-03-01: departement du lot, Unification par restructuration du collège &amp;quot;les Sept Tours&amp;quot; à MARTEL - LOT N°1 : DEMOLITION / CURAGE / DESAMIANTAGE. [source](https://ted.europa.eu/en/notice/-/detail/129045-2024)  
  **Predicted** If a buyer publishes the first works call naming a building, expect a separate later call for building completion work (CPV 454) from the same buyer naming the same building within 365 days. Window closes 2025-03-01.  
  **Happened** 2024-10-08, 221 days later: DEPARTEMENT DU LOT, Unification par restructuration du collège &amp;quot;les 7 Tours&amp;quot; à MARTEL. [ted:604871-2024](https://ted.europa.eu/en/notice/-/detail/604871-2024)
- **Saw** 2025-03-21: Nantes Métropole Habitat — Office public de l'habitat de la Métropole Nantaise, Nantes - Les Dervallières - Bâtiments B5 B6 B7 B8  - Marché global de travaux pour la réhabilitation de 189 logements collectifs. [source](https://ted.europa.eu/en/notice/-/detail/183037-2025)  
  **Predicted** If a buyer publishes the first works call naming a building, expect a separate later call for building completion work (CPV 454) from the same buyer naming the same building within 365 days. Window closes 2026-03-21.  
  **Happened** 2025-05-26, 66 days later: NANTES MÉTROPOLE HABITAT Office Public de l'Habitat de la Métropole Nantaise, Nantes - Les Dervallières - Bâtiments B2 B3 B4 - Marché global de travaux pour la réhabilitation de 144 logements collectifs. [ted:337406-2025](https://ted.europa.eu/en/notice/-/detail/337406-2025)
- **Saw** 2025-04-10: OPAC SAVOIE, TIGNES Le Glattier - Réhabilitation et extension du logement-foyer - Marchés de travaux. [source](https://ted.europa.eu/en/notice/-/detail/232056-2025)  
  **Predicted** If a buyer publishes the first works call naming a building, expect a separate later call for building completion work (CPV 454) from the same buyer naming the same building within 365 days. Window closes 2026-04-10.  
  **Happened** 2026-02-03, 299 days later: OPAC SAVOIE, TIGNES Le Glattier - Réhabilitation et extension du logement-foyer - Marchés de travaux. [ted:77657-2026](https://ted.europa.eu/en/notice/-/detail/77657-2026)
- **Saw** 2025-04-17: Stadt Münster - Zentrale Rechtsdienstleistungen und Vergabemanagement, Trockenbauarbeiten - Erweiterung der Ludgerusschule Hiltrup - Aufstockung. [source](https://ted.europa.eu/en/notice/-/detail/254436-2025)  
  **Predicted** If a buyer publishes the first works call naming a building, expect a separate later call for building completion work (CPV 454) from the same buyer naming the same building within 365 days. Window closes 2026-04-17.  
  **Happened** 2025-05-16, 29 days later: Stadt Münster - Zentrale Rechtsdienstleistungen und Vergabemanagement, Estrich- und Bodenbelagsarbeiten - Erweiterung der Ludgerusschule Hiltrup. [ted:315056-2025](https://ted.europa.eu/en/notice/-/detail/315056-2025)

Signals with no tender (false alarms): 2021-06-25 Agentur für die Verfahren und die Aufsicht im Bereich öffentliche Bau- Dienstleistungs- und Lieferaufträge; 2022-11-30 INVITALIA; 2025-09-15 SEG Stadtentwicklungsgesellschaft Wiesbaden mbH.
Tenders with no signal (misses): [ted:824647-2026](https://ted.europa.eu/en/notice/-/detail/824647-2026) 2026-11-27; [ted:824822-2026](https://ted.europa.eu/en/notice/-/detail/824822-2026) 2026-11-27; [ted:825037-2026](https://ted.europa.eu/en/notice/-/detail/825037-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

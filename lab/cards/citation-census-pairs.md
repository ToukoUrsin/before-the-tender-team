# PARTIAL: Earlier dated documents cited inside tender texts (matched pairs)

**Idea.** Tenders cite an earlier dated public document (permit, environmental decision, design approval); that document was an earlier signal.
**Rule.** If a public body issues a dated decision or permit that a later tender cites, expect the competition notice within 730 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Dated documents cited in TED notice texts (environmental decisions, building permits, design approvals; census over 811,955 TED calls)

**Verdict: PARTIAL.** fails: complete signal list (only signals already matched to a tender: no hit rate can be computed); fails: enough signals (3 scoreable signals (need 30)); fails: hit rate (100%, 95% interval 44% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched); fails: beats the same organisations on random days (lift 1.67 (95% interval 0.48 to 5.76) over a baseline of 50%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.13 (95% interval 0.59 to 2.15) over a baseline of 87%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-03-25: before 100% (2 of 2), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 11 in the file, 3 can be scored (window closed, source link present, inside the corpus) **matched pairs only: no hit rate** |
| A matching tender followed | 100%: 3 of 3 (95% interval 44% to 100%) |
| Baseline 1: same organisations, random days away from the signal's own window | 50% (organisation level; after the signal: 100%; n=2) |
| Baseline 2: matched organisations without the signal | 87% (55 control organisations) |
| Same organisations, same length of time just before the signal | 67% |
| Lift over random days | 1.67 (95% interval 0.48 to 5.76) |
| Lift over matched organisations | 1.13 (95% interval 0.59 to 2.15) |
| Lead time (signal to tender) | median 45.0 days; middle half 24.0 to 201.5; 67% at least 30 days ahead (n=3) |
| Real tenders in scope | 3728; caught 1533 (41%); missed 2195 |
| Of those in Viran's dataset | 6 in scope, 5 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 8 | 100% (8) | 22% (835 of 3728) | 1.26 |
| balanced | 730 | 3 | 100% (3) | 41% (1533 of 3728) | 1.67 |
| wide | 1460 | 0 | n/a (0) | 79% (2956 of 3728) | n/a |

## Checks
- FAIL **complete signal list**: only signals already matched to a tender: no hit rate can be computed
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 3 scoreable signals (need 30)
- FAIL **hit rate**: 100%, 95% interval 44% to 100% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
- FAIL **beats the same organisations on random days**: lift 1.67 (95% interval 0.48 to 5.76) over a baseline of 50%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.13 (95% interval 0.59 to 2.15) over a baseline of 87%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 45.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-03-25: before 100% (2 of 2), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 11. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (33%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-25: before 100% (2 of 2), after 100% (1 of 1); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 11 organisations in the signals, 11 found as buyers in the corpus (11 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-10: Generalna Dyrekcja Dróg Krajowych i Autostrad, GDOŚ environmental decision DOOŚ-WDŚOO.420.78.2021.KN.25, S12 expressway to Radom Południe | object: Projekt i budowa drogi ekspresowej S12 odcinek węzeł Wieniawa (bez węzła) - węzeł Radom Południe (z węzłem). [source](https://www.gov.pl/web/gdos/decyzja-generalnego-dyrektora-ochrony-srodowiska-z-dnia-10-stycznia-2023-r-znak-doos-wdszoo-420782021kn25)  
  **Predicted** If a public body issues a dated decision or permit that a later tender cites, expect the competition notice within 730 days. Window closes 2025-01-09.  
  **Happened** 2023-01-13, 3 days later: Generalna Dyrekcja Dróg Krajowych i Autostrad ul. Wronia 53, 00-874 Warszawa, Prowadzący postępowanie: Generalna Dyrekcja Dróg Krajowych i Autostrad Oddział w Lublinie, Dostawa energii elektrycznej do obiektów i urządzeń infrastruktury drogowej administrowanej przez GDDKiA Oddział w Lublinie – na okres od dnia 01.04.2023 r. do dnia 31.12.2023 r.. [ted:23843-2023](https://ted.europa.eu/en/notice/-/detail/23843-2023)
- **Saw** 2024-03-25: Ochtumverband, Planfeststellungsbeschluss, City of Delmenhorst | object: Vergabe von Generalplanungsleistungen. [source](/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/citation-census.md)  
  **Predicted** If a public body issues a dated decision or permit that a later tender cites, expect the competition notice within 730 days. Window closes 2026-03-25.  
  **Happened** 2025-03-18, 358 days later: Ochtumverband, Vergabe von Generalplanungsleistungen. [ted:172785-2025](https://ted.europa.eu/en/notice/-/detail/172785-2025)
- **Saw** 2024-07-22: Rectorado de la Universidad de Jaén, Univ. Jaén resolution of 22 Jul 2024: final award of FEDER 2023 research projects | object: Contrato de suministro, entrega e instalación de equipamiento para la dotación de un Centro de Simulación Clínica para la Facultad de Ciencias de la Salud.. [source](https://www.ujaen.es/investigacion-y-transferencia/sites/segundonivel_investigacion_y_transferencia/files/uploads/PLANCOMPLEMENTARIO/Resol_Def_Adjudicacion%20Proyectos%20FEDER%202023.pdf)  
  **Predicted** If a public body issues a dated decision or permit that a later tender cites, expect the competition notice within 730 days. Window closes 2026-07-22.  
  **Happened** 2024-09-05, 45 days later: Rectorado de la Universidad de Jaén, Acuerdo marco para la contratación de servicios correspondientes a las labores técnicas en el ámbito de la construcción e ingeniería. [ted:532038-2024](https://ted.europa.eu/en/notice/-/detail/532038-2024)
Tenders with no signal (misses): [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824705-2026](https://ted.europa.eu/en/notice/-/detail/824705-2026) 2026-11-27; [ted:825549-2026](https://ted.europa.eu/en/notice/-/detail/825549-2026) 2026-11-27.

## Earlier claim
- {"where": "signals/proof/citation-census.md", "n_signals": null, "hit_rate": null, "median_lead_days": null, "baseline": null, "verdict": "PARTIAL", "text": "1.9% of 811,955 TED calls cite an earlier dated document; 11 pairs in the proof table, 2 checked online; a discovery method, no forward rate"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

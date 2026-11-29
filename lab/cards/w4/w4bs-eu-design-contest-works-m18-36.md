# PARTIAL: EU: design contest for a named building, then the works call 18 to 36 months later

**Idea.** Same rule, all countries.
**Rule.** If a buyer publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 545 and 1095 days later.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design contest notices; architectural service notices, CPV 712)

**Verdict: PARTIAL.** fails: hit rate (11%, 95% interval 9.6% to 12% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.23 (95% interval 1.02 to 1.49) over a baseline of 8.6%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 4435 in the file, 2375 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 257 of 2375 (95% interval 9.6% to 12%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.6% (organisation level; after the signal: 11%; n=2003) |
| Baseline 2: matched organisations without the signal | 0.5% (3455 control organisations) |
| Same organisations, same length of time just before the signal | 5.8% |
| Lift over random days | 1.23 (95% interval 1.02 to 1.49) |
| Lift over matched organisations | 20.93 (95% interval 11.85 to 36.99) |
| Lead time (signal to tender) | median 859.0 days; middle half 726.0 to 957.0; 100% at least 30 days ahead (n=257) |
| Real tenders in scope | 89479; caught 1232 (1.4%); missed 88247 |
| Of those in Viran's dataset | 269 in scope, 5 caught |

## What to tune: which months after the contest we watch
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [730, 1095] | 2375 | 9.5% (226) | 1.0% (934 of 89479) | 1.41 |
| balanced | 1095 | 2375 | 11% (257) | 1.4% (1232 of 89479) | 1.23 |
| wide | [365, 1095] | 2375 | 11% (268) | 1.6% (1430 of 89479) | 1.13 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2375 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 9.6% to 12% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.23 (95% interval 1.02 to 1.49) over a baseline of 8.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 20.93 (95% interval 11.85 to 36.99) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 859.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-02-01: before 10% (169 of 1664), after 12% (88 of 711)

## Leakage
- Signals with any linked tender: 454. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 4435.

## Out of time
- cut 2023-02-01: before 10% (169 of 1664), after 12% (88 of 711). Holds.

## Organisations
- 3155 organisations in the signals, 3155 found as buyers in the corpus (3155 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-13: Barcelona d'Infraestructures Municipals SA, Concurso de proyectos restringido de redacción del proyecto y dirección de obras de rehabilitación de los pabellones 3 y 4 de los Jardines del Palau de Pedralbes. [source](https://ted.europa.eu/en/notice/-/detail/196364-2022)  
  **Predicted** If a buyer publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 545 and 1095 days later. Window closes 2025-04-12.  
  **Happened** 2024-11-25, 957 days later: Barcelona d'Infraestructures Municipals, SA, OBRAS DE REHABILITACIÓN DE LOS PABELLONES 3 y 4 DE LOS JARDINES DEL PALACIO DE PEDRALBES, EN EL DISTRITO DE LES CORTS DE BARCELONA, CON MEDIDAS DE CONTRATACIÓN PÚBLICA SOSTENIBLE, FINANCIADO CON FONDOS DEL PLAN DE RECUPERACIÓN, TRANSFORMACIÓN Y RESILENCIA DE CONFORMIDAD CON LO ESTABLECIDO EN EL REAL DECRETO-LEY 36/2020, DE 30 DE DICIEMBRE. [ted:717902-2024](https://ted.europa.eu/en/notice/-/detail/717902-2024)
- **Saw** 2022-07-22: Stadt Wolfsburg, 22-0281 Außenanlage Ratsgymnasium Realisierungswettbewerb und Planungsleistungen Freianlagen LPH 1-3. [source](https://ted.europa.eu/en/notice/-/detail/400951-2022)  
  **Predicted** If a buyer publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 545 and 1095 days later. Window closes 2025-07-21.  
  **Happened** 2024-07-17, 726 days later: Stadt Wolfsburg, 24-0317 Neubau Hauptgebäude Ratsgymnasium Wolfsburg - 03.300.04 Dacharbeiten. [ted:427531-2024](https://ted.europa.eu/en/notice/-/detail/427531-2024)
- **Saw** 2023-01-11: soleam, concours de Maîtrise d'oeuvre - construction d'une École Élémentaire de 16 classes à Roquefort-La-Bédoule (13). [source](https://ted.europa.eu/en/notice/-/detail/19255-2023)  
  **Predicted** If a buyer publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 545 and 1095 days later. Window closes 2026-01-10.  
  **Happened** 2025-05-19, 859 days later: SOLEAM, Opération n°333 : Travaux de construction d'une école élémentaire de 16 classes à Roquefort-la-Bédoule (13830). [ted:321517-2025](https://ted.europa.eu/en/notice/-/detail/321517-2025)
- **Saw** 2023-01-24: cctoval, concours de Maîtrise d'oeuvre pour la construction de l'alsh de Langeais. [source](https://ted.europa.eu/en/notice/-/detail/46921-2023)  
  **Predicted** If a buyer publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 545 and 1095 days later. Window closes 2026-01-23.  
  **Happened** 2025-11-24, 1035 days later: CCTOVAL, Travaux de construction de la nouvelle station d'épuration de Langeais (37130) d'une capacité de 6 000 EH. [ted:779390-2025](https://ted.europa.eu/en/notice/-/detail/779390-2025)
- **Saw** 2023-04-28: Stadt Wien - Wiener Wohnen, BERNOU | Wettbewerb für einen Neubau einer Wohnhausanlage mit einem integriertem Kindergarten. [source](https://ted.europa.eu/en/notice/-/detail/251692-2023)  
  **Predicted** If a buyer publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 545 and 1095 days later. Window closes 2026-04-27.  
  **Happened** 2025-01-23, 636 days later: Stadt Wien - Wiener Wohnen, 22., Bernoullistraße 8A – Generalunternehmung. [ted:48240-2025](https://ted.europa.eu/en/notice/-/detail/48240-2025)

Signals with no tender (false alarms): 2021-01-05 CHU de Nantes; 2022-01-19 Stockholms Hamn Aktiebolag; 2022-12-21 Stadt Kusel.
Tenders with no signal (misses): [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27; [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824771-2026](https://ted.europa.eu/en/notice/-/detail/824771-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

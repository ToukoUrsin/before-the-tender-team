# DEAD: EU (TED): any precursor contract names a project, then an equipment supply tender

**Idea.** When a buyer publishes any design, study, management or advice notice naming a project, a supply tender for equipment (medical, lab, vehicles, furniture, machinery, electrical) with that name follows.
**Rule.** If a buyer's precursor notice names a project for the first time, expect a equipment supply tender (CPV 33, 38, 34, 39, 42, 43, 31, 35, 37) from the same buyer carrying that project name within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design, engineering, study, consultancy services; design contests), local mirror of TED bulk packages

**Verdict: DEAD.** almost never followed by a tender: 1.5% of 32286, interval tops out at 1.6%

| | |
|---|---|
| Signals | 79288 in the file, 32286 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.5%: 484 of 32286 (95% interval 1.4% to 1.6%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.5% (organisation level; after the signal: 1.5%; n=14564) |
| Baseline 2: matched organisations without the signal | 0.1% (6467 control organisations) |
| Same organisations, same length of time just before the signal | 0.2% |
| Lift over random days | 2.90 (95% interval 2.23 to 3.75) |
| Lift over matched organisations | 24.51 (95% interval 15.64 to 38.42) |
| Lead time (signal to tender) | median 341.0 days; middle half 148.5 to 544.2; 96% at least 30 days ahead (n=484) |
| Real tenders in scope | 290371; caught 1179 (0.4%); missed 289192 |
| Of those in Viran's dataset | 4200 in scope, 14 caught |

## What to tune: how specific the project name must be (1.0 = two words each used by at most 5 buyers; 0.67 = two words used by at most 50 buyers; 0.34 = also a single very rare word)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 19209 | 1.3% (246) | 0.2% (610 of 290371) | 3.30 |
| balanced | 0.67 | 32286 | 1.5% (484) | 0.4% (1179 of 290371) | 2.90 |
| wide | 0.34 | 47340 | 1.8% (848) | 0.8% (2177 of 290371) | 2.85 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 32286 scoreable signals (need 30)
- FAIL **hit rate**: 1.5%, 95% interval 1.4% to 1.6% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.90 (95% interval 2.23 to 3.75) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 24.51 (95% interval 15.64 to 38.42) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 5.8% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 341.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-12: before 1.5% (333 of 22607), after 1.6% (151 of 9679)

## Leakage
- Signals with any linked tender: 1179. Tender on or before the signal (and none after): 0. Same procedure as the signal: 77. Share not ahead: 5.8%.
- Hits inside 7 days: 6 (1.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 79205.

## Out of time
- cut 2024-02-12: before 1.5% (333 of 22607), after 1.6% (151 of 9679). Holds.

## Organisations
- 28315 organisations in the signals, 28312 found as buyers in the corpus (28312 exact name, 0 by name inside name, 0 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-01: COMPANIA NATIONALA DE ADMINISTRARE A INFRASTRUCTURII RUTIERE S.A., SUPERVIZARE CONTRACT DE PROIECTARE ȘI EXECUȚIE LUCRĂRI „DRUM DE LEGATURA AUTOSTRADA A1 ARAD – TIMISOARA – DN 69”. [source](https://ted.europa.eu/en/notice/-/detail/171289-2022)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a equipment supply tender (CPV 33, 38, 34, 39, 42, 43, 31, 35, 37) from the same buyer carrying that project name within 730 days. Window closes 2024-03-31.  
  **Happened** 2022-05-25, 54 days later: COMPANIA NATIONALA DE ADMINISTRARE A INFRASTRUCTURII RUTIERE S.A., „Achiziţia și transportul semnalizării verticale necesară drumurilor naționale și autostrăzilor aflate în administrarea  C.N.A.I.R. - S.A. Lot 1 - DRDP Timişoara- Indicatoare rutiere ; Lot 2 - DRDP Timişoara - Mijloace auxiliare de semnalizare”. [ted:279167-2022](https://ted.europa.eu/en/notice/-/detail/279167-2022)
- **Saw** 2023-07-07: ville de Levallois, concours Restreint Sur Esquisse Pour La Rehabilitation Et L'Extension Du Groupe Scolaire Anatole-France Sis 2 Rue Bara A Levallois. [source](https://ted.europa.eu/en/notice/-/detail/408176-2023)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a equipment supply tender (CPV 33, 38, 34, 39, 42, 43, 31, 35, 37) from the same buyer carrying that project name within 730 days. Window closes 2025-07-06.  
  **Happened** 2025-05-06, 669 days later: Ville de Levallois, TRAVAUX DE REHABILITATION ET D'EXTENSION DU GROUPE SCOLAIRE ANATOLE FRANCE A LEVALLOIS. [ted:288808-2025](https://ted.europa.eu/en/notice/-/detail/288808-2025)
- **Saw** 2024-02-14: Liège, Marché de services relatif à la mission d’étude et de surveillance des travaux de restructuration de l’hôpital du Pèrî en logements d’intérêt public à destination des étudiants. [source](https://ted.europa.eu/en/notice/-/detail/93723-2024)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a equipment supply tender (CPV 33, 38, 34, 39, 42, 43, 31, 35, 37) from the same buyer carrying that project name within 730 days. Window closes 2026-02-13.  
  **Happened** 2025-08-11, 544 days later: Liège, Travaux de restructuration de l'hôpital du Pèrî en logements d'intérêt public à destination des étudiants. [ted:524343-2025](https://ted.europa.eu/en/notice/-/detail/524343-2025)
- **Saw** 2024-06-26: Hoogheemraadschap van Schieland en de Krimpenerwaard, Werktuigbouwkundig en elektrotechnisch onderhoud. [source](https://ted.europa.eu/en/notice/-/detail/380056-2024)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a equipment supply tender (CPV 33, 38, 34, 39, 42, 43, 31, 35, 37) from the same buyer carrying that project name within 730 days. Window closes 2026-06-26.  
  **Happened** 2024-11-20, 147 days later: Hoogheemraadschap van Schieland en de Krimpenerwaard, Levering van werktuigbouwkundige en elektrotechnische materialen en onderdelen. [ted:708827-2024](https://ted.europa.eu/en/notice/-/detail/708827-2024)
- **Saw** 2024-08-28: Deutsches Zentrum für Luft- und Raumfahrt e.V. (DLR), DLR Augsburg-Göggingen - Institut für Test und Simulation für Gasturbinen // Neubau der Halle für Rotoprüfstände und der Halle MTCV - Leistungen der Technischen Ausrüstung, Anlagengruppen 1, 2, 3, 7 (. [source](https://ted.europa.eu/en/notice/-/detail/516639-2024)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a equipment supply tender (CPV 33, 38, 34, 39, 42, 43, 31, 35, 37) from the same buyer carrying that project name within 730 days. Window closes 2026-08-28.  
  **Happened** 2025-08-04, 341 days later: Deutsches Zentrum für Luft- und Raumfahrt e.V. (DLR), Entwicklung und Herstellung eines Prüfstands für die Untersuchung von Korrosionsmechanismen und Wasserstoffversprödung unter Einwirkung von Geschwindigkeit (MTCV). [ted:507323-2025](https://ted.europa.eu/en/notice/-/detail/507323-2025)

Signals with no tender (false alarms): 2022-01-03 Stadt Ulm; 2023-01-10 Stadt Augsburg; 2024-01-10 Hamburg Port Authority AöR.
Tenders with no signal (misses): [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27; [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

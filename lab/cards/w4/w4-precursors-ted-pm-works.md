# PARTIAL: EU (TED): a project-management or site-supervision contract names a project, then the works tender

**Idea.** When a buyer publishes a project-management, technical-assistance or construction-consultancy notice naming a project, the works tender with that name follows.
**Rule.** If a buyer's precursor notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design, engineering, study, consultancy services; design contests), local mirror of TED bulk packages

**Verdict: PARTIAL.** fails: hit rate (6.7%, 95% interval 6.1% to 7.5% (lower end must reach 10%))

| | |
|---|---|
| Signals | 11450 in the file, 4781 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.7%: 322 of 4781 (95% interval 6.1% to 7.5%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.8% (organisation level; after the signal: 6.6%; n=3373) |
| Baseline 2: matched organisations without the signal | 0.2% (4772 control organisations) |
| Same organisations, same length of time just before the signal | 1.3% |
| Lift over random days | 3.74 (95% interval 2.83 to 4.96) |
| Lift over matched organisations | 27.22 (95% interval 15.21 to 48.72) |
| Lead time (signal to tender) | median 274.0 days; middle half 96.2 to 460.8; 89% at least 30 days ahead (n=322) |
| Real tenders in scope | 137228; caught 1357 (1.0%); missed 135871 |
| Of those in Viran's dataset | 592 in scope, 4 caught |

## What to tune: how specific the project name must be (1.0 = two words each used by at most 5 buyers; 0.67 = two words used by at most 50 buyers; 0.34 = also a single very rare word)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 2761 | 6.2% (172) | 0.5% (727 of 137228) | 4.04 |
| balanced | 0.67 | 4781 | 6.7% (322) | 1.0% (1357 of 137228) | 3.74 |
| wide | 0.34 | 6722 | 7.4% (496) | 1.6% (2140 of 137228) | 3.81 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4781 scoreable signals (need 30)
- FAIL **hit rate**: 6.7%, 95% interval 6.1% to 7.5% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.74 (95% interval 2.83 to 4.96) over a baseline of 1.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 27.22 (95% interval 15.21 to 48.72) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 5.4% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 274.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-02-08: before 6.6% (221 of 3350), after 7.1% (101 of 1431)

## Leakage
- Signals with any linked tender: 742. Tender on or before the signal (and none after): 0. Same procedure as the signal: 40. Share not ahead: 5.4%.
- Hits inside 7 days: 9 (2.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 11444.

## Out of time
- cut 2024-02-08: before 6.6% (221 of 3350), after 7.1% (101 of 1431). Holds.

## Organisations
- 5469 organisations in the signals, 5469 found as buyers in the corpus (5469 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-03-07: Národná diaľničná spoločnosť, a.s., Vypracovanie dokumentácie pre územné rozhodnutie (DÚR) a oznámenia o zmene navrhovanej činnosti po vypracovaní DÚR (8a po DÚR) stavby Rýchlostná cesta R4 štátna hranica SR/PR – Hunkovce, km 0,0 – 1,0. [source](https://ted.europa.eu/en/notice/-/detail/137142-2023)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2025-03-06.  
  **Happened** 2023-04-04, 28 days later: Národná diaľničná spoločnosť, a.s., R1 Banská Bystrica – Slovenská Ľupča, I. etapa, stavebné práce. [ted:198603-2023](https://ted.europa.eu/en/notice/-/detail/198603-2023)
- **Saw** 2023-07-21: Alcaldía del Ayuntamiento de Collado Villalba, Servicio de asistencia técnica en fase de redacción de proyecto y de dirección facultativa y coordinación de seguridad y salud de Ejecución de obras para el programa de actuación: Obras complejo depor. [source](https://ted.europa.eu/en/notice/-/detail/441432-2023)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2025-07-20.  
  **Happened** 2025-04-02, 621 days later: Alcaldía del Ayuntamiento de Collado Villalba, Obras de ejecución del complejo deportivo multipistas en la c/ Aguedas, nº4 de Collado Villalba. [ted:210613-2025](https://ted.europa.eu/en/notice/-/detail/210613-2025)
- **Saw** 2023-11-24: centre Hospitalier Sud Francilien, mission d'ordonnancement, pilotage et coordination (Opc) dans le cadre de la construction du pôle Mère, enfant Adolescent, Chirurgie et Ambulatoire du Centre Hospitalier d'arpajon. [source](https://ted.europa.eu/en/notice/-/detail/712838-2023)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2025-11-23.  
  **Happened** 2024-02-28, 96 days later: Centre Hospitalier Sud Francilien - CHSF - Ets support du GHT-IDF-SUD
Etablissement concerné : Centre Hospitalier d'Arpajon., Construction d'un pôle Maternité Adolescent Chirurgie Ambulatoire (MACA) au Centre Hospitalier d'Arpajon (91).. [ted:123329-2024](https://ted.europa.eu/en/notice/-/detail/123329-2024)
- **Saw** 2024-05-22: SECTORUL 6 AL MUNICIPIULUI BUCURESTI, Servicii de consultanta si dirigenție de șantier aferenta executarii lucrarilor de reabilitare termica a blocurilor de locuinte din Sectorul 6 al Municipiului Bucuresti. [source](https://ted.europa.eu/en/notice/-/detail/302040-2024)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2026-05-22.  
  **Happened** 2025-08-25, 460 days later: SECTORUL 6 AL MUNICIPIULUI BUCURESTI, Executarea lucrărilor de creștere a eficienței energetice a blocurilor de locuințe din Sectorul 6 al Municipiului București. [ted:551334-2025](https://ted.europa.eu/en/notice/-/detail/551334-2025)
- **Saw** 2024-07-12: Troms fylkeskommune, Competition - county road 862 bridge no. 19-0511 Tromsø bridge - engineering design services for renovation and maintenance measures - Tromsø municipality. [source](https://ted.europa.eu/en/notice/-/detail/417428-2024)  
  **Predicted** If a buyer's precursor notice names a project for the first time, expect a works tender (CPV 45) from the same buyer carrying that project name within 730 days. Window closes 2026-07-12.  
  **Happened** 2025-04-11, 273 days later: Troms fylkeskommune, Competition county road 862 Tromsø bridge - Expansion of the cycle path towards the north and renovation and Catholic protection of the footpath south - Troms county. [ted:237021-2025](https://ted.europa.eu/en/notice/-/detail/237021-2025)

Signals with no tender (false alarms): 2022-01-03 Conselleria de Política Territorial, Obras Públicas y Movilidad; 2023-01-25 Presidencia de la Confederación Hidrográfica del Segura; 2023-12-27 arafer.
Tenders with no signal (misses): [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27; [ted:824604-2026](https://ted.europa.eu/en/notice/-/detail/824604-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

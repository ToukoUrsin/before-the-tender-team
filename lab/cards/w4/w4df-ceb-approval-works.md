# DEAD: CEB: project approved for a named public or non-profit borrower in the EU -> works tender from that borrower on TED

**Idea.** When the Council of Europe Development Bank approves a loan to a city, region, hospital or university, the borrower then tenders the building works.
**Rule.** If the CEB approves a project for a named public or non-profit borrower in the EU, expect a works tender (CPV 45) from that borrower on TED within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** CEB projects approved by the Administrative Council

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.98, interval 0.85 to 1.13, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 89% of random days are followed by one inside the window, so the best possible lift is 1.13 and the measured one is 0.98

| | |
|---|---|
| Signals | 104 in the file, 61 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 85%: 52 of 61 (95% interval 74% to 92%) |
| Baseline 1: same organisations, random days away from the signal's own window | 89% (organisation level; after the signal: 87%; n=55) |
| Baseline 2: matched organisations without the signal | 81% (296 control organisations) |
| Same organisations, same length of time just before the signal | 90% |
| Lift over random days | 0.98 (95% interval 0.85 to 1.13) |
| Lift over matched organisations | 1.05 (95% interval 0.89 to 1.24) |
| Lead time (signal to tender) | median 35.5 days; middle half 11.0 to 93.8; 58% at least 30 days ahead (n=52) |
| Real tenders in scope | 5933; caught 2307 (39%); missed 3626 |
| Of those in Viran's dataset | 26 in scope, 8 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 78 | 82% (64) | 22% (1328 of 5933) | 1.07 |
| balanced | 730 | 61 | 85% (52) | 39% (2307 of 5933) | 0.98 |
| wide | 1095 | 48 | 88% (42) | 50% (2944 of 5933) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 61 scoreable signals (need 30)
- PASS **hit rate**: 85%, 95% interval 74% to 92% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.98 (95% interval 0.85 to 1.13) over a baseline of 89%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.05 (95% interval 0.89 to 1.24) over a baseline of 81%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 35.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-29: before 82% (37 of 45), after 94% (15 of 16)

## Leakage
- Signals with any linked tender: 82. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 8 (15%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-29: before 82% (37 of 45), after 94% (15 of 16). Holds.

## Organisations
- 92 organisations in the signals, 82 found as buyers in the corpus (72 exact name, 9 by name inside name, 1 by key words, 0 by national id); 10 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-01-29: Helsingin seudun ympäristöpalvelut -kuntayhtymä, A €100 million Public sector Financing Facility to support HSY in developing and modernising the water and sewage networks in the Helsinki Capital region in line with its 10-year Investment Plan. (CEB-RESPONDING-NEEDS-FAST-GROWING-HELSINKI-METROPOLITAN-AREA). [source](https://coebank.org/en/project-financing/projects-approved-administrative-council/responding-needs-fast-growing-helsinki-metropolitan-area/)  
  **Predicted** If the CEB approves a project for a named public or non-profit borrower in the EU, expect a works tender (CPV 45) from that borrower on TED within 730 days. Window closes 2023-01-29.  
  **Happened** 2021-04-30, 91 days later: HSY Helsingin seudun ympäristöpalvelut -kuntayhtymä, No-dig Sewage Construction Works in Helsinki Metropolian Area, TP 33/21. [ted:217745-2021](https://ted.europa.eu/en/notice/-/detail/217745-2021)
- **Saw** 2021-09-24: Leipziger Wohnungs- und Baugesellschaft mbH, Extension of a project approved in 2019 to part-finance eligible investments for the construction and refurbishment of some 875 additional rental units. (CEB-CITY-LEIPZIG-EXPANSION-LOW-INCOME-HOUSING-PORTFOLIO). [source](https://coebank.org/en/project-financing/projects-approved-administrative-council/city-leipzig-expansion-low-income-housing-portfolio/)  
  **Predicted** If the CEB approves a project for a named public or non-profit borrower in the EU, expect a works tender (CPV 45) from that borrower on TED within 730 days. Window closes 2023-09-24.  
  **Happened** 2021-10-29, 35 days later: Leipziger Wohnungs-und Baugesellschaft mbH, Freiflächengestaltung Landsberger Straße 126 Kita. [ted:549305-2021](https://ted.europa.eu/en/notice/-/detail/549305-2021)
- **Saw** 2023-01-27: wbg Nürnberg GmbH Immobilienunternehmen, An additional Programme loan request, increasing the total amount of the loan to €200 million, to partially finance the construction and modernisation of social and affordable housing, as well as the construction of modern and socially accessible care homes for the elderly. (CEB-LOW-INCOME-HOUSING-AND-SOCIAL-CARE-IN-CITY-OF-NUREMBERG). [source](https://coebank.org/en/project-financing/projects-approved-administrative-council/Low-income-Housing-and-Social-Care-in-City-of-Nuremberg/)  
  **Predicted** If the CEB approves a project for a named public or non-profit borrower in the EU, expect a works tender (CPV 45) from that borrower on TED within 730 days. Window closes 2025-01-26.  
  **Happened** 2023-02-01, 5 days later: Stadt Nürnberg vertreten durch WBG KOMMUNAL GmbH, Sanitärtechnik - KJH Nopitschstraße; Nürnberg. [ted:66896-2023](https://ted.europa.eu/en/notice/-/detail/66896-2023)
- **Saw** 2023-09-29: Société Publique des Ecoles Marseillaises, This Public Sector Financing Facility (PFF) aims at supporting the Borrower in its efforts to upgrade Marseille’s public school infrastructure, by partially financing eligible investments for the renovation, restructuring and construction of 188 public primary schools. The PFF is part of the City of (CEB-ECOLES-DE-MARSEILLE). [source](https://coebank.org/en/project-financing/projects-approved-administrative-council/ecoles-de-marseille/)  
  **Predicted** If the CEB approves a project for a named public or non-profit borrower in the EU, expect a works tender (CPV 45) from that borrower on TED within 730 days. Window closes 2025-09-28.  
  **Happened** 2024-03-11, 164 days later: Société publique des écoles marseillaises, Marché global de performance pour la construction du Groupe Scolaire Kalliste Nouvelle. [ted:145568-2024](https://ted.europa.eu/en/notice/-/detail/145568-2024)
- **Saw** 2023-11-17: Malmö kommun, An additional Public sector Financing Facility (PFF) request, increasing the total amount of the loan to € 320 million, to part-finance the City’s budgetary expenditures aimed at constructing new compulsory school buildings, as well as modernising and renovating existing ones across the City of Malm (CEB-CITY-OF-MALMO-SCHOOL-INFRASTRUCTURE-DEVELOPMENT-EDUCATION-AN). [source](https://coebank.org/en/project-financing/projects-approved-administrative-council/city-of-malmo-school-infrastructure-development-education-and-vocational-training/)  
  **Predicted** If the CEB approves a project for a named public or non-profit borrower in the EU, expect a works tender (CPV 45) from that borrower on TED within 730 days. Window closes 2025-11-16.  
  **Happened** 2023-11-28, 11 days later: Malmö kommun, Heleneholms simanläggning. [ted:722165-2023](https://ted.europa.eu/en/notice/-/detail/722165-2023)

Signals with no tender (false alarms): 2024-03-25 Kiinteistö Oy Laakson yhteissairaala (CEB-LAAKSO-HOSPITAL); 2022-11-18 Fundació Pere Tarrés (CEB-SOCIAL-WORK-EDUCATION-AND-TRAINING-CATALONIA); 2022-01-28 Institut Jules Bordet (CEB-BORDET-INSTITUTE-ADD-1).
Tenders with no signal (misses): [ted:824972-2026](https://ted.europa.eu/en/notice/-/detail/824972-2026) 2026-11-27; [ted:826099-2026](https://ted.europa.eu/en/notice/-/detail/826099-2026) 2026-11-27; [ted:822219-2026](https://ted.europa.eu/en/notice/-/detail/822219-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

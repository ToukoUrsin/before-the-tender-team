# DEAD: EIB: pipeline entry inside the EU (health, education) -> works tender from the promoter on TED

**Idea.** When the EIB lists a loan to a public promoter inside the EU, the promoter tenders the construction works on TED.
**Rule.** If the EIB releases a pipeline project inside the EU whose promoter is subject to public procurement rules, expect a works tender (CPV 45) from that promoter on TED within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** EIB project pipeline (projects to be financed)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.07, interval 0.85 to 1.35, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 70% of random days are followed by one inside the window, so the best possible lift is 1.44 and the measured one is 1.07

| | |
|---|---|
| Signals | 149 in the file, 66 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 74%: 49 of 66 (95% interval 63% to 83%) |
| Baseline 1: same organisations, random days away from the signal's own window | 70% (organisation level; after the signal: 75%; n=55) |
| Baseline 2: matched organisations without the signal | 71% (334 control organisations) |
| Same organisations, same length of time just before the signal | 74% |
| Lift over random days | 1.07 (95% interval 0.85 to 1.35) |
| Lift over matched organisations | 1.05 (95% interval 0.85 to 1.30) |
| Lead time (signal to tender) | median 75.0 days; middle half 30.0 to 172.0; 76% at least 30 days ahead (n=49) |
| Real tenders in scope | 4624; caught 1831 (40%); missed 2793 |
| Of those in Viran's dataset | 40 in scope, 18 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 82 | 71% (58) | 24% (1105 of 4624) | 1.06 |
| balanced | 730 | 66 | 74% (49) | 40% (1831 of 4624) | 1.07 |
| wide | 1095 | 45 | 84% (38) | 56% (2597 of 4624) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 66 scoreable signals (need 30)
- PASS **hit rate**: 74%, 95% interval 63% to 83% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.07 (95% interval 0.85 to 1.35) over a baseline of 70%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.05 (95% interval 0.85 to 1.30) over a baseline of 71%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 75.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-19: before 76% (35 of 46), after 70% (14 of 20)

## Leakage
- Signals with any linked tender: 77. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (10%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-19: before 76% (35 of 46), after 70% (14 of 20). Does not hold.

## Organisations
- 126 organisations in the signals, 92 found as buyers in the corpus (78 exact name, 9 by name inside name, 5 by key words, 0 by national id); 34 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-09-20: DEPARTEMENT DE LA GIRONDE, EDUCATION GIRONDE: Le projet comprend la nouvelle construction, la reconstruction ou la rénovation de 8 collèges (écoles du niveau secondaire inférieur) dans le département de la Gironde en France sur la période 2021-2026. (EIB-20210448). [source](https://www.eib.org/en/projects/pipelines/all/20210448)  
  **Predicted** If the EIB releases a pipeline project inside the EU whose promoter is subject to public procurement rules, expect a works tender (CPV 45) from that promoter on TED within 730 days. Window closes 2023-09-20.  
  **Happened** 2021-10-20, 30 days later: departement de la gironde, marche Global De Performance Energetique Relatif Aux Batiments Et Installations Techniques Du Departement De La Gironde. [ted:533373-2021](https://ted.europa.eu/en/notice/-/detail/533373-2021)
- **Saw** 2022-02-04: POLITECNICO DI TORINO, POLITECNICO TORINO CAMPUS UPGRADE: Construction of new infrastructure and refurbishment and restoration of existing facilities within the Politecnico di Torino's campus in Turin (Piedmont Region), dedicated to automotive, aerospace, architecture and digitalisation departments. (EIB-20210750). [source](https://www.eib.org/en/projects/pipelines/all/20210750)  
  **Predicted** If the EIB releases a pipeline project inside the EU whose promoter is subject to public procurement rules, expect a works tender (CPV 45) from that promoter on TED within 730 days. Window closes 2024-02-04.  
  **Happened** 2022-12-16, 315 days later: Politecnico di Torino, Affidamento dei lavori di realizzazione dell’edificio denominato “Digital Revolution House” in Torino, Via Paolo Borsellino n.4/c int.38. [ted:701259-2022](https://ted.europa.eu/en/notice/-/detail/701259-2022)
- **Saw** 2023-07-12: GENERALITAT DE CATALUNYA, ERDF CO-FINANCING CATALUNYA 2021-2027: The operation will co-finance investments in the regional government of Catalonia supported by the European Regional Development Fund (ERDF). (EIB-20230034). [source](https://www.eib.org/en/projects/pipelines/all/20230034)  
  **Predicted** If the EIB releases a pipeline project inside the EU whose promoter is subject to public procurement rules, expect a works tender (CPV 45) from that promoter on TED within 730 days. Window closes 2025-07-11.  
  **Happened** 2023-09-25, 75 days later: Infraestructures de la Generalitat de Catalunya, SAU, Acuerdo Marco para la contratación de obras de nueva construcción, reforma o instalaciones de equipamientos públicos con financiación PIREP y MRR. Clave: AMO. MRR-23900. [ted:574474-2023](https://ted.europa.eu/en/notice/-/detail/574474-2023)
- **Saw** 2023-08-04: DEPARTEMENT DE LA LOIRE-ATLANTIQUE, EDUCATION LOIRE ATLANTIQUE: Le projet financera la construction, la reconstruction ou la rénovation de collèges sous la responsabilité du Département de Loire-Atlantique. En particulier, il concerne l'amélioration de l'accessibilité, des cours et des installations sanitaires, ainsi que les équipemen (EIB-20230033). [source](https://www.eib.org/en/projects/pipelines/all/20230033)  
  **Predicted** If the EIB releases a pipeline project inside the EU whose promoter is subject to public procurement rules, expect a works tender (CPV 45) from that promoter on TED within 730 days. Window closes 2025-08-03.  
  **Happened** 2024-01-23, 172 days later: Département de la Loire, Travaux tous corps d'état dans les bâtiments et collèges départementaux. [ted:45659-2024](https://ted.europa.eu/en/notice/-/detail/45659-2024)
- **Saw** 2024-01-02: UNIWERSYTET JAGIELLONSKI, CAMPUS COLLEGIUM MEDICUM- KRAKOW PROKOCIM: The project involves the design, construction and equipping of a new state-of-the-art teaching and research facilities of the Jagiellonian University Medical College (CMUJ) in the Prokocim District of Krakow. The project involves the significant extension o (EIB-20190474). [source](https://www.eib.org/en/projects/pipelines/all/20190474)  
  **Predicted** If the EIB releases a pipeline project inside the EU whose promoter is subject to public procurement rules, expect a works tender (CPV 45) from that promoter on TED within 730 days. Window closes 2026-01-01.  
  **Happened** 2024-01-04, 2 days later: Uniwersytet Jagielloński, Wyłonienie Wykonawcy prac projektowych i robót budowlanych w zakresie modernizacji i przebudowy budynku Centrum Kultury Rotunda zlokalizowanego w Krakowie przy ul. Oleandry 1 -etap I. [ted:5208-2024](https://ted.europa.eu/en/notice/-/detail/5208-2024)

Signals with no tender (false alarms): 2024-02-29 CITY OF HELSINKI (EIB-20220092); 2022-09-13 DEPARTEMENT DE L'HERAULT (EIB-20210572); 2021-01-19 UNIVERSITATEA DE MEDICINA SI FARMACIE CAROL DAVILA DIN BUCURESTI (EIB-20200534).
Tenders with no signal (misses): [ted:826940-2026](https://ted.europa.eu/en/notice/-/detail/826940-2026) 2026-11-27; [ted:827573-2026](https://ted.europa.eu/en/notice/-/detail/827573-2026) 2026-11-27; [ted:807742-2026](https://ted.europa.eu/en/notice/-/detail/807742-2026) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

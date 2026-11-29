# DEAD: EIB: pipeline entry inside the EU (public promoters, all sectors) -> works tender from the promoter on TED

**Idea.** When the EIB lists a loan to a public promoter inside the EU, the promoter tenders the construction works on TED.
**Rule.** If the EIB releases a pipeline project inside the EU whose promoter is subject to public procurement rules, expect a works tender (CPV 45) from that promoter on TED within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** EIB project pipeline (projects to be financed)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.06, interval 0.94 to 1.19, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 791 in the file, 349 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 68%: 239 of 349 (95% interval 63% to 73%) |
| Baseline 1: same organisations, random days away from the signal's own window | 64% (organisation level; after the signal: 68%; n=292) |
| Baseline 2: matched organisations without the signal | 71% (1304 control organisations) |
| Same organisations, same length of time just before the signal | 65% |
| Lift over random days | 1.06 (95% interval 0.94 to 1.19) |
| Lift over matched organisations | 0.97 (95% interval 0.88 to 1.07) |
| Lead time (signal to tender) | median 46.0 days; middle half 14.5 to 176.5; 64% at least 30 days ahead (n=239) |
| Real tenders in scope | 18109; caught 7380 (41%); missed 10729 |
| Of those in Viran's dataset | 65 in scope, 21 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 448 | 62% (277) | 23% (4209 of 18109) | 1.05 |
| balanced | 730 | 349 | 68% (239) | 41% (7380 of 18109) | 1.06 |
| wide | 1095 | 245 | 74% (182) | 54% (9778 of 18109) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 349 scoreable signals (need 30)
- PASS **hit rate**: 68%, 95% interval 63% to 73% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.06 (95% interval 0.94 to 1.19) over a baseline of 64%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.97 (95% interval 0.88 to 1.07) over a baseline of 71%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 46.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-11-20: before 70% (172 of 245), after 64% (67 of 104)

## Leakage
- Signals with any linked tender: 363. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 38 (16%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-11-20: before 70% (172 of 245), after 64% (67 of 104). Holds.

## Organisations
- 590 organisations in the signals, 421 found as buyers in the corpus (305 exact name, 53 by name inside name, 63 by key words, 0 by national id); 169 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-07-15: SYNDICAT MIXTE DEPARTEMENTAL POUR LA VALORISATION DES DECHETS MENAGERS ET ASSIMILES, TRIFYL VALORISATION MATIERE&ECONOMIE CIRCULAIRE: Il s'agit du financement de deux centres de tri et d'une unité Tri Mécano Biologique ayant pour objectif les valorisations matières et énergétique des déchets ménagers et assimilés générés dans la région Occitanie (Midi-Pyrénées et Languedoc-Roussillo (EIB-20210384). [source](https://www.eib.org/en/projects/pipelines/all/20210384)  
  **Predicted** If the EIB releases a pipeline project inside the EU whose promoter is subject to public procurement rules, expect a works tender (CPV 45) from that promoter on TED within 730 days. Window closes 2023-07-15.  
  **Happened** 2022-08-12, 393 days later: syndicat mixte, création d'un parcours filets et d'une tour de départ de la tyrolienne sur la Base de loisirs de Jumièges - le Mesnil. [ted:438971-2022](https://ted.europa.eu/en/notice/-/detail/438971-2022)
- **Saw** 2021-09-30: BORD NA MONA PLC, OWENINNY ONSHORE WIND FARM PHASE 2: Construction and operation of an onshore wind farm with a total capacity of 83MW in County Mayo, Ireland. (EIB-20200396). [source](https://www.eib.org/en/projects/pipelines/all/20200396)  
  **Predicted** If the EIB releases a pipeline project inside the EU whose promoter is subject to public procurement rules, expect a works tender (CPV 45) from that promoter on TED within 730 days. Window closes 2023-09-30.  
  **Happened** 2021-11-15, 46 days later: Bord Na Mona, Selection of Supplier for Electrical Balance of Plant Services for Derrinlough Wind Farm. [ted:583670-2021](https://ted.europa.eu/en/notice/-/detail/583670-2021)
- **Saw** 2023-06-26: REGION PROVENCE-ALPES-COTE-D'AZUR, CITE SCOLAIRE INTERNATIONALE DE MARSEILLE: Le projet concerne la construction de la Cité Scolaire Internationale de Marseille (CSI) qui regroupe trois niveaux d'éducation : un lycée, un collège et une école élémentaire. (EIB-20220699). [source](https://www.eib.org/en/projects/pipelines/all/20220699)  
  **Predicted** If the EIB releases a pipeline project inside the EU whose promoter is subject to public procurement rules, expect a works tender (CPV 45) from that promoter on TED within 730 days. Window closes 2025-06-25.  
  **Happened** 2023-12-19, 176 days later: région Provence Alpes Côte d'azur, travaux de réhabilitation partielle des internats du lycée Massena - nice (10 lots). [ted:768667-2023](https://ted.europa.eu/en/notice/-/detail/768667-2023)
- **Saw** 2023-10-10: VLAAMSE MAATSCHAPPIJ VOOR WATERVOORZIENING, DE WATERGROEP - SUSTAINABLE WATER SUPPLY: The project concerns the extension and rehabilitation of the water supply network of De Watergroep, the largest drinking water company in Flanders, Belgium. This is part of the company's 2023-2028 investment programme.  (EIB-20230074). [source](https://www.eib.org/en/projects/pipelines/all/20230074)  
  **Predicted** If the EIB releases a pipeline project inside the EU whose promoter is subject to public procurement rules, expect a works tender (CPV 45) from that promoter on TED within 730 days. Window closes 2025-10-09.  
  **Happened** 2023-10-13, 3 days later: Vlaamse Maatschappij voor Watervoorziening cvba (De Watergroep), MS Cabine Zoutleeuw P4. [ted:622663-2023](https://ted.europa.eu/en/notice/-/detail/622663-2023)
- **Saw** 2024-11-18: CDC HABITAT, CDC HABITAT LOGEMENTS INTERMEDIAIRES: The project will finance the promoter's construction programme for approximately 3,470 affordable and energy-efficient housing units (resource-tested rental housing) to be located in urban areas with high rental tension. This is part of a broader plan to support (EIB-20230981). [source](https://www.eib.org/en/projects/pipelines/all/20230981)  
  **Predicted** If the EIB releases a pipeline project inside the EU whose promoter is subject to public procurement rules, expect a works tender (CPV 45) from that promoter on TED within 730 days. Window closes 2026-11-18.  
  **Happened** 2024-12-02, 14 days later: CDC HABITAT SOCIAL, Marché unique de conception-réalisation en procédure avec négociation pour la construction neuve de 90 logts et de 1700 m² d'activité en RDC en démarche BIM - NF Habitat HQE et RE 2020 seuil 2025 - ZAC de St Louis à Marseille (15ème). [ted:732457-2024](https://ted.europa.eu/en/notice/-/detail/732457-2024)

Signals with no tender (false alarms): 2023-02-03 RED ELECTRICA DE ESPANA SAU (EIB-20220197); 2024-05-24 ISTITUTO PER IL CREDITO SPORTIVO E CULTURALE SPA (EIB-20240290); 2024-10-11 E-DISTRIBUZIONE SPA (EIB-20240442).
Tenders with no signal (misses): [ted:825072-2026](https://ted.europa.eu/en/notice/-/detail/825072-2026) 2026-11-27; [ted:825384-2026](https://ted.europa.eu/en/notice/-/detail/825384-2026) 2026-11-27; [ted:825853-2026](https://ted.europa.eu/en/notice/-/detail/825853-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PROVEN: France: building permit of a public body outside its seat town, then a works call naming that town and the kind of building

**Idea.** A department, region, hospital group or inter-municipal body got a permit for a public building in a named town: its works tender naming that town should follow.
**Rule.** If a public body other than the commune itself is granted a building permit with at least 300 m2 of public-service floor area in a named commune, expect a building works call from the same body that names that commune and the kind of building within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Sitadel: list of building permits creating non-residential premises (SDES, monthly open file)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2890 in the file, 1645 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 23%: 382 of 1645 (95% interval 21% to 25%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 23%; n=1645) |
| Baseline 2: matched organisations without the signal | 0.1% (741 control organisations) |
| Same organisations, same length of time just before the signal | 22% |
| Lift over random days | 1.92 (95% interval 1.64 to 2.25) |
| Lift over matched organisations | 225.00 (95% interval 49.95 to 1013.47) |
| Lead time (signal to tender) | median 85.5 days; middle half 35.0 to 173.0; 77% at least 30 days ahead (n=382) |
| Real tenders in scope | 35226; caught 857 (2.4%); missed 34369 |
| Of those in Viran's dataset | 41 in scope, 4 caught |

## What to tune: smallest public-service floor area that counts
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["1000-2999 m2", "3000+ m2"] | 724 | 29% (211) | 1.6% (548 of 35226) | 1.91 |
| balanced | ["300-999 m2", "1000-2999 m2", "3000+ m2"] | 1645 | 23% (382) | 2.4% (857 of 35226) | 1.92 |
| wide | ["100-299 m2", "300-999 m2", "1000-2999 m2", "3000+ m2"] | 2827 | 19% (550) | 3.2% (1137 of 35226) | 1.88 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1645 scoreable signals (need 30)
- PASS **hit rate**: 23%, 95% interval 21% to 25% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.92 (95% interval 1.64 to 2.25) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 225.00 (95% interval 49.95 to 1013.47) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 2890 of 2890 dates are estimates; scored 3 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 85.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-03: before 23% (277 of 1196), after 23% (105 of 449)

## Leakage
- Signals with any linked tender: 550. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 25 (6.5%). Signals dated by an archive copy or an estimate: 2890. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-12-03: before 23% (277 of 1196), after 23% (105 of 449). Holds.

## Organisations
- 1267 organisations in the signals, 1214 found as buyers in the corpus (225 exact name, 69 by name inside name, 13 by key words, 907 by national id); 53 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-03: COTES D'ARMOR HABITAT OPH (272200015), Building permit 02214321C0007: 2557 m2 of public-service floor area (social care), new build, site in Matignon (22); applicant type housing-office-or-epic; taken into the Sitadel file in 2022-03 (02214321C0007). [source](https://data.statistiques.developpement-durable.gouv.fr/dido/api/v1/datafiles/f8f0700f-806c-40a7-83b1-f21cf507e7c4/json?NUM_DAU=eq:02214321C0007&columns=NUM_DAU,TYPE_DAU,DPC_AUT,DATE_REELLE_AUTORISATION,DENOM_DEM,SIREN_DEM,SIRET_DEM,CJ_DEM,COMM,ADR_LIBVOIE_TER,ADR_LOCALITE_TER,SURF_PUB_CREEE,SURF_PUB_ISSUE_TRANSFO,TYPE_SERVICE_PUBLIC,NATURE_PROJET_COMPLETEE,DATE_REELLE_DOC,DPC_DOC)  
  **Predicted** If a public body other than the commune itself is granted a building permit with at least 300 m2 of public-service floor area in a named commune, expect a building works call from the same body that names that commune and the kind of building within 365 days. Window closes 2023-05-03.  
  **Happened** 2022-06-07, 35 days later: TERRES D'ARMOR HABITAT, MATIGNON - Création d'un Foyer de Vie "Les Mouettes". [ted:303903-2022](https://ted.europa.eu/en/notice/-/detail/303903-2022)
- **Saw** 2023-09-03: UNIVERSITE DE LILLE (130029754), Building permit 05900922O0105: 876 m2 of public-service floor area (education and research), new build, site in Villeneuve-d'Ascq (59); applicant type university-education; taken into the Sitadel file in 2023-07 (05900922O0105). [source](https://data.statistiques.developpement-durable.gouv.fr/dido/api/v1/datafiles/f8f0700f-806c-40a7-83b1-f21cf507e7c4/json?NUM_DAU=eq:05900922O0105&columns=NUM_DAU,TYPE_DAU,DPC_AUT,DATE_REELLE_AUTORISATION,DENOM_DEM,SIREN_DEM,SIRET_DEM,CJ_DEM,COMM,ADR_LIBVOIE_TER,ADR_LOCALITE_TER,SURF_PUB_CREEE,SURF_PUB_ISSUE_TRANSFO,TYPE_SERVICE_PUBLIC,NATURE_PROJET_COMPLETEE,DATE_REELLE_DOC,DPC_DOC)  
  **Predicted** If a public body other than the commune itself is granted a building permit with at least 300 m2 of public-service floor area in a named commune, expect a building works call from the same body that names that commune and the kind of building within 365 days. Window closes 2024-09-02.  
  **Happened** 2024-02-23, 173 days later: UNIVERSITE DE LILLE (130029754), Mise en sécurité bâtiment C1- Villeneuve d'Ascq. [boamp:24-23264](https://www.boamp.fr/pages/avis/?q=idweb:"24-23264")
- **Saw** 2023-09-03: METROPOLE DE LYON (200046977), Building permit 0690292300006: 2543 m2 of public-service floor area (social care), extension or conversion, site in Bron (69); applicant type departement; taken into the Sitadel file in 2023-07 (0690292300006). [source](https://data.statistiques.developpement-durable.gouv.fr/dido/api/v1/datafiles/f8f0700f-806c-40a7-83b1-f21cf507e7c4/json?NUM_DAU=eq:0690292300006&columns=NUM_DAU,TYPE_DAU,DPC_AUT,DATE_REELLE_AUTORISATION,DENOM_DEM,SIREN_DEM,SIRET_DEM,CJ_DEM,COMM,ADR_LIBVOIE_TER,ADR_LOCALITE_TER,SURF_PUB_CREEE,SURF_PUB_ISSUE_TRANSFO,TYPE_SERVICE_PUBLIC,NATURE_PROJET_COMPLETEE,DATE_REELLE_DOC,DPC_DOC)  
  **Predicted** If a public body other than the commune itself is granted a building permit with at least 300 m2 of public-service floor area in a named commune, expect a building works call from the same body that names that commune and the kind of building within 365 days. Window closes 2024-09-02.  
  **Happened** 2024-05-22, 262 days later: Métropole de Lyon, Construction de 4 unités d'hébergement, d'un dispositif d'accueil de jour des enfants (DAJE) et extension de la pouponnière à l'Institut Départemental de l'Enfance et de la Famille (IDEF). [ted:298632-2024](https://ted.europa.eu/en/notice/-/detail/298632-2024)
- **Saw** 2024-03-03: DEPARTEMENT DU CALVADOS (221401185), Building permit 01411823R0080: 1360 m2 of public-service floor area (education and research), extension or conversion, site in Caen (14); applicant type departement; taken into the Sitadel file in 2024-01 (01411823R0080). [source](https://data.statistiques.developpement-durable.gouv.fr/dido/api/v1/datafiles/f8f0700f-806c-40a7-83b1-f21cf507e7c4/json?NUM_DAU=eq:01411823R0080&columns=NUM_DAU,TYPE_DAU,DPC_AUT,DATE_REELLE_AUTORISATION,DENOM_DEM,SIREN_DEM,SIRET_DEM,CJ_DEM,COMM,ADR_LIBVOIE_TER,ADR_LOCALITE_TER,SURF_PUB_CREEE,SURF_PUB_ISSUE_TRANSFO,TYPE_SERVICE_PUBLIC,NATURE_PROJET_COMPLETEE,DATE_REELLE_DOC,DPC_DOC)  
  **Predicted** If a public body other than the commune itself is granted a building permit with at least 300 m2 of public-service floor area in a named commune, expect a building works call from the same body that names that commune and the kind of building within 365 days. Window closes 2025-03-03.  
  **Happened** 2024-03-15, 12 days later: Conseil Départemental du Calvados (14), Travaux d'extension et de restructuration du collège Jean Moulin à CAEN. [ted:159362-2024](https://ted.europa.eu/en/notice/-/detail/159362-2024)
- **Saw** 2025-11-03: SCE DEPARTEMENTAL INCENDIE ET SECOURS (288000011), Building permit 0805852500002: 880 m2 of public-service floor area (special works), new build, site in Nesle (80); applicant type fire-service; taken into the Sitadel file in 2025-09 (0805852500002). [source](https://data.statistiques.developpement-durable.gouv.fr/dido/api/v1/datafiles/f8f0700f-806c-40a7-83b1-f21cf507e7c4/json?NUM_DAU=eq:0805852500002&columns=NUM_DAU,TYPE_DAU,DPC_AUT,DATE_REELLE_AUTORISATION,DENOM_DEM,SIREN_DEM,SIRET_DEM,CJ_DEM,COMM,ADR_LIBVOIE_TER,ADR_LOCALITE_TER,SURF_PUB_CREEE,SURF_PUB_ISSUE_TRANSFO,TYPE_SERVICE_PUBLIC,NATURE_PROJET_COMPLETEE,DATE_REELLE_DOC,DPC_DOC)  
  **Predicted** If a public body other than the commune itself is granted a building permit with at least 300 m2 of public-service floor area in a named commune, expect a building works call from the same body that names that commune and the kind of building within 365 days. Window closes 2026-11-03.  
  **Happened** 2026-01-27, 85 days later: SCE DEPARTEMENTAL INCENDIE ET SECOURS (288000011), CONSTRUCTION DU CENTRE D'INCENDIE ET DE SECOURS DE NESLE. [boamp:26-9251](https://www.boamp.fr/pages/avis/?q=idweb:"26-9251")

Signals with no tender (false alarms): 2022-03-03 SCE DEPARTEMENTAL INCENDIE ET SECOURS (280800012) (00808119A0010); 2023-06-03 CA PORNIC AGGLO PAYS DE RETZ (200067346) (04403922D1015); 2024-10-03 MONT DE EAU AGGLO (924781818) (04028124F0017).
Tenders with no signal (misses): [boamp:26-115112](https://www.boamp.fr/pages/avis/?q=idweb:"26-115112") 2026-11-28; [ted:825246-2026](https://ted.europa.eu/en/notice/-/detail/825246-2026) 2026-11-27; [ted:825910-2026](https://ted.europa.eu/en/notice/-/detail/825910-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/w4pi-fr-boamp-works.jsonl (146890 tenders). Thresholds: lab/bench.py, top of file.

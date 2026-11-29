# DEAD: France: building permit of a public body in the Sitadel file, then its works call

**Idea.** A town, department, hospital or university has just been granted a building permit for a public building: its works tender should follow.
**Rule.** If a public body is granted a building permit with at least 300 m2 of public-service floor area (Sitadel monthly file), expect a works call (CPV 45) from the same body within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Sitadel: list of building permits creating non-residential premises (SDES, monthly open file)

**Verdict: DEAD.** these organisations publish such a tender anyway: 69% of random days are followed by one inside the window, so the best possible lift is 1.45 and the measured one is 1.06

| | |
|---|---|
| Signals | 12335 in the file, 5955 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 73%: 4372 of 5955 (95% interval 72% to 75%) |
| Baseline 1: same organisations, random days away from the signal's own window | 69% (organisation level; after the signal: 73%; n=5951) |
| Baseline 2: matched organisations without the signal | 62% (722 control organisations) |
| Same organisations, same length of time just before the signal | 76% |
| Lift over random days | 1.06 (95% interval 1.04 to 1.09) |
| Lift over matched organisations | 1.19 (95% interval 1.16 to 1.22) |
| Lead time (signal to tender) | median 33.0 days; middle half 10.0 to 93.0; 52% at least 30 days ahead (n=4372) |
| Real tenders in scope | 94631; caught 37134 (39%); missed 57497 |
| Of those in Viran's dataset | 68 in scope, 29 caught |

## What to tune: smallest public-service floor area that counts
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["1000-2999 m2", "3000+ m2"] | 2393 | 82% (1952) | 24% (22512 of 94631) | 1.06 |
| balanced | ["300-999 m2", "1000-2999 m2", "3000+ m2"] | 5955 | 73% (4372) | 39% (37134 of 94631) | 1.06 |
| wide | ["100-299 m2", "300-999 m2", "1000-2999 m2", "3000+ m2"] | 10498 | 70% (7317) | 52% (48896 of 94631) | 1.05 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5955 scoreable signals (need 30)
- PASS **hit rate**: 73%, 95% interval 72% to 75% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.06 (95% interval 1.04 to 1.09) over a baseline of 69%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.19 (95% interval 1.16 to 1.22) over a baseline of 62%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 12335 of 12335 dates are estimates; scored 3 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 33.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-11-03: before 75% (3129 of 4178), after 70% (1243 of 1777)

## Leakage
- Signals with any linked tender: 7317. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 775 (18%). Signals dated by an archive copy or an estimate: 12335. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-03: before 75% (3129 of 4178), after 70% (1243 of 1777). Does not hold.

## Organisations
- 7352 organisations in the signals, 5720 found as buyers in the corpus (1198 exact name, 746 by name inside name, 270 by key words, 3506 by national id); 1632 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-03: COTES D'ARMOR HABITAT OPH (272200015), Building permit 02209321F0147: 308 m2 of public-service floor area (social care), extension or conversion, site in Lamballe-Armor (22); applicant type housing-office-or-epic; taken into the Sitadel file in 2022-04 (02209321F0147). [source](https://data.statistiques.developpement-durable.gouv.fr/dido/api/v1/datafiles/f8f0700f-806c-40a7-83b1-f21cf507e7c4/json?NUM_DAU=eq:02209321F0147&columns=NUM_DAU,TYPE_DAU,DPC_AUT,DATE_REELLE_AUTORISATION,DENOM_DEM,SIREN_DEM,SIRET_DEM,CJ_DEM,COMM,ADR_LIBVOIE_TER,ADR_LOCALITE_TER,SURF_PUB_CREEE,SURF_PUB_ISSUE_TRANSFO,TYPE_SERVICE_PUBLIC,NATURE_PROJET_COMPLETEE,DATE_REELLE_DOC,DPC_DOC)  
  **Predicted** If a public body is granted a building permit with at least 300 m2 of public-service floor area (Sitadel monthly file), expect a works call (CPV 45) from the same body within 365 days. Window closes 2023-06-03.  
  **Happened** 2022-06-07, 4 days later: TERRES D'ARMOR HABITAT, MATIGNON - Création d'un Foyer de Vie "Les Mouettes". [ted:303903-2022](https://ted.europa.eu/en/notice/-/detail/303903-2022)
- **Saw** 2023-03-03: COMMUNE DE VENISSIEUX (216902593), Building permit 0692592200034: 409 m2 of public-service floor area (social care), extension or conversion, site in Vénissieux (69); applicant type commune; taken into the Sitadel file in 2023-01 (0692592200034). [source](https://data.statistiques.developpement-durable.gouv.fr/dido/api/v1/datafiles/f8f0700f-806c-40a7-83b1-f21cf507e7c4/json?NUM_DAU=eq:0692592200034&columns=NUM_DAU,TYPE_DAU,DPC_AUT,DATE_REELLE_AUTORISATION,DENOM_DEM,SIREN_DEM,SIRET_DEM,CJ_DEM,COMM,ADR_LIBVOIE_TER,ADR_LOCALITE_TER,SURF_PUB_CREEE,SURF_PUB_ISSUE_TRANSFO,TYPE_SERVICE_PUBLIC,NATURE_PROJET_COMPLETEE,DATE_REELLE_DOC,DPC_DOC)  
  **Predicted** If a public body is granted a building permit with at least 300 m2 of public-service floor area (Sitadel monthly file), expect a works call (CPV 45) from the same body within 365 days. Window closes 2024-03-02.  
  **Happened** 2023-04-05, 33 days later: COMMUNE DE VENISSIEUX (216902593), Travaux de mise en conformité aux personnes handicapées, de remplacement de menuiseries extérieures et de propreté du groupe scolaire Gabriel Péri. [boamp:23-46230](https://www.boamp.fr/pages/avis/?q=idweb:"23-46230")
- **Saw** 2024-09-03: REGION NOUVELLE-AQUITAINE (200053759), Building permit 04700124A0012: 1139 m2 of public-service floor area (education and research), extension or conversion, site in Agen (47); applicant type region; taken into the Sitadel file in 2024-07 (04700124A0012). [source](https://data.statistiques.developpement-durable.gouv.fr/dido/api/v1/datafiles/f8f0700f-806c-40a7-83b1-f21cf507e7c4/json?NUM_DAU=eq:04700124A0012&columns=NUM_DAU,TYPE_DAU,DPC_AUT,DATE_REELLE_AUTORISATION,DENOM_DEM,SIREN_DEM,SIRET_DEM,CJ_DEM,COMM,ADR_LIBVOIE_TER,ADR_LOCALITE_TER,SURF_PUB_CREEE,SURF_PUB_ISSUE_TRANSFO,TYPE_SERVICE_PUBLIC,NATURE_PROJET_COMPLETEE,DATE_REELLE_DOC,DPC_DOC)  
  **Predicted** If a public body is granted a building permit with at least 300 m2 of public-service floor area (Sitadel monthly file), expect a works call (CPV 45) from the same body within 365 days. Window closes 2025-09-03.  
  **Happened** 2024-09-13, 10 days later: Conseil Régional, Travaux de modernisation du Terminal du Naye à Saint-Malo - Lot n°1 « Travaux de dragage des accès au terminal ». [boamp:24-103786](https://www.boamp.fr/pages/avis/?q=idweb:"24-103786")
- **Saw** 2024-09-03: COMMUNE DE MULHOUSE (216802249), Building permit 06822424S0007: 495 m2 of public-service floor area (special works), extension or conversion, site in Mulhouse (68); applicant type commune; taken into the Sitadel file in 2024-07 (06822424S0007). [source](https://data.statistiques.developpement-durable.gouv.fr/dido/api/v1/datafiles/f8f0700f-806c-40a7-83b1-f21cf507e7c4/json?NUM_DAU=eq:06822424S0007&columns=NUM_DAU,TYPE_DAU,DPC_AUT,DATE_REELLE_AUTORISATION,DENOM_DEM,SIREN_DEM,SIRET_DEM,CJ_DEM,COMM,ADR_LIBVOIE_TER,ADR_LOCALITE_TER,SURF_PUB_CREEE,SURF_PUB_ISSUE_TRANSFO,TYPE_SERVICE_PUBLIC,NATURE_PROJET_COMPLETEE,DATE_REELLE_DOC,DPC_DOC)  
  **Predicted** If a public body is granted a building permit with at least 300 m2 of public-service floor area (Sitadel monthly file), expect a works call (CPV 45) from the same body within 365 days. Window closes 2025-09-03.  
  **Happened** 2024-12-05, 93 days later: COMMUNE DE MULHOUSE (216802249), Travaux de rénovation et de maintenance courante dans les bâtiments communaux et communautaires (relance lots 03, 18 et 39). [boamp:24-136164](https://www.boamp.fr/pages/avis/?q=idweb:"24-136164")
- **Saw** 2025-09-03: COMMUNE DE BALARUC-LES-BAINS (213400237), Building permit 03402324V0021: 2240 m2 of public-service floor area (culture and leisure), extension or conversion, site in Balaruc-les-Bains (34); applicant type commune; taken into the Sitadel file in 2025-07 (03402324V0021). [source](https://data.statistiques.developpement-durable.gouv.fr/dido/api/v1/datafiles/f8f0700f-806c-40a7-83b1-f21cf507e7c4/json?NUM_DAU=eq:03402324V0021&columns=NUM_DAU,TYPE_DAU,DPC_AUT,DATE_REELLE_AUTORISATION,DENOM_DEM,SIREN_DEM,SIRET_DEM,CJ_DEM,COMM,ADR_LIBVOIE_TER,ADR_LOCALITE_TER,SURF_PUB_CREEE,SURF_PUB_ISSUE_TRANSFO,TYPE_SERVICE_PUBLIC,NATURE_PROJET_COMPLETEE,DATE_REELLE_DOC,DPC_DOC)  
  **Predicted** If a public body is granted a building permit with at least 300 m2 of public-service floor area (Sitadel monthly file), expect a works call (CPV 45) from the same body within 365 days. Window closes 2026-09-03.  
  **Happened** 2026-03-13, 191 days later: COMMUNE DE BALARUC-LES-BAINS (213400237), Travaux de réhabilitation de la Maison du Peuple. [boamp:26-26688](https://www.boamp.fr/pages/avis/?q=idweb:"26-26688")

Signals with no tender (false alarms): 2022-03-03 COMMUNE D'AVERMES (210300133) (00301321A0029); 2023-07-03 COMMUNE DE VILLETANEUSE (219300795) (09307922A0012); 2024-12-03 COMMUNE DE CALLAC (212200257) (02202524P0004).
Tenders with no signal (misses): [boamp:26-114971](https://www.boamp.fr/pages/avis/?q=idweb:"26-114971") 2026-11-28; [boamp:26-115112](https://www.boamp.fr/pages/avis/?q=idweb:"26-115112") 2026-11-28; [ted:824727-2026](https://ted.europa.eu/en/notice/-/detail/824727-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/w4pi-fr-boamp-works.jsonl (146890 tenders). Thresholds: lab/bench.py, top of file.

# DEAD: France: building permit of a public body, then the fit-out supply call naming the same town and kind of building

**Idea.** A public building has its permit: 6 to 30 months later the same owner buys the furniture, teaching, medical or sports equipment for it.
**Rule.** If a public body other than the commune itself is granted a building permit with at least 300 m2 of public-service floor area in a named commune, expect a supply call (furniture, medical, laboratory, sports, IT, audio-visual: CPV 39, 33, 38, 37, 30, 32) from the same body naming that commune and the kind of building 120 to 900 days later.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Sitadel: list of building permits creating non-residential premises (SDES, monthly open file)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.87, interval 0.57 to 1.34, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 2890 in the file, 962 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.1%: 68 of 962 (95% interval 5.6% to 8.9%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.4% (organisation level; after the signal: 7.3%; n=481) |
| Baseline 2: matched organisations without the signal | 0.0% (523 control organisations) |
| Same organisations, same length of time just before the signal | 8.3% |
| Lift over random days | 0.87 (95% interval 0.57 to 1.34) |
| Lift over matched organisations | 76.11 (95% interval 9.53 to 607.79) |
| Lead time (signal to tender) | median 410.0 days; middle half 270.0 to 634.8; 100% at least 30 days ahead (n=68) |
| Real tenders in scope | 20441; caught 168 (0.8%); missed 20273 |
| Of those in Viran's dataset | 106 in scope, 1 caught |

## What to tune: smallest public-service floor area that counts
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["1000-2999 m2", "3000+ m2"] | 414 | 10% (42) | 0.5% (109 of 20441) | 0.94 |
| balanced | ["300-999 m2", "1000-2999 m2", "3000+ m2"] | 962 | 7.1% (68) | 0.8% (168 of 20441) | 0.87 |
| wide | ["100-299 m2", "300-999 m2", "1000-2999 m2", "3000+ m2"] | 1685 | 5.8% (98) | 1.2% (244 of 20441) | 0.90 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 962 scoreable signals (need 30)
- FAIL **hit rate**: 7.1%, 95% interval 5.6% to 8.9% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.87 (95% interval 0.57 to 1.34) over a baseline of 8.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 76.11 (95% interval 9.53 to 607.79) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 2890 of 2890 dates are estimates; scored 3 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 410.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-10-03: before 6.9% (47 of 683), after 7.5% (21 of 279)

## Leakage
- Signals with any linked tender: 137. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 2890. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-10-03: before 6.9% (47 of 683), after 7.5% (21 of 279). Does not hold.

## Organisations
- 1267 organisations in the signals, 1205 found as buyers in the corpus (190 exact name, 82 by name inside name, 26 by key words, 907 by national id); 62 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-03: CENTRE HOSPITALIER DU PUY (264302845), Building permit 04326821Y0083: 381 m2 of public-service floor area (health), extension or conversion, site in Yssingeaux (43); applicant type hospital; taken into the Sitadel file in 2022-02 (04326821Y0083). [source](https://data.statistiques.developpement-durable.gouv.fr/dido/api/v1/datafiles/f8f0700f-806c-40a7-83b1-f21cf507e7c4/json?NUM_DAU=eq:04326821Y0083&columns=NUM_DAU,TYPE_DAU,DPC_AUT,DATE_REELLE_AUTORISATION,DENOM_DEM,SIREN_DEM,SIRET_DEM,CJ_DEM,COMM,ADR_LIBVOIE_TER,ADR_LOCALITE_TER,SURF_PUB_CREEE,SURF_PUB_ISSUE_TRANSFO,TYPE_SERVICE_PUBLIC,NATURE_PROJET_COMPLETEE,DATE_REELLE_DOC,DPC_DOC)  
  **Predicted** If a public body other than the commune itself is granted a building permit with at least 300 m2 of public-service floor area in a named commune, expect a supply call (furniture, medical, laboratory, sports, IT, audio-visual: CPV 39, 33, 38, 37, 30, 32) from the same body naming that commune and the kind of building 120 to 900 days later. Window closes 2024-09-19.  
  **Happened** 2022-12-20, 261 days later: CENTRE HOSPITALIER DU PUY (264302845), Fournitures de bureau. [boamp:22-167963](https://www.boamp.fr/pages/avis/?q=idweb:"22-167963")
- **Saw** 2022-05-03: SOCIETE DE LIVRAISON DES OUVRAGES OLYMPIQUES (834553729), Building permit 09301321J0003: 462 m2 of public-service floor area (culture and leisure), new build, site in Le Bourget (93); applicant type housing-office-or-epic; taken into the Sitadel file in 2022-03 (09301321J0003). [source](https://data.statistiques.developpement-durable.gouv.fr/dido/api/v1/datafiles/f8f0700f-806c-40a7-83b1-f21cf507e7c4/json?NUM_DAU=eq:09301321J0003&columns=NUM_DAU,TYPE_DAU,DPC_AUT,DATE_REELLE_AUTORISATION,DENOM_DEM,SIREN_DEM,SIRET_DEM,CJ_DEM,COMM,ADR_LIBVOIE_TER,ADR_LOCALITE_TER,SURF_PUB_CREEE,SURF_PUB_ISSUE_TRANSFO,TYPE_SERVICE_PUBLIC,NATURE_PROJET_COMPLETEE,DATE_REELLE_DOC,DPC_DOC)  
  **Predicted** If a public body other than the commune itself is granted a building permit with at least 300 m2 of public-service floor area in a named commune, expect a supply call (furniture, medical, laboratory, sports, IT, audio-visual: CPV 39, 33, 38, 37, 30, 32) from the same body naming that commune and the kind of building 120 to 900 days later. Window closes 2024-10-19.  
  **Happened** 2024-01-26, 633 days later: SOCIETE DE LIVRAISON DES OUVRAGES OLYMPIQUES (834553729), La présente consultation a pour objet la fourniture de prises et volumes pour les Structures Artificielles d'Escalade (SAE) de Bloc, Difficulté et Vitesse du gymnase du Bourget (93).. [boamp:24-9664](https://www.boamp.fr/pages/avis/?q=idweb:"24-9664")
- **Saw** 2022-05-03: COTES D'ARMOR HABITAT OPH (272200015), Building permit 02214321C0007: 2557 m2 of public-service floor area (social care), new build, site in Matignon (22); applicant type housing-office-or-epic; taken into the Sitadel file in 2022-03 (02214321C0007). [source](https://data.statistiques.developpement-durable.gouv.fr/dido/api/v1/datafiles/f8f0700f-806c-40a7-83b1-f21cf507e7c4/json?NUM_DAU=eq:02214321C0007&columns=NUM_DAU,TYPE_DAU,DPC_AUT,DATE_REELLE_AUTORISATION,DENOM_DEM,SIREN_DEM,SIRET_DEM,CJ_DEM,COMM,ADR_LIBVOIE_TER,ADR_LOCALITE_TER,SURF_PUB_CREEE,SURF_PUB_ISSUE_TRANSFO,TYPE_SERVICE_PUBLIC,NATURE_PROJET_COMPLETEE,DATE_REELLE_DOC,DPC_DOC)  
  **Predicted** If a public body other than the commune itself is granted a building permit with at least 300 m2 of public-service floor area in a named commune, expect a supply call (furniture, medical, laboratory, sports, IT, audio-visual: CPV 39, 33, 38, 37, 30, 32) from the same body naming that commune and the kind of building 120 to 900 days later. Window closes 2024-10-19.  
  **Happened** 2022-10-12, 162 days later: TERRES D'ARMOR HABITAT, Matignon - Création d'un foyer de vie "Les Mouettes" - Relance lots 1, 3, 5, 6 et 7. [ted:557907-2022](https://ted.europa.eu/en/notice/-/detail/557907-2022)
- **Saw** 2022-10-03: REGION ILE DE FRANCE (237500079), Building permit 0952502200007: 460 m2 of public-service floor area (education and research), extension or conversion, site in Fosses (95); applicant type region; taken into the Sitadel file in 2022-08 (0952502200007). [source](https://data.statistiques.developpement-durable.gouv.fr/dido/api/v1/datafiles/f8f0700f-806c-40a7-83b1-f21cf507e7c4/json?NUM_DAU=eq:0952502200007&columns=NUM_DAU,TYPE_DAU,DPC_AUT,DATE_REELLE_AUTORISATION,DENOM_DEM,SIREN_DEM,SIRET_DEM,CJ_DEM,COMM,ADR_LIBVOIE_TER,ADR_LOCALITE_TER,SURF_PUB_CREEE,SURF_PUB_ISSUE_TRANSFO,TYPE_SERVICE_PUBLIC,NATURE_PROJET_COMPLETEE,DATE_REELLE_DOC,DPC_DOC)  
  **Predicted** If a public body other than the commune itself is granted a building permit with at least 300 m2 of public-service floor area in a named commune, expect a supply call (furniture, medical, laboratory, sports, IT, audio-visual: CPV 39, 33, 38, 37, 30, 32) from the same body naming that commune and the kind of building 120 to 900 days later. Window closes 2025-03-21.  
  **Happened** 2023-11-17, 410 days later: region île-de-france, réalisation d'une demi-pension provisoire et de deux salles de classe provisoires dédiées aux sciences de l'ingénieur (Si) du lycée Marcelin Berthelot à saint maur des fosses (94). [ted:697430-2023](https://ted.europa.eu/en/notice/-/detail/697430-2023)
- **Saw** 2024-03-03: UNIVERSITE SAVOIE MONT BLANC (197308588), Building permit 0740102300101: 1075 m2 of public-service floor area (education and research), new build, site in Annecy (74); applicant type university-education; taken into the Sitadel file in 2024-01 (0740102300101). [source](https://data.statistiques.developpement-durable.gouv.fr/dido/api/v1/datafiles/f8f0700f-806c-40a7-83b1-f21cf507e7c4/json?NUM_DAU=eq:0740102300101&columns=NUM_DAU,TYPE_DAU,DPC_AUT,DATE_REELLE_AUTORISATION,DENOM_DEM,SIREN_DEM,SIRET_DEM,CJ_DEM,COMM,ADR_LIBVOIE_TER,ADR_LOCALITE_TER,SURF_PUB_CREEE,SURF_PUB_ISSUE_TRANSFO,TYPE_SERVICE_PUBLIC,NATURE_PROJET_COMPLETEE,DATE_REELLE_DOC,DPC_DOC)  
  **Predicted** If a public body other than the commune itself is granted a building permit with at least 300 m2 of public-service floor area in a named commune, expect a supply call (furniture, medical, laboratory, sports, IT, audio-visual: CPV 39, 33, 38, 37, 30, 32) from the same body naming that commune and the kind of building 120 to 900 days later. Window closes 2026-08-20.  
  **Happened** 2026-05-21, 809 days later: Université Savoie Mont Blanc, Prestations de nettoyage des locaux de l’université Savoie Mont-Blanc (USMB). [ted:348558-2026](https://ted.europa.eu/en/notice/-/detail/348558-2026)

Signals with no tender (false alarms): 2022-03-03 SCE DEPARTEMENTAL INCENDIE ET SECOURS (280800012) (00808119A0010); 2022-11-03 DEPARTEMENT DE LA REUNION (229740014) (97442222A0102); 2023-09-03 COMMUNAUTE DE COMMUNES DES SABLONS (246000582) (06001021T0013).
Tenders with no signal (misses): [ted:825599-2026](https://ted.europa.eu/en/notice/-/detail/825599-2026) 2026-11-27; [ted:825633-2026](https://ted.europa.eu/en/notice/-/detail/825633-2026) 2026-11-27; [ted:826503-2026](https://ted.europa.eu/en/notice/-/detail/826503-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/w4pi-fr-boamp-supplies.jsonl (108913 tenders). Thresholds: lab/bench.py, top of file.

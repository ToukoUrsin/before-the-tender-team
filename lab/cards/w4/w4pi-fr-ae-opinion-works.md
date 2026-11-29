# PARTIAL: France: regional environmental authority opinion on a project of a public body, then its works call for the same kind of works

**Idea.** A project with an impact study gets a public opinion from the regional environmental authority before the public inquiry. The works tender of the owner should follow.
**Rule.** If a public body receives an environmental authority opinion on a project, expect a works call from the same body naming the same kind of works (and the commune, when the body is not the commune itself) within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Regional lists of environmental authority opinions on projects (Île-de-France, Normandie, Bourgogne-Franche-Comté), open data

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.01 (95% interval 0.53 to 1.94) over a baseline of 30%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 2.36 (95% interval 0.94 to 5.90) over a baseline of 12%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 89 in the file, 39 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 31%: 12 of 39 (95% interval 19% to 46%) |
| Baseline 1: same organisations, random days away from the signal's own window | 30% (organisation level; after the signal: 31%; n=39) |
| Baseline 2: matched organisations without the signal | 12% (220 control organisations) |
| Same organisations, same length of time just before the signal | 18% |
| Lift over random days | 1.01 (95% interval 0.53 to 1.94) |
| Lift over matched organisations | 2.36 (95% interval 0.94 to 5.90) |
| Lead time (signal to tender) | median 47.0 days; middle half 33.5 to 67.8; 83% at least 30 days ahead (n=12) |
| Real tenders in scope | 3702; caught 115 (3.1%); missed 3587 |
| Of those in Viran's dataset | 4 in scope, 0 caught |

## What to tune: kind of works named in the decision
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["named structure"] | 23 | 35% (8) | 1.2% (44 of 3702) | 1.03 |
| balanced | ["named structure", "linear or river works"] | 39 | 31% (12) | 3.1% (115 of 3702) | 1.01 |
| wide | ["named structure", "linear or river works", "zone or land"] | 88 | 28% (25) | 3.8% (141 of 3702) | 1.36 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 39 scoreable signals (need 30)
- PASS **hit rate**: 31%, 95% interval 19% to 46% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.01 (95% interval 0.53 to 1.94) over a baseline of 30%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 2.36 (95% interval 0.94 to 5.90) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 89 of 89 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 47.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-03-22: before 22% (6 of 27), after 50% (6 of 12)

## Leakage
- Signals with any linked tender: 25. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (8.3%). Signals dated by an archive copy or an estimate: 89. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-03-22: before 22% (6 of 27), after 50% (6 of 12). Holds.

## Organisations
- 56 organisations in the signals, 55 found as buyers in the corpus (17 exact name, 3 by name inside name, 0 by key words, 35 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-30: CA CAUX SEINE AGGLO (200010700), Environmental authority opinion on a project NOR-4716, Normandie list: Création d'un canal de décharge dans le cadre d'un programme de travaux de lutte contre les inondations sur la commune de Bolbec (76); commune: Bolbec; owner type intercommunal; decision or opinion dated 2023-01-23 (NOR-4716). [source](http://www.donnees.normandie.developpement-durable.gouv.fr/pdf/AAE/A_4716.pdf)  
  **Predicted** If a public body receives an environmental authority opinion on a project, expect a works call from the same body naming the same kind of works (and the commune, when the body is not the commune itself) within 365 days. Window closes 2024-01-30.  
  **Happened** 2023-03-17, 46 days later: CA CAUX SEINE AGGLO (200010700), Travaux Bassin de rétention du val ricard à bolbec. [boamp:23-36148](https://www.boamp.fr/pages/avis/?q=idweb:"23-36148")
- **Saw** 2024-01-15: DEPARTEMENT DU CALVADOS (221401185), Environmental authority opinion on a project NOR-5140, Normandie list: Travaux de perennisation du port de la commune de Port-en-Bessin-Huppain (14); commune: Port-en-Bessin-Huppain; owner type departement; decision or opinion dated 2024-01-08 (NOR-5140). [source](http://www.donnees.normandie.developpement-durable.gouv.fr/pdf/AAE/A_5140.pdf)  
  **Predicted** If a public body receives an environmental authority opinion on a project, expect a works call from the same body naming the same kind of works (and the commune, when the body is not the commune itself) within 365 days. Window closes 2025-01-14.  
  **Happened** 2024-02-16, 32 days later: DEPARTEMENT DU CALVADOS (221401185), 2023ETP272 - Réparation et confortement des môles est et ouest et d’ouvrages associés sur le port départemental de Port-en-Bessin-Huppain. [boamp:24-19173](https://www.boamp.fr/pages/avis/?q=idweb:"24-19173")
- **Saw** 2024-08-07: DEPARTEMENT DE LA SEINE MARITIME (227605409), Environmental authority opinion on a project NOR-5429, Normandie list: Aménagement de la route départementale (RD) 925 entre Dieppe et Petit-Caux (76); commune: not stated; owner type departement; decision or opinion dated 2024-07-31 (NOR-5429). [source](http://www.donnees.normandie.developpement-durable.gouv.fr/pdf/AAE/A_5429.pdf)  
  **Predicted** If a public body receives an environmental authority opinion on a project, expect a works call from the same body naming the same kind of works (and the commune, when the body is not the commune itself) within 365 days. Window closes 2025-08-07.  
  **Happened** 2024-10-01, 55 days later: DEPARTEMENT DE LA SEINE MARITIME (227605409), Remplacement de la fosse mécanique du centre d'exploitation des routes de Bolbec. [boamp:24-111308](https://www.boamp.fr/pages/avis/?q=idweb:"24-111308")
- **Saw** 2024-08-13: COMMUNE DE CHERBOURG-EN-COTENTIN (200056844), Environmental authority opinion on a project NOR-5431, Normandie list: Aménagement d'un parking et renaturation du site Collignon sur la commune de Cherbourg-en-Cotentin (50); commune: Cherbourg-en-Cotentin; owner type commune; decision or opinion dated 2024-08-06 (NOR-5431). [source](http://www.donnees.normandie.developpement-durable.gouv.fr/pdf/AAE/A_5431.pdf)  
  **Predicted** If a public body receives an environmental authority opinion on a project, expect a works call from the same body naming the same kind of works (and the commune, when the body is not the commune itself) within 365 days. Window closes 2025-08-13.  
  **Happened** 2024-11-27, 106 days later: COMMUNE DE CHERBOURG-EN-COTENTIN (200056844), Travaux de restructuration lourde - démolitions reconstruction neuve de l'école Robert Doisneau à Cherbourg-en-Cotentin. [boamp:24-133903](https://www.boamp.fr/pages/avis/?q=idweb:"24-133903")
- **Saw** 2024-10-28: Syndicat Mixte du Point Fort (255003063), Environmental authority opinion on a project NOR-5544, Normandie list: Extension de l'installation de stockage des déchets non dangereux (ISDND) et création d'une installation de stockage de déchets inertes au lieu-dit Beauchêne sur la commune de Saint-Fromond (50); commune: Saint-Fromond; owner typ (NOR-5544). [source](http://www.donnees.normandie.developpement-durable.gouv.fr/pdf/AAE/A_5544.pdf)  
  **Predicted** If a public body receives an environmental authority opinion on a project, expect a works call from the same body naming the same kind of works (and the commune, when the body is not the commune itself) within 365 days. Window closes 2025-10-28.  
  **Happened** 2024-11-19, 22 days later: Syndicat Mixte du Point Fort (255003063), Travaux de réhabilitation du casier ZE3_C5a. [boamp:24-131075](https://www.boamp.fr/pages/avis/?q=idweb:"24-131075")

Signals with no tender (false alarms): 2022-02-03 DEPARTEMENT DES YVELINES (227806460) (IDF-6732); 2022-09-13 DEPARTEMENT DU CALVADOS (221401185) (NOR-4548); 2024-01-10 SYNDICAT INTERCOMMUNAL DE LA PERIPHERIE DE PARIS POUR LES ENERGIES ET LES RESEAUX DE COMMUNICATION (257500041) (IDF-8214).
Tenders with no signal (misses): [boamp:26-114362](https://www.boamp.fr/pages/avis/?q=idweb:"26-114362") 2026-11-25; [ted:816121-2026](https://ted.europa.eu/en/notice/-/detail/816121-2026) 2026-11-24; [ted:817378-2026](https://ted.europa.eu/en/notice/-/detail/817378-2026) 2026-11-24.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-01 to 2026-11-28; plus lab/corpus_extra/w4pi-fr-boamp-works-r2.jsonl (146890 tenders). Thresholds: lab/bench.py, top of file.

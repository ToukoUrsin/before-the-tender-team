# PARTIAL: France: département collège plans that name the school, design and works calls only

**Idea.** A département publishes its multi-year collège investment plan (plan collèges, PPI) and names each school with the job; the design or works call for that school follows.
**Rule.** If a French département's collège investment plan names a collège for major works, expect a design or works call (maîtrise d'œuvre, restructuration, réhabilitation, extension, construction, rénovation, conception-réalisation, concours, désamiantage, modulaire, réfection des toitures) naming that collège from the département or its delegated builder within 730 days of the day the plan was public.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Département collège investment plans, budget orientation reports and yearly collège press dossiers

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.20 (95% interval 0.84 to 1.72) over a baseline of 29%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 158 in the file, 131 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 47 of 131 (95% interval 28% to 44%) |
| Baseline 1: same organisations, random days away from the signal's own window | 29% (organisation level; after the signal: 35%; n=124) |
| Baseline 2: matched organisations without the signal | 0.9% (46 control organisations) |
| Same organisations, same length of time just before the signal | 35% |
| Lift over random days | 1.20 (95% interval 0.84 to 1.72) |
| Lift over matched organisations | 27.94 (95% interval 6.17 to 126.58) |
| Lead time (signal to tender) | median 132.0 days; middle half 78.0 to 293.5; 98% at least 30 days ahead (n=47) |
| Real tenders in scope | 939; caught 137 (15%); missed 802 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 150 | 29% (44) | 8.7% (82 of 939) | 1.89 |
| balanced | 730 | 131 | 36% (47) | 15% (137 of 939) | 1.20 |
| wide | 1095 | 70 | 51% (36) | 19% (179 of 939) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 131 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 28% to 44% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.20 (95% interval 0.84 to 1.72) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 27.94 (95% interval 6.17 to 126.58) over a baseline of 0.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 10 of 158 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 132.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-24: before 39% (41 of 104), after 22% (6 of 27)

## Leakage
- Signals with any linked tender: 62. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 40. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-06-24: before 39% (41 of 104), after 22% (6 of 27). Holds.

## Organisations
- 18 organisations in the signals, 18 found as buyers in the corpus (18 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-09-05: Département de la Dordogne, Rentrée 2023 article (web page) names Collège Jean Monnet, Lalinde: energy performance works (Fonds Vert 2023). [source](https://www.dordogne.fr/information-transversale/actualites/une-rentree-dans-les-colleges-placees-sous-le-signe-de-lexcellence-environnementale-22333627)  
  **Predicted** If a French département's collège investment plan names a collège for major works, expect a design or works call (maîtrise d'œuvre, restructuration, réhabilitation, extension, construction, rénovation, conception-réalisation, concours, désamiantage, modulaire, réfection des toitures) naming that collège from the département or its delegated builder within 730 days of the day the plan was public. Window closes 2025-09-04.  
  **Happened** 2023-11-22, 78 days later: conseil departemental de la dordogne, mission de maîtrise d'oeuvre pour la réfection et le pilotage de la production de chaleur dans 7 collèges et 2 Centres Médico-Sociaux de Dordogne. [ted:709269-2023](https://ted.europa.eu/en/notice/-/detail/709269-2023)
- **Saw** 2023-09-11: Département du Nord, School-year works article 2023-2024 (web page) names Collège Paul Duez, Cambrai: reconstruction (under way). [source](https://info.lenord.fr/quels-travaux-dans-les-colleges-du-nord-durant-lannee-scolaire-?archive=0)  
  **Predicted** If a French département's collège investment plan names a collège for major works, expect a design or works call (maîtrise d'œuvre, restructuration, réhabilitation, extension, construction, rénovation, conception-réalisation, concours, désamiantage, modulaire, réfection des toitures) naming that collège from the département or its delegated builder within 730 days of the day the plan was public. Window closes 2025-09-10.  
  **Happened** 2024-06-20, 283 days later: Conseil Départemental du Nord, Passation d'un marché d'assurances « dommages à l'ouvrage » pour les besoins de l'opération de construction du collège Paul Duez à Cambrai. [boamp:24-72200](https://www.boamp.fr/pages/avis/?q=idweb:24-72200)
- **Saw** 2023-11-30: Conseil départemental du Loiret, Dossier de presse rentrée 2023 (PPI 2021/2028) names Collège Jean Joudiou, Châteauneuf-sur-Loire: canteen restructuring. [source](https://www.loiret.fr/sites/loiret/files/media/documents/2023/11/Dossier%20de%20presse%20rentr%C3%A9e%202023.pdf)  
  **Predicted** If a French département's collège investment plan names a collège for major works, expect a design or works call (maîtrise d'œuvre, restructuration, réhabilitation, extension, construction, rénovation, conception-réalisation, concours, désamiantage, modulaire, réfection des toitures) naming that collège from the département or its delegated builder within 730 days of the day the plan was public. Window closes 2025-11-29.  
  **Happened** 2024-04-10, 132 days later: Conseil départemental du Loiret, Marché de travaux pour la restructuration et l'extension de la demi-pension du collège Jean Joudiou à Châteauneuf sur Loire. [boamp:24-42209](https://www.boamp.fr/pages/avis/?q=idweb:24-42209)
- **Saw** 2023-12-08: Département des Côtes d'Armor, PPIC 2023-2028 projects article (web page) names Collège Roger Vercel, Dinan: restructuring and extension (under way). [source](https://cotesdarmor.fr/actualites/colleges-departementaux-de-grands-projets-se-precisent)  
  **Predicted** If a French département's collège investment plan names a collège for major works, expect a design or works call (maîtrise d'œuvre, restructuration, réhabilitation, extension, construction, rénovation, conception-réalisation, concours, désamiantage, modulaire, réfection des toitures) naming that collège from the département or its delegated builder within 730 days of the day the plan was public. Window closes 2025-12-07.  
  **Happened** 2024-02-14, 68 days later: Département des Côtes d'Armor, Assurances construction pour le collège Roger Vercel de Dinan. [boamp:24-18515](https://www.boamp.fr/pages/avis/?q=idweb:24-18515)
- **Saw** 2023-12-08: Département des Côtes d'Armor, PPIC 2023-2028 projects article (web page) names Collège La Gautrais, Plouasne: reconstruction on site (architect chosen). [source](https://cotesdarmor.fr/actualites/colleges-departementaux-de-grands-projets-se-precisent)  
  **Predicted** If a French département's collège investment plan names a collège for major works, expect a design or works call (maîtrise d'œuvre, restructuration, réhabilitation, extension, construction, rénovation, conception-réalisation, concours, désamiantage, modulaire, réfection des toitures) naming that collège from the département or its delegated builder within 730 days of the day the plan was public. Window closes 2025-12-07.  
  **Happened** 2025-05-23, 532 days later: Département des Côtes d'Armor, Travaux de désamiantage - réemploi- déconstruction au collège "La Gautrais" à Plouasne - LOT 1 anticipé. [boamp:25-58292](https://www.boamp.fr/pages/avis/?q=idweb:25-58292)

Signals with no tender (false alarms): 2023-09-05 Département du Finistère; 2024-07-24 Département des Alpes-Maritimes; 2023-09-05 Département des Hautes-Pyrénées.
Tenders with no signal (misses): [ted:827232-2026](https://ted.europa.eu/en/notice/-/detail/827232-2026) 2026-11-27; [ted:827299-2026](https://ted.europa.eu/en/notice/-/detail/827299-2026) 2026-11-27; [boamp:26-114670](https://www.boamp.fr/pages/avis/?q=idweb:26-114670) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-28; plus lab/corpus_extra/w4-budget-lines-fr-boamp-college.jsonl (2497 tenders). Thresholds: lab/bench.py, top of file.

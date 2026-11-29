# DEAD: France: design contest for a named building, then the works call

**Idea.** Same rule, one country.
**Rule.** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design contest notices; architectural service notices, CPV 712)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.64, interval 0.46 to 0.90, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1544 in the file, 1149 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.8%: 67 of 1149 (95% interval 4.6% to 7.3%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.6% (organisation level; after the signal: 5.5%; n=958) |
| Baseline 2: matched organisations without the signal | 0.2% (533 control organisations) |
| Same organisations, same length of time just before the signal | 5.5% |
| Lift over random days | 0.64 (95% interval 0.46 to 0.90) |
| Lift over matched organisations | 20.45 (95% interval 6.80 to 61.57) |
| Lead time (signal to tender) | median 591.0 days; middle half 454.0 to 678.5; 97% at least 30 days ahead (n=67) |
| Real tenders in scope | 14054; caught 140 (1.0%); missed 13914 |
| Of those in Viran's dataset | 43 in scope, 0 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1403 | 1.3% (18) | 0.2% (31 of 14054) | 0.20 |
| balanced | 730 | 1149 | 5.8% (67) | 1.0% (140 of 14054) | 0.64 |
| wide | 1095 | 863 | 14% (120) | 2.2% (310 of 14054) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1149 scoreable signals (need 30)
- FAIL **hit rate**: 5.8%, 95% interval 4.6% to 7.3% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.64 (95% interval 0.46 to 0.90) over a baseline of 8.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 20.45 (95% interval 6.80 to 61.57) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 591.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-15: before 4.3% (35 of 805), after 9.3% (32 of 344)

## Leakage
- Signals with any linked tender: 269. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1544.

## Out of time
- cut 2023-09-15: before 4.3% (35 of 805), after 9.3% (32 of 344). Holds.

## Organisations
- 1194 organisations in the signals, 1194 found as buyers in the corpus (1194 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-22: Alpes Isère Habitat, Pont De Claix Zac des Minotiers Construction d'une trentaine de logements sociaux et d'un pôle de service public. [source](https://ted.europa.eu/en/notice/-/detail/150176-2022)  
  **Predicted** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2024-03-21.  
  **Happened** 2024-02-29, 709 days later: Alpes Isère Habitat, PONT DE CLAIX ZAC des Minotiers Construction de 30 logements locatifs sociaux et d'un pôle de services publics
Clause social - Insertion professionnelle des publics prioritaires. [ted:126347-2024](https://ted.europa.eu/en/notice/-/detail/126347-2024)
- **Saw** 2022-10-28: commune de Douchy-Les-Mines, concours restreint de maitrise D'Oeuvre sur esquisse pour la reconstruction de L'Ecole maternelle mousseron, D'Un restaurant scolaire et restructuration des abords des ecoles mousseron. [source](https://ted.europa.eu/en/notice/-/detail/598192-2022)  
  **Predicted** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2024-10-27.  
  **Happened** 2024-06-10, 591 days later: Commune de Douchy-les-Mines, RECONSTRUCTION DE L'ECOLE MATERNELLE MOUSSERON, D'UN RESTAURANT SCOLAIRE ET RESTRUCTURATION DES ABORDS DES ECOLES MOUSSERON. [ted:339820-2024](https://ted.europa.eu/en/notice/-/detail/339820-2024)
- **Saw** 2023-06-09: ACM HABITAT - OPH Montpellier Méditerranée Métropole, Concours Europeen De Marche De Maitrise D'Oeuvre Pour La Construction D'Environ 37 Logements En Brs - Residence De La Pompignane A Montpellier - Lot Acm Nord - Lot Independant. [source](https://ted.europa.eu/en/notice/-/detail/342139-2023)  
  **Predicted** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2025-06-08.  
  **Happened** 2024-03-11, 276 days later: ACM HABITAT - OPH Montpellier Méditerranée Métropole, CONSTRUCTION D'UNE RESIDENCE SENIORS ET D'UNE CRECHE - ZAC POMPIGNANE - MONTPELLIER. [ted:146463-2024](https://ted.europa.eu/en/notice/-/detail/146463-2024)
- **Saw** 2023-08-02: ville de Koungou, concours restreint de maitrise D'OEUvre  pour la construction de la mairie annexe et de la maison des projets de majicavo koropa. [source](https://ted.europa.eu/en/notice/-/detail/470649-2023)  
  **Predicted** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2025-08-01.  
  **Happened** 2024-10-22, 447 days later: Ville de Koungou (976), Travaux de création d’une couverture, d’un espace scène, plateau sportif, vestiaires et parking à Majicavo Koropa sur la commune de Koungou à Mayotte. [ted:639494-2024](https://ted.europa.eu/en/notice/-/detail/639494-2024)
- **Saw** 2024-03-13: DEPARTEMENT DE SAONE ET LOIRE, Le présent concours a pour objet la sélection d'un projet de maîtrise d'œuvre dans le cadre de la construction du nouveau collège « Roger Vailland » à SANVIGNES LES MINES - 71410.. [source](https://ted.europa.eu/en/notice/-/detail/151133-2024)  
  **Predicted** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2026-03-13.  
  **Happened** 2026-01-16, 674 days later: Département de Saône-et-Loire, Construction du nouveau collège « Roger Vailland » à Sanvignes-les-Mines. [ted:33230-2026](https://ted.europa.eu/en/notice/-/detail/33230-2026)

Signals with no tender (false alarms): 2021-01-05 CHU de Nantes; 2022-05-03 conseil départemental du Cher; 2023-07-05 cte de communes perigord limousin.
Tenders with no signal (misses): [ted:825558-2026](https://ted.europa.eu/en/notice/-/detail/825558-2026) 2026-11-27; [ted:826061-2026](https://ted.europa.eu/en/notice/-/detail/826061-2026) 2026-11-27; [ted:826494-2026](https://ted.europa.eu/en/notice/-/detail/826494-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

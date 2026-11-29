# DEAD: France: architect call for a named building, then the works call

**Idea.** Same rule, one country.
**Rule.** If a buyer in France publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design contest notices; architectural service notices, CPV 712)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.93, interval 0.77 to 1.12, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 3860 in the file, 2611 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.4%: 219 of 2611 (95% interval 7.4% to 9.5%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.2% (organisation level; after the signal: 8.5%; n=2239) |
| Baseline 2: matched organisations without the signal | 0.3% (479 control organisations) |
| Same organisations, same length of time just before the signal | 6.3% |
| Lift over random days | 0.93 (95% interval 0.77 to 1.12) |
| Lift over matched organisations | 29.27 (95% interval 14.16 to 60.48) |
| Lead time (signal to tender) | median 511.0 days; middle half 340.5 to 631.0; 97% at least 30 days ahead (n=219) |
| Real tenders in scope | 23528; caught 489 (2.1%); missed 23039 |
| Of those in Viran's dataset | 50 in scope, 0 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 3266 | 3.2% (106) | 0.7% (169 of 23528) | 0.53 |
| balanced | 730 | 2611 | 8.4% (219) | 2.1% (489 of 23528) | 0.93 |
| wide | 1095 | 1858 | 13% (238) | 3.4% (802 of 23528) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2611 scoreable signals (need 30)
- FAIL **hit rate**: 8.4%, 95% interval 7.4% to 9.5% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.93 (95% interval 0.77 to 1.12) over a baseline of 9.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 29.27 (95% interval 14.16 to 60.48) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 511.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-11-17: before 5.7% (105 of 1834), after 15% (114 of 777)

## Leakage
- Signals with any linked tender: 702. Tender on or before the signal (and none after): 0. Same procedure as the signal: 2. Share not ahead: 0.3%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3858.

## Out of time
- cut 2023-11-17: before 5.7% (105 of 1834), after 15% (114 of 777). Holds.

## Organisations
- 1844 organisations in the signals, 1844 found as buyers in the corpus (1844 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-05-10: collectivite de corse, prestations de maîtrise d'oeuvre couvrant les travaux réalisés en zones amiantifères dans le cadre de la maintenance routière de la Haute Corse. [source](https://ted.europa.eu/en/notice/-/detail/277105-2023)  
  **Predicted** If a buyer in France publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2025-05-09.  
  **Happened** 2025-01-30, 631 days later: Collectivité de Corse, Travaux de génie civil pour la maintenance du patrimoine routier (hors enrobés) de la Collectivité de Corse dans les zones amiantifères. [ted:66374-2025](https://ted.europa.eu/en/notice/-/detail/66374-2025)
- **Saw** 2023-05-19: Lyon Métropole Habitat, Neuville-sur-Saône - Gendarmerie le Gorgeat - Marché de maîtrise d'oeuvre pour la réhabilitation énergétique de 26 logements locatifs (phase 2). [source](https://ted.europa.eu/en/notice/-/detail/300265-2023)  
  **Predicted** If a buyer in France publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2025-05-18.  
  **Happened** 2025-04-18, 700 days later: Lyon Métropole Habitat, Neuville sur Saône - Gendarmerie du Gorgeat - Réhabilitation de 26 logements. [ted:255081-2025](https://ted.europa.eu/en/notice/-/detail/255081-2025)
- **Saw** 2023-06-27: region occitanie, mission de maîtrise d'oeuvre dans le cadre de la poursuite des travaux au lycée Jacques Prévert à St-Christol-Les-Alès. [source](https://ted.europa.eu/en/notice/-/detail/383641-2023)  
  **Predicted** If a buyer in France publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2025-06-26.  
  **Happened** 2024-05-30, 338 days later: Région Occitanie, Poursuite des travaux d'amélioration du confort été des salles de cours, extérieur et travaux divers au lycée Jacques Prévert-St-Christol-les-Alès (30). [ted:318483-2024](https://ted.europa.eu/en/notice/-/detail/318483-2024)
- **Saw** 2024-05-28: Crous de Strasbourg, Rédaction d'un programme pour la construction d'une résidence universitaire située Place d'Islande à Strasbourg et assistance dans le choix du lauréat dans le cadre d'une procédure de dialogue compéti. [source](https://ted.europa.eu/en/notice/-/detail/314136-2024)  
  **Predicted** If a buyer in France publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2026-05-28.  
  **Happened** 2024-11-15, 171 days later: Centre Régional des Oeuvres Universitaires et Scolaires (CROUS) de Strasbourg, Le présent marché global de performance (MGP) porte sur la conception, la construction, l'exploitation et la maintenance d'une résidence universitaire située Place d'Islande à Strasbourg (dialogue compétitif).. [ted:697992-2024](https://ted.europa.eu/en/notice/-/detail/697992-2024)
- **Saw** 2024-10-01: SEM EUROMETROPOLE METZ HABITAT, Marché de MOE portant sur la réhabilitation de 201 logements collectifs et démolition partielle  de 55 logements et garages - rues Paul Dassenoy et rue des Prémontrés METZ. [source](https://ted.europa.eu/en/notice/-/detail/590520-2024)  
  **Predicted** If a buyer in France publishes a call for architectural design services naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2026-10-01.  
  **Happened** 2026-02-24, 511 days later: SEM EUROMETROPOLE METZ HABITAT, Réhabilitation de 201 logements collectifs situés Rue Dassenoy et Rue Des Prémontrés et démolitions partielles de 55 logts et 14 garages. [ted:129201-2026](https://ted.europa.eu/en/notice/-/detail/129201-2026)

Signals with no tender (false alarms): 2021-01-04 Commune de Saint-Omer; 2022-05-20 Domofrance; 2023-09-08 sim Mayotte.
Tenders with no signal (misses): [ted:825558-2026](https://ted.europa.eu/en/notice/-/detail/825558-2026) 2026-11-27; [ted:825850-2026](https://ted.europa.eu/en/notice/-/detail/825850-2026) 2026-11-27; [ted:825910-2026](https://ted.europa.eu/en/notice/-/detail/825910-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

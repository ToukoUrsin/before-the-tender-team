# PROVEN: France: design contest for a school, hospital, care home, sports hall, library or housing block, then the works call 18 to 36 months later

**Idea.** Same rule, kept to contests whose title states the kind of building.
**Rule.** If a buyer in France publishes a design contest naming a school, hospital, care home, sports hall, pool, library, housing block or other stated kind of building, expect a works call from the same buyer naming the same building between 545 and 1095 days later.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design contest notices; architectural service notices, CPV 712)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1063 in the file, 579 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 84 of 579 (95% interval 12% to 18%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.7% (organisation level; after the signal: 14%; n=486) |
| Baseline 2: matched organisations without the signal | 0.2% (545 control organisations) |
| Same organisations, same length of time just before the signal | 7.1% |
| Lift over random days | 1.80 (95% interval 1.24 to 2.62) |
| Lift over matched organisations | 44.47 (95% interval 10.61 to 186.44) |
| Lead time (signal to tender) | median 836.0 days; middle half 708.5 to 939.5; 100% at least 30 days ahead (n=84) |
| Real tenders in scope | 10869; caught 186 (1.7%); missed 10683 |
| Of those in Viran's dataset | 40 in scope, 0 caught |

## What to tune: which months after the contest we watch
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [730, 1095] | 579 | 12% (68) | 1.2% (130 of 10869) | 1.82 |
| balanced | 1095 | 579 | 15% (84) | 1.7% (186 of 10869) | 1.80 |
| wide | [365, 1095] | 579 | 15% (87) | 2.0% (216 of 10869) | 1.51 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 579 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 12% to 18% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.80 (95% interval 1.24 to 2.62) over a baseline of 7.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 44.47 (95% interval 10.61 to 186.44) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 836.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-01-17: before 14% (56 of 405), after 16% (28 of 174)

## Leakage
- Signals with any linked tender: 161. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1063.

## Out of time
- cut 2023-01-17: before 14% (56 of 405), after 16% (28 of 174). Holds.

## Organisations
- 834 organisations in the signals, 834 found as buyers in the corpus (834 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-09-24: territoire 34, concours restreint de maîtrise d'oeuvre pour la construction d'un collège à Maraussan (34). [source](https://ted.europa.eu/en/notice/-/detail/484360-2021)  
  **Predicted** If a buyer in France publishes a design contest naming a school, hospital, care home, sports hall, pool, library, housing block or other stated kind of building, expect a works call from the same buyer naming the same building between 545 and 1095 days later. Window closes 2024-09-23.  
  **Happened** 2024-07-11, 1021 days later: TERRITOIRE 34, Travaux pour la construction d'un collège à MARAUSSAN (34)- LOT 03. [ted:414117-2024](https://ted.europa.eu/en/notice/-/detail/414117-2024)
- **Saw** 2022-02-23: ville de Téteghem-Coudekerque-Village, concours restreint de maîtrise d'oeuvre pour la construction d'un groupe scolaire et d'une salle multisport - quartier Degroote. [source](https://ted.europa.eu/en/notice/-/detail/99085-2022)  
  **Predicted** If a buyer in France publishes a design contest naming a school, hospital, care home, sports hall, pool, library, housing block or other stated kind of building, expect a works call from the same buyer naming the same building between 545 and 1095 days later. Window closes 2025-02-22.  
  **Happened** 2024-06-03, 831 days later: Ville de Téteghem-Coudekerque-Village, Construction d'un groupe scolaire et d'une salle multisport- Quartier Degroote. [ted:325514-2024](https://ted.europa.eu/en/notice/-/detail/325514-2024)
- **Saw** 2022-08-22: ACM HABITAT - OPH Montpellier Méditerranée Métropole, Concours Europeen De Maitrise D'Oeuvre Pour La Rehabilitation De 187 Logements Collectifs Sociaux - Residence Uranus - Montpellier. [source](https://ted.europa.eu/en/notice/-/detail/457286-2022)  
  **Predicted** If a buyer in France publishes a design contest naming a school, hospital, care home, sports hall, pool, library, housing block or other stated kind of building, expect a works call from the same buyer naming the same building between 545 and 1095 days later. Window closes 2025-08-21.  
  **Happened** 2024-07-29, 707 days later: ACM HABITAT - OPH Montpellier Méditerranée Métropole, TRAVAUX DE REHABILITATION DE 187 LOGEMENTS - RESIDENCE URANUS PHASE II - MONTPELLIER - TCE. [ted:453441-2024](https://ted.europa.eu/en/notice/-/detail/453441-2024)
- **Saw** 2022-11-28: oph rives de seine habitat, concours restreint de maîtrise d'oeuvre pour la construction d'un immeuble R+5 + attique de 8 logements locatifs collectifs au 67 rue Louise Michel à Levallois. [source](https://ted.europa.eu/en/notice/-/detail/659698-2022)  
  **Predicted** If a buyer in France publishes a design contest naming a school, hospital, care home, sports hall, pool, library, housing block or other stated kind of building, expect a works call from the same buyer naming the same building between 545 and 1095 days later. Window closes 2025-11-27.  
  **Happened** 2024-08-12, 623 days later: OPH Rives de Seine Habitat, Construction d'un immeuble d'habitation collectif en R+7 avec un attique situé au 116/118, rue Anatole France 92300 levallois. [ted:484206-2024](https://ted.europa.eu/en/notice/-/detail/484206-2024)
- **Saw** 2023-07-12: departement de l isere, mission de maîtrise d'oeuvre pour la restructuration du collège Pierre Dubois à Seyssinet - pariset (38170). [source](https://ted.europa.eu/en/notice/-/detail/419447-2023)  
  **Predicted** If a buyer in France publishes a design contest naming a school, hospital, care home, sports hall, pool, library, housing block or other stated kind of building, expect a works call from the same buyer naming the same building between 545 and 1095 days later. Window closes 2026-07-11.  
  **Happened** 2026-02-05, 939 days later: Département de l'Isère, Marché de reconstruction du collège Pierre Dubois à Seyssinet Pariset. [ted:85312-2026](https://ted.europa.eu/en/notice/-/detail/85312-2026)

Signals with no tender (false alarms): 2021-01-05 CHU de Nantes; 2022-01-11 commune de Cenon; 2022-12-16 département des Pyrénées-Atlantiques.
Tenders with no signal (misses): [ted:825558-2026](https://ted.europa.eu/en/notice/-/detail/825558-2026) 2026-11-27; [ted:826061-2026](https://ted.europa.eu/en/notice/-/detail/826061-2026) 2026-11-27; [ted:827333-2026](https://ted.europa.eu/en/notice/-/detail/827333-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PARTIAL: France: design contest for a named building, then the works call 12 to 36 months later

**Idea.** Same rule, window from month 12 to month 36.
**Rule.** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 365 and 1095 days later.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design contest notices; architectural service notices, CPV 712)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.80 (95% interval 1.15 to 2.83) over a baseline of 6.3%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 1544 in the file, 863 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 14%: 119 of 863 (95% interval 12% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.3% (organisation level; after the signal: 12%; n=416) |
| Baseline 2: matched organisations without the signal | 0.2% (533 control organisations) |
| Same organisations, same length of time just before the signal | 7.1% |
| Lift over random days | 1.80 (95% interval 1.15 to 2.83) |
| Lift over matched organisations | 47.80 (95% interval 13.71 to 166.66) |
| Lead time (signal to tender) | median 860.0 days; middle half 708.0 to 962.0; 100% at least 30 days ahead (n=119) |
| Real tenders in scope | 14054; caught 285 (2.0%); missed 13769 |
| Of those in Viran's dataset | 43 in scope, 0 caught |

## What to tune: which months after the contest we watch
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [545, 1095] | 863 | 13% (115) | 1.8% (250 of 14054) | 1.81 |
| balanced | 1095 | 863 | 14% (119) | 2.0% (285 of 14054) | 1.80 |
| wide | 1275 | 719 | 15% (110) | 2.3% (325 of 14054) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 863 scoreable signals (need 30)
- PASS **hit rate**: 14%, 95% interval 12% to 16% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.80 (95% interval 1.15 to 2.83) over a baseline of 6.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 47.80 (95% interval 13.71 to 166.66) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 860.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-01-23: before 13% (78 of 604), after 16% (41 of 259)

## Leakage
- Signals with any linked tender: 227. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1544.

## Out of time
- cut 2023-01-23: before 13% (78 of 604), after 16% (41 of 259). Holds.

## Organisations
- 1194 organisations in the signals, 1194 found as buyers in the corpus (1194 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-03-22: metropole rouen normandie, concours restreint de maîtrise d'oeuvre et missions complémentaires pour la réhabilitation du pôle muséal carré Beauvoisine à Rouen. [source](https://ted.europa.eu/en/notice/-/detail/150181-2022)  
  **Predicted** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 365 and 1095 days later. Window closes 2025-03-21.  
  **Happened** 2024-07-29, 860 days later: Metropole Rouen Normandie, Travaux d'aménagement de la rue Beauvoisine, de la rue Cheruel et de la rue Beffroy à Rouen dans le cadre du projet Coeur de Métropole. [ted:453448-2024](https://ted.europa.eu/en/notice/-/detail/453448-2024)
- **Saw** 2022-08-22: ACM HABITAT - OPH Montpellier Méditerranée Métropole, Concours Europeen De Maitrise D'Oeuvre Pour La Rehabilitation De 187 Logements Collectifs Sociaux - Residence Uranus - Montpellier. [source](https://ted.europa.eu/en/notice/-/detail/457286-2022)  
  **Predicted** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 365 and 1095 days later. Window closes 2025-08-21.  
  **Happened** 2024-07-29, 707 days later: ACM HABITAT - OPH Montpellier Méditerranée Métropole, TRAVAUX DE REHABILITATION DE 187 LOGEMENTS - RESIDENCE URANUS PHASE II - MONTPELLIER - TCE. [ted:453441-2024](https://ted.europa.eu/en/notice/-/detail/453441-2024)
- **Saw** 2023-01-11: soleam, concours de Maîtrise d'oeuvre - construction d'une École Élémentaire de 16 classes à Roquefort-La-Bédoule (13). [source](https://ted.europa.eu/en/notice/-/detail/19255-2023)  
  **Predicted** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 365 and 1095 days later. Window closes 2026-01-10.  
  **Happened** 2024-07-04, 540 days later: SOLEAM, Opération n°333 : Travaux de déconstruction du bâtiment dit du CCFF - 13830 Roquefort-la-Bédoule. [ted:399308-2024](https://ted.europa.eu/en/notice/-/detail/399308-2024)
- **Saw** 2023-01-24: cctoval, concours de Maîtrise d'oeuvre pour la construction de l'alsh de Langeais. [source](https://ted.europa.eu/en/notice/-/detail/46921-2023)  
  **Predicted** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 365 and 1095 days later. Window closes 2026-01-23.  
  **Happened** 2025-11-24, 1035 days later: CCTOVAL, Travaux de construction de la nouvelle station d'épuration de Langeais (37130) d'une capacité de 6 000 EH. [ted:779390-2025](https://ted.europa.eu/en/notice/-/detail/779390-2025)
- **Saw** 2023-06-09: ACM HABITAT - OPH Montpellier Méditerranée Métropole, Concours Europeen De Marche De Maitrise D'Oeuvre Pour La Construction D'Environ 37 Logements En Brs - Residence De La Pompignane A Montpellier - Lot Acm Nord - Lot Independant. [source](https://ted.europa.eu/en/notice/-/detail/342139-2023)  
  **Predicted** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 365 and 1095 days later. Window closes 2026-06-08.  
  **Happened** 2026-01-23, 959 days later: ACM HABITAT - OPH Montpellier Méditerranée Métropole, Construction d'une résidence Séniors de 58 logements et d'une Crèche de 48 berceaux - ZAC Pompignane
RELANCE LOT N°8. [ted:51486-2026](https://ted.europa.eu/en/notice/-/detail/51486-2026)

Signals with no tender (false alarms): 2021-01-05 CHU de Nantes; 2022-01-19 ville de strasbourg; 2022-12-20 commune de ploudaniel.
Tenders with no signal (misses): [ted:825558-2026](https://ted.europa.eu/en/notice/-/detail/825558-2026) 2026-11-27; [ted:826061-2026](https://ted.europa.eu/en/notice/-/detail/826061-2026) 2026-11-27; [ted:826494-2026](https://ted.europa.eu/en/notice/-/detail/826494-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

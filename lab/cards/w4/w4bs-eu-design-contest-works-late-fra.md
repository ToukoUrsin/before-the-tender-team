# PARTIAL: France: design contest for a named building, then the works call one to four years later

**Idea.** Same rule, France only.
**Rule.** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 365 and 1460 days later.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design contest notices; architectural service notices, CPV 712)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 1544 in the file, 553 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 17%: 93 of 553 (95% interval 14% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 0.2% (533 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 55.00 (95% interval 12.12 to 249.54) |
| Lead time (signal to tender) | median 941.0 days; middle half 797.0 to 1098.0; 100% at least 30 days ahead (n=93) |
| Real tenders in scope | 14054; caught 354 (2.5%); missed 13700 |
| Of those in Viran's dataset | 43 in scope, 0 caught |

## What to tune: which years after the contest we watch
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [730, 1095] | 863 | 11% (97) | 1.3% (182 of 14054) | 1.99 |
| balanced | 1460 | 553 | 17% (93) | 2.5% (354 of 14054) | n/a |
| wide | [0, 1460] | 553 | 17% (93) | 2.7% (379 of 14054) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 553 scoreable signals (need 30)
- PASS **hit rate**: 17%, 95% interval 14% to 20% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **beats matched organisations without the signal**: lift 55.00 (95% interval 12.12 to 249.54) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 941.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-05-16: before 16% (62 of 389), after 19% (31 of 164)

## Leakage
- Signals with any linked tender: 264. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1544.

## Out of time
- cut 2022-05-16: before 16% (62 of 389), after 19% (31 of 164). Holds.

## Organisations
- 1194 organisations in the signals, 1194 found as buyers in the corpus (1194 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-11-15: centre Hospitalier Moulins-Yzeure, projet resurgence : Concours restreint sur APS en vue d'un marché public de maîtrise d'oeuvre pour l'extension et la restructuration du Centre Hospitalier de Moulins-Yzeure. [source](https://ted.europa.eu/en/notice/-/detail/583419-2021)  
  **Predicted** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 365 and 1460 days later. Window closes 2025-11-14.  
  **Happened** 2024-06-13, 941 days later: Centre Hospitalier Moulins-Yzeure, PROJET RESURGENCE - LOT 1. [ted:350180-2024](https://ted.europa.eu/en/notice/-/detail/350180-2024)
- **Saw** 2022-03-04: ville du Havre, construction du nouveau gymnase Edouard Vaillant, déconstruction du gymnase actuel et reconstitution d'un demi- terrain de football synthétique sur le site du stade Ladoumègue au havre. [source](https://ted.europa.eu/en/notice/-/detail/117244-2022)  
  **Predicted** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 365 and 1460 days later. Window closes 2026-03-03.  
  **Happened** 2025-09-25, 1301 days later: Ville du Havre, Lots n°1 et 16 - Déconstruction de l'ancien gymnase Edouard Vaillant et aménagement d'un demi terrain de football synthétique et des espaces extérieurs sur le site du stade Ladoumègue au Havre. [ted:626937-2025](https://ted.europa.eu/en/notice/-/detail/626937-2025)
- **Saw** 2022-03-21: communaute de communes des coevrons, marché de maîtrise d'oeuvre pour la construction d'une maison commune à Evron (53). [source](https://ted.europa.eu/en/notice/-/detail/147530-2022)  
  **Predicted** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 365 and 1460 days later. Window closes 2026-03-20.  
  **Happened** 2024-02-20, 701 days later: Communauté de communes des Coëvrons (53), Opération de fouille archéologique préventive - Zone d'activités à EVRON sur la commune déléguée de CHATRES-LA-FORET (53). [ted:103915-2024](https://ted.europa.eu/en/notice/-/detail/103915-2024)
- **Saw** 2022-08-02: ville de Mamoudzou (976), concours restreint de maitrise D'Oeuvre pour la construction du groupe scolaire T32 de passamainty stade. [source](https://ted.europa.eu/en/notice/-/detail/421689-2022)  
  **Predicted** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 365 and 1460 days later. Window closes 2026-08-01.  
  **Happened** 2025-08-04, 1098 days later: Ville de Mamoudzou (976), Travaux préliminaires relatifs à la construction d’un groupe scolaire de Passamainty – T32. [ted:508324-2025](https://ted.europa.eu/en/notice/-/detail/508324-2025)
- **Saw** 2022-10-14: ville de Lorient, concours restreint d'architecture et d'ingénierie en vue de l'attribution du marché de maîtrise d'oeuvre pour la modernisation du stade Yves Allainmat et du parc sportif urbain du Moustoir. [source](https://ted.europa.eu/en/notice/-/detail/566242-2022)  
  **Predicted** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 365 and 1460 days later. Window closes 2026-10-13.  
  **Happened** 2024-12-19, 797 days later: Ville de Lorient, Travaux de modernisation du parc sportif urbain du Moustoir (Phase 0 de l'opération) à Lorient.. [ted:778460-2024](https://ted.europa.eu/en/notice/-/detail/778460-2024)

Signals with no tender (false alarms): 2021-01-05 CHU de Nantes; 2021-08-27 département de Meurthe-Et-Moselle; 2022-04-29 ville de Mamoudzou (976).
Tenders with no signal (misses): [ted:825558-2026](https://ted.europa.eu/en/notice/-/detail/825558-2026) 2026-11-27; [ted:826061-2026](https://ted.europa.eu/en/notice/-/detail/826061-2026) 2026-11-27; [ted:826494-2026](https://ted.europa.eu/en/notice/-/detail/826494-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

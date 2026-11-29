# PROVEN: France: design contest for a named building, then the works call 18 to 36 months later

**Idea.** In France the design contest (concours de maitrise d oeuvre) names the building; design and permit take about two years; the works call follows in months 18 to 36.
**Rule.** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 545 and 1095 days later.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design contest notices; architectural service notices, CPV 712)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1544 in the file, 863 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 13%: 115 of 863 (95% interval 11% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.8% (organisation level; after the signal: 13%; n=727) |
| Baseline 2: matched organisations without the signal | 0.2% (533 control organisations) |
| Same organisations, same length of time just before the signal | 7.5% |
| Lift over random days | 1.69 (95% interval 1.24 to 2.31) |
| Lift over matched organisations | 46.20 (95% interval 13.24 to 161.16) |
| Lead time (signal to tender) | median 861.0 days; middle half 720.5 to 965.5; 100% at least 30 days ahead (n=115) |
| Real tenders in scope | 14054; caught 250 (1.8%); missed 13804 |
| Of those in Viran's dataset | 43 in scope, 0 caught |

## What to tune: which months after the contest we watch
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [730, 1095] | 863 | 11% (97) | 1.3% (182 of 14054) | 2.02 |
| balanced | 1095 | 863 | 13% (115) | 1.8% (250 of 14054) | 1.69 |
| wide | [365, 1095] | 863 | 14% (119) | 2.0% (285 of 14054) | 1.74 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 863 scoreable signals (need 30)
- PASS **hit rate**: 13%, 95% interval 11% to 16% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.69 (95% interval 1.24 to 2.31) over a baseline of 7.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 46.20 (95% interval 13.24 to 161.16) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 861.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-01-23: before 12% (74 of 604), after 16% (41 of 259)

## Leakage
- Signals with any linked tender: 214. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1544.

## Out of time
- cut 2023-01-23: before 12% (74 of 604), after 16% (41 of 259). Holds.

## Organisations
- 1194 organisations in the signals, 1194 found as buyers in the corpus (1194 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-08: ville de Koungou, concours restreint de maitrise D'OEUvre  pour la construction D'Un groupe scolaire T15 a kangani. [source](https://ted.europa.eu/en/notice/-/detail/186766-2022)  
  **Predicted** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 545 and 1095 days later. Window closes 2025-04-07.  
  **Happened** 2024-11-28, 965 days later: Ville de Koungou (976), Petits travaux de réfection de la voirie communale. [ted:728014-2024](https://ted.europa.eu/en/notice/-/detail/728014-2024)
- **Saw** 2022-04-27: ehpad les baraquins, marché de maitrise d'oeuvre - restructuration de l'ehpad "Les Baraquins" à Villeloin Coulangé (37). [source](https://ted.europa.eu/en/notice/-/detail/222012-2022)  
  **Predicted** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 545 and 1095 days later. Window closes 2025-04-26.  
  **Happened** 2024-04-15, 719 days later: EHPAD LES BARAQUINS, Marché de Travaux - Restructuration de l'EHPAD &amp;quot;Les Baraquins&amp;quot; à Villeloin-Coulangé (37). [ted:219908-2024](https://ted.europa.eu/en/notice/-/detail/219908-2024)
- **Saw** 2022-06-22: commune de Louvroil, concours restreint de Maîtrise d'oeuvre sur niveau esquisse pour la démolition et la construction  d'un groupe scolaire - quartier " Les Longs Près " à Louvroil - relance. [source](https://ted.europa.eu/en/notice/-/detail/336244-2022)  
  **Predicted** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 545 and 1095 days later. Window closes 2025-06-21.  
  **Happened** 2024-10-30, 861 days later: Commune de Louvroil, Démolition et construction d'un groupe scolaire - Quartier "Les Longs Prés" à Louvroil. [ted:660576-2024](https://ted.europa.eu/en/notice/-/detail/660576-2024)
- **Saw** 2022-07-06: ACM HABITAT - OPH Montpellier Méditerranée Métropole, Concours Europeen De Maitrise D'Oeuvre Pour L'Operation De 48 Logements Environ Zac Roques Fraisse. [source](https://ted.europa.eu/en/notice/-/detail/365673-2022)  
  **Predicted** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 545 and 1095 days later. Window closes 2025-07-05.  
  **Happened** 2024-04-04, 638 days later: ACM HABITAT - OPH Montpellier Méditerranée Métropole, TRAVAUX POUR LA CONSTRUCTION DE 50 LOGEMENTS COLLECTIFS-ZAC ROQUE FRAISSE lot 22-SAINT-JEAN-DE-VEDAS. [ted:197532-2024](https://ted.europa.eu/en/notice/-/detail/197532-2024)
- **Saw** 2023-01-24: cctoval, concours de Maîtrise d'oeuvre pour la construction de l'alsh de Langeais. [source](https://ted.europa.eu/en/notice/-/detail/46921-2023)  
  **Predicted** If a buyer in France publishes a design contest naming a building, expect a works call from the same buyer naming the same building between 545 and 1095 days later. Window closes 2026-01-23.  
  **Happened** 2025-11-24, 1035 days later: CCTOVAL, Travaux de construction de la nouvelle station d'épuration de Langeais (37130) d'une capacité de 6 000 EH. [ted:779390-2025](https://ted.europa.eu/en/notice/-/detail/779390-2025)

Signals with no tender (false alarms): 2021-01-05 CHU de Nantes; 2022-01-21 LOGEO SEINE; 2022-12-19 brest metropole amenagement soc pub lo.
Tenders with no signal (misses): [ted:825558-2026](https://ted.europa.eu/en/notice/-/detail/825558-2026) 2026-11-27; [ted:826061-2026](https://ted.europa.eu/en/notice/-/detail/826061-2026) 2026-11-27; [ted:826494-2026](https://ted.europa.eu/en/notice/-/detail/826494-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

# PARTIAL: France: public hospitals merge -> medical supply calls of the merged hospital

**Idea.** When French public hospitals merge, one legal body buys for all sites from the start date. The merged body should put the joint medical supplies out to tender under its own name.
**Rule.** If French public hospitals merge, expect a call for tenders from the merged hospital for medical supplies (CPV 33) within 730 days of the signal date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** SIRENE register of legal units (INSEE): public hospitals (legal category 7364) closed since 2020 and the body that took over their sites; regional health agency decrees where a web search found them

**Verdict: PARTIAL.** fails: enough signals (10 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.17 (95% interval 0.52 to 2.64) over a baseline of 52%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.00 (95% interval 0.57 to 1.77) over a baseline of 70%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-12-20: before 71% (5 of 7), after 67% (2 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 24 in the file, 10 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 70%: 7 of 10 (95% interval 40% to 89%) |
| Baseline 1: same organisations, random days away from the signal's own window | 52% (organisation level; after the signal: 62%; n=8) |
| Baseline 2: matched organisations without the signal | 70% (50 control organisations) |
| Same organisations, same length of time just before the signal | 80% |
| Lift over random days | 1.17 (95% interval 0.52 to 2.64) |
| Lift over matched organisations | 1.00 (95% interval 0.57 to 1.77) |
| Lead time (signal to tender) | median 118.0 days; middle half 96.5 to 222.5; 100% at least 30 days ahead (n=7) |
| Real tenders in scope | 201; caught 61 (30%); missed 140 |
| Of those in Viran's dataset | 4 in scope, 0 caught |

## What to tune: how long after the signal date we wait for the merged hospital's medical supply call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 17 | 47% (8) | 17% (34 of 201) | 1.32 |
| balanced | 730 | 10 | 70% (7) | 30% (61 of 201) | 1.17 |
| wide | 1095 | 5 | 60% (3) | 48% (96 of 201) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 10 scoreable signals (need 30)
- PASS **hit rate**: 70%, 95% interval 40% to 89% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.17 (95% interval 0.52 to 2.64) over a baseline of 52%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.00 (95% interval 0.57 to 1.77) over a baseline of 70%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 23 of 24 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 118.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-12-20: before 71% (5 of 7), after 67% (2 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 9. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 23. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-12-20: before 71% (5 of 7), after 67% (2 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 24 organisations in the signals, 22 found as buyers in the corpus (8 exact name, 6 by name inside name, 7 by key words, 1 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-25: CH de Brocéliande, Hospital merger (new legal body): Centre hospitalier de Brocéliande takes over Centre hospitalier de Montfort-sur-Meu (SIREN 263500035), Centre hospitalier de Saint-Méen-le-Grand (SIREN 263500027); start 2022-01-01. Signal date: regional health agency decree signed 25 Jun 2021 according to the regio (FRA-HM-08). [source](https://recherche-entreprises.api.gouv.fr/search?q=263500035&minimal=true)  
  **Predicted** If French public hospitals merge, expect a call for tenders from the merged hospital for medical supplies (CPV 33) within 730 days of the signal date. Window closes 2023-06-25.  
  **Happened** 2022-03-07, 255 days later: ctre hospitalier univers pontchaillou, dispositifs medicaux steriles pour abord urologique digestif et gynecologique. [ted:118936-2022](https://ted.europa.eu/en/notice/-/detail/118936-2022)
- **Saw** 2023-01-01: CH Tarbes-Lourdes, Hospital merger (absorption, renamed): Centre hospitalier Tarbes-Lourdes takes over Centre hospitalier de Lourdes (SIREN 266500107); start 2023-01-01. Signal date: register: predecessor closed 2023-01-01; agency decision 2022-5568 is cited in a 2023 bulletin but its date was not found. (FRA-HM-09). [source](https://recherche-entreprises.api.gouv.fr/search?q=266500107&minimal=true)  
  **Predicted** If French public hospitals merge, expect a call for tenders from the merged hospital for medical supplies (CPV 33) within 730 days of the signal date. Window closes 2024-12-31.  
  **Happened** 2023-04-05, 94 days later: centre hospitalier de bigorre, acquisition de consommables de laboratoire liés à des équipements de diagnostic in vitro, micropipettes de précision & consommables de laboratoire divers. [ted:203891-2023](https://ted.europa.eu/en/notice/-/detail/203891-2023)
- **Saw** 2023-12-14: GH Saintes - Saint-Jean-d'Angély, Hospital merger (absorption, renamed): Groupe hospitalier Saintes - Saint-Jean-d'Angély takes over Centre hospitalier de Saint-Jean-d'Angély (SIREN 261700355); start 2024-01-01. Signal date: decision 2023-199 dated 14 Dec 2023 cited in a departmental document (signing date; found by web search, text (FRA-HM-15). [source](https://recherche-entreprises.api.gouv.fr/search?q=261700355&minimal=true)  
  **Predicted** If French public hospitals merge, expect a call for tenders from the merged hospital for medical supplies (CPV 33) within 730 days of the signal date. Window closes 2025-12-13.  
  **Happened** 2024-04-10, 118 days later: GH SAINTES - SAINT-JEAN-D'ANGELY, FOURNITURE DE PROTHESES D'ORTHOPEDIE ET IMPLANTS D'OSTEOSYNTHESE - RELANCE APRES DECLARATION SANS SUITE. [ted:210814-2024](https://ted.europa.eu/en/notice/-/detail/210814-2024)
- **Saw** 2023-12-20: Hôpitaux du Sud Manche, Hospital merger (absorption, renamed): Hôpitaux du Sud Manche takes over Hôpital local de Villedieu-les-Poêles (SIREN 265001099); start 2024-01-01. Signal date: regional health agency decree dated 20 Dec 2023 (signing date, cited in a prefecture bulletin; found by web search, text not opened). (FRA-HM-12). [source](https://recherche-entreprises.api.gouv.fr/search?q=265001099&minimal=true)  
  **Predicted** If French public hospitals merge, expect a call for tenders from the merged hospital for medical supplies (CPV 33) within 730 days of the signal date. Window closes 2025-12-19.  
  **Happened** 2024-02-16, 58 days later: Centre Hospitalier Avranches Granville, Fourniture, installation et maintenance de 3 autoclaves pour le service de stérilisation des Hôpitaux du Sud Manche. [ted:100044-2024](https://ted.europa.eu/en/notice/-/detail/100044-2024)
- **Saw** 2024-01-01: CH de Saint-Brieuc/Paimpol/Tréguier, Hospital merger (absorption, renamed): Centre hospitalier de Saint-Brieuc, Paimpol et Tréguier takes over Centre hospitalier de Paimpol (SIREN 262200116), Centre hospitalier de Tréguier (SIREN 262200066); start 2024-01-01. Signal date: register: predecessors closed 2024-01-01; agency decision 2023/2 (FRA-HM-11). [source](https://recherche-entreprises.api.gouv.fr/search?q=262200116&minimal=true)  
  **Predicted** If French public hospitals merge, expect a call for tenders from the merged hospital for medical supplies (CPV 33) within 730 days of the signal date. Window closes 2025-12-31.  
  **Happened** 2024-07-09, 190 days later: CH de Saint-Brieuc/Paimpol/Tréguier - Etablissement support du GHT d'ARMOR, Fourniture de dispositifs médicaux du segment PARENTERAL  pour le Groupement de commandes régional de Bretagne. [ted:408081-2024](https://ted.europa.eu/en/notice/-/detail/408081-2024)

Signals with no tender (false alarms): 2021-12-17 CH de Bar-le-Duc Fains-Véel (FRA-HM-06); 2021-12-17 CHI Hôpitaux du Massif des Vosges (FRA-HM-07); 2024-01-01 Hôpitaux Paris Est Val-de-Marne (FRA-HM-13).
Tenders with no signal (misses): [ted:823080-2026](https://ted.europa.eu/en/notice/-/detail/823080-2026) 2026-11-26; [ted:823305-2026](https://ted.europa.eu/en/notice/-/detail/823305-2026) 2026-11-26; [ted:808852-2026](https://ted.europa.eu/en/notice/-/detail/808852-2026) 2026-11-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

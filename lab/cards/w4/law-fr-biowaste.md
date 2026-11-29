# PARTIAL: France: bio-waste sorting at source, deadline 1 Jan 2024 (AGEC law, Code de l'environnement L. 541-21-1)

**Idea.** Every French waste-collection authority had to offer households bio-waste sorting by 1 Jan 2024; the ones that have not tendered for composters or bio-waste collection yet are the ones that will.
**Rule.** If a French waste-collection authority has published no bio-waste or composter call by 1 Jan 2023, expect its first such call within 365 days (by the legal deadline of 1 Jan 2024).
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** ADEME SINOE collection survey (list of waste-collection authorities) + law n° 2020-105 art. 88

**Verdict: PARTIAL.** fails: hit rate (8.1%, 95% interval 6.4% to 10% (lower end must reach 10%)); fails: beats matched organisations without the signal (lift 0.28 (95% interval 0.22 to 0.36) over a baseline of 29%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-01-01: before 8.1% (63 of 777), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 840 in the file, 777 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.1%: 63 of 777 (95% interval 6.4% to 10%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.4% (organisation level; after the signal: 8.1%; n=777) |
| Baseline 2: matched organisations without the signal | 29% (120 control organisations) |
| Same organisations, same length of time just before the signal | 3.6% |
| Lift over random days | 2.35 (95% interval 1.52 to 3.65) |
| Lift over matched organisations | 0.28 (95% interval 0.22 to 0.36) |
| Lead time (signal to tender) | median 165.0 days; middle half 88.0 to 238.0; 98% at least 30 days ahead (n=63) |
| Real tenders in scope | 660; caught 115 (17%); missed 545 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after deadline-minus-12-months we wait (365 = to the deadline, 730 = one year past it)
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 181 | 777 | 4.5% (35) | 8.9% (59 of 660) | 1.81 |
| balanced | 365 | 777 | 8.1% (63) | 17% (115 of 660) | 2.35 |
| wide | 730 | 777 | 24% (187) | 59% (390 of 660) | 7.82 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 777 scoreable signals (need 30)
- FAIL **hit rate**: 8.1%, 95% interval 6.4% to 10% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.35 (95% interval 1.52 to 3.65) over a baseline of 3.4%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.28 (95% interval 0.22 to 0.36) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 840 of 840 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 165.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-01-01: before 8.1% (63 of 777), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 232. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 840. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-01-01: before 8.1% (63 of 777), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 840 organisations in the signals, 777 found as buyers in the corpus (591 exact name, 146 by name inside name, 40 by key words, 0 by national id); 63 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-01: Communauté de Communes Corbières Salanque Méditerranée, Waste-collection authority (SINOE collection survey 2021, dept 66); bio-waste collected separately in 2021: 460.0 t; no bio-waste/composter call on BOAMP or TED from 2015 to 1 Jan 2023 (SINOE:57793). [source](https://data.ademe.fr/datasets/indicateurs-collecte-tonnage-des-flux)  
  **Predicted** If a French waste-collection authority has published no bio-waste or composter call by 1 Jan 2023, expect its first such call within 365 days (by the legal deadline of 1 Jan 2024). Window closes 2024-01-01.  
  **Happened** 2023-06-15, 165 days later: CC CORBIERES SALANQUE MEDITERRANEE, Accord Cadre De Fourniture Et De Livraison De Composteurs Partages Et Accessoires. [BOAMP-23-81031](https://www.boamp.fr/pages/avis/?q=idweb:23-81031)
- **Saw** 2023-01-01: Communauté de Communes de la Cléry, du Betz et de l'Ouanne, Waste-collection authority (SINOE collection survey 2021, dept 45); bio-waste collected separately in 2021: 0.0 t; no bio-waste/composter call on BOAMP or TED from 2015 to 1 Jan 2023 (SINOE:57320). [source](https://data.ademe.fr/datasets/indicateurs-collecte-tonnage-des-flux)  
  **Predicted** If a French waste-collection authority has published no bio-waste or composter call by 1 Jan 2023, expect its first such call within 365 days (by the legal deadline of 1 Jan 2024). Window closes 2024-01-01.  
  **Happened** 2023-03-30, 88 days later: CC de la Cléry, du Betz et de l'Ouanne, Acquisition d'un véhicule pour la collecte du biodéchet. [BOAMP-23-42897](https://www.boamp.fr/pages/avis/?q=idweb:23-42897)
- **Saw** 2023-01-01: Communauté de Communes Pleyben Châteaulin Porzay, Waste-collection authority (SINOE collection survey 2021, dept 29); bio-waste collected separately in 2021: 0.0 t; no bio-waste/composter call on BOAMP or TED from 2015 to 1 Jan 2023 (SINOE:57829). [source](https://data.ademe.fr/datasets/indicateurs-collecte-tonnage-des-flux)  
  **Predicted** If a French waste-collection authority has published no bio-waste or composter call by 1 Jan 2023, expect its first such call within 365 days (by the legal deadline of 1 Jan 2024). Window closes 2024-01-01.  
  **Happened** 2023-08-25, 236 days later: CC de Pleyben-Châteaulin-Porzay, Achat de deux bennes et deux basculeurs pour la collecte des déchets ménagers pour deux porteurs type 6/2 de 26 tonnes. [BOAMP-23-117948](https://www.boamp.fr/pages/avis/?q=idweb:23-117948)
- **Saw** 2023-01-01: Communauté de Communes du Clermontais, Waste-collection authority (SINOE collection survey 2021, dept 34); bio-waste collected separately in 2021: 961.0 t; no bio-waste/composter call on BOAMP or TED from 2015 to 1 Jan 2023 (SINOE:6056). [source](https://data.ademe.fr/datasets/indicateurs-collecte-tonnage-des-flux)  
  **Predicted** If a French waste-collection authority has published no bio-waste or composter call by 1 Jan 2023, expect its first such call within 365 days (by the legal deadline of 1 Jan 2024). Window closes 2024-01-01.  
  **Happened** 2023-02-15, 45 days later: Communauté de Communes du Clermontais, Achat de bacs pour la collecte des ordures ménagères. [BOAMP-23-20917](https://www.boamp.fr/pages/avis/?q=idweb:23-20917)
- **Saw** 2023-01-01: Redon Agglomération, Waste-collection authority (SINOE collection survey 2021, dept 35); bio-waste collected separately in 2021: 0.0 t; no bio-waste/composter call on BOAMP or TED from 2015 to 1 Jan 2023 (SINOE:700). [source](https://data.ademe.fr/datasets/indicateurs-collecte-tonnage-des-flux)  
  **Predicted** If a French waste-collection authority has published no bio-waste or composter call by 1 Jan 2023, expect its first such call within 365 days (by the legal deadline of 1 Jan 2024). Window closes 2024-01-01.  
  **Happened** 2023-09-20, 262 days later: REDON Agglomération, Fourniture de composteurs en bois et matériels associés. [BOAMP-23-130868](https://www.boamp.fr/pages/avis/?q=idweb:23-130868)

Signals with no tender (false alarms): 2023-01-01 Communauté de Communes du Pays Solesmois (SINOE:25); 2023-01-01 Communauté de Communes de la Thiérache du Centre (SINOE:2138); 2023-01-01 Communauté de Communes Orne Lorraine Confluences (SINOE:57442).
Tenders with no signal (misses): [ted:811855-2026](https://ted.europa.eu/en/notice/-/detail/811855-2026) 2026-11-23; [BOAMP-26-112554](https://www.boamp.fr/pages/avis/?q=idweb:26-112554) 2026-11-21; [BOAMP-26-106659](https://www.boamp.fr/pages/avis/?q=idweb:26-106659) 2026-11-04.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-03-02 to 2026-11-28; plus lab/corpus_extra/w4-law-fr-boamp-biowaste.jsonl (10584 tenders). Thresholds: lab/bench.py, top of file.

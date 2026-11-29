# PARTIAL: France: bio-waste sorting at source, authorities that passed the 1 Jan 2024 deadline without a call

**Idea.** The deadline does not end the buying: a waste-collection authority that reached 1 Jan 2024 without any bio-waste or composter call is now in breach, and tenders in the following year.
**Rule.** If a French waste-collection authority reached the legal deadline of 1 Jan 2024 without any bio-waste or composter call, expect its first such call within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** ADEME SINOE collection survey (list of waste-collection authorities) + law n° 2020-105 art. 88

**Verdict: PARTIAL.** fails: beats matched organisations without the signal (lift 0.97 (95% interval 0.78 to 1.20) over a baseline of 19%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-01-01: before 18% (133 of 731), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 794 in the file, 731 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 133 of 731 (95% interval 16% to 21%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.5% (organisation level; after the signal: 18%; n=731) |
| Baseline 2: matched organisations without the signal | 19% (118 control organisations) |
| Same organisations, same length of time just before the signal | 2.3% |
| Lift over random days | 7.03 (95% interval 4.40 to 11.25) |
| Lift over matched organisations | 0.97 (95% interval 0.78 to 1.20) |
| Lead time (signal to tender) | median 84.0 days; middle half 69.0 to 184.0; 94% at least 30 days ahead (n=133) |
| Real tenders in scope | 486; caught 248 (51%); missed 238 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long after the missed deadline we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 181 | 731 | 14% (99) | 28% (136 of 486) | 7.33 |
| balanced | 365 | 731 | 18% (133) | 51% (248 of 486) | 7.03 |
| wide | 730 | 731 | 25% (180) | 80% (388 of 486) | 7.01 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 731 scoreable signals (need 30)
- PASS **hit rate**: 18%, 95% interval 16% to 21% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.03 (95% interval 4.40 to 11.25) over a baseline of 2.5%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.97 (95% interval 0.78 to 1.20) over a baseline of 19%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 794 of 794 dates are estimates; scored 0 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 84.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-01-01: before 18% (133 of 731), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 200. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (0.8%). Signals dated by an archive copy or an estimate: 794. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-01-01: before 18% (133 of 731), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 794 organisations in the signals, 731 found as buyers in the corpus (545 exact name, 146 by name inside name, 40 by key words, 0 by national id); 63 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-01: Syndicat Mixte du Département de l'Oise, Waste-collection authority (SINOE collection survey 2021, dept 60); no bio-waste/composter call on BOAMP or TED from 2015 to the legal deadline of 1 Jan 2024 (SINOE:57266). [source](https://data.ademe.fr/datasets/indicateurs-collecte-tonnage-des-flux)  
  **Predicted** If a French waste-collection authority reached the legal deadline of 1 Jan 2024 without any bio-waste or composter call, expect its first such call within 365 days. Window closes 2024-12-31.  
  **Happened** 2024-03-25, 84 days later: Syndicat mixte, Fourniture de composteurs en bois. [BOAMP-24-35374](https://www.boamp.fr/pages/avis/?q=idweb:24-35374)
- **Saw** 2024-01-01: Communauté de Communes de la Dombes, Waste-collection authority (SINOE collection survey 2021, dept 01); no bio-waste/composter call on BOAMP or TED from 2015 to the legal deadline of 1 Jan 2024 (SINOE:57695). [source](https://data.ademe.fr/datasets/indicateurs-collecte-tonnage-des-flux)  
  **Predicted** If a French waste-collection authority reached the legal deadline of 1 Jan 2024 without any bio-waste or composter call, expect its first such call within 365 days. Window closes 2024-12-31.  
  **Happened** 2024-03-10, 69 days later: COMMUNAUTE DE COMMUNES DE LA DOMBES, Fourniture et livraison de composteurs individuels et collectifs, lombricomposteurs, bio-seaux. [BOAMP-24-28727](https://www.boamp.fr/pages/avis/?q=idweb:24-28727)
- **Saw** 2024-01-01: Montelimar Agglomeration, Waste-collection authority (SINOE collection survey 2021, dept 26); no bio-waste/composter call on BOAMP or TED from 2015 to the legal deadline of 1 Jan 2024 (SINOE:53245). [source](https://data.ademe.fr/datasets/indicateurs-collecte-tonnage-des-flux)  
  **Predicted** If a French waste-collection authority reached the legal deadline of 1 Jan 2024 without any bio-waste or composter call, expect its first such call within 365 days. Window closes 2024-12-31.  
  **Happened** 2024-07-03, 184 days later: CA MONTELIMAR-AGGLOMERATION, Fourniture et distribution de composteurs individuels. [ted:396265-2024](https://ted.europa.eu/en/notice/-/detail/396265-2024)
- **Saw** 2024-01-01: Smictom de Sologne, Waste-collection authority (SINOE collection survey 2021, dept 41); no bio-waste/composter call on BOAMP or TED from 2015 to the legal deadline of 1 Jan 2024 (SINOE:11959). [source](https://data.ademe.fr/datasets/indicateurs-collecte-tonnage-des-flux)  
  **Predicted** If a French waste-collection authority reached the legal deadline of 1 Jan 2024 without any bio-waste or composter call, expect its first such call within 365 days. Window closes 2024-12-31.  
  **Happened** 2024-02-16, 46 days later: SMICTOM DE SOLOGNE, Fourniture de Points d'Apport Volontaire métalliques avec contrôles d'accès pour la collecte des déchets alimentaires. [ted:99517-2024](https://ted.europa.eu/en/notice/-/detail/99517-2024)
- **Saw** 2024-01-01: Smectom du Plantaurel, Waste-collection authority (SINOE collection survey 2021, dept 09); no bio-waste/composter call on BOAMP or TED from 2015 to the legal deadline of 1 Jan 2024 (SINOE:822). [source](https://data.ademe.fr/datasets/indicateurs-collecte-tonnage-des-flux)  
  **Predicted** If a French waste-collection authority reached the legal deadline of 1 Jan 2024 without any bio-waste or composter call, expect its first such call within 365 days. Window closes 2024-12-31.  
  **Happened** 2024-09-11, 254 days later: SMECTOM DU PLANTAUREL, FOURNITURE DE COMPOSTEURS. [BOAMP-24-102969](https://www.boamp.fr/pages/avis/?q=idweb:24-102969)

Signals with no tender (false alarms): 2024-01-01 Communauté de Communes du Pays Solesmois (SINOE:25); 2024-01-01 Communauté de Communes des Portes du Haut-doubs (SINOE:2313); 2024-01-01 Communauté de Communes Haut Chemin - Pays de Pange (SINOE:57555).
Tenders with no signal (misses): [BOAMP-26-106659](https://www.boamp.fr/pages/avis/?q=idweb:26-106659) 2026-11-04; [ted:756041-2026](https://ted.europa.eu/en/notice/-/detail/756041-2026) 2026-10-30; [BOAMP-26-105344](https://www.boamp.fr/pages/avis/?q=idweb:26-105344) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-03-02 to 2026-11-28; plus lab/corpus_extra/w4-law-fr-boamp-biowaste.jsonl (10584 tenders). Thresholds: lab/bench.py, top of file.

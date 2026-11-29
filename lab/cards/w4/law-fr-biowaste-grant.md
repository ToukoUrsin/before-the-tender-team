# PARTIAL: France: ADEME recovery-plan grant list for bio-waste sorting at source

**Idea.** A body named on ADEME's recovery-plan grant list for bio-waste sorting has money for exactly the duty that falls due on 1 Jan 2024, so its composter or bio-waste collection call follows.
**Rule.** If a body is on ADEME's recovery-plan grant list for bio-waste sorting at source (public 16 May 2023), expect its bio-waste or composter call within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** ADEME open data: PDR - Bilan tri à la source et valorisation des biodéchets

**Verdict: PARTIAL.** fails: beats matched organisations without the signal (lift 1.09 (95% interval 0.90 to 1.31) over a baseline of 39%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-05-16: before 42% (134 of 317), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 446 in the file, 317 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 134 of 317 (95% interval 37% to 48%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 42%; n=317) |
| Baseline 2: matched organisations without the signal | 39% (123 control organisations) |
| Same organisations, same length of time just before the signal | 23% |
| Lift over random days | 3.36 (95% interval 2.44 to 4.60) |
| Lift over matched organisations | 1.09 (95% interval 0.90 to 1.31) |
| Lead time (signal to tender) | median 283.0 days; middle half 86.0 to 314.0; 90% at least 30 days ahead (n=134) |
| Real tenders in scope | 776; caught 261 (34%); missed 515 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 181 | 317 | 16% (52) | 13% (104 of 776) | 1.93 |
| balanced | 365 | 317 | 42% (134) | 34% (261 of 776) | 3.36 |
| wide | 730 | 317 | 55% (175) | 71% (549 of 776) | 3.06 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 317 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 37% to 48% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.36 (95% interval 2.44 to 4.60) over a baseline of 12%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.09 (95% interval 0.90 to 1.31) over a baseline of 39%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 283.0 days (need 30)
- FAIL **holds after the cut date**: cut 2023-05-16: before 42% (134 of 317), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 187. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 6 (4.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-05-16: before 42% (134 of 317), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 441 organisations in the signals, 314 found as buyers in the corpus (227 exact name, 51 by name inside name, 36 by key words, 0 by national id); 127 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-05-16: SYNDICAT MIXTE D ELIMINATION DES DECHETS MENAGERS DU TERRITOIRE D ORIENT, On ADEME's France Relance list 'tri à la source et valorisation des biodéchets' (Aube, 1 grant file(s)). [source](https://data.ademe.fr/datasets/pdr-bilan-tri-a-la-source-et-valorisation-des-biodechets)  
  **Predicted** If a body is on ADEME's recovery-plan grant list for bio-waste sorting at source (public 16 May 2023), expect its bio-waste or composter call within 365 days. Window closes 2024-05-15.  
  **Happened** 2024-02-23, 283 days later: Déchets ménagers, Assistance à la mise en place de la tarification incitative et la collecte des biodéchets. [BOAMP-24-22915](https://www.boamp.fr/pages/avis/?q=idweb:24-22915)
- **Saw** 2023-05-16: COMMUNAUTE DE COMMUNES CELAVU-PRUNELLI, On ADEME's France Relance list 'tri à la source et valorisation des biodéchets' (Corse-du-Sud, 1 grant file(s)). [source](https://data.ademe.fr/datasets/pdr-bilan-tri-a-la-source-et-valorisation-des-biodechets)  
  **Predicted** If a body is on ADEME's recovery-plan grant list for bio-waste sorting at source (public 16 May 2023), expect its bio-waste or composter call within 365 days. Window closes 2024-05-15.  
  **Happened** 2023-08-10, 86 days later: CC Celavu-Prunelli, Acquisition de véhicules poids lourds pour le ramassage et la gestion des ordures ménagères. Le marché comprend la fourniture et livraison des véhicules, des prestations d'entretien, des garantie. [BOAMP-23-113157](https://www.boamp.fr/pages/avis/?q=idweb:23-113157)
- **Saw** 2023-05-16: SYNDICAT MIXTE TRAITEMENT ORDURES MENAGERES ET ASSIMILES, On ADEME's France Relance list 'tri à la source et valorisation des biodéchets' (Gard, 1 grant file(s)). [source](https://data.ademe.fr/datasets/pdr-bilan-tri-a-la-source-et-valorisation-des-biodechets)  
  **Predicted** If a body is on ADEME's recovery-plan grant list for bio-waste sorting at source (public 16 May 2023), expect its bio-waste or composter call within 365 days. Window closes 2024-05-15.  
  **Happened** 2024-03-25, 314 days later: Syndicat mixte, Fourniture de composteurs en bois. [BOAMP-24-35374](https://www.boamp.fr/pages/avis/?q=idweb:24-35374)
- **Saw** 2023-05-16: COMMUNAUTE D'AGGLO DE L'ALBIGEOIS C2A, On ADEME's France Relance list 'tri à la source et valorisation des biodéchets' (Tarn, 1 grant file(s)). [source](https://data.ademe.fr/datasets/pdr-bilan-tri-a-la-source-et-valorisation-des-biodechets)  
  **Predicted** If a body is on ADEME's recovery-plan grant list for bio-waste sorting at source (public 16 May 2023), expect its bio-waste or composter call within 365 days. Window closes 2024-05-15.  
  **Happened** 2023-06-23, 38 days later: communauté agglo albigeois, fourniture de composteurs individuels et bio seaux. [BOAMP-23-85825](https://www.boamp.fr/pages/avis/?q=idweb:23-85825)
- **Saw** 2023-05-16: COMMUNAUTE D'AGGLOMERATION DU PAYS DE GEX, On ADEME's France Relance list 'tri à la source et valorisation des biodéchets' (Ain, 2 grant file(s)). [source](https://data.ademe.fr/datasets/pdr-bilan-tri-a-la-source-et-valorisation-des-biodechets)  
  **Predicted** If a body is on ADEME's recovery-plan grant list for bio-waste sorting at source (public 16 May 2023), expect its bio-waste or composter call within 365 days. Window closes 2024-05-15.  
  **Happened** 2024-04-07, 327 days later: Communauté d'agglomération du Pays de Gex, Marché de collecte des ordures ménagères résiduelles (OMR) et assimilés, multiflux en porte à porte, cartons bruns et biodéchets en apport volontaire.. [BOAMP-24-40600](https://www.boamp.fr/pages/avis/?q=idweb:24-40600)

Signals with no tender (false alarms): 2023-05-16 CENTRE SAINT JOSEPH; 2023-05-16 GRAND ORB COMMUNAUTE DE COMMUNES EN LANGUEDOC; 2023-05-16 COMMUNAUTE DE COMMUNES PAYS DE STE ODILE.
Tenders with no signal (misses): [BOAMP-26-115013](https://www.boamp.fr/pages/avis/?q=idweb:26-115013) 2026-11-28; [ted:811855-2026](https://ted.europa.eu/en/notice/-/detail/811855-2026) 2026-11-23; [BOAMP-26-112554](https://www.boamp.fr/pages/avis/?q=idweb:26-112554) 2026-11-21.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-03-02 to 2026-11-28; plus lab/corpus_extra/w4-law-fr-boamp-biowaste.jsonl (10584 tenders). Thresholds: lab/bench.py, top of file.

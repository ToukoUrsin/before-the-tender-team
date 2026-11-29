# DEAD: France: a newly installed scanner turns 7 (FINESS heavy-equipment register)

**Idea.** The register gives the day a new CT, MRI or PET was put into service. Seven years later (the French write-off and authorisation term) the hospital should replace it.
**Rule.** If the register shows a new CT, MRI, PET or gamma camera put into service on date M at a public hospital, cancer centre or hospital grouping, expect that hospital's tender to buy, replace or install such a device between 12 months before and 24 months after M + 7 years.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** FINESS heavy medical equipment register (EML), year-end snapshots 2004-2025, Ministry of Health open data

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.15, interval 0.91 to 1.45, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 839 in the file, 310 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 102 of 310 (95% interval 28% to 38%) |
| Baseline 1: same organisations, random days away from the signal's own window | 29% (organisation level; after the signal: 33%; n=310) |
| Baseline 2: matched organisations without the signal | 3.6% (541 control organisations) |
| Same organisations, same length of time just before the signal | 38% |
| Lift over random days | 1.15 (95% interval 0.91 to 1.45) |
| Lift over matched organisations | 8.76 (95% interval 4.89 to 15.71) |
| Lead time (signal to tender) | median 2219.0 days; middle half 1956.0 to 2317.0; 100% at least 30 days ahead (n=102) |
| Real tenders in scope | 18765; caught 114 (0.6%); missed 18651 |
| Of those in Viran's dataset | 99 in scope, 0 caught |

## What to tune: how far around the 7th birthday we look
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-180, 365] | 346 | 23% (80) | 0.4% (70 of 18765) | 1.14 |
| balanced | 730 | 310 | 33% (102) | 0.6% (114 of 18765) | 1.15 |
| wide | 1095 | 263 | 38% (100) | 0.7% (134 of 18765) | 1.14 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 310 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 28% to 38% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.15 (95% interval 0.91 to 1.45) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 8.76 (95% interval 4.89 to 15.71) over a baseline of 3.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 839 of 839 dates are estimates; scored 75 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 2219.0 days (need 30)
- FAIL **holds after the cut date**: cut 2017-03-16: before 34% (88 of 258), after 27% (14 of 52)

## Leakage
- Signals with any linked tender: 121. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 839. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2017-03-16: before 34% (88 of 258), after 27% (14 of 52). Does not hold.

## Organisations
- 507 organisations in the signals, 355 found as buyers in the corpus (309 exact name, 20 by name inside name, 26 by key words, 0 by national id); 152 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2015-03-16: HOSPICES CIVILS DE LYON, CT scanner (scanographe) at HOSPICES CIVILS DE LYON (FINESS site 690784137): put into service 2014-04-23 (first shown in the year-end 2014 register); 7 years old on 2021-04-23 (690784137-CT-2014-04-23-AGE7). [source](https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip)  
  **Predicted** If the register shows a new CT, MRI, PET or gamma camera put into service on date M at a public hospital, cancer centre or hospital grouping, expect that hospital's tender to buy, replace or install such a device between 12 months before and 24 months after M + 7 years. Window closes 2023-04-23.  
  **Happened** 2021-07-07, 2305 days later: CENTRE HOSPITALIER UNIVERSITAIRE, Scanner intra oral, logiciel d'acquisition, de planification et imprimante 3D pour impression de guide chirurgicaux dentaires. [BOAMP-21-94193](https://www.boamp.fr/pages/avis/?q=idweb:21-94193)
- **Saw** 2016-03-15: CHR LILLE, MRI (IRM) at CHR LILLE (FINESS site 590000105): put into service 2014-02-27 (first shown in the year-end 2015 register); 7 years old on 2021-02-27 (590000105-MRI-2014-02-27-AGE7). [source](https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip)  
  **Predicted** If the register shows a new CT, MRI, PET or gamma camera put into service on date M at a public hospital, cancer centre or hospital grouping, expect that hospital's tender to buy, replace or install such a device between 12 months before and 24 months after M + 7 years. Window closes 2023-02-27.  
  **Happened** 2021-02-17, 1800 days later: CENTRE HOSPITALIER UNIVERSITAIRE, Travaux de remplacement des installations de traitement d'air et de refroidissement de l'IRM 1 du CHU de Caen. [BOAMP-21-22194](https://www.boamp.fr/pages/avis/?q=idweb:21-22194)
- **Saw** 2016-03-15: CHU DE NANTES, MRI (IRM) at CHU DE NANTES (FINESS site 440000271): put into service 2015-04-20 (first shown in the year-end 2015 register); 7 years old on 2022-04-20 (440000271-MRI-2015-04-20-AGE7). [source](https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip)  
  **Predicted** If the register shows a new CT, MRI, PET or gamma camera put into service on date M at a public hospital, cancer centre or hospital grouping, expect that hospital's tender to buy, replace or install such a device between 12 months before and 24 months after M + 7 years. Window closes 2024-04-19.  
  **Happened** 2023-06-30, 2663 days later: chu de Nantes, fourniture d'équipements et prestations associées dans le cadre d'un contrat longue durée pour l'imagerie de coupe et l'imagerie interventionnelle. [ted:395296-2023](https://ted.europa.eu/en/notice/-/detail/395296-2023)
- **Saw** 2018-03-16: CH COMMINGES PYRENEES, MRI (IRM) at CH COMMINGES PYRENEES (FINESS site 310000310): put into service 2017-05-31 (first shown in the year-end 2017 register); 7 years old on 2024-05-31 (310000310-MRI-2017-05-31-AGE7). [source](https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip)  
  **Predicted** If the register shows a new CT, MRI, PET or gamma camera put into service on date M at a public hospital, cancer centre or hospital grouping, expect that hospital's tender to buy, replace or install such a device between 12 months before and 24 months after M + 7 years. Window closes 2026-05-31.  
  **Happened** 2024-04-10, 2217 days later: Institut National de la Recherche et de la Santé Médicale - Délégation Régionale Occitanie Pyrénées, Marché portant sur l’acquisition d’une IRM mobile très bas champ. [ted:210210-2024](https://ted.europa.eu/en/notice/-/detail/210210-2024)
- **Saw** 2018-03-16: HOSPICES CIVILS DE LYON, CT scanner (scanographe) at HOSPICES CIVILS DE LYON (FINESS site 690784186): put into service 2017-05-29 (first shown in the year-end 2017 register); 7 years old on 2024-05-29 (690784186-CT-2017-05-29-AGE7). [source](https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip)  
  **Predicted** If the register shows a new CT, MRI, PET or gamma camera put into service on date M at a public hospital, cancer centre or hospital grouping, expect that hospital's tender to buy, replace or install such a device between 12 months before and 24 months after M + 7 years. Window closes 2026-05-29.  
  **Happened** 2023-07-24, 1956 days later: CENTRE HOSPITALIER UNIVERSITAIRE, Fourniture d'un scanner de lames pour le laboratoire d'anatomopathologie. [BOAMP-23-105499](https://www.boamp.fr/pages/avis/?q=idweb:23-105499)

Signals with no tender (false alarms): 2015-03-16 CENTRE HOSPITALIER SUD FRANCILIEN (910020254-PET-2014-01-07-AGE7); 2015-03-16 CH D' AVRANCHES-GRANVILLE (500000260-CT-2014-06-11-AGE7); 2016-03-15 CHR METZ-THIONVILLE (570000349-MRI-2015-05-20-AGE7).
Tenders with no signal (misses): [ted:825910-2026](https://ted.europa.eu/en/notice/-/detail/825910-2026) 2026-11-27; [ted:825966-2026](https://ted.europa.eu/en/notice/-/detail/825966-2026) 2026-11-27; [ted:826021-2026](https://ted.europa.eu/en/notice/-/detail/826021-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-03-02 to 2026-11-27; plus lab/corpus_extra/fr-boamp-imaging-notices.jsonl (26191 tenders). Thresholds: lab/bench.py, top of file.

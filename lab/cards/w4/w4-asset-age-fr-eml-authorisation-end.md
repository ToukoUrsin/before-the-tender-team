# DEAD: France: imaging authorisation reaches its end date (FINESS heavy-equipment register)

**Idea.** The register says when each hospital scanner authorisation ends. The hospital has to renew, and that is when it replaces the machine.
**Rule.** If the register shows a CT, MRI, PET or gamma camera authorisation of a public hospital, cancer centre or hospital grouping ending on date D, expect that hospital's tender to buy, replace or install such a device between 18 months before and 6 months after D.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** FINESS heavy medical equipment register (EML), year-end snapshots 2004-2025, Ministry of Health open data

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.07, interval 0.98 to 1.16, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 6134 in the file, 3676 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 23%: 858 of 3676 (95% interval 22% to 25%) |
| Baseline 1: same organisations, random days away from the signal's own window | 22% (organisation level; after the signal: 23%; n=3676) |
| Baseline 2: matched organisations without the signal | 1.4% (646 control organisations) |
| Same organisations, same length of time just before the signal | 22% |
| Lift over random days | 1.07 (95% interval 0.98 to 1.16) |
| Lift over matched organisations | 16.05 (95% interval 12.22 to 21.07) |
| Lead time (signal to tender) | median 978.0 days; middle half 524.0 to 1299.5; 100% at least 30 days ahead (n=858) |
| Real tenders in scope | 19753; caught 309 (1.6%); missed 19444 |
| Of those in Viran's dataset | 106 in scope, 0 caught |

## What to tune: how far around the authorisation end date we look
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-365, 0] | 3913 | 16% (614) | 1.2% (231 of 19753) | 1.06 |
| balanced | 180 | 3676 | 23% (858) | 1.6% (309 of 19753) | 1.07 |
| wide | [-730, 365] | 3428 | 29% (982) | 1.9% (369 of 19753) | 1.05 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3676 scoreable signals (need 30)
- PASS **hit rate**: 23%, 95% interval 22% to 25% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.07 (95% interval 0.98 to 1.16) over a baseline of 22%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 16.05 (95% interval 12.22 to 21.07) over a baseline of 1.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 6134 of 6134 dates are estimates; scored 75 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 978.0 days (need 30)
- PASS **holds after the cut date**: cut 2019-03-16: before 24% (649 of 2760), after 23% (209 of 916)

## Leakage
- Signals with any linked tender: 1155. Tender on or before the signal (and none after): 19. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 6134. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2019-03-16: before 24% (649 of 2760), after 23% (209 of 916). Holds.

## Organisations
- 1026 organisations in the signals, 718 found as buyers in the corpus (605 exact name, 56 by name inside name, 57 by key words, 0 by national id); 308 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2015-03-16: ASSISTANCE PUBLIQUE-HOPITAUX DE PARIS, MRI (IRM) at ASSISTANCE PUBLIQUE-HOPITAUX DE PARIS (FINESS site 920100021): authorisation in use since 2005-07-20, ends 2018-05-22 (year-end 2014 register) (920100021-MRI-2005-07-20-END2018-05-22). [source](https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip)  
  **Predicted** If the register shows a CT, MRI, PET or gamma camera authorisation of a public hospital, cancer centre or hospital grouping ending on date D, expect that hospital's tender to buy, replace or install such a device between 18 months before and 6 months after D. Window closes 2018-11-18.  
  **Happened** 2017-11-18, 978 days later: ASSISTANCE PUBLIQUE HOPITAUX DE PARIS, Fourniture de prestations de contrôle, de maintenance préventive, corrective et la fourniture de pièces détachées des équipements de scanographie et IRM pour l'ensemble des établissements de l&ap. [BOAMP-17-161882](https://www.boamp.fr/pages/avis/?q=idweb:17-161882)
- **Saw** 2015-03-16: CH UNIVERSITAIRE, MRI (IRM) at CH UNIVERSITAIRE (FINESS site 630000404): authorisation in use since 2010-10-18, ends 2020-10-18 (year-end 2014 register) (630000404-MRI-2010-10-18-END2020-10-18). [source](https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip)  
  **Predicted** If the register shows a CT, MRI, PET or gamma camera authorisation of a public hospital, cancer centre or hospital grouping ending on date D, expect that hospital's tender to buy, replace or install such a device between 18 months before and 6 months after D. Window closes 2021-04-16.  
  **Happened** 2019-09-16, 1645 days later: CENTRE HOSPITALIER UNIVERSITAIRE, Réalisation d'une mission de maitrise d'?uvre pour le réaménagement intérieur d'un bâtiment IRM 1 existant de 200 mètres carrés et la construction d'un bâtiment IRM 2 sur une surface existant. [BOAMP-19-140748](https://www.boamp.fr/pages/avis/?q=idweb:19-140748)
- **Saw** 2016-03-15: HOSPICES CIVILS DE LYON, gamma camera (caméra à scintillation) at HOSPICES CIVILS DE LYON (FINESS site 690784186): authorisation in use since 2002-04-10, ends 2019-02-02 (year-end 2015 register) (690784186-GAMMA-2002-04-10-END2019-02-02). [source](https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip)  
  **Predicted** If the register shows a CT, MRI, PET or gamma camera authorisation of a public hospital, cancer centre or hospital grouping ending on date D, expect that hospital's tender to buy, replace or install such a device between 18 months before and 6 months after D. Window closes 2019-08-01.  
  **Happened** 2017-08-21, 524 days later: CENTRE HOSPITALIER UNIVERSITAIRE, Travaux d'extension de la médecine nucléaire pour l'installation d'une Gamma caméra au niveau 00. [BOAMP-17-118163](https://www.boamp.fr/pages/avis/?q=idweb:17-118163)
- **Saw** 2016-03-15: CHRU BREST, PET (tomographe à émission de positons) at CHRU BREST (FINESS site 290000058): authorisation in use since 2015-02-27, ends 2020-02-26 (year-end 2015 register) (290000058-PET-2015-02-27-END2020-02-26). [source](https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip)  
  **Predicted** If the register shows a CT, MRI, PET or gamma camera authorisation of a public hospital, cancer centre or hospital grouping ending on date D, expect that hospital's tender to buy, replace or install such a device between 18 months before and 6 months after D. Window closes 2020-08-24.  
  **Happened** 2019-09-25, 1289 days later: CH REG ET UNVT DE BREST, Fourniture de médicaments radiopharmaceutiques TEP et TEMP, générateurs, précurseurs, trousses à radiomarquer. [BOAMP-19-144388](https://www.boamp.fr/pages/avis/?q=idweb:19-144388)
- **Saw** 2021-03-16: ASSISTANCE PUBLIQUE-HOPITAUX DE PARIS, MRI (IRM) at ASSISTANCE PUBLIQUE-HOPITAUX DE PARIS (FINESS site 940100043): authorisation in use since 2003-05-06, ends 2022-11-08 (year-end 2020 register) (940100043-MRI-2003-05-06-END2022-11-08). [source](https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip)  
  **Predicted** If the register shows a CT, MRI, PET or gamma camera authorisation of a public hospital, cancer centre or hospital grouping ending on date D, expect that hospital's tender to buy, replace or install such a device between 18 months before and 6 months after D. Window closes 2023-05-07.  
  **Happened** 2021-08-05, 142 days later: ASSISTANCE PUBLIQUE HOPITAUX DE PARIS, Prestations de contrôle, de maintenance préventive, corrective et fourniture des pièces détachées pour équipements de scanographie et d'IRM pour l'ensemble des établissements de l'AP-HP. [BOAMP-21-107790](https://www.boamp.fr/pages/avis/?q=idweb:21-107790)

Signals with no tender (false alarms): 2015-03-16 CENTRE HOSPITALIER ROBERT PAX (570000901-CT-2011-10-17-END2016-10-16); 2016-03-15 CENTRE HOSPITALIER D'AGEN (470000423-GAMMA-2015-09-23-END2020-09-22); 2019-03-16 CHRU RENNES (350000741-MRI-2014-04-25-END2026-04-24).
Tenders with no signal (misses): [ted:825910-2026](https://ted.europa.eu/en/notice/-/detail/825910-2026) 2026-11-27; [ted:825966-2026](https://ted.europa.eu/en/notice/-/detail/825966-2026) 2026-11-27; [ted:826021-2026](https://ted.europa.eu/en/notice/-/detail/826021-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-03-02 to 2026-11-27; plus lab/corpus_extra/fr-boamp-imaging-notices.jsonl (26191 tenders). Thresholds: lab/bench.py, top of file.

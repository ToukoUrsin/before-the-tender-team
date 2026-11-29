# PARTIAL: France: first generic or biosimilar declared marketed, non-university hospitals tender the substance

**Idea.** When the first generic or biosimilar copy of a medicine is declared on sale in France, hospital buyers that tender medicines by substance publish a call naming that substance.
**Rule.** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance (title or any lot) from each French non-university hospital that tenders medicines by substance and published a medicine call in the last 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Base de données publique des médicaments (ANSM, HAS, UNCAM): open files CIS_CIP_bdpm.txt (presentations: commercialisation status and date of declaration), CIS_GENER_bdpm.txt (generic groups), CIS_COMPO_bdpm.txt (substances), CIS_bdpm.txt; biosimilars from the EMA medicine list

**Verdict: PARTIAL.** fails: hit rate (11%, 95% interval 8.5% to 15% (lower end must reach 10%))

| | |
|---|---|
| Signals | 728 in the file, 352 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 40 of 352 (95% interval 8.5% to 15%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.8% (organisation level; after the signal: 11%; n=352) |
| Baseline 2: matched organisations without the signal | 2.3% (39 control organisations) |
| Same organisations, same length of time just before the signal | 8.8% |
| Lift over random days | 3.90 (95% interval 2.00 to 7.58) |
| Lift over matched organisations | 4.66 (95% interval 2.27 to 9.54) |
| Lead time (signal to tender) | median 175.0 days; middle half 59.5 to 314.8; 85% at least 30 days ahead (n=40) |
| Real tenders in scope | 222; caught 22 (9.9%); missed 200 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call that names the substance
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 475 | 8.8% (42) | 9.9% (22 of 222) | 4.54 |
| balanced | 540 | 352 | 11% (40) | 9.9% (22 of 222) | 3.90 |
| wide | 730 | 288 | 12% (36) | 9.9% (22 of 222) | 2.56 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 352 scoreable signals (need 30)
- FAIL **hit rate**: 11%, 95% interval 8.5% to 15% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.90 (95% interval 2.00 to 7.58) over a baseline of 2.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.66 (95% interval 2.27 to 9.54) over a baseline of 2.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 728 of 728 dates are estimates; scored 31 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 175.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-08-29: before 13% (32 of 249), after 7.8% (8 of 103)

## Leakage
- Signals with any linked tender: 67. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 728. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-08-29: before 13% (32 of 249), after 7.8% (8 of 103). Holds.

## Organisations
- 18 organisations in the signals, 18 found as buyers in the corpus (7 exact name, 0 by name inside name, 0 by key words, 11 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-20: Centre hospitalier Bretagne Atlantique, Base de données publique des médicaments, presentations file: first copy of lacosamide (registered generic (generic-group file)) declared marketed on 2022-09-19: LACOSAMIDE SANDOZ 50 mg, comprimé pelliculé, holder SANDOZ, CIS 66230799, CIP 3018978. Buyer class: other hospital.. [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/66230799/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance (title or any lot) from each French non-university hospital that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2024-04-12.  
  **Happened** 2023-04-05, 167 days later: Centre hospitalier Bretagne Atlantique, fourniture de médicaments du Système nerveux - relance || substances named in this call (catalogue call, 11): acetylsalicylique ; betahistine ; buprenorphine ; fentanyl ; lacosamide ; methylphenidate ; morphine ; neostigmine ; oxycodone ; prazepam ; vigabatrine. [w4sfr:203348-2023](https://ted.europa.eu/en/notice/-/detail/203348-2023)
- **Saw** 2022-10-20: ch nevers, Base de données publique des médicaments, presentations file: first copy of lacosamide (registered generic (generic-group file)) declared marketed on 2022-09-19: LACOSAMIDE SANDOZ 50 mg, comprimé pelliculé, holder SANDOZ, CIS 66230799, CIP 3018978. Buyer class: other hospital.. [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/66230799/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance (title or any lot) from each French non-university hospital that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2024-04-12.  
  **Happened** 2023-10-25, 370 days later: ch nevers, gauloys - fourniture de produits pharmaceutiques: Médicaments - 83 lots || substances named in this call (catalogue call, 69): azacitidine ; bendamustine ; berotralstat ; bevacizumab ; bleomycine ; cabazitaxel ; celiprolol ; chlorhexidine ; cromoglicate ; cyamemazine ; cyclophosphamide ; dabigatran ; dalbavancine ; doxorubicine ; eslicarbazepine ; fluvoxamine ; folinate ; fondaparinux ; fosphenytoine ; fusidate ; fusidique ; granisetron ; haemophilus ; icatibant ; iloprost ; imipramine ; indigo ; isoprenaline ; lacosamide ; lanreotide ; lauromacrogol ; levosimendan ; mannitol ; maprotiline ; methotrexate ; metopimazine ; molsidomine ; morniflumate ; naltrexone ; nomegestrol ; octreotide ; ondansetron ; oxycodone ; pazopanib ; pentamidine ; posaconazole ; ranibizumab ; rituximab ; rivaroxaban ; sapropterine ; saxagliptine ; sorafenib ; sorbitol ; sugammadex ; ticagrelor ; trabectedine ; trastuzumab ; urapidil ; arsenic+trioxyde ; betamethasone+calcipotriol ; ethinylestradiol+gestodene ; lopinavir+ritonavir ; metformine+sitagliptine ; metformine+vildagliptine. [w4sfr:648976-2023](https://ted.europa.eu/en/notice/-/detail/648976-2023)
- **Saw** 2023-08-31: ch nevers, Base de données publique des médicaments, presentations file: first copy of sugammadex (registered generic (generic-group file)) declared marketed on 2023-07-31: SUGAMMADEX FRESENIUS KABI 100 mg/mL, solution injectable, holder FRESENIUS KABI DEUTSCHLAND (ALLEMAGNE), CIS 64353988, CIP 5509016. Buyer . [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/64353988/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance (title or any lot) from each French non-university hospital that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2025-02-21.  
  **Happened** 2023-10-25, 55 days later: ch nevers, gauloys - fourniture de produits pharmaceutiques: Médicaments - 83 lots || substances named in this call (catalogue call, 69): azacitidine ; bendamustine ; berotralstat ; bevacizumab ; bleomycine ; cabazitaxel ; celiprolol ; chlorhexidine ; cromoglicate ; cyamemazine ; cyclophosphamide ; dabigatran ; dalbavancine ; doxorubicine ; eslicarbazepine ; fluvoxamine ; folinate ; fondaparinux ; fosphenytoine ; fusidate ; fusidique ; granisetron ; haemophilus ; icatibant ; iloprost ; imipramine ; indigo ; isoprenaline ; lacosamide ; lanreotide ; lauromacrogol ; levosimendan ; mannitol ; maprotiline ; methotrexate ; metopimazine ; molsidomine ; morniflumate ; naltrexone ; nomegestrol ; octreotide ; ondansetron ; oxycodone ; pazopanib ; pentamidine ; posaconazole ; ranibizumab ; rituximab ; rivaroxaban ; sapropterine ; saxagliptine ; sorafenib ; sorbitol ; sugammadex ; ticagrelor ; trabectedine ; trastuzumab ; urapidil ; arsenic+trioxyde ; betamethasone+calcipotriol ; ethinylestradiol+gestodene ; lopinavir+ritonavir ; metformine+sitagliptine ; metformine+vildagliptine. [w4sfr:648976-2023](https://ted.europa.eu/en/notice/-/detail/648976-2023)
- **Saw** 2023-12-07: ch nevers, Base de données publique des médicaments, presentations file: first copy of amitriptyline (registered generic (generic-group file)) declared marketed on 2023-11-06: AMITRIPTYLINE SUBSTIPHARM 40 mg/mL, solution buvable en gouttes, holder SUBSTIPHARM, CIS 60082938, CIP 3026511. Buyer class: other hosp. [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/60082938/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance (title or any lot) from each French non-university hospital that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2025-05-30.  
  **Happened** 2024-10-15, 313 days later: ch nevers, Fourniture de spécialités pharmaceutiques : médicaments (73 lots) || substances named in this call (catalogue call, 55): acetylsalicylique ; albumine ; amitriptyline ; bosentan ; buprenorphine ; cefotaxime ; ceftazidime ; clozapine ; colistimethate ; cyproterone ; dabigatran ; dapagliflozine ; dexrazoxane ; diclofenac ; digoxine ; eltrombopag ; eribuline ; eslicarbazepine ; esomeprazole ; fludrocortisone ; folique ; fosphenytoine ; fusidate ; granisetron ; haemophilus ; hydrocortisone ; hydroxyzine ; imipramine ; isoprenaline ; labetalol ; metronidazole ; mitoxantrone ; montelukast ; mycophenolique ; nefopam ; nomegestrol ; paclitaxel ; paracetamol ; pilocarpine ; posaconazole ; rifaximine ; risperidone ; rivaroxaban ; rotigotine ; thalidomide ; theophylline ; tiaprofenique ; tramadol ; trandolapril ; vaseline ; vortioxetine ; alendronate+colecalciferol ; ethinylestradiol+gestodene. [w4sfr:623127-2024](https://ted.europa.eu/en/notice/-/detail/623127-2024)
- **Saw** 2025-02-08: centre hospitalier saint brieuc, Base de données publique des médicaments, presentations file: first copy of eribuline (registered generic (generic-group file)) declared marketed on 2025-01-08: ERIBULINE EVER PHARMA 0,44 mg/mL, solution injectable, holder EVER VALINJECT (AUTRICHE), CIS 63980742, CIP 3029326. Buyer class: other hosp. [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/63980742/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance (title or any lot) from each French non-university hospital that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2026-08-02.  
  **Happened** 2025-02-21, 13 days later: centre hospitalier saint brieuc, AO MEDICAMENTS ANTINEOPLASIQUES ET IMMUNOMODULATEURS (Classe ATC L) || substances named in this call (targeted call, 10): albumine ; azacitidine ; epirubicine ; eribuline ; hydroxycarbamide ; oxaliplatine ; paclitaxel ; pomalidomide ; ustekinumab ; vindesine ; albumine+paclitaxel. [w4sfr:116557-2025](https://ted.europa.eu/en/notice/-/detail/116557-2025)

Signals with no tender (false alarms): 2021-07-23 GHT de la Guadeloupe; 2023-04-13 centre hospitalier d ajaccio; 2024-08-22 CENTRE HOSPITALIER DE DUNKERQUE.
Tenders with no signal (misses): [w4sfr:778566-2026](https://ted.europa.eu/en/notice/-/detail/778566-2026) 2026-11-09; [w4sfr:710457-2026](https://ted.europa.eu/en/notice/-/detail/710457-2026) 2026-10-14; [w4sfr:670876-2026](https://ted.europa.eu/en/notice/-/detail/670876-2026) 2026-09-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4s-fr-ted-medicine-lots.jsonl (2155 tenders). Thresholds: lab/bench.py, top of file.

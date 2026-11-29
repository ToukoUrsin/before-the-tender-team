# PARTIAL: France: first generic or biosimilar declared marketed, hospital buyers tender the substance (lab corpus text only: lot text cut at 600 characters)

**Idea.** When the first generic or biosimilar copy of a medicine is declared on sale in France, hospital buyers that tender medicines by substance publish a call naming that substance.
**Rule.** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance (title, description or the first 600 characters of lot titles) from each French hospital, hospital purchasing group or central purchasing body that tenders medicines by substance and published a medicine call in the last 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Base de données publique des médicaments (ANSM, HAS, UNCAM): open files CIS_CIP_bdpm.txt (presentations: commercialisation status and date of declaration), CIS_GENER_bdpm.txt (generic groups), CIS_COMPO_bdpm.txt (substances), CIS_bdpm.txt; biosimilars from the EMA medicine list

**Verdict: PARTIAL.** fails: hit rate (3.9%, 95% interval 2.9% to 5.2% (lower end must reach 10%)); fails: holds after the cut date (cut 2024-08-29: before 4.6% (36 of 776), after 2.1% (7 of 327))

| | |
|---|---|
| Signals | 2314 in the file, 1103 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 3.9%: 43 of 1103 (95% interval 2.9% to 5.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.7% (organisation level; after the signal: 3.8%; n=1100) |
| Baseline 2: matched organisations without the signal | 0% (47 control organisations) |
| Same organisations, same length of time just before the signal | 1.9% |
| Lift over random days | 4.91 (95% interval 2.37 to 10.14) |
| Lift over matched organisations | 87.00 (95% interval 5.36 to 1411.49) |
| Lead time (signal to tender) | median 133.0 days; middle half 59.5 to 297.0; 88% at least 30 days ahead (n=43) |
| Real tenders in scope | 1026; caught 32 (3.1%); missed 994 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call that names the substance
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1499 | 2.7% (41) | 2.5% (26 of 1026) | 6.45 |
| balanced | 540 | 1103 | 3.9% (43) | 3.1% (32 of 1026) | 4.91 |
| wide | 730 | 891 | 4.4% (39) | 3.2% (33 of 1026) | 5.30 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1103 scoreable signals (need 30)
- FAIL **hit rate**: 3.9%, 95% interval 2.9% to 5.2% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.91 (95% interval 2.37 to 10.14) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 87.00 (95% interval 5.36 to 1411.49) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 2314 of 2314 dates are estimates; scored 31 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 133.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-08-29: before 4.6% (36 of 776), after 2.1% (7 of 327)

## Leakage
- Signals with any linked tender: 53. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 2314. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-08-29: before 4.6% (36 of 776), after 2.1% (7 of 327). Does not hold.

## Organisations
- 49 organisations in the signals, 49 found as buyers in the corpus (21 exact name, 0 by name inside name, 0 by key words, 28 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-20: gcs achats du centre, Base de données publique des médicaments, presentations file: first copy of lacosamide (registered generic (generic-group file)) declared marketed on 2022-09-19: LACOSAMIDE SANDOZ 50 mg, comprimé pelliculé, holder SANDOZ, CIS 66230799, CIP 3018978. Buyer class: purchasing group or central body.. [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/66230799/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance (title, description or the first 600 characters of lot titles) from each French hospital, hospital purchasing group or central purchasing body that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2024-04-12.  
  **Happened** 2023-11-21, 397 days later: GCS ACHATS DU CENTRE, 2024med-10 - Fourniture de produits pharmaceutiques : médicaments et solutés versables. [ted:705615-2023](https://ted.europa.eu/en/notice/-/detail/705615-2023)
- **Saw** 2023-03-06: gcs achats du centre, Base de données publique des médicaments, presentations file: first copy of metopimazine (registered generic (generic-group file)) declared marketed on 2023-02-03: METOPIMAZINE VENIPHARM 7,5 mg SANS SUCRE, comprimé orodispersible édulcoré à l’aspartam, holder VENIPHARM, CIS 66179148, CIP 3024847. Bu. [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/66179148/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance (title, description or the first 600 characters of lot titles) from each French hospital, hospital purchasing group or central purchasing body that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2024-08-27.  
  **Happened** 2023-11-21, 260 days later: GCS ACHATS DU CENTRE, 2024med-10 - Fourniture de produits pharmaceutiques : médicaments et solutés versables. [ted:705615-2023](https://ted.europa.eu/en/notice/-/detail/705615-2023)
- **Saw** 2023-11-02: unicancer, Base de données publique des médicaments, presentations file: first copy of eculizumab (biosimilar (EU list)) declared marketed on 2023-10-02: BEKEMV 300 mg, solution à diluer pour perfusion, holder AMGEN EUROPE, CIS 63275561, CIP 5509565. Buyer class: purchasing group or central body.. [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/63275561/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance (title, description or the first 600 characters of lot titles) from each French hospital, hospital purchasing group or central purchasing body that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2025-04-25.  
  **Happened** 2023-11-24, 22 days later: federat nal ctre lutte contre cancer, marché UNICANCER de la fourniture et la livraison de médicaments Sugmmadex et Eculizumab. [ted:715461-2023](https://ted.europa.eu/en/notice/-/detail/715461-2023)
- **Saw** 2024-02-22: GCS GRAPS Grand Est (CH Verdun Saint-Mihiel), Base de données publique des médicaments, presentations file: first copy of dabigatran (registered generic (generic-group file)) declared marketed on 2024-01-22: DABIGATRAN ETEXILATE EG LABO 110 mg, gélule, holder EG LABO - LABORATOIRES EUROGENERICS, CIS 61492018, CIP 3026124. Buyer class: purchasin. [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/61492018/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance (title, description or the first 600 characters of lot titles) from each French hospital, hospital purchasing group or central purchasing body that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2025-08-15.  
  **Happened** 2024-07-04, 133 days later: GCS GRAPS Grand Est, Fourniture de spécialités pharmaceutiques au profit des adhérents du GCS GRAPS Grand Est - Relance de lots génériques et biosimilaires. [ted:399567-2024](https://ted.europa.eu/en/notice/-/detail/399567-2024)
- **Saw** 2024-05-04: PHARMSERA (Centre hospitalier Annecy Genevois), Base de données publique des médicaments, presentations file: first copy of rivaroxaban (registered generic (generic-group file)) declared marketed on 2024-04-03: RIVAROXABAN ZENTIVA 10 mg, comprimé pelliculé, holder ZENTIVA FRANCE, CIS 63038441, CIP 3019848. Buyer class: purchasing group or central. [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/63038441/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance (title, description or the first 600 characters of lot titles) from each French hospital, hospital purchasing group or central purchasing body that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2025-10-26.  
  **Happened** 2024-07-01, 58 days later: PHARMSERA, Spécialités Pharmaceutiques AO Remise en concurence 2024-2. [ted:389855-2024](https://ted.europa.eu/en/notice/-/detail/389855-2024)

Signals with no tender (false alarms): 2021-06-19 ap-hp (ageps); 2023-05-12 ap-hm; 2024-08-22 PHARMSERA (Centre hospitalier Annecy Genevois).
Tenders with no signal (misses): [ted:826404-2026](https://ted.europa.eu/en/notice/-/detail/826404-2026) 2026-11-27; [ted:826765-2026](https://ted.europa.eu/en/notice/-/detail/826765-2026) 2026-11-27; [ted:823080-2026](https://ted.europa.eu/en/notice/-/detail/823080-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.

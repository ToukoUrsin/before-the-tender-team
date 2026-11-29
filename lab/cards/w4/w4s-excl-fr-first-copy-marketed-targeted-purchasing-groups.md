# PARTIAL: France: first generic or biosimilar declared marketed, a targeted call of a purchasing group names the substance

**Idea.** When the first generic or biosimilar copy of a medicine is declared on sale in France, hospital buyers that tender medicines by substance publish a call naming that substance.
**Rule.** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance in a targeted call (a call that names at most 10 substances) from each French hospital purchasing group or central purchasing body that tenders medicines by substance and published a medicine call in the last 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Base de données publique des médicaments (ANSM, HAS, UNCAM): open files CIS_CIP_bdpm.txt (presentations: commercialisation status and date of declaration), CIS_GENER_bdpm.txt (generic groups), CIS_COMPO_bdpm.txt (substances), CIS_bdpm.txt; biosimilars from the EMA medicine list

**Verdict: PARTIAL.** fails: hit rate (5.3%, 95% interval 3.2% to 8.6% (lower end must reach 10%))

| | |
|---|---|
| Signals | 537 in the file, 283 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.3%: 15 of 283 (95% interval 3.2% to 8.6%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.0% (organisation level; after the signal: 5.3%; n=282) |
| Baseline 2: matched organisations without the signal | 1.3% (38 control organisations) |
| Same organisations, same length of time just before the signal | 3.2% |
| Lift over random days | 4.65 (95% interval 1.44 to 15.02) |
| Lift over matched organisations | 3.78 (95% interval 1.29 to 11.09) |
| Lead time (signal to tender) | median 85.0 days; middle half 47.5 to 121.5; 87% at least 30 days ahead (n=15) |
| Real tenders in scope | 85; caught 9 (11%); missed 76 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call that names the substance
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 371 | 4.3% (16) | 8.2% (7 of 85) | 6.98 |
| balanced | 540 | 283 | 5.3% (15) | 11% (9 of 85) | 4.65 |
| wide | 730 | 232 | 5.2% (12) | 11% (9 of 85) | 7.14 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 283 scoreable signals (need 30)
- FAIL **hit rate**: 5.3%, 95% interval 3.2% to 8.6% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.65 (95% interval 1.44 to 15.02) over a baseline of 1.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.78 (95% interval 1.29 to 11.09) over a baseline of 1.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 537 of 537 dates are estimates; scored 31 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 85.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-08-29: before 5.9% (12 of 204), after 3.8% (3 of 79)

## Leakage
- Signals with any linked tender: 18. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 537. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-08-29: before 5.9% (12 of 204), after 3.8% (3 of 79). Holds.

## Organisations
- 11 organisations in the signals, 11 found as buyers in the corpus (2 exact name, 0 by name inside name, 0 by key words, 9 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-08-31: unicancer, Base de données publique des médicaments, presentations file: first copy of sugammadex (registered generic (generic-group file)) declared marketed on 2023-07-31: SUGAMMADEX FRESENIUS KABI 100 mg/mL, solution injectable, holder FRESENIUS KABI DEUTSCHLAND (ALLEMAGNE), CIS 64353988, CIP 5509016. Buyer . [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/64353988/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance in a targeted call (a call that names at most 10 substances) from each French hospital purchasing group or central purchasing body that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2025-02-21.  
  **Happened** 2023-11-24, 85 days later: unicancer, marché UNICANCER de la fourniture et la livraison de médicaments Sugmmadex et Eculizumab || substances named in this call (targeted call, 2): eculizumab ; sugammadex. [w4sfr:715461-2023](https://ted.europa.eu/en/notice/-/detail/715461-2023)
- **Saw** 2023-11-02: unicancer, Base de données publique des médicaments, presentations file: first copy of eculizumab (biosimilar (EU list)) declared marketed on 2023-10-02: BEKEMV 300 mg, solution à diluer pour perfusion, holder AMGEN EUROPE, CIS 63275561, CIP 5509565. Buyer class: purchasing group or central body.. [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/63275561/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance in a targeted call (a call that names at most 10 substances) from each French hospital purchasing group or central purchasing body that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2025-04-25.  
  **Happened** 2023-11-24, 22 days later: unicancer, marché UNICANCER de la fourniture et la livraison de médicaments Sugmmadex et Eculizumab || substances named in this call (targeted call, 2): eculizumab ; sugammadex. [w4sfr:715461-2023](https://ted.europa.eu/en/notice/-/detail/715461-2023)
- **Saw** 2024-02-22: GCS GRAPS Grand Est (CH Verdun Saint-Mihiel), Base de données publique des médicaments, presentations file: first copy of dabigatran (registered generic (generic-group file)) declared marketed on 2024-01-22: DABIGATRAN ETEXILATE EG LABO 110 mg, gélule, holder EG LABO - LABORATOIRES EUROGENERICS, CIS 61492018, CIP 3026124. Buyer class: purchasin. [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/61492018/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance in a targeted call (a call that names at most 10 substances) from each French hospital purchasing group or central purchasing body that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2025-08-15.  
  **Happened** 2024-07-04, 133 days later: GCS GRAPS Grand Est (CH Verdun Saint-Mihiel), Fourniture de spécialités pharmaceutiques au profit des adhérents du GCS GRAPS Grand Est - Relance de lots génériques et biosimilaires || substances named in this call (targeted call, 8): dabigatran ; eculizumab ; natalizumab ; plerixafor ; pomalidomide ; rivaroxaban ; tocilizumab ; ustekinumab. [w4sfr:399567-2024](https://ted.europa.eu/en/notice/-/detail/399567-2024)
- **Saw** 2024-03-09: GCS GRAPS Grand Est (CH Verdun Saint-Mihiel), Base de données publique des médicaments, presentations file: first copy of tocilizumab (biosimilar (EU list)) declared marketed on 2024-02-07: TYENNE 162 mg, solution injectable en seringue préremplie, holder FRESENIUS KABI DEUTSCHLAND (ALLEMAGNE), CIS 62118347, CIP 3027842. Buyer class: purchasing. [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/62118347/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance in a targeted call (a call that names at most 10 substances) from each French hospital purchasing group or central purchasing body that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2025-08-31.  
  **Happened** 2024-07-04, 117 days later: GCS GRAPS Grand Est (CH Verdun Saint-Mihiel), Fourniture de spécialités pharmaceutiques au profit des adhérents du GCS GRAPS Grand Est - Relance de lots génériques et biosimilaires || substances named in this call (targeted call, 8): dabigatran ; eculizumab ; natalizumab ; plerixafor ; pomalidomide ; rivaroxaban ; tocilizumab ; ustekinumab. [w4sfr:399567-2024](https://ted.europa.eu/en/notice/-/detail/399567-2024)
- **Saw** 2024-05-24: GCS GRAPS Grand Est (CH Verdun Saint-Mihiel), Base de données publique des médicaments, presentations file: first copy of natalizumab (biosimilar (EU list)) declared marketed on 2024-04-23: TYRUKO 300 mg, solution à diluer pour perfusion, holder SANDOZ (AUTRICHE), CIS 60779570, CIP 5509727. Buyer class: purchasing group or central body.. [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/60779570/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance in a targeted call (a call that names at most 10 substances) from each French hospital purchasing group or central purchasing body that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2025-11-15.  
  **Happened** 2024-07-04, 41 days later: GCS GRAPS Grand Est (CH Verdun Saint-Mihiel), Fourniture de spécialités pharmaceutiques au profit des adhérents du GCS GRAPS Grand Est - Relance de lots génériques et biosimilaires || substances named in this call (targeted call, 8): dabigatran ; eculizumab ; natalizumab ; plerixafor ; pomalidomide ; rivaroxaban ; tocilizumab ; ustekinumab. [w4sfr:399567-2024](https://ted.europa.eu/en/notice/-/detail/399567-2024)

Signals with no tender (false alarms): 2021-07-23 gcs achats du centre; 2023-03-06 uniha; 2024-08-22 unicancer.
Tenders with no signal (misses): [w4sfr:677290-2026](https://ted.europa.eu/en/notice/-/detail/677290-2026) 2026-10-01; [w4sfr:640772-2026](https://ted.europa.eu/en/notice/-/detail/640772-2026) 2026-09-17; [w4sfr:613460-2026](https://ted.europa.eu/en/notice/-/detail/613460-2026) 2026-09-07.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4s-fr-ted-medicine-lots.jsonl (2155 tenders). Thresholds: lab/bench.py, top of file.

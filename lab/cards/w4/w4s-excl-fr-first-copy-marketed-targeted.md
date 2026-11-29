# DEAD: France: first generic or biosimilar declared marketed, a targeted call (at most 10 substances) names the substance

**Idea.** When the first generic or biosimilar copy of a medicine is declared on sale in France, hospital buyers that tender medicines by substance publish a call naming that substance.
**Rule.** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance in a targeted call (a call that names at most 10 substances) from each French hospital, hospital purchasing group or central purchasing body that tenders medicines by substance and published a medicine call in the last 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Base de données publique des médicaments (ANSM, HAS, UNCAM): open files CIS_CIP_bdpm.txt (presentations: commercialisation status and date of declaration), CIS_GENER_bdpm.txt (generic groups), CIS_COMPO_bdpm.txt (substances), CIS_bdpm.txt; biosimilars from the EMA medicine list

**Verdict: DEAD.** almost never followed by a tender: 1.9% of 1103, interval tops out at 2.9%

| | |
|---|---|
| Signals | 2314 in the file, 1103 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.9%: 21 of 1103 (95% interval 1.2% to 2.9%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.3% (organisation level; after the signal: 1.9%; n=1102) |
| Baseline 2: matched organisations without the signal | 0% (28 control organisations) |
| Same organisations, same length of time just before the signal | 1.3% |
| Lift over random days | 5.01 (95% interval 1.78 to 14.07) |
| Lift over matched organisations | 43.00 (95% interval 2.61 to 709.01) |
| Lead time (signal to tender) | median 70.0 days; middle half 41.0 to 126.0; 81% at least 30 days ahead (n=21) |
| Real tenders in scope | 365; caught 16 (4.4%); missed 349 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call that names the substance
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1499 | 1.5% (23) | 3.8% (14 of 365) | 7.70 |
| balanced | 540 | 1103 | 1.9% (21) | 4.4% (16 of 365) | 5.01 |
| wide | 730 | 891 | 1.8% (16) | 4.4% (16 of 365) | 4.31 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1103 scoreable signals (need 30)
- FAIL **hit rate**: 1.9%, 95% interval 1.2% to 2.9% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.01 (95% interval 1.78 to 14.07) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 43.00 (95% interval 2.61 to 709.01) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 2314 of 2314 dates are estimates; scored 31 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 70.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-08-29: before 2.1% (16 of 776), after 1.5% (5 of 327)

## Leakage
- Signals with any linked tender: 26. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 2314. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-08-29: before 2.1% (16 of 776), after 1.5% (5 of 327). Holds.

## Organisations
- 49 organisations in the signals, 49 found as buyers in the corpus (21 exact name, 0 by name inside name, 0 by key words, 28 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-11-02: GCS GRAPS Grand Est (CH Verdun Saint-Mihiel), Base de données publique des médicaments, presentations file: first copy of eculizumab (biosimilar (EU list)) declared marketed on 2023-10-02: BEKEMV 300 mg, solution à diluer pour perfusion, holder AMGEN EUROPE, CIS 63275561, CIP 5509565. Buyer class: purchasing group or central body.. [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/63275561/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance in a targeted call (a call that names at most 10 substances) from each French hospital, hospital purchasing group or central purchasing body that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2025-04-25.  
  **Happened** 2024-07-04, 245 days later: GCS GRAPS Grand Est (CH Verdun Saint-Mihiel), Fourniture de spécialités pharmaceutiques au profit des adhérents du GCS GRAPS Grand Est - Relance de lots génériques et biosimilaires || substances named in this call (targeted call, 8): dabigatran ; eculizumab ; natalizumab ; plerixafor ; pomalidomide ; rivaroxaban ; tocilizumab ; ustekinumab. [w4sfr:399567-2024](https://ted.europa.eu/en/notice/-/detail/399567-2024)
- **Saw** 2024-02-22: gcs achats du centre, Base de données publique des médicaments, presentations file: first copy of dabigatran (registered generic (generic-group file)) declared marketed on 2024-01-22: DABIGATRAN ETEXILATE EG LABO 110 mg, gélule, holder EG LABO - LABORATOIRES EUROGENERICS, CIS 61492018, CIP 3026124. Buyer class: purchasin. [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/61492018/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance in a targeted call (a call that names at most 10 substances) from each French hospital, hospital purchasing group or central purchasing body that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2025-08-15.  
  **Happened** 2024-06-27, 126 days later: gcs achats du centre, Fourniture de produits pharmaceutiques : médicaments || substances named in this call (targeted call, 9): capecitabine ; dabigatran ; eslicarbazepine ; natalizumab ; paracetamol ; pomalidomide ; rivaroxaban ; tirofiban ; tocilizumab. [w4sfr:380318-2024](https://ted.europa.eu/en/notice/-/detail/380318-2024)
- **Saw** 2024-05-24: GCS GRAPS Grand Est (CH Verdun Saint-Mihiel), Base de données publique des médicaments, presentations file: first copy of natalizumab (biosimilar (EU list)) declared marketed on 2024-04-23: TYRUKO 300 mg, solution à diluer pour perfusion, holder SANDOZ (AUTRICHE), CIS 60779570, CIP 5509727. Buyer class: purchasing group or central body.. [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/60779570/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance in a targeted call (a call that names at most 10 substances) from each French hospital, hospital purchasing group or central purchasing body that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2025-11-15.  
  **Happened** 2024-07-04, 41 days later: GCS GRAPS Grand Est (CH Verdun Saint-Mihiel), Fourniture de spécialités pharmaceutiques au profit des adhérents du GCS GRAPS Grand Est - Relance de lots génériques et biosimilaires || substances named in this call (targeted call, 8): dabigatran ; eculizumab ; natalizumab ; plerixafor ; pomalidomide ; rivaroxaban ; tocilizumab ; ustekinumab. [w4sfr:399567-2024](https://ted.europa.eu/en/notice/-/detail/399567-2024)
- **Saw** 2024-12-13: centre hospitalier saint brieuc, Base de données publique des médicaments, presentations file: first copy of pomalidomide (registered generic (generic-group file)) declared marketed on 2024-11-12: POMALIDOMIDE VIATRIS 1 mg, gélule, holder VIATRIS (IRLANDE), CIS 66930463, CIP 3029126. Buyer class: other hospital.. [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/66930463/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance in a targeted call (a call that names at most 10 substances) from each French hospital, hospital purchasing group or central purchasing body that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2026-06-06.  
  **Happened** 2025-02-21, 70 days later: centre hospitalier saint brieuc, AO MEDICAMENTS ANTINEOPLASIQUES ET IMMUNOMODULATEURS (Classe ATC L) || substances named in this call (targeted call, 10): albumine ; azacitidine ; epirubicine ; eribuline ; hydroxycarbamide ; oxaliplatine ; paclitaxel ; pomalidomide ; ustekinumab ; vindesine ; albumine+paclitaxel. [w4sfr:116557-2025](https://ted.europa.eu/en/notice/-/detail/116557-2025)
- **Saw** 2025-02-08: centre hospitalier saint brieuc, Base de données publique des médicaments, presentations file: first copy of eribuline (registered generic (generic-group file)) declared marketed on 2025-01-08: ERIBULINE EVER PHARMA 0,44 mg/mL, solution injectable, holder EVER VALINJECT (AUTRICHE), CIS 63980742, CIP 3029326. Buyer class: other hosp. [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/63980742/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance in a targeted call (a call that names at most 10 substances) from each French hospital, hospital purchasing group or central purchasing body that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2026-08-02.  
  **Happened** 2025-02-21, 13 days later: centre hospitalier saint brieuc, AO MEDICAMENTS ANTINEOPLASIQUES ET IMMUNOMODULATEURS (Classe ATC L) || substances named in this call (targeted call, 10): albumine ; azacitidine ; epirubicine ; eribuline ; hydroxycarbamide ; oxaliplatine ; paclitaxel ; pomalidomide ; ustekinumab ; vindesine ; albumine+paclitaxel. [w4sfr:116557-2025](https://ted.europa.eu/en/notice/-/detail/116557-2025)

Signals with no tender (false alarms): 2021-06-19 ap-hp (ageps); 2023-05-12 ap-hp (ageps); 2024-08-22 Groupement Hospitalier de Territoire d'Eure-et-Loir.
Tenders with no signal (misses): [w4sfr:778566-2026](https://ted.europa.eu/en/notice/-/detail/778566-2026) 2026-11-09; [w4sfr:711628-2026](https://ted.europa.eu/en/notice/-/detail/711628-2026) 2026-10-15; [w4sfr:678878-2026](https://ted.europa.eu/en/notice/-/detail/678878-2026) 2026-10-02.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4s-fr-ted-medicine-lots.jsonl (2155 tenders). Thresholds: lab/bench.py, top of file.

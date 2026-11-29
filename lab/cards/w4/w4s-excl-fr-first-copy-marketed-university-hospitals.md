# DEAD: France: first generic or biosimilar declared marketed, university hospitals tender the substance

**Idea.** When the first generic or biosimilar copy of a medicine is declared on sale in France, hospital buyers that tender medicines by substance publish a call naming that substance.
**Rule.** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance (title or any lot) from each French university hospital that tenders medicines by substance and published a medicine call in the last 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Base de données publique des médicaments (ANSM, HAS, UNCAM): open files CIS_CIP_bdpm.txt (presentations: commercialisation status and date of declaration), CIS_GENER_bdpm.txt (generic groups), CIS_COMPO_bdpm.txt (substances), CIS_bdpm.txt; biosimilars from the EMA medicine list

**Verdict: DEAD.** almost never followed by a tender: 1.9% of 468, interval tops out at 3.6%

| | |
|---|---|
| Signals | 1049 in the file, 468 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.9%: 9 of 468 (95% interval 1.0% to 3.6%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.4% (organisation level; after the signal: 1.9%; n=468) |
| Baseline 2: matched organisations without the signal | 10% (22 control organisations) |
| Same organisations, same length of time just before the signal | 0.5% |
| Lift over random days | 4.03 (95% interval 0.97 to 16.71) |
| Lift over matched organisations | 0.20 (95% interval 0.10 to 0.39) |
| Lead time (signal to tender) | median 110.0 days; middle half 85.0 to 412.0; 100% at least 30 days ahead (n=9) |
| Real tenders in scope | 553; caught 6 (1.1%); missed 547 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call that names the substance
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 653 | 1.1% (7) | 0.5% (3 of 553) | 3.54 |
| balanced | 540 | 468 | 1.9% (9) | 1.1% (6 of 553) | 4.03 |
| wide | 730 | 371 | 2.4% (9) | 1.1% (6 of 553) | 2.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 468 scoreable signals (need 30)
- FAIL **hit rate**: 1.9%, 95% interval 1.0% to 3.6% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 4.03 (95% interval 0.97 to 16.71) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.20 (95% interval 0.10 to 0.39) over a baseline of 10%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 1049 of 1049 dates are estimates; scored 31 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 110.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-10-02: before 2.7% (9 of 335), after 0% (0 of 133)

## Leakage
- Signals with any linked tender: 10. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 1049. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-02: before 2.7% (9 of 335), after 0% (0 of 133). Does not hold.

## Organisations
- 20 organisations in the signals, 20 found as buyers in the corpus (12 exact name, 0 by name inside name, 0 by key words, 8 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-10-09: ap-hp (ageps), Base de données publique des médicaments, presentations file: first copy of abiraterone (registered generic (generic-group file)) declared marketed on 2022-09-08: ABIRATERONE BIOGARAN 500 mg, comprimé pelliculé, holder BIOGARAN, CIS 65412934, CIP 3024130. Buyer class: university hospital.. [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/65412934/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance (title or any lot) from each French university hospital that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2024-04-01.  
  **Happened** 2023-01-27, 110 days later: ap-hp (ageps), fourniture de specialites pharmaceutiques et bleu de methylene || substances named in this call (catalogue call, 71): abacavir ; abiraterone ; adrenaline ; agomelatine ; amisulpride ; apomorphine ; atovaquone ; azithromycine ; captopril ; caspofungine ; cilastatine ; clarithromycine ; clavulanique ; clomipramine ; diclofenac ; dobutamine ; domperidone ; enalapril ; eplerenone ; ertapenem ; gelatine ; grippal ; haemophilus ; hepatite ; hydrochlorothiazide ; ibuprofene ; itraconazole ; ivermectine ; ketoprofene ; lacosamide ; lamivudine ; linezolide ; lisinopril ; metoclopramide ; milrinone ; molsidomine ; nicardipine ; nifedipine ; oxybutynine ; paliperidone ; paracetamol ; perindopril ; propofol ; quetiapine ; ramipril ; riluzole ; sevelamer ; spiramycine ; tadalafil ; tenofovir ; thiopental ; trabectedine ; tramadol ; trospium ; valganciclovir ; varicelle ; amoxicilline+clavulanique ; atovaquone+proguanil ; codeine+paracetamol ; dutasteride+finasteride ; enalapril+hydrochlorothiazide ; glycerol+paraffine+vaseline ; hydrochlorothiazide+lisinopril ; indapamide+perindopril ; lamivudine+zidovudine ; lopinavir+ritonavir ; oreillons+rougeole+rubeole ; paracetamol+tramadol. [w4sfr:53441-2023](https://ted.europa.eu/en/notice/-/detail/53441-2023)
- **Saw** 2022-12-03: ap-hp (ageps), Base de données publique des médicaments, presentations file: first copy of paliperidone (registered generic (generic-group file)) declared marketed on 2022-11-02: PALIPERIDONE TEVA 100 mg, suspension injectable à libération prolongée, holder TEVA (PAYS-BAS), CIS 67203082, CIP 3023279. Buyer class: . [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/67203082/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance (title or any lot) from each French university hospital that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2024-05-26.  
  **Happened** 2023-01-27, 55 days later: ap-hp (ageps), fourniture de specialites pharmaceutiques et bleu de methylene || substances named in this call (catalogue call, 71): abacavir ; abiraterone ; adrenaline ; agomelatine ; amisulpride ; apomorphine ; atovaquone ; azithromycine ; captopril ; caspofungine ; cilastatine ; clarithromycine ; clavulanique ; clomipramine ; diclofenac ; dobutamine ; domperidone ; enalapril ; eplerenone ; ertapenem ; gelatine ; grippal ; haemophilus ; hepatite ; hydrochlorothiazide ; ibuprofene ; itraconazole ; ivermectine ; ketoprofene ; lacosamide ; lamivudine ; linezolide ; lisinopril ; metoclopramide ; milrinone ; molsidomine ; nicardipine ; nifedipine ; oxybutynine ; paliperidone ; paracetamol ; perindopril ; propofol ; quetiapine ; ramipril ; riluzole ; sevelamer ; spiramycine ; tadalafil ; tenofovir ; thiopental ; trabectedine ; tramadol ; trospium ; valganciclovir ; varicelle ; amoxicilline+clavulanique ; atovaquone+proguanil ; codeine+paracetamol ; dutasteride+finasteride ; enalapril+hydrochlorothiazide ; glycerol+paraffine+vaseline ; hydrochlorothiazide+lisinopril ; indapamide+perindopril ; lamivudine+zidovudine ; lopinavir+ritonavir ; oreillons+rougeole+rubeole ; paracetamol+tramadol. [w4sfr:53441-2023](https://ted.europa.eu/en/notice/-/detail/53441-2023)
- **Saw** 2023-04-13: ap-hp (ageps), Base de données publique des médicaments, presentations file: first copy of ranibizumab (biosimilar (EU list)) declared marketed on 2023-03-13: RANIVISIO 10 mg/mL, solution injectable, holder MIDAS PHARMA (ALLEMAGNE), CIS 64389258, CIP 3025867. Buyer class: university hospital.. [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/64389258/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance (title or any lot) from each French university hospital that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2024-10-04.  
  **Happened** 2023-07-07, 85 days later: ap-hp (ageps), fourniture de specialites pharmaceutiques || substances named in this call (catalogue call, 63): acebutolol ; adrenaline ; alfentanil ; amlodipine ; atazanavir ; candesartan ; cefazoline ; cholecalciferol ; ciprofloxacine ; clopidogrel ; colistimethate ; darunavir ; dexpanthenol ; doxycycline ; droperidol ; esmolol ; flumazenil ; gabapentine ; ganciclovir ; heparine ; indapamide ; indigo ; irbesartan ; lercanidipine ; levetiracetam ; losartan ; mesalazine ; metronidazole ; midodrine ; nicotinamide ; ofloxacine ; ondansetron ; oxcarbazepine ; oxytocine ; paroxetine ; phloroglucinol ; pirfenidone ; pregabaline ; pyridoxine ; ranibizumab ; rifampicine ; risperidone ; ritonavir ; sapropterine ; spironolactone ; sugammadex ; sumatriptan ; terbinafine ; terlipressine ; thiamine ; tranexamique ; trinitrine ; urapidil ; valsartan ; vancomycine ; venlafaxine ; voriconazole ; zolmitriptan ; carbidopa+entacapone+levodopa ; hydrochlorothiazide+losartan ; phloroglucinol+trimethylphloroglucinol. [w4sfr:412574-2023](https://ted.europa.eu/en/notice/-/detail/412574-2023)
- **Saw** 2024-05-04: ap-hm, Base de données publique des médicaments, presentations file: first copy of rivaroxaban (registered generic (generic-group file)) declared marketed on 2024-04-03: RIVAROXABAN ZENTIVA 10 mg, comprimé pelliculé, holder ZENTIVA FRANCE, CIS 63038441, CIP 3019848. Buyer class: university hospital.. [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/63038441/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance (title or any lot) from each French university hospital that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2025-10-26.  
  **Happened** 2025-06-27, 419 days later: ap-hm, 2025-0442 AOO FOURNITURE DE REACTIFS DE COAGULATION ET DE CULTURE CELLULAIRE || substances named in this call (catalogue call, 12): amphotericine ; apixaban ; argatroban ; colchicine ; dabigatran ; fibrinogene ; gentamicine ; glutamine ; heparine ; penicilline ; rivaroxaban ; thrombine. [w4sfr:417984-2025](https://ted.europa.eu/en/notice/-/detail/417984-2025)
- **Saw** 2024-10-02: ap-hm, Base de données publique des médicaments, presentations file: first copy of testosterone (registered generic (generic-group file)) declared marketed on 2024-09-01: TESTOSTERONE BESINS 1000 mg/4 mL, solution injectable, holder BESINS HEALTHCARE FRANCE, CIS 61614600, CIP 3028181. Buyer class: universi. [source](https://base-donnees-publique.medicaments.gouv.fr/medicament/61614600/extrait)  
  **Predicted** If the first copy (generic, biosimilar or substance-named speciality) of an active substance is declared marketed in France (public medicines database), expect within 540 days a call naming that substance (title or any lot) from each French university hospital that tenders medicines by substance and published a medicine call in the last 365 days. Window closes 2026-03-26.  
  **Happened** 2025-11-18, 412 days later: ap-hm, 2025-0768 AOO FOURNITURE DE REACTIFS DE BIOLOGIE || substances named in this call (catalogue call, 15): albumine ; aldosterone ; angiotensine ; borique ; calcitonine ; chikungunya ; ciclosporine ; encephalite ; glycoproteine ; haemophilus ; hepatite ; mycophenolate ; paraffine ; progesterone ; testosterone. [w4sfr:762476-2025](https://ted.europa.eu/en/notice/-/detail/762476-2025)

Signals with no tender (false alarms): 2021-06-19 ap-hp (ageps); 2023-07-15 chu limoges; 2024-08-29 CHU BORDEAUX.
Tenders with no signal (misses): [w4sfr:826404-2026](https://ted.europa.eu/en/notice/-/detail/826404-2026) 2026-11-27; [w4sfr:826765-2026](https://ted.europa.eu/en/notice/-/detail/826765-2026) 2026-11-27; [w4sfr:761405-2026](https://ted.europa.eu/en/notice/-/detail/761405-2026) 2026-11-03.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4s-fr-ted-medicine-lots.jsonl (2155 tenders). Thresholds: lab/bench.py, top of file.

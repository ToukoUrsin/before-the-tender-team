# France: ARS authorises a heavy imaging device (MRI, CT, PET) -> the hospital tenders for it

Researcher: fr-heavy-equipment sub-agent, 28 Nov 2026. Everything below was measured today unless marked "not checked".

## Verdict

PARTIAL. The signal is real, dated, machine-readable and names the hospital and the device, and it is followed by the hospital's own tender in 23 dated cases (median 220 days later). But only 13% of new public authorisations are followed by an own tender we can see on BOAMP: the device itself is mostly bought through central purchasing (UGAP, UniHA, RESAH) or by a private radiology partner, and what we see is the building works tender.

## Rule

1. When an ARS authorises a new MRI, CT or PET at a public hospital, GCS or GIE (FINESS "EML" record, or since the 2023 reform an "En attente de mise en oeuvre" imaging authorisation), expect a works or device tender by that hospital or its GHT support hospital within 3 to 36 months (median 220 days). The legal deadline is in the record (`datelimite`, authorisation date + 4 years; the old regime was 3 years). The installation date (`datemeo`) closes the window.
2. Confidence: low per authorisation (13% visible own tender, 16% for CT, 11% for MRI), high per tender (70% of hospital tenders that announce a new MRI/CT/PET had an authorisation from the same hospital in the 4 years before; 39% when only new authorisations count).

Who to contact: the hospital's biomedical engineering department (service biomédical) and imaging department of the authorised site, and the GHT support hospital's purchasing department (the GHT support hospital tenders for member hospitals: Valence for Die, Pau for Orthez, Rodez for Decazeville, Troyes for Bar-sur-Aube). For the device itself, the vendor must also be on the UGAP / UniHA / RESAH imaging framework, because that is where most of these purchases end up.

## Sources

| Source | URL | Fields | How the date is known |
|---|---|---|---|
| FINESS EML history 2004-2025 (Ministry of Health, open data) | https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip | nofinessej, rs, eml (06201 IRM, 05602 scanographe, 05705 TEP, 05701 gamma camera), noautor, dateautor, nofinesset, datemeo, datefin | dateautor = date of the ARS decision. Year-end snapshots, so the latest date the record was public in this file is 31 Dec of its year. The ARS decision itself is published in the regional Recueil des actes administratifs (RAA), usually 2 to 6 weeks after the decision (see cases). |
| FINESS / ARHGOS AMM flux, new-regime authorisations (since the 2023 reform), current file of 5 May 2026 | https://static.data.gouv.fr/resources/finess-extraction-des-autorisations-dactivites-de-soin/20260512-091929/amm-arhgos-20260505-0140.xml.gz | activite QEML1 "Radiologie diagnostique", QA040 "Medecine nucleaire"; irm, scanner, tep, temp (number authorised) and irmmeo... (number in service); statut_autorisation_lib ("Active" / "En attente de mise en oeuvre"); dateautor, datemeo, datelimite | Same: decision date; data.gouv.fr resource dated 2026-05-12. 138 imaging authorisations are "En attente de mise en oeuvre". |
| Regional RAA (prefecture of region) | e.g. Occitanie R76-2025-019 published 3 Feb 2025: https://www.prefectures-regions.gouv.fr/irecontenu/telechargement/124659/922503/file/recueil-r76-2025-019-recueil-des-actes-administratifs.pdf ; Grand Est RAA 6 Dec 2024 part 2 (ARS): https://www.prefectures-regions.gouv.fr/irecontenu/telechargement/122737/910584/file/RAA%2006122024%20P2%20ars.pdf | full decision text: applicant, site, device, "création d'une nouvelle implantation" | Publication date printed on the cover ("PUBLIÉ LE 3 FÉVRIER 2025"). |
| ARS press releases | e.g. ARS Normandie 5 Nov 2024 (6 new implantations named): https://www.normandie.ars.sante.fr/media/131426/download ; ARS Occitanie 21 Oct 2024 on Bagnères-de-Bigorre: https://www.occitanie.ars.sante.fr/system/files/2024-10/2024_10_21_CP_%20CH_Bagn%C3%A8resDeBigorre_65.pdf | names hospital and device | Date printed on the release. |
| BOAMP (French official procurement bulletin, open API) | https://boamp-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/boamp/exports/json | idweb, objet, nomacheteur, dateparution, nature, code_departement | dateparution. 26,191 notices 2015-2026 matching imaging words, 1,869 after a device regex. Notice URL: https://www.boamp.fr/pages/avis/?q=idweb:<idweb> |

## Measured numbers

Forward (signal -> tender), old regime, FINESS EML history, new authorisations dated 2014-2025, deduplicated (one row per site, device, decision date), matched to BOAMP notices (same département, buyer-name token overlap, same device, works or device-supply notice, window decision - 365 days to installation + 30 days):

| Group | New authorisations | With own BOAMP tender | Tender after the decision | Median days | Tender before the decision |
|---|---|---|---|---|---|
| All (incl. private radiology groups) | 709 | 60 (8%) | 31 | 220 | 29 |
| Public hospital / GCS / GIE / CLCC by name | 292 | 37 (13%) | 23 | 220 | 14 |
| of which MRI | 126 | 14 (11%) | 12 | 168 | 2 |
| of which CT | 132 | 21 (16%) | 10 | 197 | 11 |
| of which PET | 24 | 2 | 1 | 275 | 1 |

Reverse (tender -> was there a signal?): 242 BOAMP notices since June 2015 by hospital-type buyers whose subject announces the installation / creation / implantation of an MRI, CT or PET: 94 (39%) had a NEW authorisation for the same buyer (département + name overlap) in the 4 years before, 9 only after, 139 none. Counting any authorisation (including renewals and the 2024-25 conversions to the new regime): 171 prior (71%), 11 after only, 60 none. The name join is loose, so a part of these matches is chance (big groups such as AP-HP).

Where the device purchase goes: only 231 BOAMP notices 2015-2026 are device supply tenders for MRI/CT/PET/gamma cameras, about 15-30 a year for all of France, against about 200 new or replaced devices a year; works tenders (35-55 a year) are more visible than device tenders. Central purchasing tenders (UniHA, UGAP, RESAH) are framework tenders whose subject does not name the hospital, so the specific purchase is invisible: that is the main miss (not measured per case).

New regime (AMM flux, May 2026): 145 imaging authorisations where devices are authorised but not yet in service or installed > 30 days after the decision; 64 public-type; 9 have a matching BOAMP tender so far.

## Cases

Link type: "text names site + device" = the tender subject names the authorised site and the device type; "same buyer + object" = same hospital, same device type, text does not name the authorisation. None of the tenders quotes the ARS decision number, so there is no exact shared identifier.

| Signal date (ARS decision) | Signal URL | Tender date | Tender URL | Days | Link type |
|---|---|---|---|---|---|
| 2014-02-20 CH Aubusson, CT (FINESS EML) | https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip | 2015-03-04 works "installation d'un scanner ... Aubusson" | https://www.boamp.fr/pages/avis/?q=idweb:15-32793 | 377 | text names site + device |
| 2016-06-17 CH Châteaubriant, MRI | https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip | 2017-02-07 "Aménagement d'un service IRM" | https://www.boamp.fr/pages/avis/?q=idweb:17-18464 | 235 | same buyer + object |
| 2017-06-29 Fondation ophtalmologique Rothschild, MRI | https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip | 2018-03-13 "Restructuration du service d'imagerie, ajout de deux IRM" | https://www.boamp.fr/pages/avis/?q=idweb:18-34552 | 257 | same buyer + object |
| 2017-11-24 CH Die, CT | https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip | 2018-05-16 CH Valence (GHT) "installation d'un scanner au CH de Die" | https://www.boamp.fr/pages/avis/?q=idweb:18-66128 | 173 | text names site + device |
| 2018-01-24 CH Saint-Lô, 2nd CT | https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip | 2018-06-04 "implantation du deuxième scanner" | https://www.boamp.fr/pages/avis/?q=idweb:18-75829 | 131 | text names site + device |
| 2019-01-28 CH Ambert, CT | https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip | 2019-06-07 CH Thiers (GHT) "installation d'un scanner au CH d'Ambert" | https://www.boamp.fr/pages/avis/?q=idweb:19-87388 | 130 | text names site + device |
| 2021-02-01 CH Auch, CT | https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip | 2021-09-20 "TRAVAUX SCANNER AU CH AUCH" | https://www.boamp.fr/pages/avis/?q=idweb:21-125403 | 231 | text names site + device |
| 2022-04-19 CH Valréas, CT | https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip | 2022-11-25 CH Orange (GHT) "Création d'un scanner ... VALREAS" | https://www.boamp.fr/pages/avis/?q=idweb:22-156912 | 220 | text names site + device |
| 2022-05-09 CH Avignon, MRI | https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip | 2022-08-04 "accueil d'un nouvel IRM" | https://www.boamp.fr/pages/avis/?q=idweb:22-108654 | 87 | same buyer + object |
| 2022-05-12 GCS imagerie Pays d'Arles, MRI | https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip | 2022-05-16 CH Arles "Intégration de l'IRM 2" | https://www.boamp.fr/pages/avis/?q=idweb:22-69905 | 4 | same buyer + object |
| 2023-04-24 CH Orthez, MRI | https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip | 2023-06-29 CH Pau (GHT) "bâtiment IRM au CH d'Orthez" | https://www.boamp.fr/pages/avis/?q=idweb:23-90491 | 66 | text names site + device |
| 2023-04-24 CH Angoulême, CT | https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip | 2024-01-16 "Implantation d'un scanner ... Urgences" | https://www.boamp.fr/pages/avis/?q=idweb:24-5137 | 267 | same buyer + object |
| 2023-04-28 CH Dax, MRI | https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip | 2024-04-29 CH Mont-de-Marsan (GHT) MOE "Implantation d'une IRM 3T au CH de Dax"; works 2026-02-10 | https://www.boamp.fr/pages/avis/?q=idweb:24-50804 ; https://www.boamp.fr/pages/avis/?q=idweb:26-14309 | 367 | text names site + device |
| 2023-05-30 CH Rodez, CT | https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip | 2023-07-05 "installation d'un scanner ... CH de Rodez" | https://www.boamp.fr/pages/avis/?q=idweb:23-94086 | 36 | text names site + device |
| 2023-05-30 CHU Limoges, MRI | https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip | 2025-02-09 MOE "bâtiment neuf ... IRM" | https://www.boamp.fr/pages/avis/?q=idweb:25-14722 | 621 | same buyer + object |
| 2023-05-30 CH Condom, MRI | https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip | 2025-07-23 GHT Gers "Création salle IRM pour le CH Condom" | https://www.boamp.fr/pages/avis/?q=idweb:25-84387 | 785 | text names site + device |
| 2023-05-30 CH Decazeville, MRI | https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip | 2026-01-15 CH Rodez (GHT) "implantation d'un IRM au CH de Decazeville" | https://www.boamp.fr/pages/avis/?q=idweb:26-4702 | 961 | text names site + device |
| 2024-11-26 CH Ouest Vosgien, site Vittel, CT (RAA Grand Est 6 Dec 2024, "Décision 2024-1859 du 26 novembre 2024 CHOV Vittel"; FINESS AMM dateautor 2024-11-29) | https://www.prefectures-regions.gouv.fr/irecontenu/telechargement/122737/910584/file/RAA%2006122024%20P2%20ars.pdf | 2026-02-26 MOE "Mise en place d'un scanner au CH de l'Ouest Vosgien - site de Vittel" | https://www.boamp.fr/pages/avis/?q=idweb:26-19998 | 447 (from RAA) | text names site + device |
| 2024-12-01 GCS Hôpital privé de l'Aube, site Bar-sur-Aube, CT (AMM, pending) | https://static.data.gouv.fr/resources/finess-extraction-des-autorisations-dactivites-de-soin/20260512-091929/amm-arhgos-20260505-0140.xml.gz | 2026-11-19 CH Troyes (GHT) "Construction d'un scanner au CH de Bar-sur-Aube" (note: a design tender 23-21414 of 2023-02-14 came BEFORE the decision) | https://www.boamp.fr/pages/avis/?q=idweb:26-112424 | 718 | text names site + device |
| 2025-10-02 AP-HP, site René Muret, CT (AMM, pending) | https://static.data.gouv.fr/resources/finess-extraction-des-autorisations-dactivites-de-soin/20260512-091929/amm-arhgos-20260505-0140.xml.gz | 2026-08-04 "création d'un nouveau scanner à l'hôpital René Muret" | https://www.boamp.fr/pages/avis/?q=idweb:26-78011 | 306 | text names site + device |

Rejected after reading: Bagnères-de-Bigorre (decision 2025-01-15, RAA 3 Feb 2025) was auto-matched to 25-30941, but that tender is for Vic-en-Bigorre, another town. CHU Nîmes (tender 2016-05-12 for MRI + CTs came 77 days BEFORE the CT decision), Mâcon, Laval, Vire, Maurienne, Bar-sur-Aube design: tender before the decision. These are counted as "tender before the decision" above.

## Open predictions

Source: FINESS/ARHGOS AMM flux of 5 May 2026 (https://www.data.gouv.fr/ dataset "FINESS - autorisations et équipements matériels lourds", file amm-arhgos-20260505-0140.xml.gz), status "En attente de mise en oeuvre" (authorised, not yet in service), holder not a plain private clinic name, dedup on site+devices+date. Tenders searched on BOAMP only, through 28 Nov 2026; TED and PLACE/Maximilien not checked. Two automatic matches were read and rejected (Bagnères 25-30941, AP-HP 26-39001).

**47 authorised-not-installed rows; 4 have a tender; 43 are open predictions** (17 public hospitals, 21 GCS/GIE mixed public-private, 5 private holders that will likely never tender publicly).
Prediction: each public-hospital or GCS row should produce a BOAMP works (room/shielding/MOE) or device notice before its datelimite, most likely 6-24 months after the decision (median 220 days in the old regime). Public date of the 2025-01-15 Occitanie batch (Perpignan, Pont-St-Esprit, Ponteils, Im@coope Thuir, Imaneo Mauguio, GIE Louise, GTI Compans): RAA R76-2025-019, "publié le 3 février 2025" (checked). Normandie 2024 batch press release of 5 Nov 2024 (checked). Others: date = FINESS decision date, publication not checked.

| Decision date | Holder / site (FINESS ET) | Devices authorised (n authorised / n in service) | Deadline (datelimite) | Tender so far | Holder type |
|---|---|---|---|---|---|
| 2024-08-28 | CHIC ALENCON MAMERS / CHICAM - SITE ALENCON (610000051) | PET 1/0, gamma camera | 2028-08-28 | none found | public hospital |
| 2024-08-28 | CHU DE GUYANE / SITE DE SAINT LAURENT DU MARONI (970306858) | MRI 1/0, CT 1/0 | not in file | none found | public hospital |
| 2024-10-17 | GIE IMAGERIE NORD FRANCHE COMTE / GIE IMAGERIE FC  MAISON SANTE CITE VIE (250022894) | MRI 1/0, CT 1/0 | 2028-10-16 | none found | GCS/GIE (mixed) |
| 2024-10-24 | GCS COOPERATION IMAGERIE CHALLANS / GCS COOP IMAGERIE CHALLANS (850030982) | MRI 1/0, CT 1/0 | 2027-10-24 | none found | GCS/GIE (mixed) |
| 2024-10-28 | CH VERNEUIL-SUR-AVRE / CH VERNEUIL-SUR-AVRE (270000441) | MRI 1/0, CT 1/0 | 2028-10-27 | none found | public hospital |
| 2024-11-29 | GIE IMAGERIE MEDICALE MASSIF VOSGES / GIE IMAGERIE MEDICAL SITE CH GERARDMER (880010764) | CT 1/0 | 2028-11-28 | none found | GCS/GIE (mixed) |
| 2024-11-29 | CHI DE L' OUEST VOSGIEN / CHI DE L'OUEST VOSGIEN SITE DE VITTEL (880000070) | CT 1/0 | 2028-11-28 | 2026-02-26 MOE https://www.boamp.fr/pages/avis/?q=idweb:26-19998 "Mise en place d'un scanner au CH de l'Ouest Vosgien - site de Vittel" | public hospital |
| 2024-12-01 | GCS HOPITAL PRIVE DE L'AUBE / GCS HOP PRIVE AUBE SITE BAR-SUR-AUBE (100013358) | CT 1/0 | 2028-11-30 | 2026-11-19 works https://www.boamp.fr/pages/avis/?q=idweb:26-112424 "Construction d'un scanner au centre hospitalier de Bar Sur Aube" | GCS/GIE (mixed) |
| 2024-12-31 | CENTRE HOSPITALIER DE SARTENE / CENTRE HOSPITALIER DE SARTENE (2A0002614) | CT 1/0 | 2028-12-30 | none found | public hospital |
| 2025-01-14 | GIE GTI TOULOUSE NORD HAUTE GARONNE / GIE GTI TOULOUSE NORD SITE ST ALBAN (310034830) | CT 1/0 | not in file | none found | GCS/GIE (mixed) |
| 2025-01-15 | GCS IM@COOPE / GCS IM@COOPE SITE IM@CANET (660013517) | MRI 1/0, CT 1/0 | 2029-01-14 | 2026-04-27 works https://www.boamp.fr/pages/avis/?q=idweb:26-42403 inferred: buyer is Ville de Canet-en-Roussillon, "Aménagement d'un centre de santé et d'un plateau d'imagerie médicale ... refroidissement pour un IRM" | GCS/GIE (mixed) |
| 2025-01-15 | GCS IM@COOPE / GCS IM@COOPE SITE IM@THUIR (660013533) | MRI 1/0, CT 1/0 | 2029-01-14 | none found | GCS/GIE (mixed) |
| 2025-01-15 | GIE LOUISE / GIE LOUISE (810014001) | MRI 1/0 | 2029-01-14 | none found | GCS/GIE (mixed) |
| 2025-01-15 | CH BAGNERES DE BIGORRE / CH BAGNERES DE BIGORRE (650000052) | CT 1/0 | 2029-01-14 | none found (25-30941 is a Vic-en-Bigorre tender, false match removed) | public hospital |
| 2025-01-15 | CH PERPIGNAN / CH PERPIGNAN (660000084) | MRI 1/0, CT 1/0 | 2029-01-14 | none found | public hospital |
| 2025-01-15 | CH PONT ST ESPRIT / CH PONT ST ESPRIT (300000056) | CT 1/0 | 2029-01-14 | none found | public hospital |
| 2025-01-15 | CH PONTEILS / CH LES CHATAIGNIERS PONTEILS (300000478) | CT 1/0 | 2029-01-14 | none found | public hospital |
| 2025-01-15 | GIE IMANEO / GIE IMANEO SITE MAUGUIO (340032242) | MRI 1/0, CT 1/0 | 2029-01-14 | none found | GCS/GIE (mixed) |
| 2025-01-15 | GIE GTI TOULOUSE NORD HAUTE GARONNE / GIE GTI TOULOUSE NORD SITE COMPANS (310037205) | CT 1/0 | 2029-01-14 | none found | GCS/GIE (mixed) |
| 2025-02-03 | ASSO GEST HOP PRIVE GERIAT LES SOURCES / HOPITAL PRIVE GERIATRIQUE LES SOURCES (060791811) | CT 1/0 | 2029-02-02 | none found | private |
| 2025-04-22 | CIMIN IEC SXM / CIMIN IEC SITE CH LCF (970116604) | CT 1/0 | 2029-04-21 | none found | GCS/GIE (mixed) |
| 2025-04-29 | SA HOPITAL CLINIQUE CLAUDE BERNARD / HOPITAL-CLINIQUE CLAUDE BERNARD (570000646) | PET 1/0, gamma camera | 2029-04-28 | none found | private |
| 2025-06-05 | CH DU PENTHIEVRE ET DU POUDOUVRE / CHPP SITE LAMBALLE (220000566) | CT 1/0 | 2029-06-04 | none found | public hospital |
| 2025-07-10 | GIE COUTANCES / GIE COUTANCES (500026174) | CT 1/0 | 2029-07-09 | none found | GCS/GIE (mixed) |
| 2025-09-03 | SELAS CIMOF / SELAS CIMOF CH AUCH EN GASCOGNE (320006125) | PET 1/0, gamma camera | 2029-09-02 | none found | private |
| 2025-09-03 | SELARL SCINTIDOC / SCINTIDOC SITE HOPITAL LOZERE (480004464) | gamma camera | 2029-09-02 | none found | private |
| 2025-09-25 | GIE IMAGERIE NEWTON / CENTRE IMAGERIE NEWTON (920044849) | MRI 1/0, CT 1/0 | 2029-09-24 | none found | GCS/GIE (mixed) |
| 2025-09-29 | GIE SCANNER CARRE HAUSSMANN / CTRE IMAGERIE SCANNER CARRE HAUSSMANN (770029056) | CT 1/0 | 2029-09-28 | none found | GCS/GIE (mixed) |
| 2025-10-02 | ASSISTANCE PUBLIQUE-HOPITAUX DE PARIS / GHU APHP HU PSSD SITE MURET (930100011) | CT 1/0 | 2029-10-01 | 2026-08-04 works https://www.boamp.fr/pages/avis/?q=idweb:26-78011 "Travaux pour la création d'un nouveau scanner à l'hôpital RENE MURET" (26-39001 was an INSERM lab scanner, false) | public hospital |
| 2025-10-02 | ASSISTANCE PUBLIQUE-HOPITAUX DE PARIS / GHU APHP UPS SITE SAINTE PERINE (750100299) | CT 1/0 | 2029-10-01 | none found (26-39001 = INSERM lab "scanner multiplex", false match removed) | public hospital |
| 2025-10-14 | GIE IMAGERIE DE SAINT ANDRE DE CUBZAC / CENTRE IMAGERIE DE ST ANDRE DE CUBZAC (330068495) | MRI 1/0 | 2029-10-13 | none found | GCS/GIE (mixed) |
| 2025-12-16 | TEP DE L'EURE ET LOIR / TEP EURE ET LOIR SITE CH DREUX (280011230) | PET 1/0, gamma camera | 2029-12-15 | none found | GCS/GIE (mixed) |
| 2025-12-19 | CH MONTVAL SUR LOIR / CENTRE HOSPITALIER MONTVAL SUR LOIR (720000124) | CT 1/0 | 2029-12-18 | none found | public hospital |
| 2025-12-19 | CH SAINT NAZAIRE / SCANNER CH GUERANDE (440063758) | CT 1/0 | 2029-12-18 | none found | public hospital |
| 2025-12-30 | GIE IMAGERIE DE LA TOUR BLANCHE / GIE IMAGERIE LA TOUR BLANCHE (360009930) | MRI 1/0 | 2029-12-29 | none found | GCS/GIE (mixed) |
| 2026-01-23 | CENTRE HOSPITALIER D'EMBRUN / CENTRE HOSPITALIER D'EMBRUN (050000256) | CT 1/0 | 2030-01-22 | none found | public hospital |
| 2026-02-03 | SAS HOPITAL PRIVE SAINT-GABRIEL / HOPITAL PRIVE SAINT-GABRIEL (970302055) | CT 2/0 | 2030-02-02 | none found | private |
| 2026-04-07 | CENTRE HOSPITALIER BETHUNE BEUVRY / CH BETHUNE (620000224) | PET 1/0, gamma camera | not in file | none found | public hospital |
| 2026-04-07 | CH DE LENS / CH LENS (620000257) | PET 1/0 | 2030-04-06 | none found | public hospital |
| 2026-04-07 | CLCC OSCAR LAMBRET LILLE / CLCC OSCAR LAMBRET LILLE (590000188) | PET 1/1, gamma camera | 2030-04-06 | none found | public hospital |
| 2026-04-07 | GCS GHICL DES HOPITAUX DE L'ICL / GCS GHICL HOPITAL ST PHILIBERT (590780284) | PET 1/0, gamma camera | 2030-04-06 | none found | GCS/GIE (mixed) |
| 2026-04-09 | CH DENAIN / CH DENAIN (590000592) | PET 1/0, gamma camera | 2030-04-08 | none found | public hospital |
| 2026-04-09 | GCS MEDECINE NUCLEAIRE DES FLANDRES / GCS MEDECINE NUCLEAIRE DES FLANDRES (590074803) | PET 1/1, gamma camera | 2030-04-09 | none found | GCS/GIE (mixed) |
| 2026-04-13 | GCS CTR MEDECINE NUCLEAIRE COMPIEGNE / GCS CTR MEDECINE NUCLEAIRE COMPIEGNE (600018725) | PET 1/0, gamma camera | 2030-04-12 | none found | GCS/GIE (mixed) |
| 2026-04-13 | GCS MEDECINE NUCLEAIRE DE BEAUVAIS / GCS MEDECINE NUCLEAIRE DE BEAUVAIS (600018691) | PET 1/0 | 2030-04-12 | none found | GCS/GIE (mixed) |
| 2026-04-20 | GCS MED NUCLEAIRE BRETAGNE OCCIDENTALE / GCS MED NUCL BRET OCCI SITE CH MORLAIX (290040724) | PET 1/0, gamma camera | 2030-04-19 | none found | GCS/GIE (mixed) |
| 2026-04-20 | GCS PARTENARIAT MED NUCLEAIRE D'ARMOR / GCS PART MED NUC ARMOR SITE CH LANNION (220026918) | PET 1/0 | 2030-04-19 | none found | GCS/GIE (mixed) |

## Other countries

| Country | Signal | Public? | Tender link | Verdict |
|---|---|---|---|---|
| US (Certificate of Need, ~35 states) | State CON approval for MRI/CT/PET (e.g. North Carolina monthly "Certificates Issued" PDFs: https://info.ncdhhs.gov/DHSR/coneed/pdf/certificates/2025/CertificatesIssuedJuly2025.pdf; Georgia DCH CON tracking reports) | Yes, dated monthly lists with facility + equipment | Weak: most US hospitals are private non-profits and buy via GPOs (Vizient, Premier), no public tender. Public county/university hospitals do post RFPs, not joined. | Signal strong, tender side weak. Not measured. |
| Poland | Voivode IOWISZ opinion (Ocena celowości inwestycji) required before public money for MRI/CT/PET | No public list of opinions found (searched); some voivodes publish individual opinions in BIP | Tenders very visible (TED/BZP; e.g. Beskidzkie Centrum Onkologii CT, TED 413686-2026, 2026-06-17; many CT/MRI notices in the Viran dataset) | Tender side strong, signal side not found as a list. Not measured. |
| Belgium | Federal programming of MRI/PET/CT quotas, then regional (Wallonia/Flanders/Brussels) recognition per hospital | Partly: Royal decrees + press (RTBF on contested Brussels MRI allocation); per-hospital lists not found | Belgian hospitals tender on TED/e-Procurement | Plausible, not checked further. |
| Italy | Regional authorisation of MRI (e.g. Emilia-Romagna procedure for MRI up to 4 T), PNRR big-equipment replacement plan | Regional acts (BUR) published, per region | Mostly central regional buyers (Intercenter, Consip "Grandi apparecchiature" framework) hide hospital-level tenders | Signal exists; central purchasing hides the tender. Not measured. |
| Germany | No device-level authorisation (Großgeräteplanung abolished 1997); only Krankenhausplan beds | n/a | n/a | DEAD for this signal type (not checked live today, from known law). |
| Portugal | not checked | not checked | not checked | not checked |

## Limits

- No exact identifier: tenders never quote the ARS decision number; the join is département + name tokens + device type, then read by hand.
- Old FINESS EML file is year-end snapshots and its noautor is renumbered every year; the decision date is exact, the date of first public appearance in FINESS is only bounded by 31 Dec. The RAA gives the exact publication date but has to be read per region (PDF, 2-30 MB each).
- Only BOAMP was searched (BOAMP republishes all French above-threshold notices sent to TED, plus national notices). Purchases below the BOAMP publication threshold (MAPA < EUR 90k, which covers many small works lots) and call-offs from UGAP / UniHA / RESAH frameworks are invisible. Private radiology groups (SELARL, SAS) hold most new authorisations and do not tender.
- 2023-24 the reform converted all existing authorisations to the new regime, so new-regime "dateautor" of 2024-25 is often a conversion date, not a new device; only "En attente de mise en oeuvre" rows are clean signals.

## How to rerun

```
P=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/fr-heavy-equipment
W=/bulk2/runs/prompthack-viran/work/fr-heavy-equipment
PY=/bulk2/runs/prompthack-viran/venv/bin/python
# downloads (each in its own dir): FINESS EML history zip -> $W/finess/hist ; AMM flux -> $W/amm ; BOAMP export -> $W/boamp/imaging.json (see URLs above; BOAMP where-clause = search(objet,"IRM") OR ... for the imaging words in boamp_filter.py)
$PY -I $P/finess_eml.py $W/finess/hist/etalab-stock-eml-historique-2004-2025 $W/eml_union.csv
$PY -I $P/boamp_filter.py $W/boamp/imaging.json $W/boamp/imaging_kept.json
$PY -I $P/match.py $W/eml_union.csv $W/boamp/imaging_kept.json $W/pairs.csv      # forward pairs, old regime
$PY -I $P/rate.py $W/pairs.csv                                                    # rates
$PY -I $P/amm_parse.py $W/amm/amm-arhgos-20260505-0140.xml.gz $W/amm_imaging.csv
$PY -I $P/match_amm.py $W/amm_imaging.csv $W/pairs_boamp_classified.json $W/amm_pairs.csv x   # new regime + open predictions
$PY -I $P/reverse.py $W/pairs_boamp_classified.json $W/eml_union.csv $W/amm_imaging.csv new  # reverse check
```

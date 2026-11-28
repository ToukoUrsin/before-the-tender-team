# Radiation regulator records -> hospital tender (radiotherapy, nuclear medicine, cyclotrons)

Researcher: radiation-regulator sub-agent, 28 Nov 2026. Everything measured today unless marked "not checked".

## Verdict
PARTIAL. Spain's CSN pleno records are DEAD as a lead: they name the brand and model of the new linac/PET, so they come after the purchase (6 of 6 matched public cases: CSN record 190-461 days AFTER the TED tender, median 349). France's ASN/ASNR inspection follow-up letters WORK in a minority of cases: they quote the hospital's future project ("projet d'installation d'un nouvel accélérateur", "deuxième TEP-TDM en 2027", "remplacement du Truebeam 1 au premier trimestre 2027"). 6 dated forward pairs (3 same buyer and same object, 3 inferred), median lead 174 days; about 1 in 3 forward statements (5 of 15) is followed by an own tender we can see, because the device itself is mostly bought through UniHA / UGAP / Unicancer / RESAH.

## Rule
1. France (lead): scan every new ASNR "lettre de suite" in sectors Radiothérapie, Curiethérapie, Médecine nucléaire, Radiologie et scanographie. If one sentence has (a) a device noun (accélérateur, TEP, TEP-TDM, gamma-caméra, cyclotron, tomothérapie, bunker, scanner) with (b) a replacement/installation verb or "nouvel/deuxième/troisième" and (c) a future marker (prévu, projet, à venir, prochain(e), d'ici, a year >= the letter year), flag "project at establishment E". Expect E's own works, financing (crédit-bail) or supply tender within 0-24 months (median ~6 months in our pairs), and the device call-off in the central purchasing framework. Code: `asn_plans.py` (126 letters flagged of 954 read; many are past-tense "mise en service" letters, so a person or an extra "future only" filter must still check them).
2. Spain (not a lead): a CSN pleno item "sustitución de un acelerador marca X por ... marca Y modelo Z" means the tender is already awarded (median 349 days earlier). Use it only as a post-award signal: new installed base (model and room known) -> follow-on QA/dosimetry, maintenance and radiopharmacy purchases.

Whom to contact: the establishment named in the letter, at organisation level: its medical physics unit (service de physique médicale / radiophysique), the radiotherapy or nuclear medicine department, and the biomedical engineering and purchasing department of the hospital or of the GHT support hospital; for cancer centres (CLCC) also Unicancer Achats, which runs the accelerator framework (TED 744152-2023 / 578400-2024). Vendors must be on UniHA / UGAP / RESAH / Unicancer frameworks to win the device.

## Sources
| Source | URL | Fields used | How the date is known |
|---|---|---|---|
| ASNR (ex-ASN) medical inspection letters, 551 listing pages | https://reglementation-controle.asnr.fr/controle/actualites-du-controle/activites-medicales/lettres-de-suite-d-inspection-dans-le-domaine-medical?page=N | per teaser: "Inspection du DD/MM/YYYY", sector, establishment + town, PDF link /content/download/<id>/download_file/INSNP-<division>-<year>-<n>.pdf | Inspection date on the listing; letter date printed in the PDF ("Caen, le 3 mars 2025"). The site does not show the upload date, and the Wayback Machine has no snapshot for most PDFs (checked 21 letters: 1 snapshot). So the signal date we can defend is the letter date; the public date is letter date + an unknown lag (not checked). |
| CSN (Spain) plenary session pages 2023-2026 (147 sessions) | https://www.csn.es/csn/actas-del-pleno/<year> -> session page -> "ACTA ... firmada" PDF and "Informe ... trámite normal / simplificado" PDFs | acta item "N.N. <titular>, IRA-<n>, <town>" + text "La solicitud consiste en la sustitución de un acelerador ... por ..."; informe tables: Nombre, Localidad, IRA, Fecha Solicitud, Objeto | Session date printed in the acta header; the acta is published after signature (signature timestamp printed, e.g. "FIRMADO ELECTRÓNICAMENTE - 07/07/2025"). |
| TED (local mirror) | /bulk2/runs/prompthack-viran/ted (see its README) | buyer, title, lots, kind, pub_date | TED publication date |
| BOAMP (French official bulletin, open API) | https://boamp-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/boamp/exports/json?where=objet like "<term>" and dateparution >= date'2021-01-01' | idweb, objet, nomacheteur, dateparution, nature | dateparution. Notice URL https://www.boamp.fr/pages/avis/?q=idweb:<idweb>. Terms: accélérateur, radiothérapie, gamma caméra, TEP, tomographe, curiethérapie, scanner, scanographe, TEMP (653 notices). |

## Measured numbers
- ASNR letters harvested: 3,364 teasers (listing pages 1-260, inspections 2017-2026); 970 letters since June 2021 in the four sectors downloaded, 954 converted to text.
- Forward-statement filter (`asn_plans.py`): 126 letters flagged; stricter version with a past-tense exclusion (`asn_plans_strict.py`): 102. After reading them: about 25 are real forward projects at named establishments; the rest are past events (commissioning inspections), which also confirm the method (each new linac gets a dated ASNR "mise en service" letter).
- Forward rate (France): of 15 forward statements at public hospitals or CLCC with letter date <= June 2025, 5 were followed by an own tender of the same establishment on BOAMP/TED (2 same buyer and object, 3 inferred), 10 were not (Montluçon TEP, Chartres COREL, Poitiers, Pointe-à-Pitre, Beauvais, Troyes GCS, Tours, Vendée, Nîmes, Institut Godinot Reims "4ème bunker et un nouvel accélérateur" 2023-06-13; the device was installed anyway in at least Poitiers, Chartres COREL and Pointe-à-Pitre, so it was bought through a framework). Rate 5/15 = 33% (2/15 = 13% strong only).
- Lead (France, 6 pairs incl. Limoges): 7, 92, 117, 230, 588, 654 days from letter date; median 174 days.
- Reverse rate (France): 17 own tenders 2023-2026 for linac / PET / gamma camera / cyclotron / bunker projects by public hospitals or CLCC found in BOAMP/TED. 3 had an earlier ASNR letter of the same establishment naming the project (Martinique cyclotron, Baclesse 2023 linac, Limoges), 1 more inferred (Carcassonne): 18% (24% incl. inferred). 13 had no such sentence (Pau, ICANS bunker 7, Lyon Sud, St-Etienne x2, ICO Halcyon, Paoli Calmettes x2, Grenoble, HUS NHC, Baclesse Cyberknife, Brive, Dunkerque).
- Spain: 147 CSN sessions, 278 documents, 111 acta items with a radiotherapy / nuclear medicine device. 6 public cases matched to a TED tender for the same hospital and device: the CSN record is 190, 227, 330, 368, 402, 461 days AFTER the tender (median 349). 0 of 6 lead.

## Cases
Forward pairs (France; signal = ASNR letter date; public date not verified, see Limits):

| Signal date | Signal (establishment, quote) | Signal URL | Tender date | Tender | Days | Link type |
|---|---|---|---|---|---|---|
| 2025-12-11 (inspection 2025-11-25) | CHU Limoges (Dupuytren): "projet d'installation d'un nouvel accélérateur" | https://reglementation-controle.asnr.fr/content/download/206881/download_file/INSNP-BDX-2025-0050.pdf | 2025-12-18; relaunch 2026-02-13 | BOAMP 25-139820 "Installation d'un nouvel accélérateur à particules sur le site du CHU de Limoges" https://www.boamp.fr/pages/avis/?q=idweb:25-139820 ; BOAMP 26-15781 https://www.boamp.fr/pages/avis/?q=idweb:26-15781 | 7 / 64 | same buyer, same object |
| 2022-12-16 | Centre François Baclesse, Caen: "se prépare à renouveler un accélérateur par an" (again 2023-03-17: "changement d'accélérateurs chaque année") | https://reglementation-controle.asnr.fr/content/download/186386/download_file/INSNP-CAE-2022-0128.pdf ; https://reglementation-controle.asnr.fr/content/download/187977/download_file/INSNP-CAE-2023-0144.pdf | 2023-04-12 | TED 219840-2023 "Financement d'un accélérateur linéaire médical par crédit-bail" https://ted.europa.eu/en/notice/-/detail/219840-2023 | 117 (26 from 2nd letter) | same buyer, same object |
| 2022-06-30 (inspection 2022-06-03) | CHU Martinique: "projet de construction d'un nouveau bâtiment ... nouveau service de médecine nucléaire et un cyclotron" | https://reglementation-controle.asnr.fr/content/download/184170/download_file/INSNP-PRS-2022-0841.pdf | 2023-02-15 | TED 98136-2023 "travaux de réalisation de la production d'eau glacée du bâtiment cyclotron" https://ted.europa.eu/en/notice/-/detail/98136-2023 | 230 | same buyer, same object (works) |
| 2025-02-04 | Centre Antoine Lacassagne, Nice: remarks on "le remplacement d'accélérateurs de particules" | https://reglementation-controle.asnr.fr/content/download/202613/download_file/INSNP-MRS-2025-0570.pdf | 2025-05-07 | TED 291712-2025 "Travaux de réaménagement d'une zone de radiothérapie" https://ted.europa.eu/en/notice/-/detail/291712-2025 | 92 | inferred |
| 2022-12-16 | Centre Antoine Lacassagne, Nice: "projet à court terme le changement d'accélérateurs" | https://reglementation-controle.asnr.fr/content/download/186473/download_file/INSNP-MRS-2022-0610.pdf | 2024-07-26 | TED 452640-2024 "Travaux de modification de trois zones du service de radiothérapie" https://ted.europa.eu/en/notice/-/detail/452640-2024 | 588 | inferred |
| 2023-06-27 | CH Carcassonne: "changement de scanner à court terme, d'accélérateur à court ou moyen terme" | https://reglementation-controle.asnr.fr/content/download/190798/download_file/INSNP-MRS-2023-0590.pdf | 2025-04-11 | BOAMP 25-40732 concours de maîtrise d'oeuvre, troisième bunker de radiothérapie https://www.boamp.fr/pages/avis/?q=idweb:25-40732 | 654 | inferred |

Reverse pairs (Spain; the regulator record comes AFTER the tender, so negative lead):

| Tender date | Tender | CSN pleno date | CSN record | CSN URL | Days CSN after tender | Link type |
|---|---|---|---|---|---|---|
| 2024-04-10 | TED 210475-2024 linac for Complejo Asistencial de Soria (Hospital Santa Bárbara) | 2025-03-06 | Hospital Santa Bárbara, IRA-3601: Varian TrueBeam authorised | https://www.csn.es/documents/10182/2643286/1730+-+ACTA+-+1730_signcopy.pdf/ea595861-1164-7c1e-bf2f-0aeb1cfb3cfe | 330 | tender text names the hospital |
| 2024-06-03 | TED 324567-2024 linac for Hospital Clínico San Carlos (award 548748-2024, 2024-09-12) | 2025-07-10 | "sustitución de un acelerador Varian Clinac iX por ... Varian TrueBeam" | https://www.csn.es/documents/10182/2643286/1749+-+ACTA+1749_23-07-2025+firmada.pdf/9c9a36db-7cdd-4c1a-ac94-1bc19d2a559b | 402 | same buyer, same object |
| 2024-04-26 | TED 251996-2024 linac "con anillo" for Hospital 12 de Octubre | 2024-12-09 (acta 1724) | Clinac Unique replaced by Varian Halcyon | https://www.csn.es/documents/10182/2567023/Acta+1724_09-12-2024+firmada.pdf/6567a833-8644-d2fc-1692-707319969f39 | 227 | same buyer, same object |
| 2025-09-22 | TED 619352-2025 linac for Hospital Clínico Universitario de Valladolid | 2026-09-25 | Varian DHX replaced by Varian TrueBeam | https://www.csn.es/documents/d/portal-csn/1794-acta-publicar-firmada | 368 | tender text names the hospital |
| 2024-06-06 | TED 334966-2024 two linacs for Cuenca and Guadalajara university hospitals | 2025-09-10 | Hospital Universitario de Cuenca, IRA-3617, new radiotherapy installation | CSN acta of session 2025-09-10 (in csn_acta_items.json) | 461 | tender text names the hospital |
| 2026-03-31 | TED 221912-2026 two twin linacs for ICO Badalona | 2026-10-07 | ICO, IRA-1950: two Varian Halcyon in two new rooms | https://www.csn.es/documents/d/portal-csn/1795-acta-1795-publicar-firmada | 190 | inferred (CSN item lists IRA-1950 Hospitalet) |

## Open predictions (public now, no own tender seen on BOAMP/TED up to 27 Nov 2026)
| Letter date | Establishment | What the letter says | Expected window | URL |
|---|---|---|---|---|
| 2026-05-21 | Hôpital Nord Franche-Comté (CH Belfort-Montbéliard) | "projet de remplacement du Truebeam 1 au premier trimestre 2027" | now to Q1 2027 (works/financing tender or framework call-off): SHORT | https://reglementation-controle.asnr.fr/content/download/209424/download_file/INSNP-DJN-2026-0290.pdf |
| 2026-03-18 | Institut de Cancérologie de l'Ouest, Angers | "projet de changement de son accélérateur Truebeam" | 2026-2027; ICO tenders the financing on TED (precedent TED 80467-2025, Halcyon) | https://reglementation-controle.asnr.fr/content/download/208474/download_file/INSNP-NAN-2026-1043.pdf |
| 2026-04-17 | Groupe Hospitalier Bretagne Sud, Lorient | projects: "4ème accélérateur, changement de scanner" | 2026-2028 (bunker works first) | https://reglementation-controle.asnr.fr/content/download/209101/download_file/INSNP-NAN-2026-0739.pdf |
| 2026-06-25 | CH Avignon (Hôpital Duffaut) | "mise en route d'un deuxième TEP-TDM en 2027" | before 2027 (room works, financing, FDG supply) | https://reglementation-controle.asnr.fr/content/download/209986/download_file/INSNP-MRS-2026-0626.pdf |
| 2025-02-27 | CHRU Tours (Bretonneau) | "remplacement prochain de deux accélérateurs (Synergie et Tomothérapie)" | overdue; framework call-off likely | https://reglementation-controle.asnr.fr/content/download/202970/download_file/INSNP-OLS-2024-0760%20lettre%20de%20suite%20publi%C3%A9e.pdf |
| 2025-04-08 | CHU Nîmes / Institut de cancérologie du Gard | bunker additions "pourraient aboutir à l'attribution d'un troisième accélérateur" | 2026-2028 (needs ARS authorisation first) | https://reglementation-controle.asnr.fr/content/download/203511/download_file/INSNP-MRS-2025-0565.pdf |
| 2025-02-13 | CHD Vendée, La Roche-sur-Yon | projects: "lutetium et changement d'une gammacaméra" | overdue / framework | https://reglementation-controle.asnr.fr/content/download/202915/download_file/INSNP-NAN-2025-0711.pdf |
| inspection 2026-09-30 | Institut Bergonié, Bordeaux | effluent treatment "n'est pas adaptée à l'augmentation ... du nombre de chambres RIV" envisaged | works tender for RIV rooms / effluent tanks, 2027 | letter INSNP-BDX-2026-0007 (in asn_letters_sel.json) |

## Other countries (not checked today unless stated)
- Spain CSN: checked; open, dated, but lagging (above).
- Netherlands ANVS: Kernenergiewet decisions are searchable in the official-publications SRU API (https://repository.overheid.nl/sru, query kernenergiewet AND versneller returned 237 records, mostly laws); hospital permits not parsed: not checked.
- US: linear accelerators are licensed by state radiation programs, not NRC; NRC ADAMS covers byproduct material (HDR brachytherapy, Gamma Knife, Y-90): not checked. Canada CNSC Class II facility licences (linacs, cyclotrons): not checked. Belgium FANC, Switzerland BAG, Sweden SSM, Japan NRA: not checked. Finland STUK register is not open (see device-age-recalls.md).
- The French letters are the only source found today that quotes FUTURE plans; any regulator that publishes inspection reports in full text (France; possibly Belgium FANC, UK CQC/HSE for IR(ME)R inspections, not checked) can be scanned with the same three-part sentence rule.

## Limits
- Public date of an ASNR letter is not known: only the letter date. Limoges (+7 days from letter date) may not have been public before the tender; its relaunch (+64 days) more likely was. The Wayback Machine had 1 snapshot among 21 letters checked.
- Most French radiotherapy and PET devices are bought through UniHA / UGAP / RESAH / Unicancer frameworks: the call-off is not on BOAMP/TED, so many forward statements look like misses although the device was bought (Poitiers, Chartres COREL, Pointe-à-Pitre were installed without a visible own tender).
- BOAMP was queried with 12 terms only (word match); bunker or works tenders without those words are missed. TED mirror starts 2023.
- The 126 flagged letters were read by eye for the forward/past split; the rule still needs a past-tense filter to run unattended.
- Spain parse: pleno dates come from the acta header; some actas carry the signature date. Private hospitals excluded by name.

## How to rerun
```
# scripts: /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/radiation-regulator/
# data:    /bulk2/runs/prompthack-viran/work/radiation-regulator/{es,fr,boamp}
# 1. Spain: session pages -> PDFs -> text (done in the REPL with curl + pdftotext -raw), then
python3 -I parse_actas.py /bulk2/runs/prompthack-viran/work/radiation-regulator csn_docs.json csn_acta_items.json
python3 -I parse_csn.py   /bulk2/runs/prompthack-viran/work/radiation-regulator csn_docs.json csn_entries.json
/bulk2/runs/prompthack-viran/venv/bin/python -I ted_es.py ted_es_devices.json
# 2. France: listing pages ?page=1..260 -> asn_letters_index.json; PDFs since 2021-06 in 4 sectors -> asn_letters_sel.json; pdftotext
python3 -I asn_plans.py asn_letters_sel.json asn_plans.json      # forward-statement rule
/bulk2/runs/prompthack-viran/venv/bin/python -I ted_fr.py ted_fr_devices.json
# BOAMP: boamp_devices.json (exports API, terms listed in Sources)
```
Files: asn_letters_index.json (3,364 letters), asn_letters_sel.json (970), asn_plans.json (126 flagged), csn_acta_items.json (111), csn_entries.json, ted_es_devices.json, ted_fr_devices.json, boamp_devices.json.

# Outside Europe: equipment-grant registers that name the instrument, then the purchase

Researcher: grant-registers-world. Written 2026-11-28, all checked today unless marked "not checked".
Builds on proof/us-japan-identifiers.md (Japan JETRO works; NIH S10 gave no tender pairs) and proof/global-plans.md.

## Verdict
PARTIAL. Canada (Québec) PROVEN on a small sample: the Canada Foundation for Innovation (CFI) publishes, per round and per province, the list of funded infrastructure projects (title often names the instrument, institution, amount, dated announcement); Québec's open tender register (SEAO) then shows the purchase by the same institution or its university hospital. 14 dated pairs (2 of them a 9.4 T preclinical MRI and a micro PET/SPECT/CT), median lead 55 days (all) / 117 days (12 positive); 2 purchases were published before the announcement. Australia, US, Korea, Singapore: not proven (see "Other countries").

## Rule
When CFI publishes a John R. Evans Leaders Fund (JELF) or Innovation Fund (IF) decision whose project title names an instrument class (NMR, mass spectrometry, confocal / super-resolution microscopy, cytometry, sequencing, imaging, EEG, Raman ...), expect a purchase notice by the same institution (or its affiliated university hospital, CHU / CIUSSS) for that instrument within 0 to 8 months for JELF (median about 2 months) and 6 to 7 months for IF; Québec institutions often write "FCI" / "CFI" plus the project or item number into the tender title. For the big Innovation Fund projects expect about 7 months. Contact the institution's procurement office (SEAO notice names the contact; e.g. Concordia "Approvisionnement", CHU de Québec, INRS) and the core facility of the named lab right on the announcement day: JELF purchases are often already being quoted then.

## Sources
- CFI decision sheets (signal): one PDF per province per round, field = institution, project title, maximum CFI contribution. Québec sheets used:
  - JELF announced 2024-09-13: https://www.innovation.ca/sites/default/files/2024-09/Qu%C3%A9bec.pdf (75 projects). Date: CFI news page https://www.innovation.ca/fr/nouvelles/flje-septembre-2024 ("annoncé le 13 septembre 2024", read today via WebFetch).
  - JELF Oct 2025: https://www.innovation.ca/sites/default/files/2025-10/Qu%C3%A9bec.pdf (118 projects). Date used 2025-10-10: Université Laval news of that day "23 projets appuyés par le Fonds des leaders John-R.-Evans" https://nouvelles.ulaval.ca/2025/10/10/23-projets-appuyes-par-le-fonds-des-leaders-john-r.-evans-9fca74d5-7ce8-42f8-9f4c-6e172564f269 and UBC news https://research.ubc.ca/news/october-10-2025/jelf-2025 (URL date; CFI's own page for this round not found, so the day is from university news; the file folder proves October 2025).
  - JELF announced 2026-08-20: https://www.innovation.ca/sites/default/files/2026-07/Qu%C3%A9bec.pdf (84 projects). Date: https://www.innovation.ca/fr/nouvelles/flje-fc-aout-2026 (WebFetch: published 20 Aug 2026; lists INRS "JASMIN" project).
  - JELF 2022: https://www.innovation.ca/sites/default/files/2022-09/FCI-JELF-2022-Decisions-Quebec.pdf (73 projects; announcement day not checked).
  - Innovation Fund (IF) 2025 results, announced 2026-03-13: https://www.innovation.ca/news/innovation-fund-march-2026 (WebFetch today: "Publication date: March 13, 2026"; 92 projects, CAD 424.7M; Québec projects listed with institution, title, amount, e.g. McGill "Douglas Cerebral Imaging Centre: High Field Animal and Post-mortem imaging" CAD 4,158,712; INRS "H2-CO2 Transition" CAD 2,086,289). Same day on GlobeNewswire: https://www.globenewswire.com/news-release/2026/03/13/3255682/0/fr/ . INRS's own release followed 2026-03-16 (https://educationnewscanada.com/article/education/level/university/1/1189896/-7m-for-sustainable-solutions-that-benefit-society-three-inrs-teams-receive-funding-from-the-cfi-innovation-fund.html).
  - The same sheets exist for every province (Ontario, BC, Alberta PDFs seen at innovation.ca/sites/default/files/2025-10/*.pdf). The CFI dashboard (innovation.ca/projects-results/funded-projects-dashboard) is behind a Cloudflare challenge from both our box and the home IP; the PDFs and news pages are not.
- SEAO (tender side), Québec's official e-tendering system, open data CC-BY, OCDS JSON, monthly + weekly: https://www.donneesquebec.ca/recherche/dataset/systeme-electronique-dappel-doffres-seao . Downloaded 2024-01 to 2026-11-22 (592,953 releases, 283,860 procedures). Fields: ocid, buyer, tender.title, tenderPeriod.startDate (publication date), procurementMethodDetails ("Avis d'appel d'offres" = open tender; "sur invitation"; "Contrat de gré à gré" = direct award, published after signature), award value, notice URL (seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=...). Covers universities, CHUs/CIUSSS (Santé Québec), research institutes.
- CanadaBuys open data (federal only): https://canadabuys.canada.ca/opendata/pub/tenderNoticeComplete-avisAppelOffresComplet.csv — 31,635 notices since 2022-08-08, only 1 mentions CFI; universities (MERX, Bonfire) are not in it. Not useful for this signal.

## Measured numbers
- SEAO procedures whose title cites FCI / CFI / JELF / "Fondation canadienne pour l'innovation": 140 (2015 to 2026, 20 buyers; McGill 61, U. de Montréal 21, INRS 20, Concordia 14). So in Québec the tender itself often names the grant: link type "tender text names the signal". Most are lab renovation works (themselves an early signal of the instrument), the rest equipment. File: grant-registers-world/seao_fci.csv.
- CFI Québec JELF projects with an instrument word in the title: 2022: 21 of 73; 2024-09: 15 of 75; 2025-10: 32 of 118; 2026-08: 21 of 84.
- Hand-checked matches with a later SEAO purchase by the same institution for the same object: 2024-09 round 1 of 15; 2025-10 round 6 of 32 (19%); 2026-08 round 3 of 21 after only 3 months. Floor, not a rate: many JELF items (CAD 80k to 800k with partner money) fall under the open-tender threshold, are bought through hospital foundations, or are sole-sourced.
- IF 2025 (2026-03-13), Québec-led projects: 31. Hand-checked SEAO purchase by 2026-11-22: 3 (Douglas 9.4 T MRI; INRS H2/CO2 items; plus weaker UQAT/ETS/INRS candidates not counted).
- Lead (14 pairs below): median 55 days; 12 positive pairs median 117 days; 2 purchases published 1 and 4 days before the announcement (the decision was internal earlier). Open / invitation tenders only (8): -1, 28, 35, 63, 171, 236, 405 days and the PET re-issue. IF (big projects) leads 200 to 228 days; JELF (small) 0 to 2 months.
- Dates of SEAO notices come from the official open-data field tenderPeriod.startDate (publication date); the SEAO web pages are a JavaScript app and could not be read by our fetcher, so the notice URLs were not opened today.

## Cases
| Signal date | Signal (CFI, institution, project) | Tender date | Tender (SEAO) | Days | Link type |
|---|---|---|---|---|---|
| 2025-10-10 | JELF Québec sheet https://www.innovation.ca/sites/default/files/2025-10/Qu%C3%A9bec.pdf — Concordia, "CARBON: Cryo-NMR for Accelerated Research ...", CAD 791,581 | 2026-03-30 (open tender); award 2026-09-10 CAD 1,422,458 | "Acquisition et installation d'un spectromètre RMN 500 MHz équipé d'une sonde cryogénique" https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=bda4ba37-b24d-4a21-9301-3658d3b4072b (award: ItemId=b8f3ab6b-603a-4c33-86ce-fc3b8b458034) | 171 | same buyer + same object (cryo-probe NMR) |
| 2024-09-13 | JELF Québec sheet https://www.innovation.ca/sites/default/files/2024-09/Qu%C3%A9bec.pdf — McGill, "... Emerging Zoonotic Human Pathogens using Super-resolution Microscopy", CAD 553,482 | 2024-11-15 (open tender), award value CAD 906,669 | "Super-Resolution Fluorescence Microscope" https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=a38c8d01-36b4-4b64-864e-5f4601206f34 | 63 | same buyer + same object (inferred: McGill has several imaging projects) |
| 2026-03-13 | IF 2025 https://www.innovation.ca/news/innovation-fund-march-2026 — McGill "Douglas Cerebral Imaging Centre: High Field Animal and Post-mortem imaging", CAD 4,158,712 | 2026-10-27 (direct award) CAD 6,816,060 | Santé Québec Ouest-de-l'Île-de-Montréal (runs the Douglas institute): "ACQUISITION D'UN SYSTÈME D'IMAGERIE PAR RÉSONANCE MAGNÉTIQUE (IRM) BIOSPEC 94/30" https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=bd13ba8f-349c-448a-88a8-1e6074eea9ff | 228 | same object (high-field animal MRI = 9.4 T BioSpec), affiliated hospital buys |
| 2026-08-20 | JELF sheet https://www.innovation.ca/sites/default/files/2026-07/Qu%C3%A9bec.pdf — Université Laval "Preclinical Molecular Imaging Core Facility", CAD 526,222 | 2026-09-24 (open tender), re-issued 2026-10-30 | CHU de Québec – Université Laval: "Système d'imagerie préclinique micro PET/SPECT/CT avec un système d'anesthésie animale" https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=2568ed60-1fe2-42a1-81e0-e69be1a5dff7 (re-issue ItemId=38bf3db0-ac4c-4540-b2b0-4233529d9e68) | 35 | same object, affiliated hospital buys |
| 2026-03-13 | IF 2025, INRS "H2-CO2 Transition: un nouveau laboratoire ... pour le captage et le stockage des gaz", CAD 2,086,289 | 2026-09-29 (direct award) CAD 1,216,976 | INRS "FCI 13.2 - Perméamètre à l'H2 et au CO2" https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=81d8f15b-6f11-4591-af80-292ee2649dca | 200 | tender names FCI + same object (inferred: INRS's "FCI 13.x" item numbering already appears in 2023, so it may be an older CFI project) |
| 2026-03-13 | same | 2026-10-02 (direct award) CAD 127,968 | INRS "FCI 13.10 - Analyseur isotopique du CO2" https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=7a06d09f-8338-4273-b520-4852e58b159f | 203 | inferred, as above |
| 2026-08-20 | JELF Aug 2026, INRS "JASMIN - Laboratoire Jumelé ..." CAD 149,786 https://www.innovation.ca/fr/nouvelles/flje-fc-aout-2026 | 2026-09-17 (invitation tender) CAD 26,659 | INRS "FCI JASMIN équipement photo" https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=ee057c99-b0dc-418b-80a4-5db4b0412da7 | 28 | exact shared identifier (project acronym in tender title) |
| 2026-08-20 | JELF sheet https://www.innovation.ca/sites/default/files/2026-07/Qu%C3%A9bec.pdf — UQAC "Microscopie confocal RAMAN ...", CAD 100,000 | 2026-10-02 (direct award) CAD 412,798 | "Mise à jour et acquisition d'un spectromètre Raman" https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=9b0d76de-fd49-4037-969a-e757bbf83688 | 43 | same buyer + same object |
| 2026-08-20 | same sheet — U. de Montréal "Viral Uncoating ... Super-resolution Cryo-correlative Microscopy", CAD 330,000 | 2026-10-06 (direct award) CAD 105,000 | "Acquisition d'un microscope à super-résolution usagé ONI Nanoimager S" https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=c2b51618-bcfb-4a8f-87cf-9441031cf99a | 47 | inferred (same buyer, same instrument class) |
| 2025-10-10 | 2025-10 sheet — Laval "Hybrid stereo-electroencephalography in drug-resistant focal epilepsy", CAD 199,986 | 2025-10-24 (direct award, CHU de Québec) CAD 402,666 | "STÉRÉO-ÉLECTROENCÉPHALOGRAPHIE (SEEG) HYBRIDE" https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=0241dd95-9031-4cdc-b963-0d9e4ad9f3a1 | 14 | same object, affiliated hospital buys (title nearly identical) |
| 2025-10-10 | 2025-10 sheet — Laval "Analyse dynamique de la mitochondrie par imagerie confocale à haut débit et haute résolution", CAD 310,000 | 2025-10-06 (direct award, CHU de Québec) CAD 633,926 | "Microscope confocal à haut débit et haute résolution" https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=f18b1b4e-8b78-4260-a506-a6089d93596b | -4 | same object (identical words) — purchase BEFORE announcement |
| 2025-10-10 | 2025-10 sheet — Polytechnique "Advanced Lunar and Extreme Robotics Laboratory (ALERT)", CAD 125,000 | 2025-10-09 (open tender); award 2026-04-02 CAD 229,420 | "Acquisition d'une infrastructure de laboratoire de robotique lunaire et d'environnements extrêmes" https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=6a20d24d-6b2e-40ae-bb60-3504bf907ab9 | -1 | same buyer + same object — tender BEFORE announcement |
| 2025-10-10 | 2025-10 sheet — Laval "Single-cell high-throughput proteomics ... pediatric oncology", CAD 175,533 | 2026-06-03 (open tender, CHU de Québec) CAD 788,367 | "Spectromètre de masse en tandem à chromatographe liquide (LC-MS/MS)" https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=c3ca30d7-49db-46c5-aea0-f0895f9752e8 | 236 | inferred |
| 2025-10-10 | 2025-10 sheet — Sherbrooke "Systèmes de chromatographie ionique pour la décontamination des sols ...", CAD 99,001 | 2026-11-19 (invitation tender) CAD 45,287 | "Acquisition d'équipements ... pour l'analyse chimique et la chromatographie ionique" https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=1033976b-9f32-4f87-b2de-57a502960511 | 405 | same buyer + same object |

Hospital / medtech-relevant SEAO tenders that cite the CFI in the title (signal side not matched to a decision sheet yet): CIUSSS Est-de-l'Île-de-Montréal, "système de nucléofection ... (projet financé par la FCI)", open tender 2024-02-29, CAD 677,989; Hôpital Maisonneuve-Rosemont research centre, "station de culture cellulaire hypoxique ... (projet financé par la FCI)", open tender 2026-07-10, CAD 209,454; IUCPQ (Laval cardiology/pneumology institute) "Infrastructure de recherche - FCI", open tender 2025-11-13, CAD 173,080.

## Open predictions (public now, no SEAO purchase found by 2026-11-22)
IF 2025, announced 2026-03-13 (https://www.innovation.ca/news/innovation-fund-march-2026). Measured IF lead 200 to 228 days, so the window is NOW to about April 2027 — short lead:
- McGill "Imaging Parkinson's Disease Across Scales", CAD 6,492,693 (imaging: PET/MRI/microscopy class).
- McGill "McGill Platform for Neuroinflammation Research (MPNIR)", CAD 5,531,670.
- McGill (with MUHC, Polytechnique, Sherbrooke) "BRAVO: biofabrication for organoids", CAD 6,056,914 (bioprinters, bioreactors, imaging).
- Université de Montréal (with IRCM) "OPTICS: Ophthalmology Platform Towards Innovation in Clinical Solutions", CAD 3,688,610 (ophthalmic imaging, OCT).
- Université Laval (with CIUSSS Capitale-Nationale) "The Canadian Optogenetics and Vectorology Foundry", CAD 3,720,000.
- Université Laval "Vascos: bone-derived factors ... vascular alterations", CAD 2,110,000; McGill "CONNECT: cell-cell communication networks in immune health", CAD 2,580,090 (cytometry / single-cell class).
- Université de Montréal "Measuring Energy and Time in All Regimes for Materials Discovery", CAD 10,944,434; INRS "Advanced Characterization Tools Enabling High Temporal- and Spatial-Resolution", CAD 3,214,433.
JELF Québec, announced 2026-08-20 (sheet above); window 2026-09 to about 2027-04:
- McGill "An Integrated MS Platform for Multi-modal Metabolomics", CAD 337,166 (mass spectrometer).
- U. de Montréal "High-resolution Spatiotemporal Live Imaging ... Collective Cell Migration", CAD 400,000.
- McGill "Innovative Imaging of Brain Activity Patterns in Memory Networks", CAD 402,401; "Low-cost Imaging Biomarkers for Point-of-care Assessment of Neurodegeneration", CAD 190,986; "Whole-brain-hemisphere Cryosectioning for Spatially Resolved Transcriptomics and Proteomics", CAD 220,933.
- Université de Sherbrooke "Plateforme intégrée pour la caractérisation opérando des matériaux ...", CAD 530,000; "Next-generation RNA Vector Platforms for Precision Immunotherapy", CAD 481,820.
- U. de Montréal "Mass Spectrometry Imaging Suite", CAD 534,656 (a MALDI MSI direct award by UdeM is already on SEAO 2026-07-07; may be this project bought early).
Count: 17 open predictions (9 IF, 8 JELF). Weak SEAO candidates not counted as matches: UQAT FEG-SEM open tender 2026-07-07 and PGA-GC-MS/MS open tender 2026-11-20 (UQAT IF project "EMiRCo"?), ETS microscope CAD 956,394 2026-11-09, INRS cryogenic optical system 2026-08-20.

## Other countries
- Canada, other provinces: the same CFI province sheets exist (Ontario, BC, Alberta ... same URL pattern). Tender side is not open data: universities post on MERX (e.g. University of Waterloo "Field Emission Scanning Electron Microscope with nanomanipulators - CFI", https://www.merx.com/oupma/uwaterloo/solicitations/Field-Emission-Scanning-Electron-Microscope-with-nanomanipulators-CFI/0000151480 — tender title names CFI; date not checked) and Bonfire. CanadaBuys open data is federal only. Not measured.
- Australia: ARC Data Portal API works without a key (https://dataportal.arc.gov.au/NCGP/API/grants?filter=%22Linkage%20Infrastructure,%20Equipment%20and%20Facilities%22 → 1,508 LIEF grants, fields: code, admin organisation, summary naming the equipment, funding-commencement-year). Tender side: AusTender covers federal agencies only; universities buy on their own portals (VendorPanel, TenderLink), not open. The ARC also publishes a dated selection report per round (e.g. https://www.arc.gov.au/linkage-infrastructure-equipment-and-facilities-selection-report-funding-commencing-2025). Pairs: not checked (no open tender register for universities).
- United States: NSF awards API works (MRI awards with title, institution, date). The NSF MRI program page (https://new.nsf.gov/funding/opportunities/mri-major-research-instrumentation-program, per search snippet today, not opened) says FY2025 proposals are still in review and no 2025 deadlines were held, so the flow of new MRI awards is thin right now. 4 web searches for an MRI-funded bid at a public university (incl. Texas ESBD) found none; the earlier NIH S10 attempt also found none. Fails for lack of an open, searchable university bid register (Texas ESBD is a JS app; not scraped).
- Japan: KAKEN not checked; JETRO pairs are in proof/us-japan-identifiers.md.
- Korea: ZEUS / NFEC equipment review (도입심의, threshold raised to KRW 300m in 2026 per press) is not public per item; registration happens after purchase. Not checked further.
- Singapore: not checked.

## Limits
- Small sample (14 pairs), one province. Link is title/object match, not a shared code, except INRS JASMIN (acronym) and the many "FCI" mentions.
- Signal day for the Oct 2025 round comes from university news (2025-10-10), not CFI's page.
- Direct-award ("gré à gré") notices are published after the contract; for those the supplier had to be in before the announcement. JELF purchases are often pre-quoted (CFI asks for quotes in the application), so lead time is short or negative.
- SEAO monthly file for Aug 2025 is truncated in our copy (parallel download collision), so a few Aug 2025 notices are missing.
- Keyword matcher (match_qc.py) is noisy; every case above was read by hand from the titles.

## How to rerun
```
S=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/grant-registers-world
W=/bulk2/runs/prompthack-viran/work/grant-registers-world
cd $W/seao && xargs -P4 -n1 curl -sSLO < $S/seao_urls.txt     # SEAO open data, then: cd ~
python3 -I $S/seao_parse.py $W/seao $W/seao_releases.jsonl
/bulk2/runs/prompthack-viran/venv/bin/python -I $S/seao_fci.py $W/seao_releases.jsonl      # -> seao_fci.csv (tenders citing CFI)
# CFI sheets: curl -o $W/cfi/qc_2025-10.pdf https://www.innovation.ca/sites/default/files/2025-10/Qu%C3%A9bec.pdf ; pdftotext -layout ...
python3 -I $S/cfi_parse.py $W/cfi $S/cfi_qc_projects.json
/bulk2/runs/prompthack-viran/venv/bin/python -I $S/match_qc.py $W/seao_releases.jsonl $S/cfi_qc_projects.json $S/qc_pairs_raw.json
```

## Summary table
| Country | Register (signal) | Tender portal | Pairs | Median lead |
|---|---|---|---|---|
| Canada (Québec) | CFI JELF / IF decision lists | SEAO open data | 14 | 55 d (117 d positive only) |
| Canada (other provinces) | same CFI sheets | MERX / Bonfire (not open) | 0 measured | – |
| Australia | ARC LIEF (API) | university portals, not open | not checked | – |
| United States | NSF MRI / NIH S10 (APIs) | none open | 0 | – |
| Japan | (JETRO pre-tender notices, other file) | JETRO | 291 (other file) | 56 / 131 d |
| Korea | ZEUS / NFEC | KONEPS | not checked | – |
| Singapore | NRF | GeBIZ | not checked | – |

## Why Québec works and how to find the next one (playbook)
A grant register only becomes a tender signal where (1) the grant list names the instrument and is dated, and (2) the buyer's tenders are open data. Québec has both (CFI lists + SEAO OCDS, and Québec institutions write "FCI" into titles). Same test for other places: Spain (AEI equipment calls + PLACSP open data), Colombia (SECOP), Chile (Mercado Público API), Brazil (PNCP API) have open tender data; pair them with their national equipment-grant lists. Not checked here.

# France: ANR / EquipEx+ / PEPR identifiers quoted in instrument tenders

Researcher run 28 Nov 2026 (about 40 min). Everything below was checked today unless marked "not checked".

## Verdict
PARTIAL. The link is real and exact: tenders quote ANR codes or name the EquipEx+/PEPR project, and ANR's winner lists carry a defensible public date. But the lead is a funding decision 1 to 5 years ahead (EquipEx+ median 1,020 days, n=13), and fewer than one French tender in a thousand quotes a code. It is a watchlist of funded labs, not a timing signal. The one short-lead case is a new PEPR project: winner list public 8 Jan 2026, tender 5 Jul 2026 (178 days).

## Rule
1. When ANR publishes a selection list for an equipment-type France 2030 action (EquipEx+/ESR, PEPR `PE**`, exploratory PEPR `EX**`, national biology/health infrastructures `INBS`), add every project to the watchlist with the list's publication date as the signal date. Expect instrument tenders by the coordinator and partner labs from about 6 months (new PEPR) to 5 years (EquipEx+) later, most of them 1 to 3 years out.
2. A tender is matched when its text quotes the exact code `ANR-NN-AAAA-NNNN` (exact identifier) or says "Equipex+ <ACRONYM>" / "PEPR <ACRONYM>" (tender names project).

Whom to contact: the coordinator institution named in the ANR selection list and in the ANR partner file (`...-partenaires.csv`), i.e. the university or CNRS regional delegation's procurement office and the platform or lab that owns the project. Organisations only.

## Sources
- **Signal, EquipEx+ (ESR, 53 projects, codes ANR-21-ESRE-00NN).** ANR press release "Annonce des résultats de l'AMI Equipements Structurants pour la Recherche (ESR : EquipEx+)", https://anr.fr/fileadmin/aap/2020/selection/ia-ami-esr-CP-resultats.pdf. Date: the document is headed "Le 18 décembre 2020", and the server sends `Last-Modified: Fri, 18 Dec 2020 15:48:52 GMT` (checked today). Every project cited below (ALADIN, CONTINUUM, NANOFUTUR, FASUM, MARMOR, TIRREX, IMF-NMR, HIPE, MesoNET, e-DIAMANT, IDEC) is named in it (checked with pdftotext).
- **Signal, PEPR Santé numérique 2024 call.** List of selected projects https://anr.fr/fileadmin/aap/2024/france2030-aap-pepr-sante-num-2024-projets-selectionnes.pdf, linked from https://anr.fr/fr/detail/call/pepr-santenum-appel-a-projets-sante-num-sante-numerique-2024/ as "Liste des projets sélectionnés – décembre 2025". The PDF's CreationDate and HTTP Last-Modified are both 8 Jan 2026. Wayback snapshot from 2026-02-04: http://web.archive.org/web/20260204145049/https://anr.fr/fileadmin/aap/2024/france2030-aap-pepr-sante-num-2024-projets-selectionnes.pdf. The PDF is a scanned image, so INSIDE being on it is **not checked**. ANR open data does list ANR-25-PESN-0007 "INSIDE" with start 2026-05-01.
- **Register, all projects with codes.** data.gouv.fr "ANR_02 Projets ANR DGPIE" (France 2030/PIA, 2,818 projects), https://static.data.gouv.fr/resources/anr-02-projets-anr-dgpie-detail-des-projets-et-des-partenaires/20261101-235329/anr-dgpie-depuis-2010-projets-finances-20261102-projets.csv. Fields used: `Projet.Code_Decision`, `Projet.Date_debut`, `Action.Titre.Francais` (action code), `Projet.Acronyme`, `Projet.Aide_allouee`. Also "ANR_01 DGDS" (27,036 regular ANR projects), https://static.data.gouv.fr/resources/anr-01-projets-anr-dos-et-dgds-detail-des-projets-et-des-partenaires/20261101-232222/anr-dgds-depuis-2010-projets-finances-20261102-projets.csv. The register holds a project start date, not a decision date or publication date, so the signal date comes from the ANR selection list or press release.
- **Tenders.** BOAMP open API, https://www.boamp.fr/api/explore/v2.1/catalog/datasets/boamp/ (exports for search("ANR"), "PEPR", "ESRE", "CPER", "France 2030", "équipement d'excellence": 7,376 notices, plus 854 per-acronym queries). TED search API (FT~"ANR" / "PEPR" / "France 2030", buyer FRA: 392 notices). Viran's dataset (`documents.parquet`, `notices.parquet`).

## Measured numbers
- **Exact code in the tender text:** 10 tender notices in BOAMP and TED, 2015 to 2026, carry a valid ANR code (9 distinct codes; every one is found in the ANR register). In Viran's 55k documents: 0 French documents with an ANR code. 15 French documents name EquipEx, CPER 2021-2027 or France 2030.
- **Matched pairs (BOAMP+TED, exact code or "Equipex/PEPR <acronym>"):** 23 unique competition notices, 16 projects. One acronym match ("Equipements", CSTB) is a false positive and is dropped. The others were checked by reading the titles.
- **EquipEx+ (signal 18 Dec 2020), 13 tender pairs verified by title or text:** median **1,020 days**, min 415, max 1,800. 0 of 13 within one year.
- **Rate, EquipEx+:** 11 of 53 projects (21%) have at least one BOAMP tender that names the project in its title or text. This is a lower bound: the code usually sits in the tender documents (DCE), which BOAMP does not index. There is no denominator for misses on the tender side: thousands of French lab-instrument tenders a year name no funding source at all.
- **Short lead:** 1 case under one year, the PEPR INSIDE indenter (178 days from the selection list).
- **Acronym search is unusable on its own:** 362 of 854 France 2030 projects get BOAMP hits on the bare acronym, mostly noise (COLLECTIF, SYNERGIE, CINEMA). Matching needs the code, or the acronym next to "Equipex"/"PEPR".

## Cases
Signal date for EquipEx+ = 2020-12-18 (press release above, https://anr.fr/fileadmin/aap/2020/selection/ia-ami-esr-CP-resultats.pdf). BOAMP URL form: https://www.boamp.fr/pages/avis/?q=idweb:<id>.

| # | Project / code | Signal date, URL | Tender (buyer, object) | Tender date, URL | Days | Link type |
|---|---|---|---|---|---|---|
| 1 | ALADIN, ANR-21-ESRE-0021 | 2020-12-18, ESR press release | INSA Toulouse, automated analyser for biomolecules | 2023-09-13, https://www.boamp.fr/pages/avis/?q=idweb:23-126100 (TED/JOUE notice) | 999 | exact code ("Projet Equipex ALADIN ANR-21-ESRE-0021") |
| 2 | NANOFUTUR, ANR-21-ESRE-0012 | 2020-12-18 | CNRS, five molecular beam epitaxy systems "dans le cadre de l'equipex+ NANOFUTUR" | 2022-02-06, https://www.boamp.fr/pages/avis/?q=idweb:21-159390 | 415 | tender names project |
| 3 | CONTINUUM, ANR-21-ESRE-0030 | 2020-12-18 | Université de Lille, fixed and portable eye trackers "Equipex+ CONTINUUM et CPER ENHANCE" | 2022-06-18, https://www.boamp.fr/pages/avis/?q=idweb:22-84545 | 547 | tender names project |
| 4 | CONTINUUM, ANR-21-ESRE-0030 | 2020-12-18 | UTBM, immersive stereoscopic visualisation system | 2025-11-22, https://www.boamp.fr/pages/avis/?q=idweb:25-128804 | 1,800 | exact code |
| 5 | MesoNET, ANR-21-ESRE-0051 | 2020-12-18 | Université de Lille, supercomputer and maintenance | 2022-10-21, https://www.boamp.fr/pages/avis/?q=idweb:22-140369 | 672 | tender names project (acronym in title) |
| 6 | e-DIAMANT, ANR-21-ESRE-0031 | 2020-12-18 | Université de Rennes 1, electron lithography module for an SEM | 2023-07-07, https://www.boamp.fr/pages/avis/?q=idweb:23-96452 | 931 | tender names project (acronym in title) |
| 7 | MARMOR, ANR-21-ESRE-0020 | 2020-12-18 | IRD, eight acoustic drifting floats (Géoazur) | 2023-08-02, https://www.boamp.fr/pages/avis/?q=idweb:23-109310 | 957 | tender names project |
| 8 | FASUM, ANR-21-ESRE-0027 | 2020-12-18 | Université Grenoble Alpes, low-temperature superconducting magnet "pour le projet FASUM" | 2023-10-04, https://www.boamp.fr/pages/avis/?q=idweb:23-136575 | 1,020 | tender names project |
| 9 | HIPE, ANR-21-ESRE-0004 | 2020-12-18 | Aix-Marseille Université (the coordinator), mobile platform for the HIPE Human Lab | 2024-11-06, https://www.boamp.fr/pages/avis/?q=idweb:24-125459 | 1,419 | same buyer and named project |
| 10 | TIRREX, ANR-21-ESRE-0015 | 2020-12-18 | CNRS Centre Limousin Poitou-Charentes, robot cell with four industrial robots | 2025-02-25, https://ted.europa.eu/en/notice/-/detail/125232-2025 | 1,530 | tender names project |
| 11 | IMF-NMR (EquipEx+) | 2020-12-18 | ENS-PSL, cryogenic NMR probes and cooling system ("projet France 2030 Equipex+/ESR IMF-NMR") | 2025-07-31, https://www.boamp.fr/pages/avis/?q=idweb:25-87164 | 1,686 | tender names project |
| 12 | MARMOR, ANR-21-ESRE-0020 | 2020-12-18 | CNRS DR17, seafloor geodetic positioning system "EQUIPEX MARMOR" | 2025-08-21, https://www.boamp.fr/pages/avis/?q=idweb:25-93584 | 1,707 | tender names project |
| 13 | TIRREX, ANR-21-ESRE-0015 | 2020-12-18 | CNRS DR17, large cable-driven parallel robot "TIRREX-XXL" | 2025-10-23, https://www.boamp.fr/pages/avis/?q=idweb:25-117999 | 1,770 | tender names project |
| 14 | TIRREX + ROBOTEX (medtech) | 2020-12-18 | Université de Montpellier, bimanual robotic assistance platform for orthopaedics | 2026-08-26, https://ted.europa.eu/en/notice/-/detail/587940-2026 and https://www.boamp.fr/pages/avis/?q=idweb:26-83013 (in Viran's dataset) | 2,077 | tender names project (DCE text) |
| 15 | INSIDE, ANR-25-PESN-0007 (PEPR Santé numérique) | 2026-01-08, selection list PDF (Last-Modified; Wayback 2026-02-04) | UCBL Lyon 1, instrumented indenter ("Le projet PEPR INSIDE ... prothèse implantée") | 2026-07-05, https://www.boamp.fr/pages/avis/?q=idweb:26-66137 ; TED https://ted.europa.eu/en/notice/-/detail/463114-2026 (2026-07-06) | 178 | tender names project; INSIDE on the PDF list not checked (scanned image) |
| 16 | NF-Plateforme XG, ANR-22-PEFT-0011 (PEPR 5G) | start 2023-05-01 (register; publication date not checked) | CNRS Aquitaine, microwave equipment | 2026-07-01, https://ted.europa.eu/en/notice/-/detail/451402-2026 | 1,157 from start | tender names project |
| 17 | CISAM+, ANR-21-EXES-0001 (ExcellencES, not EquipEx) | start 2022-01-03 (publication date not checked) | Aix-Marseille Université, advanced-oxidation reactor | 2024-06-13, https://ted.europa.eu/en/notice/-/detail/349787-2024 | 892 from start | exact code |
| 18 | AnaEE, ANR-24-INBS-0001 | start 2024-09-01 (publication date not checked) | CNRS DR13, overhead crane for a lysimeter platform | 2026-09-30, https://www.boamp.fr/pages/avis/?q=idweb:26-94130 | 759 from start | exact code |
| 19 | MoCHy, ANR-24-MAFM-0003 | start 2025-01-01 (publication date not checked) | Ifremer, pressurisation system | 2026-05-28, https://ted.europa.eu/en/notice/-/detail/366585-2026 | 512 from start | exact code |
| 20 | REALCAT (EquipEx 2011), ANR-11-EQPX-0037 | start 2012-06-01 | Université Lille 1, high-throughput catalyst surface characterisation ("financé par l'ANR ... Equipex REALCAT") | 2015-04-30, https://www.boamp.fr/pages/avis/?q=idweb:15-67099 | 1,063 from start | tender names project |

All pairs, with lead from the register start date: `/bulk2/runs/prompthack-viran/work/fr-anr-equipex/matched.csv`.

## Open predictions
The register gives no equipment budget, so the forward list is "funded, no tender found", not "tender due". France 2030 projects from the 2025-26 editions with at least EUR 1.5m and an instrument or health theme, with no BOAMP tender naming them yet (acronym in title, checked today):
- PEPR Santé numérique: ANR-25-PESN-0008 INTERACTION (integrated cardiac electrophysiology and imaging, EUR 1.55m, start 2026-05-01); PESN-0001 BRAINMIT (brain microstructure twins, EUR 1.6m); PESN-0006 FM4L (optical twin, leukaemia, EUR 1.55m). By analogy with INSIDE (tender 2 months after start), the window is now to mid-2027.
- Exploratory PEPR organ-on-chip (EXME, start 2026-04-01): NeMOCHIP EUR 2.42m, SOFTER EUR 2.38m, ON-CHIP EUR 2.34m, MICROCOSM EUR 2.0m, MOHICAN EUR 1.63m. These are microfluidics and imaging lab buyers; window 2026-2028.
- PEPR biotherapies (PEBI, start Sep/Oct 2026): MONO-CHEM EUR 3.0m, IceTherapies EUR 2.7m.
- PEPR robotics (PERO, start 2025-11-01): PERSEO, DRMI, MINIRO, HAMMER, EUR 3.0 to 3.3m each.

That makes 17 projects with an instrument or health theme (65 at EUR 1.5m or more). Full list: `python3 -I forward.py`. None is a short-lead prediction with a hard date.

## Other countries (not checked today unless stated)
- Germany: DFG Großgeräte (Art. 91b) and DFG project numbers in tenders; another researcher has it (`dfg-instruments`).
- EU: ERC/Horizon grant agreement numbers in tenders (CORDIS has the signature date); see `erc-horizon-instruments`.
- US: NSF MRI award numbers (NSF award search gives the award date) quoted in university bids. NIH S10 instrument grants (RePORTER).
- Japan: KAKENHI or JST grant numbers rarely appear in university procurement notices (not checked).
- The same pattern (national grant code quoted in an EU-funded tender's BT-5010 field) is what `first-build/id_census.py` harvests.

## Limits
- The ANR open data has no decision or publication date. The signal date has to come from ANR's selection lists and press releases, one call at a time.
- Most tenders put the code in the DCE (consultation documents), not in the BOAMP/TED notice. BOAMP full-text search tokenises "ANR-21-ESRE" loosely ("EquipEx" matches 486k notices), so retrieval goes through exports plus a local regex.
- Leads are long and spread out: EquipEx+ money is spent over 5+ years. Timing value is low; the value is knowing which lab will buy which class of instrument.
- Funding decisions in general are on the "already known" list, so this adds identifier-exact matching, not a new source.
- Variant seen but **not checked**: Rennes tenders quote CPER 2021-2027 phase numbers ("CPER B2S – Phase 5", "CPER Space Tech Drone Tech Phase 4", BOAMP 26-58624, 26-55866). If the Région Bretagne programming committee publishes each phase before the tender, that would be a shorter-lead signal.

## How to rerun
Scripts are in `/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/fr-anr-equipex/`; data is in `/bulk2/runs/prompthack-viran/work/fr-anr-equipex/`.
```
W=/bulk2/runs/prompthack-viran/work/fr-anr-equipex; S=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/fr-anr-equipex
# ANR register
curl -s -o $W/anr/dgpie.csv <ANR_02 projets csv URL above>; curl -s -o $W/anr/dgds.csv <ANR_01 projets csv URL above>
# BOAMP exports (one per term), e.g.
curl -s -G https://www.boamp.fr/api/explore/v2.1/catalog/datasets/boamp/exports/json --data-urlencode 'where=search("ANR")' -o $W/boamp/anr.json
# TED (rate-limited, cached)
python3 -I $S/tedfetch.py 'anr=FT~"ANR" AND buyer-country=FRA AND publication-date>=20190101' 'pepr=FT~"PEPR" AND buyer-country=FRA AND publication-date>=20190101' 'f2030=FT~"France 2030" AND buyer-country=FRA AND publication-date>=20210101'
python3 -I $S/harvest.py      # exact ANR codes in BOAMP
python3 -I $S/match.py        # codes + "Equipex/PEPR <acronym>" over BOAMP+TED -> $W/matched.csv
python3 -I $S/acrscan.py && python3 -I $S/acrsum.py   # per-project BOAMP search (rate estimate)
python3 -I $S/forward.py      # open predictions
(cd /tmp && /bulk2/runs/prompthack-viran/venv/bin/python -I $S/viran.py)   # Viran's documents
```

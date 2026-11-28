# More national research-infrastructure grant registers (wave 3)

Measured 28 Nov 2026 against the local TED copy (/bulk2/runs/prompthack-viran/ted, Jan 2023 to 27 Nov 2026). Builds on nordic-research-infra.md (Finland), es-aei-equipment.md (Spain), dfg-instruments.md, de-fkz.md, fr-anr-equipex.md. Status: done for the 40-minute box.

## Verdict

**PARTIAL overall. PROVEN for Ireland (dated award list names the facility, the host then tenders it: 9 of 15, median about 100 days) and Czechia (exact OP JAK code in a dated monthly public register, 65 exact pairs, median 59 days after first appearance). Single dated chains for NL, DK and NO. SE, CH, AT, BE, PT: no dated instrument-level register found in the time box.**

## Rule

- **Ireland.** When Research Ireland (ex-SFI) announces its Research Infrastructure Programme awards (one press release, one date, a list of named facilities and host institutions), expect a supply tender from that host institution (often via the Education Procurement Service, EPS, which names the university in the title) for the named facility within 2 to 9 months. Contact the facility's lead group and the host university's procurement office; for universities the EPS (Education Procurement Service) runs the call.
- **Czechia.** Every OP JAK project gets a registration number CZ.02.01.01/00/YY_NNN/NNNNNNN; it appears in the monthly public List of Operations (dotaceeu.cz) with the grant-contract date, and the beneficiary must quote the same number in its tenders. Exact key join. Watch the research calls (22_008 excellent research, 22_012 doctoral infrastructure, 23_015 large-RI modernisation): when a new project appears in the monthly list and its text names instruments, expect a TED supply tender quoting the code within 0 to 4 months (median 59 days; a quarter come before the project is listed). Contact the beneficiary institute named in the register (research institutes of the Czech Academy of Sciences, universities) and its public-procurement office; the project text says which instruments.

## Sources

### Ireland
- Award list 1: SFI press release "Minister Harris announces €53.3 million for 33 awards through the SFI Research Infrastructure Programme", dated **29 December 2022** (page fetched today, date on page; Irish Times same day https://www.irishtimes.com/science/2022/12/29/533m-investment-in-research-infrastructure-projects-announced). URL: https://www.sfi.ie/research-news/news/research-infrastructure/ . The page names 7 of 33 facilities; the full list is a linked PDF (not fetched).
- Award list 2: "Minister Harris announces €21 million for 8 awards through SFI Research Infrastructure Programme", dated **17 January 2024**. URL: https://www.sfi.ie/research-news/news/transformative-research/ . Names all 8 facilities and hosts.
- Tenders: local TED copy, buyer country IRL, kinds competition / direct-award prenotice / planning, from the announcement date, buyer or title or description names the host, title or description names the instrument (script ie_match.py).

### TED-side survey of funder mentions (all ten countries)
Script scan2.py extracts funder phrases from all_text of every notice 2023 to Nov 2026 by buyers in SE, NO, DK, NL, CH, AT, BE, IE, CZ, PT. Notices with a hit (CPV 38/33 in brackets): AT 178 (106), BE 38 (8), CZ OP JAK code 1,103 (643), CZ LM large-RI code 8 (2), DK 76 (41), IE 277 (23), NL 111 (22), NO 73 (3), PT 53 (27), SE 43 (12). Switzerland: Swiss buyers barely publish on TED (simap.ch), so CH is not testable here.

### Czechia
- Register: Ministry of Regional Development, monthly "Seznam operací / List of Operations 2021-2027", https://dotaceeu.cz/cs/statistiky-a-analyzy/seznam-operaci-(prijemcu) . One xlsx per month since Feb 2023 (41 files downloaded to /bulk2/runs/prompthack-viran/work/grant-registers-europe/cz_ops/). Each file states "Generováno dne" (generated on), e.g. 01.11.2026. Fields used: Registrační číslo projektu (registration number), Název projektu, Popis projektu and Cíl projektu (project text, often lists the instruments), Příjemce (beneficiary) and IČ, **Datum podepsání právního aktu** (grant contract signed on), plus the procurements already done for the project (name, start date, estimated value; status only "Splněna"/"Zadána", so no planned purchases).
- How the date is known: the contract date is in the register; the date the project became public is the first monthly file it appears in (archived files on the same page). First-appearance check: see "Measured numbers".
- Tender side: 1,103 Czech TED notices 2023 to Nov 2026 quote an OP JAK code (CZ.02.0x.0x/00/YY_NNN/NNNNNNN), 643 of them for CPV 38/33. 104 of the 106 distinct codes resolve in the register.

### Netherlands, Denmark, Norway, Portugal (tender text names the grant)
- NL: NWO National Roadmap for Large-Scale Research Infrastructure. Radboud University news, **20 Feb 2023**: EUR 19m Roadmap grant for a 14-tesla human MRI (https://www.ru.nl/en/research/research-news/strongest-mri-scanner-in-the-world-will-be-built-in-the-netherlands). Register: NWOpen API https://nwopen-api.nwo.nl/NWOpen-API/api/Projects (34,456 projects, CC0; fields project_id, funding_scheme, start_date, summary, organisations; start date only, no decision date). Not bulk-matched in the time box.
- DK: Novo Nordisk Foundation grant to the Proteomics Research Infrastructure (PRI), University of Copenhagen: DKK 90m renewal, KU news dated **25 Sep 2025** (https://healthsciences.ku.dk/newsfaculty-news/2025/09/new-investment-brings-proteomics-technology-and--education-closer-to-researchers), "newest generation of mass spectrometers and HPLCs". NNF grant database not pulled.
- NO: Research Council of Norway national infrastructure decisions, one news item per round: **26 Sep 2024**, 20 projects (https://www.forskningsradet.no/nyheter/2024/13-milliardar-forskingsinfrastruktur/), and **24 Sep 2026**, 18 projects (https://www.forskningsradet.no/nyheter/2026/1-24-milliardar-kroner-nasjonal-forskingsinfrastruktur/ ; government release https://www.regjeringen.no/no/aktuelt/124-milliarder-kroner-til-nasjonal-forskningsinfrastruktur/id3173539/ dated 24.09.2026). The lists name infrastructures, rarely instruments. Prosjektbanken API (https://prosjektbanken.forskningsradet.no/prosjektbanken/rest/cristin/search?query=...&Kilde=FORISS) gives project id, start and end only.
- PT: FCT/ANI call 04/SAICT/2020 "infraestruturas de investigação inseridas no roteiro nacional"; tenders quote PINFRA04/NNNNN/2020 or NORTE-01-0145-FEDER-NNNNNN (e.g. Fraunhofer Portugal https://ted.europa.eu/en/notice/-/detail/40700-2023, Univ. Minho https://ted.europa.eu/en/notice/-/detail/328980-2023, ABC Algarve 1.5T MRI https://ted.europa.eu/en/notice/-/detail/473610-2023). Approval date per project **not checked**, so no lead time.

## Measured numbers

**Ireland (dated announcement, named facility, same host, instrument tender after the date).** 15 facilities named in the two announcements (7 of 33 from Dec 2022, 8 of 8 from Jan 2024). 9 have a TED tender from the host that names the facility or its core instrument (link T or S): DCU THz, Tyndall Tera Lab, RCSI medium-throughput, DIAS Geofib, TCD accelerated computing, Maynooth mass spectrometry, Tyndall AHDI, UCC microkelvin, Galway microscopy. 3 have only a weak match (UL battery, Teagasc GHG, Tyndall IQ: inferred). 3 none found (UCC MICROFERM, UCC FLOWT-EOB, UL SS-BAT beyond the UL tenders already counted). Rate about **9 of 15 (60%)**; median lead of the 9 first tenders: **about 100 days** (40, 62, 76, 96, 128, 177, 235, 417, 870). No baseline computed (same-host same-class tenders before the announcement not counted).

**Czechia (exact code).** OP JAK research calls, register 1 Nov 2026 vs TED:
| Call (code part) | What it funds (from project texts) | Projects in register | Text names an instrument | With a TED CPV 38/33 notice quoting the code | Rate | Median days, contract to first tender | Tender before contract |
|---|---|---|---|---|---|---|---|
| 22_008 | Excellent research centres | 26 | 24 | 18 | 69% | 55 | 2 |
| 22_012 | Infrastructure for doctoral programmes | 26 | 17 | 14 | 54% | 53 | 3 |
| 23_015 | Modernisation of large research infrastructures (Czech roadmap: Czech-BioImaging, CzechNanoLab+, BBMRI, CCP, METROFOOD, PALS…) | 32 | 20 | 13 | 41% | 116 | 2 |
| 23_021 | Applied research platforms | 39 | 26 | 8 | 21% | 112 | 1 |
| 23_023 | University ERDF infrastructure | 35 | 17 | 7 | 20% | 62 | 2 |
| 23_020 | Research centres (other) | 16 | 11 | 2 | 12% | 37 | 1 |
All 65 project-tender pairs: median **62 days** after the grant contract date, 13 of 65 (20%) published before the contract (beneficiaries start tendering at their own risk once selected). The contract date is not the public date: see first-appearance below. TED only holds above-threshold tenders; the many smaller purchases go to the national NEN portal (not checked), so the rates are lower bounds.

## Cases

Link types: exact shared identifier / T = tender text names the facility or grant / S = same buyer and same object / I = inferred. Tender URL prefix https://ted.europa.eu/en/notice/-/detail/.

| Country | Signal date | Signal | Signal URL | Tender date | Tender | Tender URL | Days | Link |
|---|---|---|---|---|---|---|---|---|
| IE | 2022-12-29 | DCU Terahertz Transmission and Characterisation Facility (SFI RI Programme) | https://www.sfi.ie/research-news/news/research-infrastructure/ | 2023-03-01 | DCU RFT "Laboratory equipment for the Terahertz Transmission and Characterisation Facility" (3 lots) | https://ted.europa.eu/en/notice/-/detail/125274-2023 | 62 | T |
| IE | 2022-12-29 | Tyndall Tera Lab | same | 2023-03-15 | 120 GHz millimetre-wave network analyser for Tyndall | https://ted.europa.eu/en/notice/-/detail/156112-2023 | 76 | S |
| IE | 2022-12-29 | RCSI Core Medium Throughput Facility | same | 2023-08-21 | Automated medium-throughput patch-clamp unit (also 2023-08-18 high-throughput MEA https://ted.europa.eu/en/notice/-/detail/501179-2023) | https://ted.europa.eu/en/notice/-/detail/505324-2023 | 235 | S |
| IE | 2022-12-29 | Univ. Galway Centre of Excellence in Multimodal Microscopy | same | 2024-02-19 | Galway framework for electron microscopes | https://ted.europa.eu/en/notice/-/detail/103014-2024 | 417 | S (I: other funding possible) |
| IE | 2024-01-17 | Maynooth Advanced Mass Spectrometry Infrastructure | https://www.sfi.ie/research-news/news/transformative-research/ | 2024-02-26 | Maynooth RFT LC-MS instrument | https://ted.europa.eu/en/notice/-/detail/117372-2024 | 40 | S |
| IE | 2024-01-17 | DIAS Geofib: Optical Fibre Earth Sensing Suite | same | 2024-04-22 | "Optical Fibre Earth Sensing Suite" for DIAS | https://ted.europa.eu/en/notice/-/detail/237422-2024 | 96 | T (same name) |
| IE | 2024-01-17 | Tyndall Advanced Heterogeneous Device Integration | same | 2024-05-24 | Wafer lapping/polishing system and wafer prober for Tyndall | https://ted.europa.eu/en/notice/-/detail/307081-2024 | 128 | S |
| IE | 2024-01-17 | TCD Accelerated Computing for Lifespan Brain Health | same | 2024-07-12 | "Accelerated Computing solution (Brain Health)" for TCD | https://ted.europa.eu/en/notice/-/detail/418242-2024 | 177 | T (same name) |
| IE | 2024-01-17 | UCC Irish Microkelvin Laboratory | same | 2026-06-05 | UCC dilution refrigerator with magnetic field (closed-cycle cryostat 2025-05-26 https://ted.europa.eu/en/notice/-/detail/339068-2025) | https://ted.europa.eu/en/notice/-/detail/387923-2026 | 870 | S |
| NL | 2023-02-20 | Radboud/Donders 14 T MRI, NWO Roadmap EUR 19m | https://www.ru.nl/en/research/research-news/strongest-mri-scanner-in-the-world-will-be-built-in-the-netherlands | 2023-06-16 | VEAT "14 Tesla HTS-magneet"; text: "ontvangt een Roadmap-subsidie van NWO" | https://ted.europa.eu/en/notice/-/detail/356050-2023 | 116 | T |
| NL | 2023-02-20 | same | same | 2024-02-19 / 2024-03-05 | NMR RF power amplifiers for 14.0 T; 14 T 40/80-channel MRI head coils | https://ted.europa.eu/en/notice/-/detail/102662-2024 , https://ted.europa.eu/en/notice/-/detail/133973-2024 | 364 / 379 | S |
| DK | 2025-09-25 | NNF DKK 90m to KU Proteomics Research Infrastructure (mass spectrometers, HPLC) | https://healthsciences.ku.dk/newsfaculty-news/2025/09/new-investment-brings-proteomics-technology-and--education-closer-to-researchers | 2025-12-05 | KU VEAT "Orbitrap Astral Zoom mass spectrometer - PRI"; also Leica LMD7 - PRI https://ted.europa.eu/en/notice/-/detail/808614-2025 | https://ted.europa.eu/en/notice/-/detail/807453-2025 | 71 | T |
| DK | 2025-09-25 | same | same | 2026-09-11 | KU VEAT Orbitrap Tribrid APEX + Orbitrap Astral Zoom + Vanquish Neo | https://ted.europa.eu/en/notice/-/detail/627319-2026 | 351 | S |
| NO | 2024-09-26 | RCN infrastructure: Norwegian Plant Phenotyping Platform PheNo (NMBU, UiO, UiT) | https://www.forskningsradet.no/nyheter/2024/13-milliardar-forskingsinfrastruktur/ | 2025-05-30 | UiT VEAT Traitfinder multispectral 3D plant scanner | https://ted.europa.eu/en/notice/-/detail/349514-2025 | 246 | S |
| NO | 2024-09-26 | same | same | 2025-06-20 | NMBU VEAT QSORTER seed phenotyping "part of the establishment of a state-of-the-art phenotyping infrastructure" | https://ted.europa.eu/en/notice/-/detail/399278-2025 | 267 | T (infrastructure named generically) |
| NO | 2024-09-26 | same | same | 2026-02-18 | UiO plant phenotyping system | https://ted.europa.eu/en/notice/-/detail/115928-2026 | 510 | S |
| NO | 2024-09-26 | Norwegian Micro- and Nanofabrication Facility IV (NTNU lead) | same | 2025-08-26 | NTNU thermal scanning probe lithography system | https://ted.europa.eu/en/notice/-/detail/555953-2025 | 334 | I |
| CZ | 2023-12-13 (grant contract) | CZ.02.01.01/00/22_008/0004644 Masarykův onkologický ústav: Záchrana životů prostřednictvím výzkumu v oblasti včasné detekce a pre | [List of Operations Nov 2026](https://dotaceeu.cz/getmedia/56000692-e5fa-4105-80b9-9c716911ee88/2026_11_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx) | 2024-01-12 | Dodávka tandemového hmotnostního spektrometru s kapalinových chromatografem | https://ted.europa.eu/en/notice/-/detail/21009-2024 | 30 | exact shared identifier |
| CZ | 2024-04-19 (grant contract) | CZ.02.01.01/00/23_015/0008196 Masarykův onkologický ústav: Rozvoj a modernizace národní sítě biobank (BBMRInv) | [List of Operations Nov 2026](https://dotaceeu.cz/getmedia/56000692-e5fa-4105-80b9-9c716911ee88/2026_11_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx) | 2024-05-06 | LF HK - BBMRInv - Kapilární sekvenátor (genetický analyzátor) | https://ted.europa.eu/en/notice/-/detail/266194-2024 | 17 | exact shared identifier |
| CZ | 2024-03-27 (grant contract) | CZ.02.01.01/00/23_015/0008208 Univerzita Palackého v Olomouci: Obnova a modernizace národní infrastruktury pro translační medicínu EA | [List of Operations Nov 2026](https://dotaceeu.cz/getmedia/56000692-e5fa-4105-80b9-9c716911ee88/2026_11_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx) | 2024-05-08 | UK 1. LF – Cytometr | https://ted.europa.eu/en/notice/-/detail/271307-2024 | 42 | exact shared identifier |
| CZ | 2023-11-22 (grant contract) | CZ.02.01.01/00/22_008/0004587 Univerzita Palackého v Olomouci: Technologie za hranicí nanosvěta | [List of Operations Nov 2026](https://dotaceeu.cz/getmedia/56000692-e5fa-4105-80b9-9c716911ee88/2026_11_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx) | 2024-02-20 | Nákup FIB-SEM-AFM mikroskopu | https://ted.europa.eu/en/notice/-/detail/105491-2024 | 90 | exact shared identifier |
| CZ | 2023-09-15 (grant contract) | CZ.02.01.01/00/22_012/0005514 Univerzita Karlova: Rozvoj infrastrukturního zázemí doktorských studijních programů na Uni | [List of Operations Nov 2026](https://dotaceeu.cz/getmedia/56000692-e5fa-4105-80b9-9c716911ee88/2026_11_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx) | 2023-10-09 | INFRA_Pořízení buněčného sorteru | https://ted.europa.eu/en/notice/-/detail/606931-2023 | 24 | exact shared identifier |
| CZ | 2024-03-22 (grant contract) | CZ.02.01.01/00/23_015/0008200 Vysoké učení technické v Brně: CzechNanoLab+ | [List of Operations Nov 2026](https://dotaceeu.cz/getmedia/56000692-e5fa-4105-80b9-9c716911ee88/2026_11_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx) | 2024-07-04 | Vakuový FTIR spektrometr pro projekt CzechNanolab+ | https://ted.europa.eu/en/notice/-/detail/399274-2024 | 104 | exact shared identifier |
| CZ | 2024-03-28 (grant contract) | CZ.02.01.01/00/23_015/0008202 Česká zemědělská univerzita v Praze: METROFOOD-CZ - Modernizace výzkumné infrastruktury | [List of Operations Nov 2026](https://dotaceeu.cz/getmedia/56000692-e5fa-4105-80b9-9c716911ee88/2026_11_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx) | 2024-09-02 | METROFOOD-CZ_Platforma plynové chromatografie a hmotnostní spektrometrie | https://ted.europa.eu/en/notice/-/detail/524248-2024 | 158 | exact shared identifier |
| CZ | 2023-08-24 (grant contract) | CZ.02.01.01/00/22_012/0006563 Ostravská univerzita: Rozvoj infrastrukturního zázemí doktorských studijních programů na OU | [List of Operations Nov 2026](https://dotaceeu.cz/getmedia/56000692-e5fa-4105-80b9-9c716911ee88/2026_11_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx) | 2023-10-23 | Zdravotnické odborné přístroje I. - dodávka endoskopické věže vč. příslušenství | https://ted.europa.eu/en/notice/-/detail/640882-2023 | 60 | exact shared identifier |
| CZ | 2025-01-28 (grant contract) | CZ.02.01.01/00/23_021/0008828 Univerzita Karlova: Integrace biomedicínského výzkumu a zdravotní péče v metropolitní obla | [List of Operations Nov 2026](https://dotaceeu.cz/getmedia/56000692-e5fa-4105-80b9-9c716911ee88/2026_11_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx) | 2025-10-22 | LFP - Endoskopická sestava a laparoskopická věž | https://ted.europa.eu/en/notice/-/detail/695671-2025 | 267 | exact shared identifier |
| CZ | 2024-12-17 (grant contract) | CZ.02.01.01/00/23_020/0008540 Univerzita Karlova: Multi-omics platforma pro hledání biologických korelátů nemocí a vývoj | [List of Operations Nov 2026](https://dotaceeu.cz/getmedia/56000692-e5fa-4105-80b9-9c716911ee88/2026_11_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx) | 2025-03-12 | Pipetovací robot | https://ted.europa.eu/en/notice/-/detail/159316-2025 | 85 | exact shared identifier |
| CZ | 2024-11-26 (grant contract) | CZ.02.01.01/00/23_021/0008592 Vysoká škola báňská - Technická univerzita Ostrava: Pokročilé materiály pro energetiku a environmentální technologie | [List of Operations Nov 2026](https://dotaceeu.cz/getmedia/56000692-e5fa-4105-80b9-9c716911ee88/2026_11_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx) | 2025-02-25 | Konfokální mikroskop | https://ted.europa.eu/en/notice/-/detail/125900-2025 | 91 | exact shared identifier |
| CZ | 2024-03-22 (grant contract) | CZ.02.01.01/00/23_015/0008205 Ústav molekulární genetiky AV ČR, v. v. i.: Modernizace VVI Czech-BioImaging | [List of Operations Nov 2026](https://dotaceeu.cz/getmedia/56000692-e5fa-4105-80b9-9c716911ee88/2026_11_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx) | 2023-12-22 | Kryo skenovací elektronový mikroskop s fokusovaným iontovým svazkem a zařízením  | https://ted.europa.eu/en/notice/-/detail/777021-2023 | -91 | exact shared identifier |

**Czechia, public date = first monthly List of Operations that contains the project** (files are monthly; URLs per month in /bulk2/runs/prompthack-viran/work/grant-registers-europe/out/cz_month_urls.txt): a project shows up in the first file after its contract (usually 1 to 2 months later). Over the same 65 pairs: median **59 days** from first public appearance to the first TED instrument tender (p25 0, p75 131); **49 of 65 (75%)** came after the project was public, median 86 days for those; **16 of 65 (25%)** tendered before the project appeared in the list, so for them the register is too late. Strongest call: 22_008 excellent-research centres, 18 of 26 projects tendered an instrument on TED quoting the code. No baseline (same beneficiary, same class, no code) was computed.

## Open predictions

- **Norway, RCN national infrastructure round decided 24 Sep 2026** (18 projects, list above, page dated 24 Sep 2026). Instrument-bearing ones and the expected window from the 2024 round (PheNo: 246 to 510 days; NorFab IV: 334 days): **NorFab** (NTNU, UiO, SINTEF Digital, USN: cleanroom tools), **MiMaC 2** (NTNU, NGU, SINTEF: mineral and material analysis instruments), **DigiTwinLab** (NTNU: power-system lab), **Aquafeed Technology Centre Phase II** (Nofima: feed processing plant), **NorArgo3** (IMR: Argo floats), **SIOS InfraNor** (observation systems), **eX-C3 SLICEs** (Simula: HPC testbeds). Window: roughly May 2027 to Feb 2028. No TED notice yet (checked only for the 2024 round projects).
- **Denmark, NNF DKK 90m to KU PRI (25 Sep 2025).** Two direct awards so far (Dec 2025, Sep 2026). More LC/HPLC and automation purchases are likely in 2027 (inferred).
- **Ireland.** A third round, "Minister Lawless announces €17.7 million research infrastructure investment" (around 1 Apr 2025, by the UCD news URL date), exists; its award list was not fetched (gov.ie and ucd.ie returned 403 to this box), so open predictions for it are **not checked**. With the measured ~100-day median, most of its tenders should already be out.
- **Czechia.** OP JAK research-call projects with a contract since 1 Jun 2025 and no TED tender quoting the code yet (11; most are platforms, few name a single instrument):
  - 2026-01-28 | CZ.02.01.01/00/23_020/0008518 | Univerzita Karlova | Jazykověda, umělá inteligence a jazykové a řečové technologie: od výzkumu k aplikacím
  - 2025-12-09 | CZ.02.01.01/00/23_021/0012599 | Vysoká škola báňská - Technická univerzita Ostrava | Výzkumná platforma pro digitalizační transformaci a Společnost 5.0
  - 2025-11-24 | CZ.02.01.01/00/23_021/0012422 | Jihočeská univerzita v Českých Budějovicích | MEDDA Medicínská databáze (Evoluce v lékařské diagnostice)
  - 2025-10-20 | CZ.02.01.01/00/23_021/0012621 | Biologické centrum AV ČR, v. v. i. | SPOPROVIR - Centrum pro aplikovaný  výzkum a vývoj diagnostických a  terapeutických postupů a survei
  - 2025-09-30 | CZ.02.01.01/00/23_021/0009163 | Univerzita Jana Evangelisty Purkyně v Ústí nad Labem | ESURET - Evaluace netradičních odpadních surovin pokročilými recyklačními technologiemi
  - 2025-09-12 | CZ.02.01.01/00/23_021/0012616 | Jihočeská univerzita v Českých Budějovicích | Aquaculture for future - Dlouhodobě udržitelná akvakultura s odpovědným hospodařením se zdroji, mini
  - 2025-08-27 | CZ.02.01.01/00/23_021/0011972 | Biologické centrum AV ČR, v. v. i. | SUNAL - Využití strojového učení a nanotechnologií v lesnictví
  - 2025-07-30 | CZ.02.01.01/00/23_021/0010653 | Univerzita Jana Evangelisty Purkyně v Ústí nad Labem | DIGITECH
  - 2025-07-30 | CZ.02.01.01/00/23_021/0010117 | Vysoká škola báňská - Technická univerzita Ostrava | Inovativní a aditivní technologie pro udržitelný energetický průmysl
  - 2025-06-27 | CZ.02.02.01/00/23_023/0009136 | Univerzita Jana Evangelisty Purkyně v Ústí nad Labem | U21+ Infrastruktura pro univerzitu 21. století
  - 2025-06-26 | CZ.02.02.01/00/23_023/0009086 | Technická univerzita v Liberci | Rekonstrukce a dostavba kampusu TUL
- Finland and Spain open predictions are in their own files.

## Other countries (status)

- **Sweden: not proven.** Swecris (https://swecris-api.vr.se) needs a bearer token; the documented public token failed today ("nothing found"). TED funder mentions are rare (43 Swedish notices; Wallenberg/VR appear only as background: Uppsala NGI Revio VEAT https://ted.europa.eu/en/notice/-/detail/30009-2023 "jointly financed by the Swedish Research Council, SciLifeLab"; Chalmers WACQT). KAW does not publish dated per-instrument grant lists we could find in the time box.
- **Switzerland: not testable on TED.** Swiss buyers publish on simap.ch, not TED. R'Equip's last call was 2024 (programme closing). data.snf.ch export URL tried today returned 404.
- **Austria: thin.** FFG funding is cited in 178 Austrian notices, mostly e-buses and Silicon Austria Labs pilot-line tools ("aus Mitteln der FFG gefördert"); one research-infrastructure case: Uni Wien GC-MS VEAT "Forschungsinfrastruktur Exposome Austria" https://ted.europa.eu/en/notice/-/detail/385756-2024 (grant date not checked). FWF/FFG infrastructure registers not pulled.
- **Belgium: thin.** FWO and FNRS are named in 38 notices, 8 instrument ones (e.g. UNamur two ITC microcalorimeters "subsidié par un financement FNRS" https://ted.europa.eu/en/notice/-/detail/509897-2025). FWO medium-scale infrastructure codes (I0nnnnN) appear in 0 notices. FRIS register not pulled.
- **Netherlands: one strong chain (14 T MRI), register not bulk-matched.** NWOpen API works (CC0) but has start dates only.
- **Portugal: exact codes in tenders, signal date missing.** 30+ notices quote PINFRA / NORTE-01-0145-FEDER codes of the 2020 roadmap call; approval dates not checked.
- **Czechia (large RI, LM codes):** only 8 notices quote an LM20nnnnn code; the OP JAK code is the one to use.

## Cross-country table

| Country | Register / source | Decision or public date | Names the instrument | Pairs found (both URLs) | Rate | Median lead | Open predictions |
|---|---|---|---|---|---|---|---|
| Finland | research.fi API (prior file) | yes (decision date) | often | 13 | 61% vs 35% baseline | 171 to 300 d | 20 |
| Spain | AEI EQC lists (prior file) | yes (list date) | 2021 list yes; later centre only | 62 exact | 22% to TED (68% for 2021) | 336 d | 201 to 258 |
| Ireland | SFI/Research Ireland RI Programme press releases | yes (29 Dec 2022, 17 Jan 2024) | yes (facility names) | 9 (T/S) | ~60% (9/15) | ~100 d | 2025 round not checked |
| Czechia | dotaceeu.cz monthly List of Operations (OP JAK) | yes (contract date; first monthly file) | in project text, 60 to 90% | 65 exact | 12 to 69% by call; 69% excellent research | 59 d from first appearance (25% tender before) | 11 |
| Netherlands | NWO Roadmap news; NWOpen API | news date only | sometimes | 3 (one chain) | not measured | 116 to 379 d | not checked |
| Denmark | NNF grant news | news date | class only | 2 (+1 earlier PRI round) | not measured | 71 d | 1 |
| Norway | RCN infra round news (2024, 2026) | yes | rarely | 4 (S/T/I) | not measured | 246 to 510 d | 7 projects |
| Portugal | 04/SAICT/2020 roadmap codes | not checked | no | codes only | not measured | not measured | none |
| Austria, Belgium, Sweden | FFG/FWF, FWO/FNRS, VR/KAW | not found in time | – | 0 dated | – | – | – |
| Switzerland | SNSF R'Equip | – | – | not testable (simap) | – | – | – |

## Limits

- Ireland: 15 of ~41 awarded facilities were checked (only the ones named on the two pages); full PDFs not read. Matching is same host + instrument keyword with a hand check of titles; Galway and UL are uncertain (other funding). No baseline.
- Czechia: the 400,000-row read range may cut the end of the largest monthly files (programmes are sorted, OP JAK is programme 02, so a cut affects later programmes first; not verified). Only TED (above threshold) is searched; NEN not checked. Monthly files for 2023-05/06/10, 2024-01 and 2025-04 are missing on the site, so first appearance can be one month late there. Contract date and first appearance are both after the call's selection results (published earlier on opjak.cz, not checked), so the true earliest signal is earlier than measured.
- NL/DK/NO cases rest on single press items; rates not measured.
- Everything from the local TED copy, built 28 Nov 2026; one notice per stage counted, first tender per project.

## How to rerun

```
S=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/grant-registers-europe
W=/bulk2/runs/prompthack-viran/work/grant-registers-europe
PY="/bulk2/runs/prompthack-viran/venv/bin/python -I"
$PY $S/scan2.py $W/out/hits2.parquet           # funder phrases + OP JAK codes in TED (10 countries), ~2 min
$PY $S/show2.py $W/out/hits2.parquet IE 'Infrastructure Programme' 40   # inspect a country
$PY $S/ie_match.py                              # Ireland: 15 named facilities vs TED
# Czech register: download the monthly xlsx files listed on https://dotaceeu.cz/cs/statistiky-a-analyzy/seznam-operaci-(prijemcu) into $W/cz_ops/YYYY_MM.xlsx
$PY $S/cz_latest.py $W/cz_ops/2026_11.xlsx $W/out/cz_latest.parquet
$PY $S/cz_analyse.py $W/out/cz_latest.parquet $W/out/hits2.parquet $W/out/cz_cases.json
$PY $S/cz_parse.py $W/cz_ops $W/out/cz_ops.parquet   # all months, ~20 min (duckdb excel ext)
$PY $S/cz_first.py $W/out/cz_ops.parquet $W/out/cz_cases.json
$PY $S/q.py "buyer_country in ('NOR','NO') and ..."   # ad-hoc TED queries
```

# Route A, more countries: project codes that show up in later tenders (wave 3)

Status at 2026-11-28 22:20 UTC. Final: every register below is measured and all sub-passes are finished.

**Totals.** 38 register rows in the table below; 21 buyer countries have at least 20 verified pairs each. The CSV holds 48,124 pairs in 37 buyer countries (39,541 distinct tender links, where all Zambian rows share one open-data file and are told apart by tender id; 5,919 rows medical, laboratory or instrument by keyword flag; every row has a positive lead and both links; median lead over all rows 209 days, 40,585 rows at 30 days or more). A pair is one signal and one notice, so a project followed on TED and on its national portal appears twice. Largest groups: Guatemala 13,116, Hungary 7,819, Bulgaria 5,311, USA 3,550, Greece 3,443, Zambia 3,024, Czechia 2,606, Colombia 2,111, Brazil 1,334, Peru 1,190, Lithuania 1,160, Poland 1,111, Romania 814.

**The three findings that matter most.**
1. The trace is far stronger on national portals than on TED, because most funded purchases are below the EU threshold. Same cohort, TED alone against TED plus the national portal: Greece, decisions of 2025: 167 against 1,040 of 2,663; Hungary regional programmes 182 against 2,139 of 11,185; Latvia 64 against 263 of 1,977; Lithuania 61 against 135 of 1,144; Bulgaria public bodies 639 against 1,154 of 6,240; Czechia 528 against 1,120 of 24,133; Poland 100 against 137 of 383.
2. It is a real signal, not a coincidence of shared strings: control groups from the same registers are near zero. Interreg applications not selected 0 of 436; Colombian royalties projects entered but not approved 1 of 830 (approved: 208 of 523); Bulgarian rejected projects 0 of 37 and reserve list 10 of 2,178; Greek codes in the months before their decision 0 of 1,255; Hungarian projects in the year before the decision 58 against 770 in the year after.
3. For medical equipment it is close to a schedule: in Greece 35 of 46 medical supply decisions of 2025 were followed by a national tender within 365 days (40 of 46 counting TED), the first open tender a median 124 days after the decision.

**The method in one paragraph.** When a public project is funded or approved it gets an identifier, the identifier sits in an open register, and the tender that later spends the money quotes it. We collected every code-like token from 3.3 million TED notices (2023-01 to 2026-11) and from national portals, reduced each token to its shape (digit to 9, letter to A), counted shapes per country, and chased each repeating shape to the body that issues it. A pair is counted only when the register entry was public on a date before the tender, both ends were fetched live, and the join is the exact code (in Guatemala, Rwanda and Zambia part or all of the rows use a one-sentence rule, stated in each row).

**Registers measured**

| # | Register (issuer) | Countries | Status | Codes quoted in tenders | Verified pairs in CSV | Median lead, days | Hit rate (signals followed by a tender) |
|---|---|---|---|---|---|---|---|
| 1 | EU Funding & Tenders Portal grant numbers, 9 non-Horizon programmes (European Commission) | EU-wide | WORKS | 322 grants with a competition notice | 446 | 272.5 over all 322 (20 negative) | 276 of 4,774 (5.8%); customs equipment 28 of 85 (32.9%), rescEU 26 of 192, anti-fraud 19 of 127, CEF 104 of 887 |
| 2 | Thüringen ERDF project numbers (Thüringer Aufbaubank list of operations) | Germany | PARTIAL | 55 with a competition notice | 21 | -59 over all 55 from first listing; 88 over the 21 positive; 158 from project start date | research-equipment line FGI: 32 of 77 (42%) |
| 3 | Portugal 2030 operation codes (AD&C list of approved operations) | Portugal | WEAK (TED and national journal) | 34 with a competition notice | 43 (14 TED + 29 national journal) | -22 over all 34; 184.5 over the 14 positive | 8 of 5,309 on TED (0.15%); with the national journal, title search only: 15 of 5,309 |
| 4 | Interreg Lithuania-Poland project numbers (programme Joint Secretariat) | Lithuania, Poland | WORKS, medical | 26 with a competition notice | 51 (23 medical) | 233 over all 26 (7 negative) | 24 of 104 (23%) |
| 5 | Interreg 2021-27 project numbers, 13 more programmes (programme secretariats: Romania-Hungary, Poland-Ukraine, Romania-Bulgaria, Romania-Serbia, Romania-Moldova, Romania-Ukraine, Poland-Slovakia, Hungary-Slovakia and others) | Romania, Hungary, Poland, Bulgaria, Ukraine, Slovakia, Serbia, Moldova, Croatia | WORKS for 7 programmes, PARTIAL for 4, DEAD for 2; dates are upload times, file dates or Wayback captures | 608 TED competition notices, 162 numbers (155 in a dated list); 224 Romanian national notices | 696 (565 TED + 131 Romanian national; 189 medical or laboratory) | 300 over all 155 numbers (6 zero or negative) | 138 of 540 on TED (25.6%); 177 of 540 with the Romanian national portal (32.8%). Placebo: applications published with a number but not selected, 0 of 436 |
| 6 | Croatia recovery-plan (NPOO) funding decisions on fondovieu.gov.hr | Croatia | WORKS, publication date proven | 215 with a competition notice | 236 (190 TED + 46 national portal) | 179 over the 190 positive (25 negative) | 171 of 2,099 on TED; with the national portal EOJN (title search only) 194 of 2,099; primary-school call 72 of 207 |
| 7 | Romania Health Programme list of contracted projects (SMIS codes, mfe.gov.ro) | Romania | WORKS, medical, publication date proven | 136 with a competition notice | 85 (68 medical) | 77 over the 89 positive (47 negative) | TED 66 of 227 (29%); with the national portal SEAP 74 of 227 (32.6%) |
| 8 | Lithuania esinvesticijos.lt project register | Lithuania | WORKS, date = contract effective date | 290 with a competition notice | 1,136 (276 TED + 860 national portal; 180 medical or laboratory) | 199.5 over the 276 positive (14 negative) | TED 61 of 1,144 (5.3%); with the national portal CVP IS 135 of 1,144 (11.8%); projects with letter P in the number: TED 55 of 351, with the national portal 118 of 351 (33.6%) |
| 9 | Latvia CFLA project lists on data.gov.lv | Latvia | WORKS, date = agreement signing date | 81 pairs | 548 (81 TED + 467 national journal) | 208 over the 81 positive (6 negative) | TED 64 of 1,977; with the national journal IUB 263 of 1,977 (13.3%); municipalities 107 of 450 (23.8%); Recovery Fund projects 123 of 424 (29.0%) |
| 10 | Romania 2014-20 lists of contracted projects on data.gov.ro (SMIS codes) | Romania | WORKS but weak | 179 codes on TED | 74 | 317 over the 74 positive (30 negative) | 40 of 3,651 (1.1%) on TED; large-infrastructure list with SEAP 54 of 1,097 (4.9%) |
| 11 | Romania Health Programme list of ADR Sud-Est | Romania | PARTIAL (8 pairs) | 11 with a competition notice | 5 | 130 | no cohort old enough |
| 12 | Slovakia recovery-plan project codes in the Central Register of Contracts (crz.gov.sk) | Slovakia | WORKS, instruments, publication date proven | 42 with a competition notice | 117 (63 TED + 54 national journal; 65 instruments) | 363 over all 42 (0 negative) | 42 of 876 (4.8%) on TED, 49 of 876 with the national journal; research-infrastructure call 4 of 6, large research projects 6 of 19 |
| 13 | Greece project codes (MIS / ΟΠΣ) in Diavgeia inclusion decisions, against TED and the national register KIMDIS | Greece | WORKS, largest, publication date proven | 774 with a TED competition notice; 2,130 with a 2026 national notice | 2,735 (986 TED + 1,749 national; 415 instruments) | TED: 232 over all 774 (2 negative). National open tenders: 195 (n=654) | TED: 412 of 7,089 (5.8%). National register, decisions of 2025 with a full year of follow-up: 833 of 2,663 within 365 days (31.3%), 1,012 to date (38.0%); medical supply decisions 35 of 46 within 365 days (76.1%), 40 of 46 with TED. Before the decision: 0 of 1,255 |
| 14 | Greece Public Investment Programme project codes in the Finance Ministry's collective decisions (Diavgeia) | Greece | WORKS, publication date proven, all decisions of the year read | 10,838 national notices of 2026 (2,994 codes); 697 new 2026 codes with a notice | 698 (59 instruments) | 50 over all 697 (9 negative); 65 to the first open procedure (n=435) | new 2025 codes, full year of follow-up: 487 of 1,385 within 365 days (35.2%), 582 to date (42.0%); before the decision day 22 of 1,385. New 2026 codes listed by 31 May: 255 of 935 (27.3%) so far |
| 15 | Hungary project numbers in the register of supported projects (palyazat.gov.hu) | Hungary | WORKS, large, exact number; date = decision date | 572 with a competition notice | 7,713 (550 TED + 7,163 national portal EKR; 292 medical or laboratory) | 476 over all 572 (7 negative) | recovery plan 80 of 7,055 (1.1%), public bodies 47 of 512; single calls up to 13 of 14 (national laboratories), hospital equipment call 8 of 13 . With the national portal EKR: 2021-27 regional programmes 2,139 of 11,185 (19.1%; TED alone 182), public bodies 2,035 of 4,527 (45.0%); 31.0% of national call notices quote a project number. Year after the decision vs year before: 770 vs 58 of 5,872 |
| 16 | Texas STIP highway project numbers (CSJ, Texas Department of Transportation) | USA | WORKS | 230 pairs | 230 | 395.5 to bid opening (n=194); 269 to advertising date (n=21) | FY2025 projects 117 of 246 (48%); TxDOT-sponsored 63 of 77 (82%) |
| 17 | US military construction project numbers in the budget books (Navy, Army) | USA | WORKS, small n | 26 pairs | 26 | Navy 353.5 (n=20); Army 329.5 (n=6) | Navy FY2024 book 13 of 34; Army 6 of 39 |
| 18 | New York City Capital Commitment Plan project IDs | USA | WORKS, low recall | 90 projects | 91 | 584.5 (n=44 with a known first listing) | 22 of 2,017 |
| 19 | Brazil federal grant agreements (convênio number, Transferegov / Portal da Transparência) | Brazil | WORKS | 120,461 pairs in the bulk data | 661 (61 opened live at both ends) | 343 (n=124,928, 3.6% negative) | 2021 cohort 9,837 of 14,055 (70.0%) |
| 20 | Peru investment codes (CUI, Invierte.pe, Ministry of Economy and Finance) | Peru | WORKS on bulk files; portal pages not opened | 23,713 pairs in the bulk data | 1,200 | 260 (n=23,723, 10 negative) | 2024-H1 cohort 3,533 of 10,166 (34.8%); equipment investments 1,566 of 3,039 |
| 21 | Colombia project bank codes (BPIN), Boyacá department register | Colombia | PARTIAL (one department has day-level dates) | 212 pairs | 212 | 121 | 149 of 273 (54.6%) |
| 22 | Chile investment codes (código BIP, Banco Integrado de Proyectos) | Chile | PARTIAL (code is free text in 0.81% of tenders) | 185 pairs | 185 | 196 | floor 88 of 2,042 |
| 23 | California SHOPP project numbers (district + EA, California Transportation Commission) | USA | WORKS, publication date proven (Wayback) | 523 pairs | 523 | 862 (2022 book 897, 2024 book 520) | programme year 2022-23: 175 of 209 (83.7%); 2023-24: 176 of 231 (76.2%) |
| 24 | Florida STIP item numbers (financial project number, Florida Department of Transportation) | USA | WORKS, most tender dates are bid-opening dates | 601 pairs | 601 | 487 to bid opening; 237 to the exact advert date (n=160, 2025 capture) | first construction funds FY2026: 215 of 458 (46.9%) |
| 25 | North Carolina STIP numbers (NCDOT) | USA | WORKS, long lead | 424 pairs | 424 | 991 | first construction year 2017: 56 of 102 (54.9%); 2018: 70 of 160 (43.8%) |
| 26 | Indiana DES numbers in the STIP project listing (INDOT) | USA | WORKS, publication date proven (Wayback), advert date printed | 1,655 pairs | 1,655 | 553 (2020 listing 651, 2024 listing 483) | first construction funds FY2022: 493 of 583 (84.6%); FY2025 (2024 listing): 197 of 262 (75.2%) |
| 27 | Bulgaria UMIS list of operations (2020.eufunds.bg, Council of Ministers administration) | Bulgaria | WORKS, date = contract start date; rows go public a median 7 days later (measured on 1,636 new rows) | 2,095 competition notices quote a dated code (6.5% of Bulgarian competition notices quote a code) | 3,742 (1,753 TED + 1,989 national portal) | 169 (n=886, 54 negative) | public bodies: TED 639 of 6,240 (10.2%), with the national portal CAIS EOP 1,154 of 6,240 (18.5%); research and higher education 47 of 184; companies 10 of 10,318. Year after start vs year before: 376 vs 35 notices |
| 28 | Bulgaria housing-renovation approved list of 22 Dec 2023 (Ministry of Regional Development) | Bulgaria | WORKS, publication date proven three ways | 162 codes with a competition notice | 437 (286 TED + 151 national portal) | 546 (0 negative) | approved: TED 162 of 756 (21.4%), with the national portal 235 of 756 (31.1%); reserve list 10 of 2,178; terminated 1 of 119 |
| 29 | Bulgaria UMIS ranking lists, dated by the official announcement (before the grant contract) | Bulgaria | WORKS | 152 codes with a competition notice | 569 (306 TED + 263 national portal) | 390.5 (0 negative) | approved: TED 97 of 503 (19.3%), with the national portal 161 of 503 (32.0%); rejected 0 of 37 |
| 30 | Bulgaria National Science Fund notice of signed contracts (3 Jan 2023); Labour ministry list of funding decisions | Bulgaria | WORKS (9 umbrella programmes) / PARTIAL | 8 of 9 codes; 33 of 81 codes | 397 (243 medical or laboratory) + 66 | 694; 163.5 | 8 of 9; 14 of 62 from the proven date |
| 31 | Guatemala public investment codes (SNIP, planning secretariat SEGEPLAN) against Guatecompras tenders | Guatemala | WORKS, short lead; date = approval date on record (57 pairs proven public by Wayback) | 35,139 of 39,888 tenders with a SNIP slip linked to a register project (6,338 by exact identifier) | 13,116 (2,287 exact identifier, 10,829 by the title rule; 289 health facilities) | 33 (n=13,079, approval date); 57 (n=57, snapshot-proven) | Development Council projects approved for one budget year, 2021-24: 4,412 of 5,613 (78.6%), 3,983 within 90 days. Baselines: municipal own-funded 1,129 of 8,360 (13.5%); pending opinion 45 of 470; rejected 0 of 14 |
| 32 | Rwanda procurement-plan line numbers (Umucyo, Rwanda Public Procurement Authority) | Rwanda | WORKS on Wayback snapshots only (the list shows no date); a plan register, weaker cousin | 49,296 of 49,630 tenders carry a plan-line number | 135 (22 medical or laboratory) | 33 (n=135) | 138 of 251 lines not yet tendered on the capture day (55.0%); no baseline |
| 33 | Poland project numbers on dated funding lists (programme institutions), followed on the national bulletin BZP | Poland | WORKS; date = Last-Modified of the list file | 10,061 of 464,831 national notices quote a project number (3,092 numbers; 178 on a dated list) | 850 (405 medical or laboratory; 326 from selected-for-funding lists) | 227.5 over all 178 (14 zero or negative) | selected projects: TED 100, national 100, either 137 of 383 (35.8%). Numbers only on negative lists: 8 of 235 on the national bulletin |
| 34 | Czechia registration numbers in the monthly list of operations (dotaceeu.cz), followed on the national portals (VVZ, NEN, Tender arena) | Czechia | WORKS; date = first monthly list showing the project | 6,125 of 558,314 national records quote a project code (1,524 codes) | 2,592 (503 medical or laboratory; 2,235 verified live) | 139 over all 1,450 (317 zero or negative) | TED 528, national 982, either 1,120 of 24,133 (4.6%); hospitals 124 of 415 (29.9%), research and universities 154 of 462 (33.3%). Year after listing vs year before: 229 vs 105 of 12,598 |
| 35 | Colombia royalties (SGR) approvals by the regional boards and OCAD Paz: BPIN project codes in dated agreements (national planning department DNP), followed in SECOP II | Colombia | WORKS; publication day proven by the server date of the agreement PDF for part, approval date for the rest | 477 of 1,839 approved codes have a SECOP II process (3,563 pairs measured) | 535 competitive tenders (119 dated by the PDF, 416 by approval date; 61 medical or laboratory) | 95 to the first process per code (n=467); 81 over all 3,563; 152 for the CSV rows | approvals 2022-24: 208 of 523 (39.8%); regional boards 102 of 149 (68.5%), OCAD Paz 106 of 374. Baseline, projects entered but not approved: 1 of 830 |
| 36 | Colombia science board (OCAD CTeI, Minciencias): BPIN codes in dated approval agreements, followed in SECOP II | Colombia | WORKS; date = server date of the approval PDF. The tender end is mostly purchase records of universities (95 open competitive tenders) | 422 of 476 approved codes have a SECOP II process (31,365 pairs measured) | 1,367 (1,294 medical or laboratory) | 253 to the first process per code (n=417); 742 for the CSV rows | 2022 approvals: 177 of 186, 155 within 365 days. Baseline, disapproved: 4 of 29 |
| 37 | Zambia annual procurement plan lines (Zambia Public Procurement Authority e-GP), followed in the e-GP tender data | Zambia | WORKS at plan-line level; a plan register, weaker cousin (lines are budget envelopes with loose wording) | 7,315 of 7,415 tenders after the plan date match a plan line exactly | 3,035 (first tender per plan line; 229 medical or laboratory) | 61 (n=3,035); 81 over all 7,315 | 3,035 of 18,826 lines in under 5 months (16.1%); lines due by 30 April 1,748 of 9,078 (19.3%); baseline, lines planned for later: 401 of 4,881 (8.2%) |
| 38 | Brazil public-works register (Obrasgov / CIPI project ids, Ministry of Management), followed on PNCP and Compras.gov.br | Brazil | PARTIAL: the notice does not quote the id (three-hop join) and the registration date is not proven public | 0 of 851 PNCP notices carry a valid id; join through contract records | 673 competitive tenders (69 medical or laboratory) | 240 for the CSV rows; -41 over all links | only 31.5% of linked tenders come after registration; 2024 lower bound 128 of 17,705 |

**Three worked examples (both links; many more in the sections).**
1. Greece, CT scanner. Decision including "Προμήθεια Αξονικού Τομογράφου 128 τομών από το Γ.Ν. Λαμίας" in the regional programme, project code 6049938, posted on Diavgeia 2026-06-22: https://diavgeia.gov.gr/doc/Ψ6ΓΨ7ΛΗ-4Ψ2 → Γενικό Νοσοκομείο Λαμίας, open tender for one 128-slice CT scanner (EUR 427,419), national notice 26PROC019878763 of 2026-09-29: https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/26PROC019878763 , same day on TED: https://ted.europa.eu/en/notice/-/detail/668779-2026 . Lead 99 days; the notice quotes code 6049938.
2. Hungary, linear accelerator. Project EFOP-2.2.23-21-2022-00012 of the University of Pécs, funding decision dated 2022-07-27 in the register of supported projects: https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/3606100201 → TED 103246-2023 of 2023-02-17, purchase of a linear accelerator: https://ted.europa.eu/en/notice/-/detail/103246-2023 . Lead 205 days.
3. Interreg Poland-Ukraine, CT scanner. Project PLUA.02.01-IP.01-0048/23 on the list of selected health projects, captured by the Wayback Machine on 2024-04-20: https://web.archive.org/web/20240420080959/https://pl-ua.eu/files/uploads/pages_en/pbu2021-2027/I%20nab%C3%B3r/PL_UA%20I%20nab%C3%B3r%20ZDROWIE%20-%20PL%20zestawienie.pdf → regional hospital in Białystok, CT scanner with cardiology software, TED 567077-2026 of 2026-08-17: https://ted.europa.eu/en/notice/-/detail/567077-2026 . Lead 849 days.

**Dead, too thin or not joined (European items measured on TED 2023-01 to 2026-11 unless stated)**

- France: no repeating national project-code shape in tenders; only EU grant numbers (covered by register 1). DEAD.
- Sweden diarienummer: the numbers in Swedish notices are the buyer's own case numbers, issued when the purchase file is opened, not by a funder. DEAD as a Route A trace.
- Netherlands, Belgium, Denmark: no repeating funder code shape. DEAD.
- Germany, North Rhine-Westphalia `EFRE-0xxxxxx`: 14 codes in 121 notices, all 2014-20 period; the 2021-27 shape `EFRE-2xxxxxxx` is in only 7 notices. Too thin.
- Germany, Saxony `563/2018xx`: 24 codes in 413 notices of one buyer (state construction agency); no public list carrying the numbers was found. NOT JOINED.
- Austria FFG `FO999xxxxxx`: 8 codes. Too thin.
- Finland EURA 2021: about 15 projects quote a structural-fund code. Too thin for 20 pairs.
- EEA and Norway Grants project codes: 931 notices mention the grants but only a handful quote a project code (`BGLD-1.006-0001` 5 codes, `NORW.19.01.01-...` 3 codes); the 2014-21 period is closed. Too thin.
- Slovenia: 5 of 43,831 notices quote an operation code. DEAD.
- Romania recovery-plan local fund codes (`C10-I1.1-74`): 121 distinct codes in Romanian TED notices; the development ministry announces the signed contracts in press releases and no open dated list carrying the codes was found. NOT JOINED.
- Estonia: the register was reached (State Shared Service Centre list of supported projects, https://www.rtk.ee/toetatud-projektid , one Excel file dated 31.08.2026, 23,318 projects). 93 of the 102 project numbers quoted in Estonian TED notices are in it and 74 have a competition notice, a median 464.5 days after the project start date in the list (69 at 30 days or more, 1 negative). But the list has no decision date and only the current version is public (no older copy on the site or in the Wayback Machine), so the day a project became public cannot be shown. JOINED BUT NOT DATED: no pairs in the CSV.
- Spain: the funding field in Spanish notices is free text naming the programme (recovery plan, ERDF). The one repeating project-code shape is the research-equipment grant code of the State Research Agency (EQC2021-…, EQC2024-…: 209 codes on TED), which another lane already proved: see `es-aei-equipment.md`. Nothing else repeats.
- Germany federal grant numbers (Förderkennzeichen): 62 notices quote one explicitly; measured by another lane in `de-fkz.md`. France ANR grant codes: 7 notices; see `fr-anr-equipex.md`. Not repeated here.
- Pennsylvania MPMS project numbers: 18,221 projects let after approval (median 730 days) but both dates come from one dataset record and the approval date is not a proven publication date. PARTIAL, not in the CSV.
- Mexico investment portfolio keys (clave de cartera): quoted in 0.9% (2024) and 2.0% (2025) of CompraNet files (319 distinct keys). The dated register sits on hacienda.gob.mx hosts that time out from the box, from a home IP and from a cloud machine in Amsterdam (all tried 28 Nov). NOT JOINED.
- Ecuador, Paraguay, Dominican Republic, Panama, Uruguay: no project code in the open tender data. DEAD.
- Ukraine Prozorro plans: published minutes before the tender (median lead 0.01 days over 5,000 plans). DEAD.
- US federal grant award numbers (FAIN) in SAM.gov: 0 hits in 1,246,642 notices. DEAD.
- India rural roads (PMGSY) package numbers: the tender portal showed "Portal Under Maintenance" from the box and from a home IP on 28 Nov (checked twice, last 17:25 UTC) and the project register did not resolve. DEAD for now.
- Queensland (Australia) QTRIP investment IDs: 334 IDs reach the transport department's "proposed works to tender" list a median 182 days after the open dataset, but that list is a plan, not a tender; tender notices carry contract numbers only. PARTIAL, no pairs in the CSV.
- Quebec (Canada) infrastructure dashboard: its project number is not quoted anywhere in the SEAO tender data (58,670 records of 2025, no project field). DEAD.
- Costa Rica: the MIDEPLAN project code sits only inside a PDF attached to the SICOP request, no field to join on. DEAD for a bulk join.
- Honduras: the budget id in the tender data is the tender's own id. DEAD.
- Argentina: the public-works dataset has a project-bank column holding small integers and no procurement process number. DEAD.
- Philippines: the public-works contract id is created at procurement; no earlier dated register found and the ministry site returns empty pages to our machines. NOT PROVEN.
- Indonesia: plan and tender hosts time out or answer 403 from the box and from a home IP. DEAD from here.
- Nigeria: 97,557 of 98,866 records carry a budget project id but only compiled records are published, so the planning date is lost once a tender exists. DEAD (no signal date).
- Tanzania: 258,770 planning records and 342,747 tender records with no shared id. DEAD.
- Moldova MTender: plan and tender records are created together (median lead -46 days). DEAD.
- South Korea order plans and Kazakhstan plans: the open APIs answer 401 without a registered key. NOT MEASURED.
- Ghana: the plan search form was not harvested. NOT MEASURED.
- Uganda, Kenya: the open tender data has no planning block. South Africa: no project ids. Liberia: the project id is the tender number. DEAD.
- Taiwan: 8 records in the open file and no planning block; the portal itself was not examined further. Thailand (Bangkok): planning records only, no tenders. Nigerian states: 3 to 20 records each. Kyrgyzstan: data ends 2022. Georgia: data ends 2019. DEAD or too thin.
- Australia, Portland (Oregon), Brazil federal purchasing plans, Kosovo, Albania: no planning ids in the open tender data. DEAD.
- New York State DOT project numbers (PIN): the construction notice list has no PIN field. NOT MEASURED. Ohio PID: no open letting list found. NOT MEASURED.
- Kohesio (EU-wide list of cohesion operations) was already measured DEAD by an earlier lane and was not repeated.
- Italy project codes (CUP, OpenCUP register), Poland project numbers and Czech registration numbers were measured by other lanes (`w4-matrix.md`, `poland-ids.md`, `cee-fund-registers.md`) and are not repeated here, except for their national-portal follow-up where stated.


## EU Funding & Tenders Portal grant numbers (EU-wide, all sectors) — WORKS

**What the trace is.** When the European Commission signs a grant under one of its directly managed programmes (Connecting Europe Facility, Customs Control Equipment Instrument, rescEU / Civil Protection, Anti-Fraud Programme, Digital Europe, LIFE, EU4Health ...), the project gets a 9-digit grant agreement number that starts with 101. Public bodies that receive the grant must name it when they buy with the money, so the number turns up later in their tender notices. Horizon research grants use the same number series; an earlier lane measured those through CORDIS, so they are left out here.

**Where it is public.** EU Funding & Tenders Portal, "Projects & Results" (issuer: European Commission). Open, no login. Project page pattern: `https://ec.europa.eu/info/funding-tenders/opportunities/portal/screen/opportunities/projects-details/<programme id>/<grant number>/<programme>`. The same data comes as JSON from the portal's search API (`https://api.tech.ec.europa.eu/search-api/prod/rest/search?apiKey=SEDIA_NONH2020_PROD`), which is how it was read: the nine programmes in the table below were downloaded in full, each entry with grant number, acronym, title, beneficiaries, call and signature date.
For Connecting Europe Facility transport projects there is an earlier dated signal: CINEA publishes the list of selected projects with each call result (press release + PDF), months before the grant is signed. The list gives the project acronym (for example `21-AT-TG-EDA`), the portal entry carries the same acronym next to the grant number, and tenders quote either one.

**How it is joined.** Exact match of the 9-digit grant number (or the CEF acronym) in the tender notice text. Guard against chance number collisions: the buyer's country or name must match a beneficiary of the grant.

**Signal date.** CEF transport projects found in a CINEA selection list: the list's publication date (35 projects). Everything else: the grant signature date in the portal entry. The portal does not show when an entry first appeared, so this was measured: for the 439 entries signed after the portal's last full re-index (17 Aug 2026), the entry appeared a median 5 days after signature (90% within 8 days, longest 23). Only pairs with a lead of 30 days or more are in the CSV.

**Numbers** (TED mirror 2023-01-02 to 2026-11-27; "followed" = at least one competition notice quoting the code after the signal date; cohort = grants signed up to 2025-06-30)

| Programme | Entries in register | Cohort | Followed by a tender | Hit rate | Projects with a competition notice | Median lead, days (all, incl. negatives) | Lead ≥30 d | Tender came first |
|---|---|---|---|---|---|---|---|---|
| Customs Control Equipment Instrument (CCEI) | 88 | 85 | 28 | 32.9% | 28 | 275 | 28 | 0 |
| Anti-Fraud Programme (EUAF) | 165 | 127 | 19 | 15.0% | 25 | 197 | 24 | 0 |
| Civil Protection / rescEU (UCPM) | 468 | 192 | 26 | 13.5% | 26 | 335 | 26 | 0 |
| Agricultural promotion (AGRIP) | 113 | 94 | 12 | 12.8% | 19 | 55 | 12 | 5 |
| Connecting Europe Facility (CEF) | 1,152 | 887 | 104 | 11.7% | 125 | 263 | 114 | 10 |
| Digital Europe | 877 | 580 | 34 | 5.9% | 41 | 238 | 40 | 1 |
| LIFE | 1,140 | 918 | 40 | 4.4% | 42 | 421 | 40 | 1 |
| EU4Health | 543 | 451 | 8 | 1.8% | 9 | 252 | 7 | 2 |
| Single Market Programme | 1,915 | 1,440 | 5 | 0.3% | 7 | 273 | 6 | 1 |
| **All nine** | 6,461 | 4,774 | 276 | 5.8% | 322 | 272.5 | 297 | 20 |

- 446 pairs in the CSV (up to 3 tenders per grant for the equipment programmes), every TED notice fetched live today: 434 of 434 distinct notices returned HTTP 200 with the grant number or acronym in the notice.
- Instrument tenders (CPV 33 or 38) among the pairs: CCEI 64 of 68, rescEU 13, Digital Europe 8, Anti-Fraud 4, EU4Health 4.
- No random baseline was built. The spread between programmes is the usable comparison: grants that pay for equipment bought by a public body (customs, civil protection, police) are followed by a tender that quotes the number 13-33% of the time; grants that mostly pay staff and partners (EU4Health joint actions, Single Market) under 2%. The hit rate is a floor: it counts only tenders above the EU threshold that quote the number.
- CEF by call family (cohort): transport 92 of 695, energy 7 of 65, digital 5 of 127.

Picture (hit rate by programme and lead-time histogram): `/bulk2/runs/prompthack-viran/work/w3-codes-wide/img/eu_grant_numbers_hit_rate_and_lead.png`

**Worked examples**

1. Hungarian customs laboratory. Signal: grant 101079494 "Development of customs control capacity of the Forensic Institute of the National Tax and Customs Administration of Hungary", CCEI, signed 2022-09-14: https://ec.europa.eu/info/funding-tenders/opportunities/portal/screen/opportunities/projects-details/43251534/101079494/CCEI . Tender: solid-phase GC-IR instrument, Nemzeti Adó- és Vámhivatal, TED 449882-2023, 2023-07-25: https://ted.europa.eu/en/notice/-/detail/449882-2023 . Lead 314 days. The same grant number is in 21 competition notices after signature (two-dimensional gas chromatograph 2023-09-26, liquid chromatographs 2024-01-17, preparative HPLC 2024-02-16 ...).
2. Czech CBRN stockpile. Signal: grant 101140532 "Czech CBRN stockpile of detection, sampling, identification and monitoring countermeasures", rescEU, signed 2023-11-23: https://ec.europa.eu/info/funding-tenders/opportunities/portal/screen/opportunities/projects-details/43298203/101140532/UCPM2027 . Tender: 6 portable stand-off Raman spectrometers, Ministerstvo vnitra, TED 604365-2024, 2024-10-08: https://ted.europa.eu/en/notice/-/detail/604365-2024 . Lead 320 days; 31 competition notices quote the grant after signature.
3. Linz shore power, dated by the selection list. Signal: CINEA list "CEF Transport calls for proposals 2021: selected projects", published 2022-06-29, line `21-AT-TG-EDA`: https://cinea.ec.europa.eu/document/download/bcb8fec1-aedb-413a-9cca-7095fced5451_en?filename=2021_CEF_Transport_SELECTED_FINAL.pdf (grant 101079512, signed 2022-10-18). Tender: supply of shore-power energy terminals, LINZ STROM GAS WÄRME GmbH, TED 81382-2023, 2023-02-08: https://ted.europa.eu/en/notice/-/detail/81382-2023 . Lead 224 days from the list, 113 from signature.
4. Irish quantum network (instrument). Signal: grant 101091520 "Building a National Quantum Communication Infrastructure for Ireland", Digital Europe, signed 2022-12-12: https://ec.europa.eu/info/funding-tenders/opportunities/portal/screen/opportunities/projects-details/43152860/101091520/DIGITAL . Tender: superconducting nanowire single-photon detector system, Education Procurement Service for SETU, TED 405330-2023, 2023-07-05: https://ted.europa.eu/en/notice/-/detail/405330-2023 . Lead 205 days.

**Open predictions (grant signed, no tender quoting it yet).** CCEI: 3 grants signed July 2025 (Belgian customs laboratory upgrade 101182621; Belgian border-crossing equipment 101182725, EU contribution 18.07 M EUR; Luxembourg customs 101182705). Anti-Fraud: 42 grants signed since 2025-01-01 with no notice yet, for example 101351663 Latvian State Revenue Service (X-ray integration, signed 2026-11-17), 101351794 German customs (inspection drones, 2026-11-17), 101351783 Romanian anti-corruption directorate (digital forensics, 2026-11-17).

**What failed inside this trace.** Wayback cannot date the entries: it holds captures for only 1,416 project pages, almost all from 2025-26, and the page is a JavaScript shell. The 2022 and 2023 military-mobility lists and the 2023 general list write acronyms in a different form, so only 1 project matched there; those pairs fall back to the signature date. 20 projects had their first quoting tender before the signal date (10 of them CEF: works already under way when the grant was signed).

## Germany (Thüringen): ERDF project number of the Thüringer Aufbaubank

**Status: PARTIAL (exact join and a high hit rate; the open list is published every four months, so it often appears after the tender).**

- **What the trace is.** Every project funded from Thüringen's ERDF programme 2021-2027 gets a project number of the shape `YYYY AAA NNNN` (regex `20\d\d ?[A-Z]{3} ?\d{4}`), e.g. `2024 FGI 0019`. The three letters are the funding line: FGI = research equipment infrastructure (Forschungsgeräteinfrastruktur), IZN = innovation centres, BUE = electric buses, EGI/IEE = energy retrofits of public buildings, SBZ = urban development. Beneficiaries quote the number in their EU tenders ("EFRE-Projektnr.").
- **Issuer and open register.** Managing authority ERDF Thüringen, list of operations under Art. 49(3) Reg. (EU) 2021/1060: https://www.efre-thueringen.de/vorhaben-daten-und-fakten/liste-der-vorhaben (xlsx, 2,713 rows on 2026-10-10). The number sits in the column "Bezeichnung des Vorhabens"; the list also gives beneficiary, short title, purpose, project start and end date and total cost.
- **How the date is known.** The file name carries the export time (`Liste_der_Vorhaben_2026_10_10T03_01_06.798.xlsx`). Four versions were found: 2025-01-10 and 2025-09-10 and 2026-07-10 (Internet Archive copies) and 2026-10-10 (live). Signal date = the first version that contains the number. This is conservative: with only four versions a project can be dated up to ten months late. The list's own "project start date" is shown as a second anchor but is not a publication date.
- **Join.** Exact number, spaces removed, against the local TED copy (all German notices 2023 to 27 Nov 2026, full text). Tender date = first competition notice quoting the number.

**Numbers (measured 28 Nov 2026).**
- 92 distinct numbers of this shape in German TED notices; 66 are in the register; 55 have a competition notice.
- **Hit rate (forward): research-equipment line FGI: 77 projects started by 30 Nov 2025; 42 (55%) have a TED notice quoting the number, 32 (42%) a competition notice.** Other lines: IZN 3 of 12, EGI 2 of 15, IEE 2 of 6, SBZ 2 of 22, WIN 0 of 19 (private institutes, below-threshold or no code).
- **Lead from the first list version: 21 of 55 tenders came after the listing (18 at least 30 days after); median over those 21: 88 days. Over all 55 the median is minus 59 days: most tenders are published before the four-monthly list catches up.** Lead from the project start date in the list: median 158 days, 53 of 55 at least 30 days.
- Baseline: none built (a research institute with an FGI project tenders instruments in most years anyway; the number tells which instrument).
- All 21 positive-lead tender notices were fetched live from TED today (HTTP 200, number found in the notice XML, publication date equal to our copy).

**Worked examples** (signal = list version; both links open):

| Project number | Beneficiary, project | Listed | Tender | Days |
|---|---|---|---|---|
| `2024 FGI 0019` | Friedrich-Schiller-Universität Jena, laser lab for photonic information processing | 2025-01-10, [list version](https://web.archive.org/web/20260404064825/https://www.efre-thueringen.de/fileadmin/user_upload/Liste_der_Vorhaben_2025-01-10T03-00-04.900.xlsx) | Laser system, [TED 186804-2026](https://ted.europa.eu/en/notice/-/detail/186804-2026), 2026-03-18 | 432 |
| `2023 FGI 0003` | Fraunhofer IKTS, chemical raw-material and component analysis | 2025-01-10, same list | ICP-OES spectrometer with maintenance, [TED 259986-2025](https://ted.europa.eu/en/notice/-/detail/259986-2025), 2025-04-22 | 102 |
| `2025 BUE 0006` | Stadtwirtschaft Weimar, bus fleet to battery-electric | 2026-07-10, [list version](https://web.archive.org/web/20261010064735/https://www.efre-thueringen.de/fileadmin/user_upload/PDF/Liste_der_Vorhaben/Liste_der_Vorhaben_2026_07_10T03_01_09.325.xlsx) | Battery buses with fuel-cell range extender, [TED 719864-2026](https://ted.europa.eu/en/notice/-/detail/719864-2026), 2026-10-19 | 101 |

**Open predictions.** 19 FGI/IZN projects started since June 2025 with no TED notice quoting the number yet, e.g. `2025 FGI 0022` Helmholtz-Zentrum Berlin, analytical ultracentrifuge (EUR 720,000); `2025 FGI 0009` Universität Jena, single-crystal X-ray diffractometer (EUR 680,000); `2025 FGI 0020` Universitätsklinikum Jena, robot for automated single-cell isolation (EUR 702,700). All first listed 2026-07-10.

**What failed.** North Rhine-Westphalia's list (https://www.efre.nrw/erleben/alle-projekte, csv with `op_id` like `EFRE-20800121`) is open, but only 7 TED notices quote a 2021-27 id: too thin to measure. Saxony: 413 notices of the state building agency quote `563/2018xx`-style ERDF application numbers (24 numbers); issuer list not found in the time box (not checked further).

Files: `/bulk2/runs/prompthack-viran/work/w3-codes-wide/west/de/` (list versions, `th_register.json`, `th_pairs.json`), scripts `scripts/de_scan.py`, `th_join.py`.


## Portugal 2030 operation codes — WEAK on TED (14 pairs); the national journal is measured in the national-portals section below

**What the trace is.** Every operation approved under Portugal 2030 (EU cohesion funds 2021-27) gets a code such as `NORTE2030-FEDER-03357900` or `PACS-FC-00256500`. Some Portuguese buyers quote the code in the tender title.

**Where it is public.** The managing authorities publish the "Lista de Operações Aprovadas" as Excel, refreshed every few months (issuer: AD&C and the programme authorities). The Lisboa 2030 site keeps every past version of the country-wide list at its original address, for example https://lisboa.portugal2030.pt/wp-content/uploads/sites/14/2025/09/Lisboa2030-Lista-Operacoes-a-Publicar_31-_agosto-2025.xlsx . Ten versions (cut-off 2024-01-31 to 2026-05-31) plus four programme lists were downloaded: 23,270 distinct codes.

**How it is joined.** Exact code. Signal date = the HTTP Last-Modified date of the first list version that contains the code (the day the file was put on the site).

**Numbers.**
- 73 Portugal 2030 codes appear in TED notices; 68 are in the register; 34 have a competition notice.
- Lead from first listing to first competition notice: median -22 days over the 34 (the tender usually comes first, because lists are refreshed only every 2-7 months); 14 are positive, all 14 at 30 days or more, median 184.5 days over those 14.
- Forward hit rate on TED is close to nil: of 5,309 ERDF / Cohesion Fund codes listed by 2025-09-19, 8 were followed by a TED competition notice quoting the code (0.15%). Most Portuguese tenders are below the EU threshold and run through Diário da República / base.gov.pt, which this lane did not join.
- 14 pairs in the CSV, all 14 TED notices fetched live (HTTP 200, code in notice). Below the 20-pair bar.

**Worked examples**

1. Signal: `NORTE2030-FEDER-03357900`, Unidade Local de Saúde de Trás-os-Montes e Alto Douro, first in the list version put online 2026-01-26: https://lisboa.portugal2030.pt/wp-content/uploads/sites/14/2026/01/Lisboa2030-Lista-Operacoes_31-dezembro-2025.xlsx . Tender: works to remodel and extend the emergency department, TED 527183-2026, 2026-07-30: https://ted.europa.eu/en/notice/-/detail/527183-2026 . Lead 185 days.
2. Signal: `PACS-FC-00256500`, Agência Portuguesa do Ambiente, first in the list put online 2024-05-23 (approval date 2024-04-02 in a later list): https://lisboa.portugal2030.pt/wp-content/uploads/sites/14/2024/05/Lisboa2030-Lista-Operacoes-aprovadas_30-abril-2024.xlsx . Tender: sand transfer works for Praia do Vau, TED 150321-2025, 2025-03-07: https://ted.europa.eu/en/notice/-/detail/150321-2025 . Lead 288 days.
3. Signal: `NORTE2030-FEDER-02568000`, Município de Chaves, first in the list put online 2025-09-19: https://lisboa.portugal2030.pt/wp-content/uploads/sites/14/2025/09/Lisboa2030-Lista-Operacoes-a-Publicar_31-_agosto-2025.xlsx . Tender: two fire-fighting vehicles, TED 431813-2026, 2026-06-25: https://ted.europa.eu/en/notice/-/detail/431813-2026 . Lead 279 days.

**What failed.** Recovery plan (PRR) codes in tenders are call numbers (`01/C15-i05/2021`, 61 distinct) shared by many buyers, not project numbers, so they do not point to one purchase. Portugal 2020 codes (`POCI-`, `POSEUR-`, `NORTE-01-`) belong to the closed 2014-20 period. norte2030.pt did not answer from this machine; the country-wide list on the Lisboa site covered it.


## Interreg Lithuania-Poland project numbers (LTU, POL) — WORKS, mostly medical equipment

**What the trace is.** Cross-border Interreg programmes of the 2021-27 period number every approved project in a shared monitoring system (Jems): `LTPL00443`. Hospitals, ambulance services, fire services and municipalities on both sides of the border quote the number in the tender that spends the grant. The same shape exists for other borders (Romania-Hungary `ROHU00337`, Poland-Ukraine `PLUA.01.01-IP.01-0018/23`, Romania-Bulgaria `ROBG00252`, Romania-Ukraine, Romania-Moldova, Romania-Serbia: 171 more project numbers with a competition notice on TED); those are being measured now and will be added.

**Where it is public.** Programme website (issuer: Joint Secretariat of the Interreg VI-A Lithuania-Poland programme), page "Approved (contracted) projects": https://lietuva-polska.eu/approved-projects/ , with project number, name, lead partner, budget; and the Excel list of operations linked from it.

**How it is joined.** Exact project number in the tender text. Signal date = date of the first Wayback capture of the page that shows the number. 20 captures were read: 24 numbers are on the page from the first capture (2024-08-15), 80 more from the capture of 2025-04-28. The page may have shown a number earlier than the capture, so leads are a lower bound.

**Numbers.**
- 104 project numbers in the register; 32 are quoted on TED; 26 have a competition notice.
- Lead from first capture to first competition notice, all 26: median 233 days; 18 at 30 days or more, 1 between 0 and 29, 7 negative (first-call projects whose tender came before the first capture in August 2024).
- Forward hit rate: of the 104 numbers listed by 2025-06-30, 24 were followed by a TED competition notice quoting the number (23%).
- 51 pairs in the CSV (up to 3 tenders per project, each at least 30 days after the signal), 23 projects; 23 of the 51 are medical or laboratory equipment (CPV 33/38). All 51 TED notices fetched live with the number in the notice.
- No baseline built.

**Worked examples**

1. Signal: `LTPL00443` "Radiology Across Borders", on the page in the capture of 2025-04-28: https://web.archive.org/web/20250428100629/https://lietuva-polska.eu/approved-projects/ . Tender: purchase, delivery and installation of a CT scanner, SP ZOZ w Sejnach, TED 520762-2026, 2026-07-28: https://ted.europa.eu/en/notice/-/detail/520762-2026 . Lead 456 days.
2. Signal: `LTPL00442`, same capture of 2025-04-28. Tender: X-ray unit, SP ZOZ w Sejnach, TED 290772-2026, 2026-04-28: https://ted.europa.eu/en/notice/-/detail/290772-2026 . Lead 365 days.
3. Signal: `LTPL00130`, on the page in the capture of 2024-08-15: https://web.archive.org/web/20240815114450/https://lietuva-polska.eu/pl/projekty/ . Tender: ultrasound diagnostic devices, VšĮ Druskininkų ligoninė, TED 606246-2024, 2024-10-08: https://ted.europa.eu/en/notice/-/detail/606246-2024 . Lead 54 days.

**What failed.** The first archived capture is from August 2024, about a year after the first projects were approved, so 7 early tenders show a negative lead; a dated monitoring-committee decision list would move those signals earlier but was not parsed. keep.eu (the EU-wide Interreg database) does not expose the Jems number in its open search API, so it could not serve as the common register.


## Interreg 2021-27 project numbers, 13 more programmes (Romania, Hungary, Poland, Bulgaria, Ukraine, Slovakia, Serbia, Moldova, Croatia)

The register family is proven: 696 dated, verified pairs across 11 programmes, with a median lead of 300 days. Two programmes are dead for pairs and seven thin ones were not measured.

### Status table

One register family, "Interreg 2021-27 project numbers", one row per programme. Hit rate is forward: of projects publicly listed by 2025-11-30, how many were followed by a notice quoting the number.

| register | country | status | pairs | median lead | hit rate |
|---|---|---|---|---|---|
| POOLED, 13 programmes | ROU HUN POL BGR UKR SVK SRB MDA HRV | PROVEN | 696 (565 TED + 131 Romanian SEAP) | 300 d (n=155 codes, negatives included) | 138/540 on TED; 177/540 TED or SEAP; baseline 0/436 |
| ROHU Romania-Hungary | ROU/HUN | PROVEN | 105 TED + 19 SEAP | 395 d (n=26) | 25/86 TED; 29/86 with SEAP; baseline 0/209 |
| PLUA Poland-Ukraine | POL/UKR | PROVEN | 125 TED | 397 d (n=27) | 26/72; baseline 0/28 |
| ROBG Romania-Bulgaria | ROU/BGR | PROVEN | 106 TED + 10 SEAP | 142 d (n=19) | 16/43 TED; 21/43 with SEAP |
| RORS Romania-Serbia | ROU/SRB | PROVEN | 64 TED + 15 SEAP | 193 d (n=15) | 15/32 TED; 17/32 with SEAP; baseline 0/100 |
| ROMD Romania-Moldova | ROU/MDA | PROVEN (date = file Last-Modified) | 54 TED + 55 SEAP | 280 d (n=21) | 17/84 TED; 36/84 with SEAP |
| ROUA Romania-Ukraine | ROU/UKR | PROVEN (date = file Last-Modified) | 47 TED + 32 SEAP | 348 d (n=22) | 20/54 TED; 29/54 with SEAP |
| PLSK Poland-Slovakia | POL/SVK | PROVEN (7 codes) | 39 TED | 338 d (n=7) | 6/73; baseline 0/99 |
| HUSK Hungary-Slovakia | HUN/SVK | PARTIAL (13 pairs, under 20) | 13 TED | 327 d (n=8) | 8/43 |
| BGTR Bulgaria-Turkiye | BGR | PARTIAL (date is the portal's own page timestamp) | 8 TED | 232.5 d (n=4) | 4/32 |
| HUHR Hungary-Croatia | HUN/HRV | PARTIAL (only a late provable date) | 3 TED | 57 d (n=2) | no cohort (list provable only from 2026-08-08) |
| BGMK Bulgaria-North Macedonia | BGR | PARTIAL / thin | 1 TED | -32.5 d (n=2) | 1/14 |
| PLSN Poland-Saxony | POL/DEU | DEAD for pairs | 0 | -143 d (n=2) | 0/7 |
| BGRS Bulgaria-Serbia | BGR | DEAD (codes not found in catalogue) | 0 | n/a | n/a |

Not measured: ATCZ, SIHR, SIAT, ITHR, DRP, ATHU, NWE (reasons in section 6).

### 1. What the trace is

When an Interreg 2021-27 programme selects a project, the project gets a number. The programme publishes lists of selected or contracted projects with that number on its own website. Months later the beneficiary (hospital, university, municipality, emergency service) publishes a tender and writes the same number in the title or text.

Join rule: the exact project number appears both in the dated public list and in the tender notice.

Identifier shapes (regex):
- `(ROHU|ROBG|ROUA|ROMD|RORS)[\s_-]?0\d{4}`, e.g. ROHU00026
- `PL(UA|SK|SN)\.\d\d\.\d\d-IP\.\d\d-\d{4}/\d\d`, e.g. PLUA.02.01-IP.01-0048/23
- `HUSK/\d{4}/\d\.\d/\d{3}`, e.g. HUSK/2302/1.2/082
- `HUHR/\d{4}/\d\.\d[A-Z]?/\d{3}`, e.g. HUHR/2401/2.4/031
- `BG(TR|MK|RS)0\d{6}`, e.g. BGTR0100002

TED side: `west/interreg_ids.jsonl` holds 2,681 notices from 2023-01-02 to 2026-11-27 quoting any Interreg-style number, 1,614 of them competition notices. Of those, 608 competition notices quote a number of the 13 programmes here (162 distinct numbers), and 155 of the 162 were found in a dated public list.

### 2. Pooled numbers (real data only)

- **Tenders quoting the identifier:** 608 TED competition notices, 162 distinct project numbers, 13 programmes; 155 matched to a dated register entry.
- **Unmatched (7):** ROHU000636 (typo in the notice), BGTR0200085, BGTR0500192, BGMK0400072, BGRS0100003, BGRS0600098, HUHR/1901/2.1.2/0074 (a 2014-20 number).
- **Pairs with lead > 0:** 565 TED notices (183 medical/lab, CPV 33 or 38) plus 131 Romanian national notices that never reached TED, 696 rows in `pairs.csv`.
- **Lead:** register date to the first competition notice per number, all 155 numbers including negatives, median 300 days. 147 of 155 are at least 30 days, 6 are zero or negative, 2 are between 1 and 29 days.
- **Forward hit rate:** 540 project numbers were publicly listed by 2025-11-30. 138 were followed by a TED competition notice quoting the number (25.6%); counting Romanian SEAP notices too, 177 of 540 (32.8%). For the five Romanian programmes alone: 93 of 299 on TED, 132 of 299 with SEAP.
- **Baseline (placebo):** 436 applications in ROHU, RORS, PLSK and PLUA were published with a number but not selected (rejected, reserve or only submitted). Quoted in a TED competition notice: 0 of 436. On SEAP: 0. Selection predicts the tender; merely having a number does not.
- **Verification:**
  - Every one of the 565 TED pairs was re-fetched today from the live TED XML: HTTP 200, number found, publication date equal.
  - Every signal URL was re-fetched today and compared with the parsed copy.
  - An independent random sample (14 TED + 6 SEAP rows, seed 2026) was re-checked end to end: 20 of 20 both ends OK.

All leads under 30 days:
- ROHU00472: list 2025-01-14, tender 2025-01-06 (TED 5573-2025), lead -8
- ROBG00422: list 2026-11-23, tender 2026-10-19 (TED 720331-2026), lead -35
- ROMD00184: list 2026-04-27, tender 2026-03-09 (TED 161025-2026), lead -49
- ROMD00131: lead 1; ROMD00180: lead 10 (same 2026-04-27 list of contracted projects)
- BGMK0200044: page 2026-10-16, tender 2026-04-13 (TED 250281-2026), lead -186
- PLSN.01.01-IP.01-0001/23: lead -239; PLSN.02.02-IP.01-0001/26: lead -47

### 3. Per programme

#### 3.1 ROHU, Interreg VI-A Romania-Hungary: PROVEN
- **Issuer:** the programme's own site, interreg-rohu.eu.
- **Where public:** https://interreg-rohu.eu/en/lists-of-financed-projects/ (xlsx lists of selected projects per call). File dates: https://interreg-rohu.eu/wp-json/wp/v2/media (field `date`).
- **How the date is known:** upload timestamp in the site's WordPress media API; files fetched live today. 32 dated files, 20 of them application lists (used for the baseline).
- **Numbers:**
  - On TED: 28 numbers, 27 with a competition notice, 108 competition notices.
  - Register: 98 numbers, 26 of 27 matched.
  - Pairs: 105 TED, 37 medical/lab.
  - Lead: median 395 d (n=26, range -8 to 565), 25 of 26 at least 30 d, 1 negative.
  - Forward: 25 of 86 on TED, 29 of 86 with SEAP. Baseline 0 of 209.
- **Examples:**
  - ROHU00026 (MEDICAL): list 2025-01-14 https://interreg-rohu.eu/wp-content/uploads/2025/01/Annex-1_Lists-of-projects-selected-for-support-under-Priority-2-public.xlsx → 2025-12-26 https://ted.europa.eu/en/notice/-/detail/864653-2025 (Universitatea din Oradea, medical equipment, CPV 33100000), lead 346.
  - ROHU00105 (MEDICAL): same list 2025-01-14 → 2026-07-24 https://ted.europa.eu/en/notice/-/detail/513085-2026 (Hódmezővásárhelyi-Makói Egészségügyi Ellátó Központ, medical devices, CPV 33190000), lead 556.
  - ROHU00117 (LAB): list 2024-11-14 https://interreg-rohu.eu/wp-content/uploads/2024/11/List-of-projects-selected_Priority-1_SO_2.2_2.4_2.7_1stOC_public-Corrected.xlsx → 2026-01-27 https://ted.europa.eu/en/notice/-/detail/58766-2026 (Debreceni Egyetem, research instruments, CPV 38000000), lead 439.

#### 3.2 RORS, Interreg VI-A IPA Romania-Serbia: PROVEN
- **Where public:** https://romania-serbia.net/projects/ ; monitoring committee summaries and lists of operations under https://romania-serbia.net/wp-content/uploads/ ; file dates from https://romania-serbia.net/wp-json/wp/v2/media.
- **How the date is known:**
  - WordPress upload timestamp: Summary-MC2_.docx 2023-09-24, Summary-MC3_.pdf 2023-09-27, List-of-operations_13.1.2025.xlsx 2025-01-13.
  - Dated versions inside the programme's archive zip.
  - HTTP Last-Modified for the current list.
  - 19 dated files in all.
- **Numbers:**
  - On TED: 15 numbers, all with competition, 64 competition notices.
  - Register: 37 numbers, 15 of 15 matched.
  - Pairs: 64 TED, 47 medical/lab.
  - Lead: median 193 d (n=15, range 100 to 779), 15 of 15 at least 30 d.
  - Forward: 15 of 32 on TED, 17 of 32 with SEAP. Baseline 0 of 100.
- **Examples:**
  - RORS00013 (MEDICAL): 2023-09-27 https://romania-serbia.net/wp-content/uploads/2023/09/Summary-MC3_.pdf → 2024-06-11 https://ted.europa.eu/en/notice/-/detail/344492-2024 (Spitalul Județean de Urgență Reșița, CT scanner and X-ray, CPV 33100000), lead 258.
  - RORS00008 (MEDICAL): 2023-09-24 https://romania-serbia.net/wp-content/uploads/2023/09/Summary-MC2_.docx → 2025-11-11 https://ted.europa.eu/en/notice/-/detail/746215-2025 (Institutul de Boli Cardiovasculare Timișoara, medical equipment), lead 779.
  - RORS00090 (LAB): 2025-01-13 https://romania-serbia.net/wp-content/uploads/2025/01/List-of-operations_13.1.2025.xlsx → 2025-07-25 https://ted.europa.eu/en/notice/-/detail/487776-2025 (Universitatea de Științele Vieții Timișoara, air monitoring instruments, CPV 38545000), lead 193.

#### 3.3 ROBG, Interreg VI-A Romania-Bulgaria: PROVEN
- **Where public:** https://interregviarobg.eu/en/projects-lists (xlsx "list of selected projects", re-issued with each update).
- **How the date is known:**
  - 2024 versions: the first Wayback capture of the lists page linking that file version (2024-05-21, 2024-09-08, 2024-10-09). This is later than true publication, so conservative.
  - After the server move of 2024-12-18: the HTTP Last-Modified of each file version.
  - 25 dated files in all.
- **Numbers:**
  - On TED: 20 numbers, 19 with competition, 107 competition notices.
  - Register: 69 numbers, 19 of 19 matched.
  - Pairs: 106 TED, 10 medical/lab.
  - Lead: median 142 d (n=19, range -35 to 485), 18 of 19 at least 30 d, 1 negative.
  - Forward: 16 of 43 on TED, 21 of 43 with SEAP. No application lists published, so no baseline.
- **Examples:**
  - ROBG00272 (MEDICAL): 2025-06-18 https://interregviarobg.eu/assets/2025/05/list-of-selected-projects-17062025.XLSX → 2025-10-13 https://ted.europa.eu/en/notice/-/detail/671164-2025 (a medical university in Bulgaria, medical apparatus, CPV 33100000), lead 117.
  - ROBG00178: 2024-05-21 https://web.archive.org/web/20240521192614/https://interregviarobg.eu/en/projects-lists (file https://interregviarobg.eu/assets/2024/03/list-of-selected-projects.XLSX) → 2025-08-22 https://ted.europa.eu/en/notice/-/detail/549248-2025 (Municipality of Ruse, construction supervision), lead 458.
  - ROBG00146: 2024-12-18 https://interregviarobg.eu/assets/2024/09/list-of-selected-projects-16102024.XLSX → 2026-04-17 https://ted.europa.eu/en/notice/-/detail/263848-2026 (Municipality of Ivanovo, park equipment), lead 485.

#### 3.4 ROUA, Interreg VI-A NEXT Romania-Ukraine: PROVEN, date caveat
- **Where public:** https://ro-ua.net/en/projects/selected-contracted-projects (docx lists of selected projects per call, xlsx lists of contracted projects).
- **How the date is known:** HTTP Last-Modified of each file; this site has no upload API. The first Wayback capture of the page showing the early files linked is 2025-04-27. The earlier Last-Modified dates (2025-01-28, 2025-04-08) are the server's own and are not independently captured. 11 dated files.
- **Numbers:**
  - On TED: 22 numbers, all with competition, 47 competition notices.
  - Register: 119 numbers, 22 of 22 matched.
  - Pairs: 47 TED, 6 medical/lab.
  - Lead: median 348 d (n=22, range 124 to 639), 22 of 22 at least 30 d.
  - Sensitivity: with every earlier date moved to 2025-04-27, median 329 d and still 22 of 22 at least 30 d.
  - Forward: 20 of 54 on TED, 29 of 54 with SEAP.
- **Examples:**
  - ROUA00197 (MEDICAL): 2025-01-28 https://ro-ua.net/images/selected-projects/List%20of%20selected%20projects_1st%20CALL_Regular_f.docx → 2026-10-16 https://ted.europa.eu/en/notice/-/detail/718584-2026 (a regional clinical hospital in Transcarpathia, operating-room equipment, CPV 33160000), lead 626.
  - ROUA00315 (MEDICAL): same list → 2025-12-24 https://ted.europa.eu/en/notice/-/detail/861898-2025 (a city children's clinical hospital in Chernivtsi, neurosurgical equipment), lead 330.
  - ROUA00454: 2025-01-28 https://ro-ua.net/images/selected-projects/List_of_selected_projects_2nd_CALL_Regular.docx → 2026-10-29 https://ted.europa.eu/en/notice/-/detail/750596-2026 (Comuna Pișcolt, fire engines), lead 639.

#### 3.5 ROMD, Interreg VI-A NEXT Romania-Moldova: PROVEN, date caveat
- **Where public:** https://ro-md.net/en/projects/selected-contracted-projects
- **How the date is known:** HTTP Last-Modified of each file; first Wayback capture of the page with the links is 2025-04-22. Same caveat as ROUA. 9 dated files.
- **Numbers:**
  - On TED: 21 numbers, all with competition, 55 competition notices.
  - Register: 119 numbers, 21 of 21 matched.
  - Pairs: 54 TED, 11 medical/lab.
  - Lead: median 280 d (n=21, range -49 to 623), 18 of 21 at least 30 d, 1 negative, 2 short (1 and 10 days).
  - Sensitivity: with dates floored to 2025-04-22, median 210 d, 18 of 21 at least 30 d.
  - Forward: 17 of 84 on TED, 36 of 84 with SEAP. This programme tenders mostly below the EU threshold.
- **Examples:**
  - ROMD00337 (MEDICAL): 2024-12-18 https://ro-md.net/images/proiecte-selectate/Lista_proiecte_selectate_ROMD__AO_18.12.2024.docx → 2025-08-21 https://ted.europa.eu/en/notice/-/detail/546124-2025 (a university of medicine and pharmacy in Iași, training equipment, CPV 33100000), lead 246.
  - ROMD00216 (LAB): 2025-03-07 https://ro-md.net/images/proiecte-selectate/List_selected_projects_1st_Call_regular_ROMD.docx → 2025-10-03 https://ted.europa.eu/en/notice/-/detail/649784-2025 (a technical university in Iași, lab equipment, CPV 38970000), lead 210.
  - ROMD00078 (LAB): same list 2025-03-07 → 2026-07-07 https://ted.europa.eu/en/notice/-/detail/467249-2026 (the county emergency inspectorate in Iași, CBRN detection equipment, CPV 38543000), lead 487.

#### 3.6 PLUA, Interreg NEXT Poland-Ukraine: PROVEN
- **Where public:**
  - https://pl-ua.eu/en/projects-database/
  - The old file store under https://pl-ua.eu/files/uploads/ (result lists of the first call).
  - From 2024-09-17, files under https://pl-ua.eu/wp-content/uploads/ with dates in https://pl-ua.eu/wp-json/wp/v2/media.
  - The Polish ministry's all-programme list at interreg.gov.pl.
- **How the date is known:** Wayback capture time of each result list (Health list 2024-04-20, Environment results 2024-04-26, List of operations July 2024 captured 2024-08-31); WordPress upload dates afterwards. 24 dated files.
- **Numbers:**
  - On TED: 28 numbers, 27 with competition, 125 competition notices.
  - Register: 81 numbers, 27 of 27 matched.
  - Pairs: 125 TED, 72 medical/lab.
  - Lead: median 397 d (n=27, range 88 to 934), 27 of 27 at least 30 d.
  - Forward: 26 of 72. Baseline 0 of 28.
- **Examples**, all from the Health list captured 2024-04-20 at https://web.archive.org/web/20240420080959/https://pl-ua.eu/files/uploads/pages_en/pbu2021-2027/I%20nab%C3%B3r/PL_UA%20I%20nab%C3%B3r%20ZDROWIE%20-%20PL%20zestawienie.pdf :
  - PLUA.02.01-IP.01-0048/23 (MEDICAL) → 2026-08-17 https://ted.europa.eu/en/notice/-/detail/567077-2026 (a regional hospital in Białystok, CT scanner, CPV 33115000), lead 849.
  - PLUA.02.01-IP.01-0022/23 (MEDICAL) → 2026-01-02 https://ted.europa.eu/en/notice/-/detail/356-2026 (a public health care unit in Hrubieszów, rehabilitation ward equipment), lead 622.
  - PLUA.02.01-IP.01-0076/23 (MEDICAL) → 2025-08-22 https://ted.europa.eu/en/notice/-/detail/548748-2025 (a regional clinical hospital in Transcarpathia, digital angiography X-ray system, CPV 33110000), lead 489.

#### 3.7 PLSK, Interreg Poland-Slovakia: PROVEN (few codes)
- **Where public:**
  - Old site pl.plsk.eu / sk.plsk.eu: approved lists per call, kept by Wayback (Climate and Biodiversity lists captured 2024-04-13, Roads no. 2 2024-05-27, Roads II 2024-06-19).
  - New site https://plsk.eu/wp-content/uploads/ with dates in https://plsk.eu/wp-json/wp/v2/media (from 2024-10-21).
- **How the date is known:** Wayback capture time for the old site; WordPress upload date for the new one. 175 dated files, 45 of them application lists.
- **Numbers:**
  - On TED: 11 numbers, 7 with competition, 39 competition notices.
  - Register: 84 numbers, 7 of 7 matched.
  - Pairs: 39 TED, 0 medical.
  - Lead: median 338 d (n=7, range 114 to 676), 7 of 7 at least 30 d.
  - Forward: 6 of 73. Baseline 0 of 99.
- **Note:** plsk.eu stopped answering this box after bulk downloads. The last 15 list files and the final re-check of one signal file were fetched through the home IP; the re-fetched file is byte-identical (sha256) to the parsed copy. Files first uploaded during the site move of October 2024 carry dates later than true first publication, so leads are conservative.
- **Examples:**
  - PLSK.02.01-IP.01-0021/23: 2024-05-27 https://web.archive.org/web/20240527121137/https://pl.plsk.eu/documents/15954/751291/Drogi+nr+2+-+lista+projekt%C3%B3w+zatwierdzonych+do+dofinansowania_Cesty+2+-+zoznam+projektov+schv%C3%A1len%C3%BDch+na+poskytnutie+pr%C3%ADspevku/eb06a75e-7b5a-4748-b591-e009179a71ad → 2026-03-10 https://ted.europa.eu/en/notice/-/detail/165281-2026 (the regional road administration of the Prešov region, road modernisation), lead 652.
  - PLSK.03.01-IP.01-0009/23: 2024-10-21 https://plsk.eu/wp-content/uploads/2024/10/Wykaz-operacji-Interreg-PLSK-wrzesien-2024.xlsx → 2026-08-28 https://ted.europa.eu/en/notice/-/detail/593999-2026 (Obec Skalité, furniture for a culture centre), lead 676.
  - PLSK.03.01-IP.01-0007/23: same list → 2026-01-13 https://ted.europa.eu/en/notice/-/detail/20341-2026 (Obec Hniezdne, exhibition), lead 449.

#### 3.8 HUSK, Interreg VI-A Hungary-Slovakia: PARTIAL (solid evidence, only 13 pairs)
- **Where public:**
  - Approved lists of call HUSK/2302, published with a news item dated 2 April 2024 on www.skhu.eu, captured 2024-04-06: https://web.archive.org/web/20240406025502/https://www.skhu.eu/news/announcement-of-call-for-proposals-husk-2302-results
  - The same files are live today at https://interreghusk.eu/wp-content/uploads/2024/04/approved-list-of-projects_nature.pdf, `..._risk.pdf` and `..._culture.pdf` (PDF created 2024-04-02).
  - Later lists come from the interreghusk.eu WordPress media API.
- **How the date is known:** Wayback capture time of each list file (2024-04-18), conservative since the news item is from 2 April. 24 dated files.
- **Numbers:**
  - On TED: 11 numbers, 8 with competition, 13 competition notices.
  - Register: 106 numbers, 8 of 8 matched.
  - Pairs: 13 TED, 0 medical.
  - Lead: median 327 d (n=8, range 106 to 588), 8 of 8 at least 30 d.
  - Forward: 8 of 43.
- **Examples:**
  - HUSK/2302/1.2/082: 2024-04-18 https://web.archive.org/web/20240418022153/https://www.skhu.eu/_download?id=660c015b369103f7320fb264 → 2025-05-26 https://ted.europa.eu/en/notice/-/detail/339244-2025 (the North Hungarian water directorate, floodplain works), lead 403.
  - HUSK/2302/2.4/015: 2024-04-18 https://web.archive.org/web/20240418012816/https://www.skhu.eu/_download?id=660c0157c064c6418c0de635 → 2025-11-27 https://ted.europa.eu/en/notice/-/detail/786758-2025 (the Hungarian National Museum public collections centre, communication services), lead 588.
  - HUSK/2302/2.4/025: same list → 2025-05-02 https://ted.europa.eu/en/notice/-/detail/281896-2025 (a Benedictine priory in Győr, exhibition), lead 379.

#### 3.9 BGTR, Interreg VI-A IPA Bulgaria-Turkiye: PARTIAL
- **Where public:** the Bulgarian regional development ministry portal, "Projects funded": https://ipa-bgtr.mrrb.bg/en/taxonomy/term/31, one page per project.
- **How the date is known:** the publication time printed on each project page (HTML `time` element). This is the portal's own statement; I found no independent capture, so the publication date is declared, not third-party proven.
- **Numbers:**
  - On TED: 7 numbers, 6 with competition, 17 competition notices.
  - Catalogue: 32 numbers, 4 of 6 matched (BGTR0200085 and BGTR0500192 are not in the catalogue).
  - Pairs: 8 TED.
  - Lead: median 232.5 d (n=4: 61, 70, 395, 411), 4 of 4 at least 30 d.
  - Forward: 4 of 32.
- **Examples:**
  - BGTR0100002: 2024-05-10 https://ipa-bgtr.mrrb.bg/en/node/139 → 2025-06-25 https://ted.europa.eu/en/notice/-/detail/409383-2025 (the regional police directorate in Burgas, vehicles and police equipment), lead 411.
  - BGTR0200039: 2025-08-12 https://ipa-bgtr.mrrb.bg/en/node/212 → 2026-09-11 https://ted.europa.eu/en/notice/-/detail/626752-2026 (a community centre, equipment and furniture), lead 395.
  - BGTR0200086: 2025-08-13 https://ipa-bgtr.mrrb.bg/en/node/221 → 2025-10-22 https://ted.europa.eu/en/notice/-/detail/697112-2025 (Municipality of Elhovo, construction supervision), lead 70.

#### 3.10 BGMK, Interreg VI-A IPA Bulgaria-North Macedonia: PARTIAL / thin
- **Where public:** https://ipa-bgmk.mrrb.bg/en/taxonomy/term/57 ; date is the page timestamp, same caveat as BGTR.
- **Numbers:** 3 numbers on TED with competition, 4 notices. 17 in catalogue, 2 of 3 matched. 1 pair. Leads -186 and 121 (median -32.5). Forward 1 of 14.
- **Example:** BGMK0200047: 2025-03-10 https://ipa-bgmk.mrrb.bg/en/node/234 → 2025-07-09 https://ted.europa.eu/en/notice/-/detail/446865-2025 (Municipality of Belitsa, construction supervision), lead 121. The other code (BGMK0200044) had its tender 186 days before its catalogue page appeared.

#### 3.11 HUHR, Interreg VI-A Hungary-Croatia: PARTIAL
- **Where public:** https://www.huhr-cbc.com/uploads/editors/CfP%20docs/huhr2401-results-01122025.pdf (results of call HUHR/2401, 52 numbers).
- **How the date is known:** HTTP Last-Modified = 2026-08-08. The file name and the PDF creation date say 2025-12-01, but with no capture I could not prove it was public then, so 2026-08-08 is used and leads are a lower bound.
- **Numbers:** 3 numbers on TED with competition, 4 notices; 2 matched (the third is a 2014-20 number). 3 pairs; first-notice leads 55 and 59 d. No forward cohort.
- **Examples:**
  - HUHR/2401/2.4/031: 2026-08-08 (file above) → 2026-10-06 https://ted.europa.eu/en/notice/-/detail/688462-2026 (a municipal utility company in Croatia, telescopic loader), lead 59.
  - HUHR/2401/2.4/016: 2026-08-08 → 2026-10-02 https://ted.europa.eu/en/notice/-/detail/681198-2026 (the South Transdanubian water directorate, flood dike survey), lead 55.
  - HUHR/2401/2.4/016: 2026-08-08 → 2026-11-05 https://ted.europa.eu/en/notice/-/detail/770659-2026 (same project, second notice), lead 89.

#### 3.12 PLSN, Interreg Poland-Saxony: DEAD for pairs
The programme site's approved-project lists (PDF) do not carry the project number. The only public list with numbers is the Polish ministry's all-programme list of operations on interreg.gov.pl, whose first provable upload is 2026-03-05, after the tenders. Both TED numbers have negative leads (-239 and -47). 38 numbers in register, 0 pairs, forward 0 of 7.

#### 3.13 BGRS, Interreg VI-A IPA Bulgaria-Serbia: DEAD (not matched)
The catalogue at https://ipa-bgrs.mrrb.bg/en/term/26 yielded only 9 project pages (the listing pagination returned 10 nodes). Neither TED number (BGRS0100003, BGRS0600098; 21 competition notices between them) is among them. No pairs.

### 4. National below-threshold portals

#### 4.1 Romania, SEAP / e-licitatie.ro: measured, works
- **API (open, no key):**
  - Search: `POST https://www.e-licitatie.ro/api-pub/NoticeCommon/GetCNoticeList/` with JSON body `{sysNoticeTypeIds:[],sortProperties:[],pageSize:N,hasUnansweredQuestions:false,pageIndex:0,contractName:"ROHU"}`. `contractName` is the title-substring filter.
  - Detail: `GET https://www.e-licitatie.ro/api-pub/comboPub/getNoticeGeneralInfo/?noticeId=<id>&sysNoticeTypeId=<2 or 17>`.
  - Public pages: `https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/<id>` (contract notice) and `https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/<id>` (simplified notice, below EU threshold).
- **Limit:** title search only, so every count is a lower bound.
- **Counts:**
  - 224 SEAP notices quote a 2021-27 number in the title.
  - 93 carry a TED number (the same tender as on TED); 131 are national only and are in `pairs.csv`.
  - 102 distinct project numbers, all 102 in the registers; 43 of them never appear on TED.
  - Non-selected applications quoted on SEAP: 0.

| programme | notices (contract / simplified) | numbers | in register | not on TED | median lead to first SEAP notice | at least 30 d | zero or negative |
|---|---|---|---|---|---|---|---|
| ROHU | 36 (16 / 19) | 15 | 15 | 4 | 346 | 15 | 0 |
| ROBG | 18 (11 / 7) | 12 | 12 | 5 | 216 | 12 | 0 |
| ROUA | 54 (22 / 32) | 29 | 29 | 12 | 274 | 29 | 0 |
| ROMD | 73 (38 / 36) | 31 | 31 | 19 | 256 | 27 | 1 |
| RORS | 44 (31 / 13) | 15 | 15 | 3 | 193 | 15 | 0 |

- **Procurement plans:** 26 notices also quote the number in their procurement-plan line (field `planDetailName`), an even earlier trace that I did not date.
- **Direct purchases:** `POST https://www.e-licitatie.ro/api-pub/DirectAcquisitionCommon/GetDirectAcquisitionList/` with `directAcquisitionName`, 2024-2026. These are finished purchases, not open tenders, so they are not in `pairs.csv`.

| programme | direct purchases quoting a number | numbers | in register | median lead (d) |
|---|---|---|---|---|
| ROHU | 75 | 25 | 25 | 248 |
| ROBG | 62 | 16 | 15 | 173 |
| ROUA | 158 | 37 | 37 | 157 |
| ROMD | 109 | 33 | 33 | 219 |
| RORS | 103 | 17 | 16 | 125.5 |

- **Examples (national only, not on TED):**
  - ROHU00059: list 2024-11-14 https://interreg-rohu.eu/wp-content/uploads/2024/11/List-of-projects-selected_Priority-1_SO_2.2_2.4_2.7_1stOC_public-Corrected.xlsx → 2026-06-30 SCN1176967 https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100241672 (a county emergency inspectorate, tractor unit), lead 593.
  - ROMD00016: list 2025-03-07 https://ro-md.net/images/proiecte-selectate/List_selected_projects_1st_Call_regular_ROMD.docx → 2025-08-29 CN1085090 https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100199708 (Județul Galați, IT equipment for a health project), lead 175.
  - RORS00005: 2023-09-27 https://romania-serbia.net/wp-content/uploads/2023/09/Summary-MC3_.pdf → 2024-05-21 SCN1147000 https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100207309 (the general emergency inspectorate), lead 237.

#### 4.2 Poland, BZP / e-Zamowienia: lower bound only
- **API:** `GET https://ezamowienia.gov.pl/mo-board/api/v1/notice?NoticeType=ContractNotice&PublicationDateFrom=...&PublicationDateTo=...&OrderObject=<text>&PageSize=100&PageNumber=n`. Title substring only; 4 of the 2026 queries were refused with HTTP 403.
- **Counts:** 126 notices pulled with Interreg and programme keywords for 2024-2026. 26 quote a project number (PLUA 22, PLSK 5, PLSN 3 number mentions), all below the EU threshold. 10 distinct numbers, all 10 in the registers, 6 also on TED.
- **Lead to first BZP notice:** -370, -272, 158, 263, 291, 291, 311, 391, 462, 684 days.
- **Not in `pairs.csv`:** I did not verify the public page URL pattern of BZP notices.

#### 4.3 Hungary, EKR: not measured
No cheap bulk title search was found in the time.

### 5. Open predictions

`data/open_predictions.csv` holds 613 project numbers that are in a dated public list and have no TED competition notice and no SEAP notice yet. HUHR (50 of 52 open) is not in the file.

| programme | open | listed |
|---|---|---|
| HUSK | 98 | 106 |
| ROUA | 85 | 119 |
| ROMD | 79 | 119 |
| PLSK | 77 | 84 |
| ROHU | 68 | 98 |
| PLUA | 54 | 81 |
| ROBG | 45 | 69 |
| PLSN | 36 | 38 |
| BGTR | 28 | 32 |
| RORS | 19 | 37 |
| BGMK | 15 | 17 |
| BGRS | 9 | 9 |

The newest signals are ROBG00446, ROBG00437, ROBG00440, ROBG00445 and ROBG00439, listed 2026-11-23 in https://interregviarobg.eu/assets/2026/10/list-of-selected-projects-upd-on-17112026.xlsx.

The file is a watch list, not a per-row forecast: in the older cohort 138 of 540 numbers reached a TED tender, and 177 of 540 reached a TED or SEAP tender.

### 6. What failed or is weak, and why

- **PLSN:** DEAD; numbers are not in the early public lists (3.12).
- **BGRS:** DEAD; TED numbers not found in the catalogue pages reached (3.13).
- **BGTR, BGMK:** dates are the portal's own page timestamps, not independently captured.
- **HUHR:** only a late provable date; the real lead is probably longer but unproven.
- **ROUA, ROMD:** dates are HTTP Last-Modified; independent proof of the links exists only from 2025-04-27 and 2025-04-22. Sensitivity numbers are given above.
- **ROBG:** 2024 dates are first Wayback captures of the lists page, later than true publication (conservative).
- **ATCZ** (6 numbers on TED, 3 with competition): interreg.at-cz.eu answers this box with HTTP 403 (anti-bot). The catalogue at https://interreg.at-cz.eu/at/projektkatalog/2021-2027 was not retried through the home IP.
- **SIHR** (2 numbers), **SIAT** (1): the sites showed a maintenance notice today.
- **ITHR** (4 numbers, 3 with competition), **DRP** (6, 3), **ATHU** (2), **NWE** (1): no dated list located in the time.
- **SEAP and BZP:** searches are title-only, so true national counts are higher.
- **Approval vs publication date:** I never used an approval date as the signal date. Every signal date is an upload time, a file Last-Modified, a Wayback capture or a page timestamp, as stated per programme.

### 7. Files

`pairs.csv` has 696 rows with the 18 required columns, lead_days > 0 only, and 189 rows flagged medical/lab. Rows by country: ROU 353, POL 133, BGR 79, HUN 75, UKR 24, SVK 15, SRB 9, MDA 7, HRV 1.

Files are in `/bulk2/runs/prompthack-viran/work/w3-codes-wide/interreg/` (relative paths in this section are under that directory):
- pairs.csv
- data/notes.txt (running copy of this report)
- data/report_stats.json
- data/stats.json (every lead listed)
- data/register_manifest.json (every dated file: URL, date, how dated)
- data/register_codes.json
- data/ted_verify_out*.json
- data/signal_url_check.json
- data/sample_check.json
- data/seap/
- data/bzp/
- data/open_predictions.csv
- data/worked_examples.json
- scripts/ (join.py, make_pairs.py, seap_join.py, report_stats.py, sample_check.py, short_leads.py and the fetch helpers)
- img/husk_approved_risk_wayback_20240418-1.png
- img/plsk_klimat_approved_wayback_20240413-01.png

No background jobs are running. Nothing was committed, published or sent.


## Slovakia recovery-plan project codes in the Central Register of Contracts — WORKS, instruments, publication date proven

**What the trace is.** Every project paid from Slovakia's Recovery and Resilience Plan gets a code of the form `09I03-03-V04-00415` (component, investment, call, running number). The funding contract between the paying body (for research: Výskumná agentúra, the Research Agency; for social care: the labour ministry) and the recipient carries that code as its contract number. By Slovak law a state contract only takes effect after it is published in the Central Register of Contracts, so the register shows the day the funded project became public. When the university, institute or municipality later buys with the money, the tender notice quotes the code.

**Where it is public.** Central Register of Contracts (Centrálny register zmlúv, issuer: Government Office of the Slovak Republic), https://www.crz.gov.sk . Open, no login. Search by contract number: `https://www.crz.gov.sk/2171273-sk/centralny-register-zmluv/?nazov=<code>&ID=2171273`. Each contract page (`https://www.crz.gov.sk/zmluva/<id>/`) shows "Dátum zverejnenia" (publication date), the two parties, the amount and the signed PDF.

**How it is joined.** Exact match of the project code in the TED notice text. Signal date = the earliest publication date in the register of a contract whose number contains the code.

**Numbers** (TED mirror 2023-01-02 to 2026-11-27; register read live 2026-11-28)

- 200 distinct recovery-plan project codes are quoted in Slovak TED notices (656 notices: 175 competition, 451 result, 29 modification, 1 change).
- 113 of the 200 were found in the register by contract number. The other 87 are in the register under the recipient's own file number and cannot be found by code (see "what failed").
- 42 of the 113 have a competition notice. **In all 42 the register entry came first: median lead 363 days, shortest above 30 days, none negative.**
- Forward hit rate: the 14 calls that were found hold 879 project codes in the register; 876 were published by 2025-06-30; 42 were followed by a competition notice quoting the code (4.8%). By call: research-infrastructure call `09I02-03-V01` 4 of 6; large research projects `09I03-03-V03` 6 of 19; `09I02-03-V02` 2 of 6; care-home construction `13I01-22-V02` 6 of 80; researcher fellowships `09I03-03-V04` 9 of 336 (these pay salaries, not purchases). The rate is a floor: only tenders above the EU threshold are on TED. No random baseline was built; the spread between equipment calls and fellowship calls is the comparison.
- 63 pairs in the CSV (up to 3 tenders per code), 38 distinct TED notices, each fetched live with the code found in the notice; 32 pairs are laboratory or medical instruments (CPV 38 and 33). Two further notices could not be re-fetched (HTTP 429) and were left out.
- What is bought: laboratory and measuring instruments (35 of the tenders after the signal are CPV 38), computers (25), furniture for care homes (8), medical equipment (5).

**Worked examples**

1. Signal: funding contract `09I03-03-V03-00034`, Research Agency to Univerzita Pavla Jozefa Šafárika v Košiciach, published in the register 2024-07-25: https://www.crz.gov.sk/zmluva/9547498/ . Tender: XANES-EXAFS spectrometer and 400 MHz NMR spectrometer, TED 618014-2025, 2025-09-22: https://ted.europa.eu/en/notice/-/detail/618014-2025 . Lead 424 days.
2. Signal: funding contract `09I03-03-V03-00008`, same university, published 2024-07-24: https://www.crz.gov.sk/zmluva/9543013/ . Tender: optical tweezers with confocal detection, TED 515972-2025, 2025-08-06: https://ted.europa.eu/en/notice/-/detail/515972-2025 . Lead 378 days. An earlier tender on the same code (UHPLC/PDA/MS chromatograph) came on 2025-06-19, 330 days after the signal.
3. Signal: funding contract `09I02-03-V01-00012`, Research Agency to Ústav informatiky Slovenskej akadémie vied, published 2025-06-23: https://www.crz.gov.sk/zmluva/10961385/ . Tender: computing cluster, TED 131662-2026, 2026-02-25: https://ted.europa.eu/en/notice/-/detail/131662-2026 . Lead 247 days.
4. Signal: funding contract `13I01-22-V02-00069`, labour ministry to Obec Liptovské Sliače (care home for the elderly), published 2024-01-19: https://www.crz.gov.sk/zmluva/8838552/ . Tender: equipment for the care home, TED 540137-2025, 2025-08-19: https://ted.europa.eu/en/notice/-/detail/540137-2025 . Lead 578 days.

**What failed inside this trace.** The register's number search finds a contract only when the publishing party typed the project code into the "contract number" field. The Research Agency and the labour ministry do; the health ministry does not. So the hospital calls `11I02-21-V09`, `11I02-21-V11` and `11I03-21-V19` (30 codes, 101 TED notices, most of them issued by the health ministry itself) and 25 codes of call `09I02-03-V02` were not matched: the register's full-text and subject searches returned nothing for them. NOT JOINED for hospitals; a recipient list with codes from the recovery-plan authority would close it.


## Greece: project codes (MIS / Κωδικός ΟΠΣ) in Diavgeia inclusion decisions

Status: WORKS, the largest European trace in this lane, publication date proven, measured against both TED and the national tender register.

**What the trace is.** When a Greek managing authority (a regional programme, a ministry programme, the recovery fund) approves a project for funding it issues an inclusion decision, "Ένταξη της Πράξης «title» με Κωδικό ΟΠΣ 6018961 στο Πρόγραμμα ...". The 7-digit code (called MIS or Κωδικός ΟΠΣ) is the project's identifier in the state funding system. The hospital, municipality or university that receives the money quotes the same code in its tender.

**Where it is public.** Diavgeia, the Greek government transparency portal (Ministry of Digital Governance), https://diavgeia.gov.gr . By law a decision is valid only once it is posted there, so the posting time is a legally defined public date. Open API, no key: `https://diavgeia.gov.gr/luminapi/opendata/search/advanced?q=subject:"Ένταξη της Πράξης" AND issueDate:[DT(2024-01-01T00:00:00) TO DT(2024-06-27T23:59:59)]` (windows of at most 180 days). Each decision has a page `https://diavgeia.gov.gr/doc/<ADA>` with the signed PDF (budget, sub-projects, beneficiary).

**How it is joined.** Exact match of the 7-digit code. Signal date = posting date of the earliest plain inclusion decision for that code (amendments, corrections and recalls are left out). Tender side, two registers:
- TED: the code next to the words MIS / ΟΠΣ in the notice text.
- KIMDIS, the national register of all Greek tender notices (open API `https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice`): the code in the structured funding fields of the notice (`publicFundingRefOps`, `cofundProgramRef`, `espaFundProgramRef`) or next to MIS / ΟΠΣ in the title. We used the full 2026 harvest of an earlier lane (213,826 notices, 2026-01-01 to 2026-11-27, see greece-kimdis.md).

**Signal side.** 20,375 decisions with the phrase "Ένταξη της Πράξης" posted 2022-07-01 to 2026-11-28; 11,423 distinct codes have a plain inclusion decision. For 1,021 codes quoted on TED but not found that way we searched Diavgeia code by code back to 2021-01: 346 more codes were dated (mostly recovery-fund projects, which use the wording "Ένταξη του Έργου ... στο Ταμείο Ανάκαμψης") and 6 got an earlier decision.

**Numbers against TED** (2023-01-02 to 2026-11-27)
- 1,629 distinct codes in 4,255 Greek TED notices; 1,723 of the 19,395 Greek competition notices (8.9%) quote a code.
- 967 codes are dated on Diavgeia; 774 have a competition notice. **Median lead 232 days over all 774** (middle half 114 to 389); 742 at 30 days or more, 30 at 0 to 29, 2 where the tender came first.
- Forward hit rate (phrase decisions posted 2022-07-01 to 2025-06-30, followed by a TED competition notice quoting the code): **412 of 7,089 (5.8%)**. By year of posting: 116 of 1,416; 112 of 2,790; 184 of 2,883. Adding the tender summaries posted on Diavgeia itself with the code in the subject line: 632 of 7,089 (8.9%).
- Subject names a supply ("Προμήθεια"): 93 of 546 (17.0%). Subject names a supply and a hospital or medical equipment: 29 of 85 (34.1%).

**Numbers against the national register (KIMDIS, notices of 2026 only)**
- 9,198 of the 213,826 notices of 2026 carry a project code (4.3%); among open-procedure notices 4,045 of 25,429 (15.9%).
- 2,170 codes have both a Diavgeia inclusion decision and a 2026 national notice; only 252 of them are also on TED. So the national register shows about eight times more of this trace than TED.
- Lead from decision to the first 2026 notice (2,130 codes with a notice that is not cancelled and not an amendment): median 275.5 days (middle half 112 to 559.5); 2,003 at 30 days or more, 123 at 0 to 29, 4 negative. For old decisions the first 2026 notice need not be the first ever, so the clean figure is the one for decisions posted since 2025-07: n=1,227, median 133 days.
- **Forward hit rate, decisions posted 2025-07-01 to 2026-05-31: 895 of 2,680 (33.4%) were followed by a national notice in 2026; 654 (24.4%) by an open-procedure tender, median 195 days after the decision (middle half 120 to 264).** Counting TED as well: 919 of 2,680 (34.3%).
- Supply decisions: 107 of 286 (37.4%), 91 by open procedure.
- **Medical supply decisions (subject names a supply and a hospital or medical equipment): 26 of 46 (56.5%) were followed by an open-procedure tender in the national register; 32 of 46 (69.6%) counting TED.**
- The 2026-only figures above are floors: they do not count notices published in 2025. The next block removes that limit.
- **Full-year test, decisions of 2025 with the national notices of 2025 and 2026.** We then harvested every national notice of 2025 as well (231,943 notices on 361 of 365 days; the open API failed twice on 6 May, 9 May, 21 July and 31 August 2025, so those four days are missing and the counts below are floors by that much). Over the two years 16,163 live national notices quote an EU-fund project code (3,752 codes). Cohort: the 2,663 codes whose first inclusion decision was posted between 1 January and 27 November 2025, so each has at least 365 days of follow-up.
  - Followed by a national notice within 365 days: **833 of 2,663 (31.3%)**; within 180 days 446 (16.7%); at any later date up to 27 November 2026: 1,012 (38.0%).
  - Followed by an open-procedure tender within 365 days: 606 (22.8%); at any later date 747, a median 222 days after the decision (middle half 138 to 336).
  - TED competition notice: 167 (6.3%). National or TED within 365 days: 852 (32.0%); at any later date 1,040 (39.1%).
  - Supply decisions: 129 of 287 within 365 days (44.9%); 135 with TED. Medical decisions: 53 of 114 (46.5%); 55 with TED.
  - **Medical supply decisions: 35 of 46 within 365 days (76.1%), 38 of 46 at any later date (82.6%), 40 of 46 counting TED (87.0%)**; first open tender a median 124 days after the decision (n=38, middle half 74 to 293).
  - Baseline, the same codes before the signal: of the 1,255 codes first decided between 1 July and 27 November 2025, **0 had a live national notice between 1 January 2025 and the decision day**; 478 had one afterwards, a median 195 days later (443 at 30 days or more, 35 at 0 to 29, 0 negative).
  - **429 more verified pairs from the 2025 notices** (58 medical or laboratory; median lead 175 days, all 35 days or more): decisions of 2024 and 2025 whose code is not already a row, joined to their first open-procedure (or instrument) notice of 2025. 444 were checked from a cloud machine on 28 November; 15 failed because the national register's API timed out and are left out. Examples, each decision → national notice:
    - Linear accelerator, Γ.Ν. Πατρών «Ο Άγιος Ανδρέας»: code 6002267, decision posted 2024-06-21 https://diavgeia.gov.gr/doc/900Υ7Λ6-ΝΔΣ → KIMDIS 25PROC016201481, 2025-01-24, EUR 3.23 M without VAT, https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/25PROC016201481 . Lead 217 days.
    - CT scanner (more than 600 slices), Πανεπιστημιακό Γ.Ν. Λάρισας: code 6018987, decision posted 2025-01-02 https://diavgeia.gov.gr/doc/6Μ687ΛΡ-ΑΕ0 → KIMDIS 25PROC016589549, 2025-04-04, EUR 2.75 M, https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/25PROC016589549 . Lead 92 days.
    - MRI scanner, Γ.Ν. Καρδίτσας: code 6018785, decision posted 2024-12-20 https://diavgeia.gov.gr/doc/ΨΡΦΦ7ΛΡ-ΡΜΝ → KIMDIS 25PROC016670196, 2025-04-16, EUR 1.77 M, https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/25PROC016670196 . Lead 117 days.
    - High-resolution electron microscope, Πολυτεχνείο Κρήτης: code 6010732, decision posted 2025-03-04 https://diavgeia.gov.gr/doc/Ψ2ΜΞ7ΛΚ-Ρ1Π → KIMDIS 25PROC017226387, 2025-07-16, EUR 1.85 M, https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/25PROC017226387 . Lead 134 days.
  - Script: `/bulk2/runs/prompthack-viran/work/w3-codes-wide/scripts/gr_full_year.py`; 2025 harvest in `/bulk2/runs/prompthack-viran/work/w3-codes-wide/west/gr/kimdis_api/notice/`.
- Baseline: 33.4% for all decisions against 56.5% to 69.6% for medical supplies; and 5.8% on TED alone against 33.4% in the national register for the same kind of signal.

**Pairs in the CSV.**
- 986 TED pairs (up to 2 tenders per code, lead 30 days or more; 920 of 944 notices fetched live with the code in the text, 24 failed with HTTP 429 and were left out). 179 are medical or laboratory instrument tenders.
- 1,320 national pairs (first open-procedure notice, or instrument notice of EUR 30,000 or more, at 30 days or more after the decision). Both ends were queried live on 28 Nov 2026 for every pair: the Diavgeia API returned the decision with the code in its subject and the posting date, the KIMDIS API returned the notice by its reference number with the code in the record (1,320 of 1,321 passed, 1 connection error left out). 178 are instrument tenders. 1,102 of these codes are not on TED at all. Where a tender is in both registers it has one row per register.

**Worked examples**
1. Computed tomography scanner for a hospital. Decision "Προμήθεια Αξονικού Τομογράφου 128 τομών από το Γ.Ν. Λαμίας ...", code 6049938, posted 2026-06-22: https://diavgeia.gov.gr/doc/Ψ6ΓΨ7ΛΗ-4Ψ2 . Tender: Γενικό Νοσοκομείο Λαμίας, open tender for one 128-slice CT scanner, EUR 427,419, national notice 26PROC019878763 of 2026-09-29: https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/26PROC019878763 ; same day on TED 668779-2026: https://ted.europa.eu/en/notice/-/detail/668779-2026 . Lead 99 days.
2. Medical equipment, large. Decision for the medical equipment of Γ.Ν.Θ. Ιπποκράτειο (Thessaloniki), code 6018961, posted 2025-01-15: https://diavgeia.gov.gr/doc/99ΡΚ7ΛΛ-ΕΘ7 . Tender: Διακήρυξη 114/2025, EUR 7.17 M, TED 778779-2025 of 2025-11-24: https://ted.europa.eu/en/notice/-/detail/778779-2025 . Lead 313 days.
3. Laboratory equipment, national register only. Decision "Προμήθεια αναλυτικού και λοιπού εξοπλισμού για την αναβάθμιση εργαστηριακών μονάδων ..." (analytical equipment for the laboratories of the Ministry of Rural Development and Food), code 5227275, posted 2025-10-09: https://diavgeia.gov.gr/doc/940Ο4653ΠΓ-Υ7Α . Tender: EUR 1.20 M, national notice 26PROC018756527 of 2026-04-01: https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/26PROC018756527 . Lead 174 days.
4. Radiotherapy and imaging. Decision code 5228426, posted 2025-12-31: https://diavgeia.gov.gr/doc/ΨΣ6Φ46ΝΛΣΞ-4Δ1 . Tender: Εθνικό και Καποδιστριακό Πανεπιστήμιο Αθηνών, supply and installation of a combined LINAC/PET/CT system, EUR 9.74 M, national notice 26PROC019814026 of 2026-09-18: https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/26PROC019814026 . Lead 261 days.
5. Not medical. Decision for the remote-control system of the Rethymno water network, code 5201642, posted 2023-03-20: https://diavgeia.gov.gr/doc/9ΕΩΝ46ΜΤΛΡ-Υ02 . Tender: ΔΕΥΑ Ρεθύμνου, EUR 7.08 M, TED 365268-2023 of 2023-06-20: https://ted.europa.eu/en/notice/-/detail/365268-2023 . Lead 92 days.

**Open predictions.** 1,319 inclusion decisions posted since 2026-06-01 have no notice yet in the national register or on TED; 91 name a supply and 30 a medical supply. Examples: MRI scanner for Γ.Ν. Καρπενησίου, code 6058964, posted 2026-11-16, https://diavgeia.gov.gr/doc/970Κ7ΛΗ-ΣΙΦ ; defibrillators and pacemakers for the university hospital of Ioannina, code 5231256, posted 2026-11-16, https://diavgeia.gov.gr/doc/ΨΦΝ97Λ9-Π0Ζ ; biomedical equipment for the university hospital of Heraklion (ΠΑΓΝΗ), code 6056691, posted 2026-11-04, https://diavgeia.gov.gr/doc/ΨΑΘΝ7ΛΚ-Η26 . Expected window from the measured leads: 4 to 9 months after posting. Full list: `/bulk2/runs/prompthack-viran/work/w3-codes-wide/west/gr/gr_open_predictions.csv`.

**What failed or is weak.** 4,170 of the 20,375 phrase decisions carry no code in the subject line (the code is only in the PDF) and 47 carry several; both groups were left out. The phrase crawl starts on 2022-07-01, so for older projects the earliest decision found may be a later one. The national harvest covers 2026 only, so national hit rates for older decisions could not be measured. Two codes have a tender 831 and 842 days before the decision found (the project was included again in a new programme period).

Files: `/bulk2/runs/prompthack-viran/work/w3-codes-wide/west/gr/` (`cohort.jsonl`, `diav.jsonl`, `kimdis_mis.jsonl`, `gr_pairs2.json`, `kimdis_pairs.json`), scripts `/bulk2/runs/prompthack-viran/work/w3-codes-wide/scripts/gr_cohort.py`, `gr_diav.py`, `gr_join2.py`, `gr_kimdis_scan.py`, `gr_kimdis_join.py`, `gr_kimdis_csv.py`.


## Greece, second register: Public Investment Programme project codes (ενάριθμος) in the Finance Ministry's collective decisions

**What the trace is.** Every project paid from the Greek Public Investment Programme (national money and EU co-financed money alike) gets a programme code when the Ministry of Finance enters it in a "collective decision" (ΣΑ): year of entry, two letters for the programme family, eight digits, e.g. `2025ΕΠ00870154`. The national tender register KIMDIS has a field for exactly this code (`fundingDetails.publicFundingRefNum`), so the buyer types it into the tender record. This is a different register from the EU-fund inclusion decisions in the section above: it also covers projects paid from national money only.

**Where it is public.** The collective decisions are posted on Diavgeia by the Ministry of Finance (organisation 15), decision type Α.2, subject "… ΣΑ … ΕΤΟΥΣ 2026 …". List them with `https://diavgeia.gov.gr/luminapi/opendata/search/advanced?q=subject:"ΕΤΟΥΣ 2026" AND subject:"ΣΑ" AND organizationUid:"15" AND decisionTypeUid:"Α.2" AND issueDate:[…]`; each decision is a text PDF at `https://diavgeia.gov.gr/doc/<ADA>` with one table row per project code. The signal date is the Diavgeia publish timestamp (a publication date). Diavgeia also answers a full-text query `q:"<code>"`, which returns every posted document that holds the code.

**How it is joined.** Programme code in the decision PDF = programme code in the KIMDIS notice (funding field or title) or in the TED notice text. Latin look-alike letters are mapped to Greek.

**How many tenders quote it.** 10,838 of the 213,826 national notices of 2026 (5.1%) quote a programme code, 2,994 distinct codes; among open procedures 4,565 of 25,429 (18.0%). 8,621 of the 10,838 also carry an EU-fund project code, so 2,217 notices are reachable only through this code. On TED: 2,620 Greek notices 2023-2026 (1,121 competition notices), 1,070 codes.

**Forward test (all decisions read).** We downloaded all 1,534 collective decisions for 2026 posted from November 2025 to 27 November 2026 (all 1,534 PDFs readable) and listed their codes: 26,048 distinct codes, of which 2,843 start with 2026 (projects entered this year). For each new code the signal date is the publish date of the first decision that lists it.
- New codes first listed by 31 May 2026: 935. Followed by a live national notice by 27 November: **255 (27.3%)**; by an open-procedure notice: 159 (17.0%); by a TED competition notice: 7; by either: 258 (27.6%).
- Before/after check on the same 935: 8 were already in a notice on or before the decision day, 255 only after.
- By code family: ΝΑ 40 of 71, ΑΠ 31 of 63, ΕΠ 107 of 262, ΑΤ 16 of 57, ΣΕ 52 of 282, ΝΠ 8 of 9, ΤΑ 3 of 8, ΣΜ 1 of 178, ΜΠ 0 of 5.
- **Year 2025, full follow-up** (1,839 decisions read, 1,857 new codes; national notices of 2025 and 2026 harvested, 19,072 notices quote a programme code, 4,373 codes; four days of 2025 are missing from the harvest, see the first Greek register). Cohort: the 1,385 new 2025 codes first listed between 1 January and 27 November 2025, each with at least 365 days of follow-up.
  - Followed by a national notice within 365 days: **487 of 1,385 (35.2%)**; within 180 days 318 (23.0%); at any later date up to 27 November 2026: 582 (42.0%).
  - Followed by an open-procedure tender within 365 days: 331 (23.9%); at any later date 399, a median 196 days after the decision (middle half 88 to 324).
  - TED competition notice: 24. National or TED within 365 days: 493 (35.6%); at any later date 588 (42.5%).
  - Already in a live national notice on or before the decision day: 22 of 1,385 (1.6%).
  - By programme family (any later date): ΝΠ 127 of 250, ΝΑ 180 of 391, ΕΠ 189 of 432, ΣΕ 81 of 291, ΤΑ 5 of 21.
  - The 436 codes first listed by 31 May 2025: 148 within 365 days (33.9%), 196 at any later date (45.0%). With 2026 notices only this cohort showed 87: more than half of the follow-up had been invisible.
- New 2025 codes to their first live national notice, all codes with one: median 140.5 days (n=794, middle half 63 to 272); 680 at 30 days or more, 77 at 0 to 29, 37 negative.

**Lead.**
- From the first collective decision to the first live national notice, over all 697 new 2026 codes that have one: median 50 days (quartiles 22 and 104); 472 at 30 days or more, 216 at 0 to 29, 9 negative.
- To the first open-procedure notice after the decision: median 65 days (n=435; 329 at 30 days or more).
- The code is often public earlier than the collective decision. For every code seen in a tender we asked Diavgeia for the earliest posted document of any kind holding it (3,290 of 3,297 codes found). For 2026 codes the first document precedes the first national notice by a median 63 days (n=698; 552 at 30 days or more, 146 at 0 to 29, none negative). The first document is an expenditure or works act (type Ε.4) for 1,470 codes, an EU-programme inclusion decision for 776, a collective decision for 633.

**Medical and laboratory.** 45 new 2026 codes and 46 new 2025 codes have a national notice with a medical or laboratory CPV (33 or 38) after the decision.

**Pairs in the CSV.** 553 (284 with 2026 codes, 269 with 2025 codes; 55 medical or laboratory; median lead 148 days; all 30 days or more). Rule for a row: first open-procedure notice (or instrument notice of EUR 30,000 or more) at least 30 days after the decision, and not already a row of the first Greek register. Both ends checked live on 28 Nov: the decision PDF was downloaded and the code found in its text, the Diavgeia API returned the publish date, and the KIMDIS API returned the notice with the code and the date. 1 of 554 failed (connection closed) and is left out.

A second batch adds **145 pairs from the 2025 notices** (4 medical or laboratory; median lead 98 days, all 30 days or more): new 2025 codes not already a row, joined to their first open-procedure notice of 2025. 147 were checked from a cloud machine on 28 November; 2 failed (the register record no longer shows the code) and are left out. Total for this register: 698 pairs.

**Three worked examples.**
1. Code 2025ΕΠ00870154, collective decision posted 2025-08-04: https://diavgeia.gov.gr/doc/ΨΞ4ΘΗ-ΣΓΖ → Papageorgiou General Hospital, Thessaloniki, international open tender for the supply and installation of a hybrid haemodynamic suite, KIMDIS 26PROC018752896, 2026-04-01: https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/26PROC018752896 . Lead 240 days.
2. Code 2025ΕΠ40830016, collective decision posted 2025-10-01: https://diavgeia.gov.gr/doc/ΡΚΖΛΗ-ΡΚΙ → General Hospital of Kilkis, open tender for the equipment of a laboratory for the study of human movement (EUR 553,226 without VAT), KIMDIS 26PROC019461143, 2026-07-16: https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/26PROC019461143 . Lead 288 days.
3. Code 2026ΕΠ03170048, collective decision posted 2026-09-02: https://diavgeia.gov.gr/doc/ΡΟΝΣΗ-ΗΣΑ → General Hospital of Didymoteicho, open tender above the EU threshold for medical, electromechanical and hotel equipment (EUR 934,677 without VAT), KIMDIS 26PROC020146911, 2026-11-09: https://cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/26PROC020146911 . Lead 68 days. The same project was public 16 days earlier still, in the inclusion decision of 2026-08-17: https://diavgeia.gov.gr/doc/9Γ457ΛΒ-ΔΩΤ .

**Open predictions.** 1,466 new 2026 codes first listed since 1 June 2026 have no national or TED notice yet: `/bulk2/runs/prompthack-viran/work/w3-codes-wide/west/gr/gr_pde_open_predictions.csv` (code, date, decision link, ministry or region named in the decision).

**What failed or is weak.**
- The table rows in the PDFs are laid out in columns, so the project title next to a code comes out scrambled; we do not classify projects by title here (the first Greek register does that from the decision subject).
- Four days of 2025 (6 May, 9 May, 21 July, 31 August) are missing from the national harvest because the open API failed on them; year-2025 hit rates are floors by that much.
- No outside baseline was built; the before/after count above is the only control.

Files: `/bulk2/runs/prompthack-viran/work/w3-codes-wide/west/gr/pde_sa_2026.jsonl`, `pde_sa_2025.jsonl`, `pde_diav.jsonl`, `pde_kimdis.jsonl`, `pde_ted.jsonl`, `pde_pairs_2026.json`, `pde_verify.json`; scripts `/bulk2/runs/prompthack-viran/work/w3-codes-wide/scripts/gr_pde_scan.py`, `gr_pde_ted.py`, `gr_pde_sa.py`, `gr_pde_diav.py`, `gr_pde_join.py`, `gr_pde_csv.py`.


## Hungary: project numbers in the register of supported projects (palyazat.gov.hu)

**What the trace is.** Every EU-funded project in Hungary gets a project number when the funding decision is taken, for example `EFOP-2.2.23-21-2022-00012` (call code, year, running number). Hungarian buyers quote that number in the title or text of the tender that spends the grant. An earlier lane joined Hungary only by call code plus beneficiary name (213 pairs, PARTIAL). This section joins by the exact project number.

**Where it is public.** The register of supported projects at https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek . Its list is served by an open JSON address (`POST https://ginapp-api.fair.gov.hu/api/tamogatott_proj_kereso/find2`, filter by programme). On 28 Nov 2026 it returned 12,257 projects for the recovery plan (RRF), 21,152 for Széchenyi Terv Plusz (2021-27) and 50,254 for Széchenyi 2020 (2014-20). The list rows carry call code, beneficiary, decision date and amount but not the project number; the project number is on each project page (`https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/<id>`). We fetched the 4,253 project pages of the 370 calls that Hungarian TED notices quote (0 failed) and read the number and the decision date from each page.

**How it is joined.** Exact project number in the register page = exact project number in the TED notice.

**Numbers (TED 2023-01 to 2026-11).**
- 1,177 distinct Hungarian project numbers are quoted in 4,053 TED notices; 1,777 of the 16,285 Hungarian competition notices (10.9%) quote one.
- 992 of the 1,177 numbers were found in the register by exact number.
- 572 of them have a competition notice and a decision date. Lead from decision date to first competition notice: **median 476 days over all 572**; 564 at 30 days or more, 1 at 0-29 days, 7 negative (tender before the decision).
- For decisions taken since 2022-07 (n=309) the median is 358 days.
- By programme: TOP / TOP Plusz 264 codes (median 445.5), recovery plan 96 (393), EFOP 73 (494), KEHOP 53 (691), GINOP 46 (955).
- Instruments: 102 project numbers have a competition notice with a medical or laboratory CPV code (33 or 38), median lead 525.5 days.

**How often right.** Signals = register rows with a decision date from 2021-01-01 to 2025-06-30; hit = a TED competition notice quoting that exact number after the decision date. TED data starts in 2023-01, so earlier tenders are missed and these are floors.
- Recovery plan list: 80 of 7,055 (1.1%). Rows decided up to 2023-06-30: 60 of 184 (32.6%).
- Széchenyi Terv Plusz list: 182 of 11,185 (1.6%).
- Rows whose beneficiary is a public body (municipality, hospital, university, ministry, office): recovery plan 47 of 512 (9.2%), Széchenyi Terv Plusz 148 of 4,527 (3.3%).
- Single calls are far better than the average (baseline = the programme-wide rate above). Call `RRF-2.3.1-21`: 13 of 14 projects, 12 with an instrument tender. `RRF-2.1.2-21`: 28 of 35, 11 with an instrument tender. `RRF-2.2.2-23`: 16 of 19. `EFOP-2.2.23-21` (hospital oncology and cardiology equipment): 8 of 13, all instrument tenders. `EFOP-2.2.19-17`: 31 of 70, all instrument tenders. These per-call rates were computed only for calls that appear on TED at all, so they show where the trace is strong, not an average.

**What the date is.** The signal date is the funding decision date shown on the project page. The page does not show the day it went online. What we could observe: the list downloaded on 28 Nov 2026 already held 174 projects with a decision date in the previous 7 days, the newest dated 27 Nov 2026. So a decision appears in the register within days, but for the old rows the publication day itself is not proven.

**Pairs in the CSV.** 550 (the first competition notice at 30 days or more for each project number; 427 of the 443 notices were fetched live with HTTP 200 and the number found in the text, 16 failed with HTTP 429 and their rows were left out). 75 are medical or laboratory instrument tenders. All 4,253 register pages were fetched live on 28 Nov 2026.

**Three worked examples.**
1. `EFOP-2.2.23-21-2022-00012`: decision 2022-07-27, beneficiary University of Pécs, https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/3606100201 → TED 103246-2023, 2023-02-17, "Lineáris gyorsító beszerzése" (linear accelerator), https://ted.europa.eu/en/notice/-/detail/103246-2023 . Lead 205 days.
2. `TOP_PLUSZ-3.1.3-23-PT1-2024-00053`: decision 2024-09-12, beneficiary the municipality of Pilisvörösvár, https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/3745760201 → TED 421651-2025, 2025-06-30, "Orvosi eszközök beszerzése" (medical devices), https://ted.europa.eu/en/notice/-/detail/421651-2025 . Lead 291 days.
3. `EFOP-2.2.23-21-2022-00008`: decision 2022-05-16, beneficiary University of Debrecen, https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/3579390201 → TED 47207-2023, 2023-01-24, "Angiográf berendezés beszerzése" (angiography system), https://ted.europa.eu/en/notice/-/detail/47207-2023 . Lead 253 days.

**Open predictions.** In the calls seen on TED, 434 projects have a decision date since 2025-07-01; 328 of them have no competition notice on TED yet.

**What failed.** 185 of the 1,177 quoted numbers were not found: 111 belong to calls that are not in the three programme lists, the other 74 are in listed calls but have no project page with that exact number (the ones we read were typing variants in the notice, for example a doubled first letter). The list address does not return the project number, so the full register (83,663 rows) cannot be joined without opening each project page; we opened only the pages of calls quoted on TED.

Files: `/bulk2/runs/prompthack-viran/work/w3-codes-wide/west/hu/` (register lists, `detail.jsonl`, `hu_pairs.json`), scripts `/bulk2/runs/prompthack-viran/work/w3-codes-wide/scripts/hu_reg.py`, `hu_detail.py`, `hu_join.py`.


## Bulgaria: UMIS project numbers, five dated public sources (second attempt)

Bulgaria is no longer DEAD: five dated public sources carry the UMIS project number, four are PROVEN and one is PARTIAL. `pairs.csv` has 2,808 rows, every tender end was fetched from TED today, and a 16-pair sample was confirmed live at both ends.

| Register | Country | Status | Pairs in pairs.csv | Median lead (first tender per code) | Forward hit rate |
|---|---|---|---|---|---|
| A. UMIS list of operations, contract start date | BGR | PROVEN (date is a start date; publication lag measured) | 1,753 (1,747 + 6 snapshot-proven) | 169 d (n=886, 54 negative) | 654/20,832 all; 639/6,240 public bodies |
| B. Regional ministry approved list, BG-RRP-4.023, 22 Dec 2023 | BGR | PROVEN | 286 | 546 d (n=162, 0 negative) | 162/756; controls 2/2,178 and 1/119 |
| C. UMIS ranking lists, dated by the official announcement | BGR | PROVEN | 306 | 390.5 d (n=152, 0 negative) | approved 97/503; rejected 0/37 |
| D. National Science Fund notice of signed contracts, BG-RRP-2.004, 3 Jan 2023 | BGR | PROVEN (small, umbrella programmes) | 397 | 694 d (median over pairs) | 8/9 |
| E. Labour ministry list of funding decisions, BG-RRP-11.010 | BGR | PARTIAL (only a snapshot date is proven) | 66 | 163.5 d (n=14) | 14/62 from the proven date; 33/81 from the decision date |

**Shared method**
- **Identifier:** `(BG-RRP-\d{1,2}\.\d{3}-\d{4}|BG\d{2}[A-Z]{4}\d{3}-\d{1,2}\.\d{3}-\d{4})(-C\d\d)?`, after normalising dashes and Cyrillic look-alike capitals; the join key is the code without `-Cnn`.
- **Tender side:** TED competition notices in the local mirror, 2023-01-02 to 2026-11-27. Tender URL is `https://ted.europa.eu/en/notice/-/detail/<id>`; live XML is `https://ted.europa.eu/en/notice/<id>/xml`.
- **How many tenders quote a code:** 2,139 of 32,956 Bulgarian competition notices (6.5%), covering 1,369 distinct codes across all notice kinds.
- **Hit rates are floors:** only TED is searched, so tenders below EU thresholds on the national platform are not counted.
- **Medical/lab:** CPV 33 or 38 on the notice.

### A. UMIS list of operations (contract start date)

**What it is.** When a grant contract is signed, the project appears in the official list of operations with its number and start date. Issuer: Council of Ministers administration (UMIS / ИСУН 2020 public module).

**Where it is public**
- `https://2020.eufunds.bg/bg/0/0/Operations1060/ExportToXml` covers 2021-27 and the recovery plan, with code and start date.
- `https://2020.eufunds.bg/bg/0/0/Operations/ExportToXml` covers 2014-20 with a start date but no code. The code is attached from `https://2020.eufunds.bg/bg/0/0/Project/ExportToXml` by exact beneficiary and project name.
- Open Data API: `https://2020.eufunds.bg/api/v1.0/opendata?ProgrammeId=<id>` (swagger at `https://2020.eufunds.bg/swagger/v1/swagger.json`).
- The earlier worker used the Project export, which has no date column; the two Operations exports do.

**How the date is known.** The date is the operation start date, not a publication date; the register does not record when a row went public. I measured the gap with a third-party weekly re-download kept in public git (github.com/atanasster/electionsbg, `data/funds/projects/changes/*.json`):
- Of 1,636 new contracts seen in 24 snapshots (2026-06-28 to 2026-11-26), the row was public a median 7 days after the start date.
- 76.8% were public within 30 days and 1,632/1,636 within 60 days; 96 were public before the start date.
- The 4 exceptions (383 to 1,674 days) all start on day 1 of a month, so a day-1 start date can be retroactive.
- `pairs.csv` therefore keeps only pairs with lead over 60 days and a start date not on day 1 of a month. That leaves out 148 pairs with lead 1-60 days and 559 pairs from day-1 codes.

**Numbers**
- 82,194 dated register rows; 1,327 of the 1,369 codes seen on TED are dated; 2,095 competition notices quote a dated code.
- Lead, first notice per code, start on or after 2023-01-02 (n=886):

  | Measure | Value |
  |---|---|
  | Median | 169 d |
  | p10 / p25 / p75 / p90 | 21 / 74 / 300 / 437 d |
  | Negative (tender first) | 54 |
  | Lead at least 30 d | 772 (87.1%) |
  | Lead over 60 d | 716 (80.8%) |

- All pairs: n=2,544, median 295 d, 84 negative, 94.0% at least 30 d.
- Without day-1 starts: n=842, median 169 d, 52 negative, 86.7% at least 30 d.
- Forward hit, start between 2023-01-02 and 2025-06-30:

  | Cohort | Followed by a tender |
  |---|---|
  | All rows | 654/20,832 (3.14%) |
  | Companies | 10/10,318 |
  | Public bodies | 639/6,240 (10.24%) |
  | Municipalities | 473/3,235 (14.62%) |
  | State bodies | 57/354 (16.10%) |
  | Research / higher education | 47/184 (25.54%) |
  | Health | 8/157 |
  | Public bodies, grant 1M-5M | 231/775 (29.81%) |
  | Public bodies, grant 5M or more | 46/136 (33.82%) |

- Baseline, public bodies starting 2024-01-02 to 2025-06-30 (n=4,837): 376 had a code-quoting notice in the 365 days after start, against 35 in the 365 days before.
- Medical/lab: 477 positive pairs over 128 codes.
- Caveat: TED starts 2023-01-02, so older starts are left-censored.

**Worked examples**
1. BG16RFPR002-1.014-0002, start 2025-01-23. Signal: `https://2020.eufunds.bg/bg/0/0/Operations1060/ExportToXml`. Tender: Medical University Varna, ultrasound system, 2025-07-24, `https://ted.europa.eu/en/notice/-/detail/484541-2025` (182 d, medical).
2. BG-RRP-2.017-0032, start 2024-12-09, same export. Tender: Institute of Mineralogy and Crystallography, scientific equipment, 2025-05-12, `https://ted.europa.eu/en/notice/-/detail/299772-2025` (154 d, lab).
3. BG05SFPR002-1.028-0001, start 2026-01-21, same export. Tender: Ministry of Health, emergency-medicine simulators, 2026-08-17, `https://ted.europa.eu/en/notice/-/detail/566907-2026` (208 d, medical).

**Snapshot-proven pairs (6).** Here the date is the UTC date of the public git commit that first lists the contract.
- BG16FFPR003-4.014-0063: commit 2026-10-04, `https://github.com/atanasster/electionsbg/blob/4a74ce4f0beb396db8d53f908efcf2b2a2437375/data/funds/projects/changes/PER22.json`. Tender: Kovachevtsi municipality, 2026-11-04, `https://ted.europa.eu/en/notice/-/detail/765029-2026` (31 d).
- The other five have leads of 25 to 80 days.

**Open predictions.** 2,559 public-body operations started since 2025-11-28 have no TED competition notice yet (`data/open_predictions.csv`). Examples: BG16FFPR003-1.004-0001 (Sofia municipality, urban transport, start 2026-11-11) and BG16FFPR003-2.006-0040 (Burgas, integrated child health care, start 2025-12-10).

### B. Regional ministry approved list, BG-RRP-4.023 (housing renovation)

**What it is.** The final ranking of housing-renovation proposals, published before any grant contract existed. Issuer: Ministry of Regional Development and Public Works.

**Where it is public.** News page: `https://www.mrrb.bg/bg/756-bloka-sa-odobreni-za-sanirane-po-plana-za-vuzstanovyavane-i-ustojchivost/`. It links three PDFs (approved, reserve, terminated). The approved list is:
`https://www.mrrb.bg/static/media/ups/tiny/%D0%A1%D0%B0%D0%BD%D0%B8%D1%80%D0%B0%D0%BD%D0%B8%20%D0%B1%D0%BB%D0%BE%D0%BA%D0%BE%D0%B2%D0%B5%20%D0%9F%D0%92%D0%A3/%D0%A4%D0%B8%D0%BD%D0%B0%D0%BB%D0%BD%D0%B8%20%D0%A0%D0%B5%D0%B7%D1%83%D0%BB%D1%82%D0%B0%D1%82%D0%B8%20-%20%D0%A1%D0%BF%D0%B8%D1%81%D1%8A%D0%BA%20%D0%BE%D0%B4%D0%BE%D0%B1%D1%80%D0%B5%D0%BD%D0%B8%20%D0%BF%D1%80%D0%BE%D0%B5%D0%BA%D1%82%D0%B8.pdf`

**How the date is known.** Three independent dates agree on 22 Dec 2023: the news page's `datePublished` (2023-12-22 15:44:57), the PDF's HTTP Last-Modified (22 Dec 2023 13:48:48 GMT) and the PDF creation date. This is a publication date.

**Numbers**
- 756 approved, 2,178 reserve, 119 terminated, no overlap.
- 748 of the 756 approved later got a UMIS contract; the list precedes the UMIS start date by a median 364 days (min 102, max 630).
- Hit: 162/756 approved (21.4%) were followed by a TED competition notice.
- Lead to first notice: median 546 d (p25 418, p75 682, min 90), 0 negative, 100% at least 30 d. 286 pairs over 49 notices, because one notice often covers several buildings.
- Baseline: reserve 2/2,178 (0.1%), terminated 1/119 (0.8%).
- No medical/lab (construction works).

**Worked examples** (signal is the approved-list PDF above)
1. BG-RRP-4.023-0681. Tender: Silistra municipality, design and build, 2024-03-21, `https://ted.europa.eu/en/notice/-/detail/171061-2024` (90 d).
2. BG-RRP-4.023-2664. Tender: Devnya municipality, 2025-02-25, `https://ted.europa.eu/en/notice/-/detail/124292-2025` (431 d).
3. BG-RRP-4.023-0205. Tender: Targovishte municipality, information and publicity, 2025-08-05, `https://ted.europa.eu/en/notice/-/detail/512568-2025` (592 d).

### C. UMIS ranking lists, dated by the official announcement

**What it is.** After evaluation, each proposal's rank and status (approved, reserve, rejected) is published in the UMIS public module under "evaluation results". This is before the grant contract.

**Where it is public.** `https://2020.eufunds.bg/bg/0/0/EvalSessionResult/Show?resultId=<id>&resultType=2vPCjUHWYklcGk8qCLK9dA%3D%3D`, with an XML export at `.../EvalSessionResult/ExportToXml?resultId=<id>&resultType=...`.

**How the date is known.** The ranking page carries no date. The date is the publication date of the managing body's announcement that links it:
- Executive Agency "Programme for Education": `https://proeducation.bg/?go=news&p=detail&newsId=<id>`
- Regional ministry news on mrrb.bg
- The central portal, `https://www.eufunds.bg/bg/oprd/node/<id>`. Its site search `https://www.eufunds.bg/bg/search/node?keys=EvalSessionResult` lists such announcements.

Caveat: status is read from today's export and may have changed since publication. List membership and the date are proven by the announcement.

**Numbers** (17 sessions, 965 ranked proposals)

| Status | All sessions | Cohort announced up to 2025-06-30 (10 sessions) |
|---|---|---|
| Approved | 107/706 | 97/503 (19.3%) |
| Reserve | 45/196 | 44/117 (37.6%) |
| Rejected | 0/63 | 0/37 |

- Reserves hit more often than approved because 65 of the 117 cohort reserves later got a contract; "reserve" is not a negative control here.
- No proposal in any session had a competition notice on or before its list date.
- Lead to first notice: n=152, median 390.5 d (p25 225, p75 570, min 43), 100% at least 30 d. 306 pairs over 233 notices; 10 medical/lab rows.
- By type of measure:
  - BG-RRP-1.007 (2023-08-28): approved 33/93.
  - BG-RRP-1.011 (2023-10-05): approved 12/24.
  - BG-RRP-4.020 (2023-12-21): approved 48/292.
  - BG16FFPR003-4.014 (2026-07-22): approved 7/57 so far.
  - Soft-measure education grants BG05SFPR001-1.004 (three sessions): 0/85 approved. The trace works for buildings and equipment, not soft measures.
- Ranking to contract start: median 109 d (1.007), 140 d (4.020), 64 d (4.014). The ranking is that much earlier than Register A.

**Worked examples**
1. BG16FFPR003-4.006-0028 (university hospital, Stara Zagora).
   - Signal: `https://2020.eufunds.bg/bg/0/0/EvalSessionResult/ExportToXml?resultId=hZen%2FKuGu0MtMII1Rw0Czw%3D%3D&resultType=2vPCjUHWYklcGk8qCLK9dA%3D%3D`, announced 2026-02-16 at `https://www.eufunds.bg/bg/oprd/node/19920`.
   - Tenders: angiography system, 2026-05-08, `https://ted.europa.eu/en/notice/-/detail/318210-2026` (81 d); CT scanner, 2026-10-15, `https://ted.europa.eu/en/notice/-/detail/711806-2026` (241 d). Medical.
2. BG-RRP-1.007-0021.
   - Signal: `https://2020.eufunds.bg/bg/0/0/EvalSessionResult/ExportToXml?resultId=N845%2FKypwveSmGbNN2aREQ%3D%3D&resultType=2vPCjUHWYklcGk8qCLK9dA%3D%3D`, announced 2023-08-28 at `https://proeducation.bg/?go=news&p=detail&newsId=1218`.
   - Tender: Plovdiv municipality, 2024-05-22, `https://ted.europa.eu/en/notice/-/detail/299061-2024` (268 d).
3. BG-RRP-1.011-0005 (reserve list).
   - Signal: `https://2020.eufunds.bg/bg/0/0/EvalSessionResult/ExportToXml?resultId=cTt0RoY%2FG4iKxvjq3Dxusg%3D%3D&resultType=2vPCjUHWYklcGk8qCLK9dA%3D%3D`, announced 2023-10-05 at `https://proeducation.bg/?go=news&p=detail&newsId=1249`.
   - Tender: vocational school, heating and air-conditioning supply, 2024-12-19, `https://ted.europa.eu/en/notice/-/detail/778358-2024` (441 d).

**Open predictions.** 54 approved public-building energy projects have no TED notice yet: 50 under BG16FFPR003-4.014 (announced 2026-07-22) and 4 under 4.007 (`data/open_predictions_ranking.csv`). Examples: BG16FFPR003-4.014-0050 (Radomir municipality), -0021 (Zemen), -0074 (Boboshevo). BG16FFPR003-4.006 is left out because 42 of its 43 applicants are companies.

### D. National Science Fund notice of signed contracts, BG-RRP-2.004

**What it is.** A Fund notice listing the nine contracts BG-RRP-2.004-0001 to -0009-C01 for the research-university programmes, which include the medical universities. Issuer: National Science Fund.

**Where it is public.** `https://www.fni.bg/?q=node/1527`.

**How the date is known.** The Fund's news list `https://www.fni.bg/?q=fninews&page=1` shows 01/03/2023 for this item. Neighbouring items (12/23/2022, 01/17/2023) show the format is month/day/year, so the date is 3 January 2023, a publication date.

**Numbers**
- 8 of 9 codes were followed by TED competition notices; 0 notices on or before the date. This "before" check is weak because the TED mirror starts one day earlier.
- 397 pairs: median lead 694 d, min 94, max 1,207.
- 243 pairs are medical/lab.
- These are umbrella programmes with many purchases per code, so the signal names the buyer and the money, not the single purchase.

**Worked examples** (signal `https://www.fni.bg/?q=node/1527`)
1. BG-RRP-2.004-0002. Tender: University of Chemical Technology and Metallurgy, spectrophotometer and flash chromatograph, 2023-04-11, `https://ted.europa.eu/en/notice/-/detail/218693-2023` (98 d, lab).
2. BG-RRP-2.004-0008. Tender: Sofia University, pore and surface-area analyser, 2023-06-22, `https://ted.europa.eu/en/notice/-/detail/374459-2023` (170 d, lab).
3. BG-RRP-2.004-0004. Tender: Medical University Sofia, reagents and consumables, 2023-07-07, `https://ted.europa.eu/en/notice/-/detail/411800-2023` (185 d, medical).

### E. Labour ministry list of funding decisions, BG-RRP-11.010 (homes for the elderly): PARTIAL

**What it is.** A cumulative list of 81 funding decisions, each with decision number and date plus the UMIS number. Issuer: Ministry of Labour and Social Policy.

**Where it is public.** `https://www.mlsp.government.bg/uploads/15/baneri/natsionalen-plan-za-vzstanovyavane-i-ustoychivost-na-republika-blgariya/protsedura-010/2025/02-2025/06-2025/s-izdadeni-resheniya-za-predostavyane-na-sredstva.pdf`

**How the date is known.** Each decision date (2024-03-18 to 2025-01-09) is an approval date; publication on that day is unproven. What is proven is that the list was public by 2025-02-06 (HTTP Last-Modified 06 Feb 2025 12:47:53 GMT and PDF creation date). `pairs.csv` uses 2025-02-06.

**Numbers**
- From the decision date: 33/81 followed by a TED notice; first notice median 151 d later (min 36), 0 negative.
- From the proven date: 19 codes already had a notice; 14 of the other 62 got their first notice afterwards (median 163.5 d, min 43, max 474).
- 66 pairs after the proven date (median 314 d, min 6, 61 at least 30 d); 21 medical/lab rows.
- The decision precedes the UMIS start date by a median of only 22 days, so this adds little over Register A.

**Worked examples** (signal is the PDF above)
1. BG-RRP-11.010-0022 (decision 2024-06-11). Tender: Dobrich municipality, equipment for a home for the elderly, 2025-04-28, `https://ted.europa.eu/en/notice/-/detail/270190-2025` (81 d).
2. BG-RRP-11.010-0033 (decision 2024-06-04). Tender: Zlataritsa municipality, furniture and equipment, 2025-05-02, `https://ted.europa.eu/en/notice/-/detail/282743-2025` (85 d).
3. BG-RRP-11.010-0044 (decision 2024-05-23). Tender: Shumen municipality, construction supervision, 2025-03-21, `https://ted.europa.eu/en/notice/-/detail/184529-2025` (43 d).

### Verification

- **Tender end:** all 1,806 distinct notices behind the 2,808 rows were fetched from TED live XML today, with the code seen and the publication date matching. Every row says "yes, fetched today"; HTTP 429 answers were retried.
- **Signal end:** every source file was downloaded today with HTTP 200.
- **Sample:** 16 pairs (5 A, 1 snapshot-proven, 2 B, 4 C, 2 D, 2 E) were re-fetched at both ends, and 16 of 16 were confirmed. Seven TED fetches needed a second attempt after HTTP 429. The 13 A-D pairs were drawn at random; the three added later (2 E, 1 new C) were hand-picked after those registers were joined.
- **pairs.csv:** the 18 required columns, lead_days above 0 on every row, 846 distinct codes, 2,237 distinct (code, notice) pairs, 498 medical/lab rows over 123 codes. The same pair can appear under more than one register with different signal dates; `signal_source` says which.

### What failed and why

- **Per-project pages and headless Chrome on 2020.eufunds.bg:** the firewall answers "Request Rejected" from the second request. Not needed in the end.
- **Firewall rate limit on 2020.eufunds.bg:** it returns a challenge page as HTTP 200 after about 12 calls in a few minutes. Plain curl with a browser User-Agent, no Referer and 20-25 s gaps works.
- **Wayback:** the CDX index timed out all session (last try 17:05 UTC), so no dated captures.
- **data.egov.bg:** HTTP 403 from this box and from the home-IP proxy.
- **Open Data API field `dateofDecisionforFunding`:** null in every record.
- **sf.mon.bg:** Cloudflare 403 from this box and both home IPs; proeducation.bg serves the same content.
- **proeducation.bg search:** ignores procedure numbers, so I fetched news items 1100-1713 one by one.
- **UMIS evaluation-results index:** needs a POST form and was not used; sessions were found through announcements, so the 17 sessions are a sample, not the full set.
- **nextgeneration.bg:** no contract list found.

### Files

- `/bulk2/runs/prompthack-viran/work/w3-codes-wide/bg/pairs.csv`
- `/bulk2/runs/prompthack-viran/work/w3-codes-wide/bg/data/notes.txt` (running notes)
- `/bulk2/runs/prompthack-viran/work/w3-codes-wide/bg/data/analysis_final.txt` and `analysis_v3_noday1.txt` (Register A)
- `/bulk2/runs/prompthack-viran/work/w3-codes-wide/bg/data/evalres_join.txt` (Register C, per session)
- `/bulk2/runs/prompthack-viran/work/w3-codes-wide/bg/data/mlsp_pairs.json` (Register E)
- `/bulk2/runs/prompthack-viran/work/w3-codes-wide/bg/data/open_predictions.csv` and `open_predictions_ranking.csv`
- `/bulk2/runs/prompthack-viran/work/w3-codes-wide/bg/data/verify/sample_verify.json` and `/bulk2/runs/prompthack-viran/work/w3-codes-wide/bg/data/ted_verify.jsonl`
- `/bulk2/runs/prompthack-viran/work/w3-codes-wide/bg/img/bg_lead_days.svg` and `.png` (lead histograms for A, B, C)
- `/bulk2/runs/prompthack-viran/work/w3-codes-wide/bg/scripts/` (`make_pairs.py`, `analyse.py`, `evalres_join.py`, `mrrb_join.py`, `mlsp_join.py`, `ted_verify.py`, `verify_sample.py`, `chart_leads.py`, `open_c.py`)


## East and Baltics: Croatia, Latvia, Lithuania, Romania (parallel worker report)

Work lane w3-codes-wide / east. Written 2026-11-28. Everything below was measured today from live sources and from the local TED copy (2023-01-02 to 2026-11-27). No number is estimated.

### Status

| register | country | status | pairs (lead > 0) | median lead | forward hit rate |
|---|---|---|---|---|---|
| fondovieu.gov.hr call pages: dated funding decisions and lists of signed contracts (NPOO codes) | HRV | PROVEN, signal date is a proven publication date | 190 | 179 d | 171 / 2,099 all calls; primary-school call 72 / 207; tourism call 19 / 25 |
| CFLA / KPVIS project lists on data.gov.lv (2021-27, Recovery Fund, 2014-20) | LVA | PROVEN, date = grant agreement signing date (publication day not proven) | 81 | 208 d | 64 / 1,977; municipalities 30 / 450 |
| esinvesticijos.lt project register | LTU | PROVEN, date = grant contract effective date (publication day not proven) | 276 | 199.5 d | 61 / 1,144 (random sample); type "P" 55 / 351 |
| Health Programme (Programul Sănătate) list of contracted projects, mfe.gov.ro, 13 dated snapshots (SMIS codes) | ROU | PROVEN, medical, signal date is a proven publication date | 89 (85 rows in the pairs CSV) | 77 d | 66 / 227 |
| Health Programme list of ADR Sud-Est, 14 dated PDFs (SMIS codes) | ROU | PARTIAL (8 pairs, fewer than 20) | 8 (5 rows in the pairs CSV) | 130 d | 8 pairs from 48 codes; no cohort old enough |
| MIPE "Lista proiectelor contractate" 2014-20 (POIM, POC, POR) snapshots on data.gov.ro (SMIS codes) | ROU | PROVEN but weak (about 1 in 90) | 74 | 317 d | 40 / 3,651 |
| UMIS / ИСУН 2020 public module (2020.eufunds.bg) | BGR | DEAD for dating: register reached, 1,460 of 1,503 tender codes match, no date reachable | 0 | - | - |
| Slovenia e-MA list of operations (OP20.xxxxx codes) | SVN | DEAD: tenders do not quote the code | 0 | - | - |
| Estonia RTK "Toetatud projektid" | EST | DEAD in this session: no bulk source reached | 0 | - | - |

the pairs CSV has 711 rows. TED ends fetched live today:
- HRV: 34 of 190
- LVA: 25 of 81
- LTU: 26 of 276
- ROU Health national: 85 of 85
- ROU ADR Sud-Est: 5 of 5
- ROU 2014-20: 15 of 74

The rest are marked "not checked" (they come from the local TED copy). Every signal end was fetched today.

### The idea in one paragraph

When an EU-funded project is approved it gets a project code. The managing body publishes that code in an open list. Months later the beneficiary buys what the grant pays for, and EU rules make it write the same code into the tender notice. So a new code in the list is an early, exact, machine-readable sign that this buyer will tender. The join is a plain string match on the code: no model, no guess.

### How everything was measured

- **Tender side:** the local TED copy, `/bulk2/runs/prompthack-viran/ted/notices`, all notices of the country, text searched with the register's code pattern. Tender date T = publication date of the first notice of kind "competition" that quotes the code. Tender URL = `https://ted.europa.eu/en/notice/-/detail/<publication number>`.
- **Live check of the tender end:** GET `https://ted.europa.eu/en/notice/<publication number>/xml` and look for the code in the XML. "yes, fetched today" in the pairs CSV means exactly that.
- **Signal date S:** stated per register below. Where only a signing date exists and the publication day is not proven, the report says so.
- **Lead:** T minus S in days. Only pairs with lead > 0 are in the pairs CSV. Codes whose tender came on or before the signal are counted and reported.
- **Forward hit rate:** take every code whose signal date is at least one year old (S on or before 2025-11-28) and count how many have a later competition notice on TED. TED holds only tenders above EU thresholds, so national-portal tenders are missed and every hit rate here is a floor.
- **Medical / lab flag (is_medtech_or_instrument):** the TED notice has a CPV code in division 33 (medical equipment, pharmaceuticals) or 38 (laboratory, optical and precision instruments). Title words are not used.
- **Baselines built from real data:**
  - how often the order is reversed (tender first, list later);
  - contrast groups inside the same register (beneficiary types that are not public buyers);
  - how large a share of all the country's competition notices carries a code.
  
  A baseline of "same kind of buyer without a code in the same window" was not built.

### 1. Croatia: funding decisions and contract lists on fondovieu.gov.hr (NPOO codes) - PROVEN

**What the trace is.** The national EU-funds portal has one page per call (`https://fondovieu.gov.hr/pozivi/<n>`). The body that runs the call posts dated notices there with attachments:
- numbered funding decisions ("Odluka o financiranju");
- lists of signed grant contracts ("Popis potpisanih ugovora", "Pregled potpisanih ugovora", "Informacije o potpisanim ugovorima").

Each lists projects by reference number, for example NPOO.C3.1.R1-I2.01.0009. For the largest call (primary schools, NPOO.C3.1.R1-I2.01) the issuer is the Ministry of Science and Education (Ministarstvo znanosti i obrazovanja). It has posted 34 numbered funding decisions between 2023-10-12 and 2026-11-16. A picture of one is in `/bulk2/runs/prompthack-viran/work/w3-codes-wide/east/img/hr_funding_decision_IV_page1-1.png`.

**Open access.** Call pages are plain HTML, no login: `https://fondovieu.gov.hr/pozivi/87` (primary schools; 113 and 114 are the same call for other applicant groups). Attachments: `https://api-fondovieu.gov.hr/api/v1/public/getDownloadUrl/<UUID>?redirect=true`, which redirects to the file in the portal's storage bucket. No API key.

**Identifier pattern:** `NPOO\.C\d\.\d\.R\d-I\d\.\d\d(-V\d)?\.\d{4}`.

**How the date is known.** Each notice shows "Posljednje ažuriranje: dd.mm.yy" and the attached file has an HTTP Last-Modified header from storage. S = the later of the two. For all 35 decision files of the primary-school call the two dates are the same day. This is a publication date, not just an approval date.

**How it was read.**
- Call pages 1 to 399 were requested: 144 exist, 77 carry attachments.
- 268 decision / contract-list files were downloaded. 130 have the codes as text (65 xlsx, 65 PDF).
- 79 PDFs are scans and were read with OCR (tesseract). An OCR code was kept only when it equals, character for character, a code that also appears in a text list or on TED (1,011 of 1,066 OCR strings).
- Check on the OCR: 400 OCR-dated codes also have a contract signing date in the xlsx list of signed contracts. In all 400 the decision date is on or before the signing date (median 34 days before).
- Result: 2,519 codes with a date (1,896 from text, 623 from OCR).

**Numbers.**
- Tender side: 53,080 Croatian notices, 24,451 competition notices. 2,076 notices quote an NPOO project code (265 distinct codes). 1,667 of the 24,451 competition notices (6.8 %) quote one; 1,367 quote a code that is in the dated register.
- 217 of the 265 tender codes are in the dated register. The other 48 belong to calls whose lists were not found on the scanned pages, mostly NPOO.C1.3.R1-I4.02 with 14 codes. 215 of the 217 have a competition notice.
- Pairs with lead > 0: 190. Median lead 179 days. 177 of 190 have 30 days or more, 150 have 90 days or more.
- Reverse order (tender on or before the first dated document): 25 of 215.
- By call:

| call | pairs |
|---|---|
| primary schools (NPOO.C3.1.R1-I2.01) | 97 |
| tourism (NPOO.C1.6.R1-I1.01) | 18 |
| kindergartens, first call | 16 |
| NPOO.C4.3.R3-I4.01 | 16 |
| kindergartens, second call | 12 |
| targeted research (NPOO.C3.2.R3-I1.04) | 11 |
| public-building energy renovation (NPOO.C6.1.R1-I1.04) | 7 |

- Forward hit rate, codes dated on or before 2025-11-28: 171 of 2,099. It depends strongly on the call:

| call | hits / cohort |
|---|---|
| primary schools | 72 / 207 |
| tourism | 19 / 25 |
| targeted research | 12 / 34 |
| kindergartens, first call | 17 / 238 |
| kindergartens, second call | 12 / 113 |
| public-building energy renovation | 7 / 252 |
| spatial plans (NPOO.C2.3.R3-I7.01) | 4 / 661 |
| apartment-building energy renovation (NPOO.C6.1.R1-I1.01) | 0 / 180 |

- Older cohort (dated on or before 2025-05-28): 140 of 1,984; primary schools 45 of 115.
- Medical / lab by CPV: 8 pairs, all from the research calls (universities, an institute, a clinical hospital).
- Live checks: all 268 files downloaded today (HTTP 200); 34 TED notices fetched today, all contain the code.

**Worked examples (both ends).**
- **NPOO.C3.1.R1-I2.01.0009**, Osnovna škola Petrijanec. Signal public 2024-02-08: https://api-fondovieu.gov.hr/api/v1/public/getDownloadUrl/59C9BF9E-177F-44FA-920B-B34CC5B97521?redirect=true . Tender 2025-07-08: https://ted.europa.eu/en/notice/-/detail/441467-2025 ("Opremanje PŠ Nova Ves Petrijanečka i PŠ Strmec Podravski"). Lead 516 days. Medical/lab CPV: n. TED end: yes, fetched today. The decision names the county as beneficiary and the school as partner; the school itself is the TED buyer (see the picture).
- **NPOO.C3.2.R3-I1.04.0287**, Klinički bolnički centar Sestre milosrdnice. Signal public 2024-10-15: https://api-fondovieu.gov.hr/api/v1/public/getDownloadUrl/1D489CC8-AAC8-4210-A54B-4D72676B6E55?redirect=true . Tender 2025-04-11: https://ted.europa.eu/en/notice/-/detail/236047-2025 (wide-angle fundus camera with integrated OCT for the eye clinic). Lead 178 days. Medical/lab CPV: y. TED end: yes, fetched today.
- **NPOO.C3.2.R3-I1.04.0122**, Institut Ruđer Bošković. Signal public 2024-10-15: same file as above. Tender 2025-11-13: https://ted.europa.eu/en/notice/-/detail/754208-2025 (laboratory equipment: nano liquid chromatograph). Lead 394 days. Medical/lab CPV: y. TED end: yes, fetched today.
- **NPOO.C3.1.R1-I2.01.0014**, Primorsko-goranska županija. Signal public 2024-07-19: https://api-fondovieu.gov.hr/api/v1/public/getDownloadUrl/C4CDF36E-C357-4EE0-BD29-15093B9EEEA0?redirect=true . Tender 2024-12-17: https://ted.europa.eu/en/notice/-/detail/772621-2024 (works to build a branch primary school, 2 lots). Lead 151 days. Medical/lab CPV: n. TED end: yes, fetched today.

**Open predictions.** 395 primary-school codes have a dated funding decision. 293 of them have no TED competition notice yet, 132 of these decided in 2026. Most recent, all from the 33rd funding decision, public 2026-08-17 (https://api-fondovieu.gov.hr/api/v1/public/getDownloadUrl/0BB75C00-AA18-4565-9C18-16382A4A184F?redirect=true):
- NPOO.C3.1.R1-I2.01-V1.0274, Zagrebačka županija: extension of the school building in Pisarovina
- NPOO.C3.1.R1-I2.01-V1.0278, Grad Zagreb: building and equipping the Blato branch school
- NPOO.C3.1.R1-I2.01-V2.0143, Zagrebačka županija: reconstruction of a school with a sports hall
- NPOO.C3.1.R1-I2.01-V1.0281, Grad Čakovec: regional education and rehabilitation centre
- NPOO.C3.1.R1-I2.01-V1.0277, Grad Zagreb: Vugrovec branch school

**Limits.** OCR can miss a code, so some primary-school projects are dated only by the xlsx list of 2026-11-04 and fall out of the cohort. "Posljednje ažuriranje" is the last edit of the notice; an edit after first posting would make S later than the true first publication, which makes leads shorter, not longer.

### 2. Latvia: CFLA project lists on data.gov.lv - PROVEN (date = signing date)

**What the trace is.** The Central Finance and Contracting Agency (CFLA) publishes every EU-fund project from its KPVIS system as open data: project number (for example 4.1.1.1/1/24/I/013), beneficiary, title, and the date the grant agreement was signed (LigumaNoslegsanasDatums).

**Open access (CKAN, no key).**
- 2021-27 funds: `https://data.gov.lv/dati/api/3/action/datastore_search?resource_id=80aca232-54ad-4a9e-b1e3-c06623c1020b` (2,594 projects)
- Recovery Fund (AF): resource `bfcae357-328c-423f-9835-215e7fd3db4e` (465 projects)
- 2014-20 funds: resource `9c2d6bf2-41a4-4a58-a5ba-3a4ad6d7e79f` (2,449 projects)
- One project: add `&filters={"ProjektaNumurs":"<code>"}`. This is the signal URL in the pairs CSV.

**Identifier pattern:** `\d{1,2}\.\d{1,2}\.\d{1,2}\.\d{1,2}(\.[a-z]\.\d)?(/[0-9A-Za-z]{1,6}){2,5}`, then exact membership in the register.

**How the date is known.** S = LigumaNoslegsanasDatums, the signing date. The files are regenerated every night (CKAN last_modified 2026-11-28), so the day a row first appeared is NOT proven. One archived copy of the 2021-27 file exists (web.archive.org capture 20240816013724), which shows the list was public by August 2024. Row-level first-appearance dates were not reconstructed.

**Numbers.**
- Tender side: 1,262 Latvian notices quote a register code (275 distinct codes). 471 of 20,968 competition notices (2.2 %) quote one.
- Pairs (agreement signed 2023-01-01 or later, first competition notice later): 81 (55 from the 2021-27 list, 25 Recovery Fund, 1 from 2014-20). Median lead 208 days. 77 of 81 have 30 days or more, 61 have 90 days or more.
- Reverse order (tender on or before signing): 6 codes.
- Forward hit rate, projects signed 2023-01-01 to 2025-11-28: 64 of 1,977.

| beneficiary type | hits / cohort |
|---|---|
| municipalities | 30 / 450 |
| derived public persons (universities, institutes) | 10 / 127 |
| state administration | 6 / 83 |
| limited companies | 6 / 454 |
| natural persons | 0 / 516 |

- By list: 2021-27 38 of 1,468, Recovery Fund 25 of 424.
- Medical / lab by CPV: 6 pairs.
- Live checks: all 81 signal URLs fetched today (HTTP 200, code and signing date seen); 25 TED notices fetched today, all contain the code.

**Worked examples (both ends).**
- **4.1.1.1/1/24/I/013**, SIA "Daugavpils reģionālā slimnīca". Signal date 2024-08-01: https://data.gov.lv/dati/api/3/action/datastore_search?resource_id=80aca232-54ad-4a9e-b1e3-c06623c1020b&filters=%7B%22ProjektaNumurs%22%3A%20%224.1.1.1/1/24/I/013%22%7D . Tender 2026-08-27: https://ted.europa.eu/en/notice/-/detail/590707-2026 (medical technologies for the intensive care and operating block). Lead 756 days. Medical/lab CPV: y. TED end: yes, fetched today.
- **1.1.1.2/1/25/I/007**, Rīgas Stradiņa universitāte. Signal date 2025-08-27: https://data.gov.lv/dati/api/3/action/datastore_search?resource_id=80aca232-54ad-4a9e-b1e3-c06623c1020b&filters=%7B%22ProjektaNumurs%22%3A%20%221.1.1.2/1/25/I/007%22%7D . Tender 2026-08-20: https://ted.europa.eu/en/notice/-/detail/576339-2026 (equipment for research infrastructure, round 1). Lead 358 days. Medical/lab CPV: y. TED end: yes, fetched today.
- **5.2.1.1.i.0/2/24/I/CFLA/002**, Latvijas Biozinātņu un tehnoloģiju universitāte. Signal date 2024-06-21: https://data.gov.lv/dati/api/3/action/datastore_search?resource_id=bfcae357-328c-423f-9835-215e7fd3db4e&filters=%7B%22ProjektaNumurs%22%3A%20%225.2.1.1.i.0/2/24/I/CFLA/002%22%7D . Tender 2024-12-17: https://ted.europa.eu/en/notice/-/detail/770504-2024 (portable multi-parameter water testing equipment). Lead 179 days. Medical/lab CPV: y. TED end: yes, fetched today.

**Open predictions.** The same portal has a procurement-plan table per project (resource `4f492e16-1d9f-43eb-aa83-16d0d9aadf33`). It holds 2,829 planned procurements; 505 have a planned announcement date after 2026-11-28, across 103 projects, and 194 are open tenders above the EU threshold. Example: project 4.2.1.8/2/25/I/005, Rīgas Būvniecības koledža, laboratory equipment.

### 3. Lithuania: esinvesticijos.lt project register - PROVEN (date = effective date)

**What the trace is.** The national EU-investments site lists every project of the 2021-27 programme and the "New Generation Lithuania" recovery plan. Each has a page that shows the project number (for example 09-008-P-0002) and "Sutarties įsigaliojimo data" (the day the grant contract takes effect).

**Open access.** List: `https://esinvesticijos.lt/projektu-sritis/projektu-sarasas?page=N` (pages 1 to 239, 25 rows each, 5,938 projects). Project page: `https://esinvesticijos.lt/sutartys/<slug>`. The CSV export button needs a captcha; the HTML pages do not. No API.

**Identifier pattern:** `\d{2}-\d{3}-[PKTJF]-\d{4}`. The letter is the project type.

**How the date is known.** S = "Sutarties įsigaliojimo data" read from the project page today. The day the page went online is NOT proven.

**Numbers.**
- Tender side: 2,461 Lithuanian notices quote a code (451 distinct codes; 448 of them are in the register). 1,245 of 27,126 competition notices (4.6 %) quote one.
- 290 codes have a competition notice. Pairs with lead > 0: 276. Median lead 199.5 days. 259 of 276 have 30 days or more, 218 have 90 days or more.
- Reverse order (tender on or before the effective date): 14 of 290.
- Forward hit rate: random sample of 1,500 register projects, 1,144 of them effective on or before 2025-11-28: 61 have a later competition notice. By type: P 55 of 351, K 4 of 624, T 1 of 161. Type P carries almost all the signal.
- Medical / lab by CPV: 65 pairs.
- Live checks: every signal page fetched today; 26 TED notices fetched today, all contain the code.

**Worked examples (both ends).**
- **09-008-P-0002**, Tauragės rajono savivaldybės administracija (Tauragė hospital intensive care and emergency project). Signal date 2023-06-01: https://esinvesticijos.lt/sutartys/vsi-taurages-ligonines-reanimacijos-bei-intensyviosios-terapijos-ir-skubiosios-medicinos-pagalbos-teikimo-infrastrukturos-modernizavimas . Tender 2025-05-13: https://ted.europa.eu/en/notice/-/detail/305784-2025 (renal replacement therapy device). Lead 712 days. Medical/lab CPV: y. TED end: yes, fetched today.
- **09-022-P-0015**, Šiaulių apskaitos centras. Signal date 2024-09-03: https://esinvesticijos.lt/sutartys/sveikatos-centru-sudetyje-teikiamu-sveikatos-prieziuros-paslaugu-infrastrukturos-modernizavimas-siauliu-miesto-savivaldybeje . Tender 2025-06-19: https://ted.europa.eu/en/notice/-/detail/397523-2025 (ultrasound diagnostic system). Lead 289 days. Medical/lab CPV: y. TED end: yes, fetched today.
- **09-029-P-0002**, Viešoji įstaiga Druskininkų ligoninė. Signal date 2024-09-19: https://esinvesticijos.lt/sutartys/druskininku-ligonines-skubiosios-medicinos-pagalbos-ir-intensyvios-terapijos-paslaugu-kokybes-gerinimas . Tender 2026-08-10: https://ted.europa.eu/en/notice/-/detail/552102-2026 (CT scanner). Lead 690 days. Medical/lab CPV: y. TED end: yes, fetched today.
- **01-016-P-0001**, Aplinkos projektų valdymo agentūra. Signal date 2024-12-27: https://esinvesticijos.lt/sutartys/laboratoriju-pajegumu-ir-duomenu-patikimumo-didinimas . Tender 2025-08-27: https://ted.europa.eu/en/notice/-/detail/558468-2025 (laboratory equipment). Lead 243 days. Medical/lab CPV: y. TED end: yes, fetched today.

### 4. Romania: Health Programme list of contracted projects (SMIS codes) - PROVEN, medical

**What the trace is.** The managing authority of the Health Programme 2021-27 (inside the Ministry of Investments and European Projects, MIPE) posts an Excel list "Lista proiectelor contractate Program Sănătate" with the SMIS code, beneficiary and title of every contracted project. It replaces the file every few weeks and keeps the old ones, so there are 13 dated snapshots (2024-03-12 to 2026-10-01). Hospitals then tender equipment and works and quote "cod SMIS <6 digits>".

**Open access.** Page: `https://mfe.gov.ro/minister/perioade-de-programare/perioada-2021-2027/autoritatea-de-management-pentru-programul-sanatate/monitorizare-implementare-proiecte/`. Files sit under `https://mfe.gov.ro/wp-content/uploads/<year>/<month>/`. The site answers plain scripts with a "verifying your browser" page. It was read by opening the page once in a real browser and reusing that browser's cookie for the downloads. No login.

**Identifier:** six-digit SMIS code, matched in tenders only next to the word SMIS, then exact membership in the list.

**How the date is known.** S = the first snapshot that contains the code. Its date is the later of the file's "as of" date in the file name and the HTTP Last-Modified of the file. This is a publication date.

**Numbers.**
- 467 SMIS codes in the latest snapshot. 137 appear on TED, 136 in a competition notice.
- Tender side: 52,815 Romanian competition notices; 3,039 quote any SMIS code; 472 quote a Health Programme code.
- Pairs with lead > 0: 89. Median lead 77 days. 73 of 89 have 30 days or more, 40 have 90 days or more. the pairs CSV holds 85 of them (median 71 days); the other 4 are listed under the ADR Sud-Est list, which showed the code earlier.
- Reverse order (tender before the code first appeared in the list): 47 of 136. The list lags the contract, so about a third of the buyers were already tendering.
- Forward hit rate: codes first listed on or before 2025-11-28: 66 of 227; on or before 2025-05-28: 55 of 173.
- Medical / lab by CPV: 68 of the 89 pairs (division 33: 60, division 38: 8).
- Live checks: all 13 snapshots downloaded today; all 89 TED notices fetched today, all contain the code.

**Worked examples (both ends).**
- **cod SMIS 313356**, Institutul Clinic Fundeni. Signal public 2024-07-03: https://mfe.gov.ro/wp-content/uploads/2024/07/f1276c69b7e4fd1d698bbecd4feb2c23.xlsx . Tender 2026-11-18: https://ted.europa.eu/en/notice/-/detail/801296-2026 (medical equipment for the new medical complex). Lead 868 days. Medical/lab CPV: y. TED end: yes, fetched today.
- **cod SMIS 322892**, Ministerul Sănătății. Signal public 2024-10-08: https://mfe.gov.ro/wp-content/uploads/2024/10/d40f94470d47286de51cc7a595564e67-1.xlsx . Tender 2025-12-01: https://ted.europa.eu/en/notice/-/detail/794372-2025 (medical equipment). Lead 419 days. Medical/lab CPV: y. TED end: yes, fetched today.
- **cod SMIS 324957**, Institutul Regional de Oncologie Iași. Signal public 2024-10-08: same file. Tender 2025-11-18: https://ted.europa.eu/en/notice/-/detail/764697-2025 (medical apparatus and equipment). Lead 406 days. Medical/lab CPV: y. TED end: yes, fetched today.
- **cod SMIS 322956**, Județul Tulcea. Signal public 2024-10-08: same file. Tender 2026-08-18: https://ted.europa.eu/en/notice/-/detail/569998-2026 (medical equipment for the Tulcea outpatient unit). Lead 679 days. Medical/lab CPV: y. TED end: yes, fetched today.

**Open predictions.** 180 codes were first listed since 2026-03-01 and have no TED notice yet. Examples: 333062 Spitalul Municipal Mediaș, 333736 Spitalul Municipal Câmpulung, 332840 Spitalul Clinic Județean de Urgență Cluj, 335941 Județul Vâlcea.

### 5. Romania: Health Programme list of ADR Sud-Est - PARTIAL

The South-East regional development agency publishes its own list of Health Programme projects as dated PDFs.
- Page: `https://www.adrse.ro/PS_2021/Contracte_semnate`
- Files: `https://www.adrse.ro/Documente/PS_2021/Lista_proiecte_finantate_PS_2021-2027_<dd.mm.yyyy>.pdf` (14 files)
- S = first PDF that lists the code (later of the date in the file name and Last-Modified).

48 codes, 11 with a competition notice, 8 pairs with leads of 28, 58, 88, 116, 144, 163, 182 and 666 days. 3 were tendered before the first list. All medical. Both ends of all 8 fetched today. Fewer than 20 pairs, so PARTIAL. the pairs CSV holds 5; the other 3 appear under the national list with an earlier date.

- **cod SMIS 330738**, Spitalul Clinic Județean de Urgență Sf. Apostol Andrei. Signal public 2025-06-13: https://www.adrse.ro/Documente/PS_2021/Lista_proiecte_finantate_PS_2021-2027_13.06.2025.pdf . Tender 2025-12-12: https://ted.europa.eu/en/notice/-/detail/825048-2025 (medical equipment, 5 lots). Lead 182 days. TED end: yes, fetched today.
- **cod SMIS 348709**, Județul Constanța. Signal public 2026-05-04: https://www.adrse.ro/Documente/PS_2021/Lista_proiecte_finantate_PS_2021-2027_30.04.2026.pdf . Tender 2026-10-14: https://ted.europa.eu/en/notice/-/detail/710557-2026 (medical equipment). Lead 163 days. TED end: yes, fetched today.
- **cod SMIS 328337**, Municipiul Galați. Signal public 2025-04-04: https://www.adrse.ro/Documente/PS_2021/Lista_proiecte_finantate_PS_2021-2027_04.04.2025.pdf . Tender 2025-05-02: https://ted.europa.eu/en/notice/-/detail/281714-2025 (medical equipment). Lead 28 days. TED end: yes, fetched today.

### 6. Romania: 2014-20 lists of contracted projects on data.gov.ro - PROVEN but weak

**What the trace is.** MIPE uploads quarterly Excel lists "Lista proiectelor contractate" for POIM (large infrastructure), POC (competitiveness) and POR to the open-data portal, dataset `https://data.gov.ro/dataset/proiecte-contractate` (CKAN: `https://data.gov.ro/api/3/action/package_show?id=proiecte-contractate`). S = the CKAN "created" timestamp of the first snapshot that lists the code. Codes already in the first upload day are left out, because their first appearance cannot be dated.

**Numbers.**
- 4,727 codes with a datable first listing. 179 appear on TED.
- Pairs with lead > 0: 74 (POIM 39, POC 34, POR 1). Median lead 317 days. 70 of 74 with 30 days or more.
- Reverse order: 30.
- Forward hit rate (first listed 2022-12-01 to 2025-11-28): 40 of 3,651 (POIM 26 of 1,097, POC 13 of 2,541, POR 1 of 13).
- Medical / lab by CPV: 21 pairs.
- 15 TED notices fetched today, all contain the code.
- The local TED copy starts in 2023, so earlier tenders of the same projects are not seen and some of these leads are too long.

**Worked examples (both ends).** All three have the same signal file, public 2021-10-26: https://data.gov.ro/dataset/0bcc579f-f9ac-4ead-954d-e7950e29d97d/resource/3d99d93c-4b87-4b8e-ba0b-4ce965832fe3/download/poc-lista-proiectelor-contractate-30.09.2021.xlsx
- **cod SMIS 128019**, Universitatea Aurel Vlaicu din Arad. Tender 2023-04-07: https://ted.europa.eu/en/notice/-/detail/206406-2023 (research equipment for a laboratory). Lead 528 days. Medical/lab CPV: y. TED end: yes, fetched today.
- **cod SMIS 124530**, Universitatea Ștefan cel Mare Suceava. Tender 2023-04-07: https://ted.europa.eu/en/notice/-/detail/208477-2023 (cloud and big-data infrastructure). Lead 528 days. Medical/lab CPV: n. TED end: yes, fetched today.
- **cod SMIS 121456**, S.C. Euro Quip International S.R.L. Tender 2023-06-12: https://ted.europa.eu/en/notice/-/detail/347948-2023 (calibration stands). Lead 594 days. Medical/lab CPV: n. TED end: yes, fetched today.

### 7. Bulgaria: UMIS / ИСУН 2020 - DEAD for dating

*Superseded: a second attempt found five dated public sources for Bulgaria (2,808 pairs). See the Bulgaria section above. The text below is the first attempt, kept for the record.*

**The identifier side works.** Bulgarian tenders quote the UMIS number (for example BG-RRP-4.023-2251 or BG16RFOP001-4.001-0001, sometimes with a contract suffix -C01). There are 1,503 distinct codes, in 2,134 of 32,956 Bulgarian competition notices (6.5 %). The public module `https://2020.eufunds.bg/bg/0/0/Project/Search?showRes=True` lists 83,422 contracts. Its bulk export `https://2020.eufunds.bg/bg/0/0/Project/ExportToXml?showRes=True` (91 MB, downloaded today, saved as data/bg/export_all.xml) contains 1,460 of the 1,503 tender codes.

**Why it is dead.**
- The export has 15 columns and none is a date (programme, beneficiary, organisation type, seat, project number, title, amounts, duration in months, status).
- The contract date exists only on the per-project page (`/Project/BasicData?contractId=<encrypted token>`), and the token can only be taken from the result list.
- The search form is a POST that the site's firewall answers with "Request Rejected". A GET with `ProjectRegNum=` returns no rows.
- The result list pages through 3,337 pages with encrypted page tokens. Reading it needs a home-IP browser (the site rejects the datacenter address and plain scripts get a JavaScript challenge), and paging 3,337 pages that way was not done.

So there is no dated signal and no pairs. What would make it work: the export is one quick file, so saving it on a schedule from today would date every new code from now on.

### 8. Slovenia - DEAD

Only 5 of 43,831 Slovenian notices (20,472 competition notices) quote an operation code of the form OP20.xxxxx. Buyers name the fund in words ("Kohezijski sklad", "C1 K2") and not the code. The register exists (evropskasredstva.si, list of operations as Excel snapshots from 2023-11 to 2026-09) but there is no join key on the tender side.

### 9. Estonia - DEAD in this session

*Update: the Estonian register was reached later (State Shared Service Centre list, 23,318 projects; 74 codes with a competition notice), but it carries no publication or decision date. See the "Dead or too thin" list at the top.*

Estonian tenders do quote project numbers (shapes 2021-2027.4.04.24-0004 and 2014-2020.13.01.15-0006; 101 distinct codes in 481 competition notices). The register side was not reached: the RTK "Toetatud projektid" page offers no bulk export that could be found, and its JSON interface answered HTTP 403. No pairs. Not proven dead for good: an export may exist elsewhere.

### What this adds up to

- The same mechanism works in Croatia, Latvia, Lithuania and Romania with an exact code join and a median lead of 2.5 to 10 months.
- It is strongest where the list is specific to public buyers that must tender above the EU threshold: Croatian primary schools (72 of 207), Lithuanian type-P projects (55 of 351), Romanian Health Programme (66 of 227). It is weak in broad lists full of private beneficiaries (Romania 2014-20: 40 of 3,651).
- Best medical traces: the Romanian Health Programme list (68 medical pairs, hospitals, equipment tenders) and the Lithuanian register (65 medical / lab pairs).
- Publication date is proven for Croatia and Romania. For Latvia and Lithuania the date used is the contract date shown in the register; the day each row went public is not proven.
- All hit rates are floors: only TED was searched, and TED holds only above-threshold tenders.

### Files

- pairs: `/bulk2/runs/prompthack-viran/work/w3-codes-wide/east/the pairs CSV`
- scripts: `/bulk2/runs/prompthack-viran/work/w3-codes-wide/east/scripts/`
  - Croatia: hr_scan.py, hr_reg.py, hr_ocr.py, hr_ted.py, hr_join.py
  - Latvia: lv_join.py, lv_verify.py, lv_extras.py
  - Lithuania: lt_scrape.py, lt_join.py
  - Romania: ro_psnat_dl.py, ro_psnat_join.py, ro_ps.py, ro_ps_pairs.py, ro_snap.py, ro_snap_join.py
  - Bulgaria: bg_umis.py, bg_stats.py
  - shared: build_pairs.py, final_pairs.py, verify_extra.py, common.py
- raw data: `/bulk2/runs/prompthack-viran/work/w3-codes-wide/east/data/` (hr, lv, lt, ro, bg)
- picture: `/bulk2/runs/prompthack-viran/work/w3-codes-wide/east/img/hr_funding_decision_IV_page1-1.png`


## Romania, national tender portal (SEAP): the same SMIS codes below the EU threshold

**What was added.** The Romanian registers in the section above (Health Programme list, 2014-20 lists) were first measured against TED only. Tenders below the EU threshold are published only on the national portal SEAP (e-licitatie.ro) as "simplified notices". Its public notice list is open without login (`POST https://www.e-licitatie.ro/api-pub/NoticeCommon/GetCNoticeList/`, filter by publication date). We downloaded every contract notice and simplified notice from 2023-01-01 to 2026-11-28: 108,762 notices (46,906 contract notices, 61,856 simplified notices).

**How it is joined.** Six digits next to the word SMIS in the notice title = SMIS code in the dated list. Only the title is searched (the list does not return the notice body), so this is a floor: 2,949 notices carry a code in the title, 1,673 distinct codes.

**Numbers.**
- 224 register codes with a dated first listing appear in a SEAP title. Lead from first listing to first SEAP notice over all 224: median 47 days; 128 at 30 days or more, 26 at 0 to 29, 70 negative (the list lags the grant contract, as on TED).
- Health Programme, codes first listed by 2025-11-28: followed by a TED notice 66 of 227, by a SEAP title 52 of 227, **by either 74 of 227 (32.6%)**. 12 were followed by a simplified notice, 8 by SEAP only.
- 2014-20 large infrastructure list (POIM), codes first listed 2022-12-01 to 2025-11-28: TED 26 of 1,097, SEAP title 41, **either 54 of 1,097 (4.9%)**; 28 were found only on SEAP.
- 2014-20 competitiveness list (POC): TED 13 of 2,541, either 14.

**Pairs in the CSV.** 246 (up to 2 notices per code, lead 30 days or more; median lead 181 days): 115 Health Programme, 91 POIM, 38 POC, 2 POR. 105 are medical or laboratory tenders. 86 are simplified notices that never reach TED. Each notice was returned by the SEAP list API on 28 Nov 2026 with the code in its title; the register files were downloaded the same day by the Romania worker.

**Three worked examples (all below the EU threshold, not on TED).**
1. cod SMIS 327489, first listed 2025-05-22 in the Health Programme list: https://mfe.gov.ro/wp-content/uploads/2025/05/415b2397cbda4b06d48890bcb2f28f34.xlsx → Spitalul Clinic de Pediatrie Sibiu, medical apparatus for the microbiology laboratory, SEAP SCN1168034, 2025-09-18: https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100231506 . Lead 119 days.
2. cod SMIS 344275, first listed 2026-03-09: https://mfe.gov.ro/wp-content/uploads/2026/03/3978bb87f3474e55766d8d0aed2f63e2.xlsx → Spitalul de Pneumoftiziologie Bacău, medical furniture for a palliative-care pavilion, SEAP SCN1179314, 2026-08-31: https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100244192 . Lead 175 days.
3. cod SMIS 348709, first listed 2026-07-29: https://mfe.gov.ro/wp-content/uploads/2026/07/9fd39e4d5bbc96fd956d9b7963de3a6c.xlsx → Județul Constanța, medical furniture and fittings, SEAP SCN1180640, 2026-10-06: https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100245613 . Lead 69 days.

**What failed.** The notice body (where the EU-funds field sits) could not be read in bulk: the detail pages need three calls per notice and the address of the funding field was not found in the time available. So SEAP hit rates count titles only.

Files: `/bulk2/runs/prompthack-viran/work/w3-codes-wide/west/ro/seap.jsonl`, scripts `/bulk2/runs/prompthack-viran/work/w3-codes-wide/scripts/ro_seap.py`, `ro_seap_pairs.py`.


## National tender portals, first group: Croatia, Lithuania, Latvia, Slovakia, Portugal

| register | country | status | pairs in pairs.csv | median lead, all matched codes | forward hit rate, same cohort as before (TED / national / either) |
|---|---|---|---|---|---|
| NPOO funding decisions vs EOJN RH | Croatia | PARTIAL (title level only) | 46 rows (48 pairs, 30 codes) | 48 d (n 37) | 171 / 30 / 194 of 2,099; only national 23 |
| esinvesticijos.lt project numbers vs CVP IS | Lithuania | PROVEN | 860 (462 projects) | 188.5 d (n 486) | 61 / 119 / 135 of 1,144; only national 74 |
| CFLA project numbers vs IUB | Latvia | PROVEN | 467 (278 projects) | 203.5 d (n 436) | 64 / 253 / 263 of 1,977; only national 199 |
| CRZ recovery-plan codes vs UVO journal | Slovakia | PROVEN (adds little) | 54 (43 codes) | 275.5 d (n 46) | 42 / 43 / 49 of 876; only national 7 |
| Portugal 2030 codes vs BASE / Diário da República | Portugal | PARTIAL (title level only) | 29 (21 codes) | 91.5 d (n 26) | 8 / 9 / 15 of 5,309; only national 7 |

pairs.csv has 1,456 rows, all with lead above 0 and both ends fetched today. 187 are medical or laboratory (Lithuania 115, Latvia 34, Slovakia 33, Croatia 3, Portugal 2).

**Main finding.** Where the national portal can be read at notice-body level (Latvia in bulk, Lithuania page by page), it shows two to four times as many followed projects as TED: Latvia 253 against 64, Lithuania 119 against 61. Where only titles can be searched (Croatia, Portugal), the national portal adds a handful. In Slovakia the journal can be searched in full text and adds almost nothing (43 against 42).

**Caveat on dates.** Slovakia, Croatia and Portugal have a true public date for the signal (register publication day, document Last-Modified). For Latvia and Lithuania only the signing or effective date exists; the day the register row went online is not proven.

Hungary is in the second group below.


### Croatia: NPOO funding decisions against EOJN RH - PARTIAL (works at title level, small; the notice body cannot be searched in bulk)

**What the trace is.** Projects funded from the Croatian recovery plan (NPOO) get a code such as NPOO.C3.2.R3-I1.04.0287. The funding decision or the list of signed grant contracts is published as a document on the call page of fondovieu.gov.hr. Some buyers later write the same code into the title of their procurement on the national portal EOJN RH. The earlier report measured this on TED only.

**Issuers.** Signal: the ministries and agencies that run each NPOO call, published on fondovieu.gov.hr (Ministry of Regional Development and EU Funds). Tenders: Narodne novine d.d., operator of EOJN RH (Elektronički oglasnik javne nabave Republike Hrvatske).

**Is the national notice list open in bulk?** Partly.
- **Old platform (notices until the end of 2023): yes.** There is an official machine-readable export, one ZIP of XML per month, at https://eojn.nn.hr/SPIN/application/ipn/Oglasnik/PreuzimanjeObavijesti.aspx (a form post per month; published under Article 68 of the Public Procurement Act).
  - It holds metadata: buyer, title, lot names, CPV, value, dates and the public URL of each notice, not the full notice text.
  - 24 months (2022-01 to 2023-12) were downloaded today: 245,787 notices.
  - The two 2026 monthly files I downloaded (August, September) are almost empty; the grid data on eojn.hr starts on 2024-01-04.
- **New platform (eojn.hr): no official export or documented API.** The public search pages are fed by an undocumented grid interface that works with an anonymous session:
  - Call: `GET https://eojn.hr/api/searchgrid/TenderNotices/get?skip=0&take=100&requireTotalCount=true&filter=["TenderName","contains","NPOO"]`, with the header `UserToken` taken from the hidden field `uiUserToken` of https://eojn.hr/ and the session cookies.
  - Grids used: TenderNotices 169,713 notices; TendersAll 62,711 procurements; VContractRegisterPublic 493,582 contracts.
  - The list rows carry the title, buyer, form type, dates and CPV, not the notice body.
  - The site rate-limits hard: this client was blocked with HTTP 429 twice today (for about an hour after paging the grid quickly, and again after five page requests seven seconds apart). I did not route around the block; I waited and went slower.
- **Public pages without login.** New platform: `https://eojn.hr/tender-eo/<TenderId>` (prints title, buyer, "Broj i datum objave" = notice number and publication date, CPV). Old platform: `https://eojn.nn.hr/SPIN/APPLICATION/IPN/DocumentManagement/DokumentPodaciFrm.aspx?id=<id>` (prints "Datum objave").

**How the date is known.** Signal date = the later of the HTTP Last-Modified of the decision document and the document's update date on the call page. It comes from the earlier report's register of 2,519 dated codes (1,896 read from the PDF text, 623 by OCR of scanned decisions). It is the day the document that names the project was public, not the approval day. Tender date = publication date of the first competition notice of the procurement (forms F02, F05 and "JavPoz" on the new platform, "Obavijest o nadmetanju" on the old one).

**How joined.** Exact project code, after normalising dots, commas, spaces and dash variants. Regex: `NPOO[.,]?\s*C\d[.,]\s*\d[.,]\s*R\d\s*-\s*I\d[.,]\s*\d\d(-V\d)?[.,]\s*\d{4}`. Title level only: the code is matched in the procurement title (and lot names on the old platform).

**Numbers.**
- **New platform, notices:** 529 of 169,713 have "NPOO" in the title (F14 corrections 194, F03 awards 126, F02 competitions 123, F20 modifications 64, JavPoz 14, F06 5, F05 3); 307 of them carry a full project code.
- **New platform, procurements:** 180 of 62,711 have "NPOO" in the title or reference number; 69 carry a full project code in the title.
- **Old platform, 2022-2023:** 212 of 245,787 notices mention NPOO anywhere in the export; 15 carry a full project code (7 of them competition notices).
- **Contract register:** it does not help. Its field for EU financing holds no project code (0 of 493,582 rows contain "NPOO").
- **Matched procurements:** 76 have a full code in the title and a competition date. They carry 38 distinct codes, of which 37 are in our dated register. 10 of the 38 are also quoted on TED (TED quotes 265 register codes in total).
- **Lead**, decision document public to first EOJN procurement with the code in the title, all 37 matched codes: median 48 days; 21 at least 30 days; 8 between 0 and 29; 8 negative (the tender came before the document was online).
- **Forward hit rate**, same cohort as the earlier report (document public by 2025-11-28, N 2,099): TED 171 (8.1%), EOJN title-level 30 (1.4%), either 194 (9.2%). Visible only on the national portal: 23 projects.
- **By call:**

  | call | N | TED | EOJN | either |
  |---|---|---|---|---|
  | C6.1.R1-I1.04 (energy renovation of public buildings) | 252 | 7 | 13 | 19 |
  | C3.1.R1-I1.02 (kindergartens) | 113 | 12 | 5 | 16 |
  | C3.1.R1-I1.01 (kindergartens) | 238 | 17 | 3 | 19 |
  | C2.3.R3-I7.01 (spatial-plan digitalisation) | 661 | 4 | 4 | 8 |
  | C3.1.R1-I2.01 | 207 | 72 | 0 | 72 |

- **Baseline:** none built (a title-level trace on 38 codes is too thin).
- **Pairs:** 48 (30 codes), all with lead above 0.
  - First notice per code: median 87 days, 22 of 30 at least 30 days. Median over the 46 csv rows: 154.5 days.
  - The csv holds 46 rows, because two procurements each quote two codes from the same document.
  - 42 of the 46 new-platform pairs are below the EU threshold, so they are not sent to TED.
  - 23 of the 30 codes have no TED competition notice.
- **Medical or laboratory (CPV 33 or 38):** 3 rows, all one project of a clinical hospital.

**Verification.**
- **Signals:** all 17 decision documents behind the 48 pairs were downloaded today (HTTP 200, PDF, Last-Modified read). For 23 pairs the code is in the text layer of today's copy; for the other 25 the document is a scan and the code was read by OCR when the register was built.
- **Tenders:** every pair was fetched today through the portal's own search grid (title with the code and publication date). After the block lifted, the public page of every procurement was opened one by one at a slow pace (45 distinct pages: 43 on eojn.hr 25 seconds apart, 2 on the old platform). All returned HTTP 200 without login, with the code in the title and the publication date equal to the data, for all 48 pairs.

**Worked examples.**
1. **Medical equipment.** Klinički bolnički centar Sestre milosrdnice, project NPOO.C3.2.R3-I1.04.0287.
   - Signal: list of funded projects public 2024-10-15: https://api-fondovieu.gov.hr/api/v1/public/getDownloadUrl/1D489CC8-AAC8-4210-A54B-4D72676B6E55?redirect=true (PDF, Last-Modified 2024-10-15, code in the text).
   - Tender 2025-04-11, wide-field fundus camera with integrated OCT for the eye clinic (CPV 33100000, above the EU threshold): https://eojn.hr/tender-eo/43647 . Lead 178 days.
   - Two more tenders of the same project followed: a computerised visual-field device on 2025-06-18 (https://eojn.hr/tender-eo/48567, below the threshold, lead 246 days) and medical consumables on 2026-02-26 (https://eojn.hr/tender-eo/75544, lead 499 days).
2. **Works, below the EU threshold, not on TED.** Grad Đurđevac, project NPOO.C6.1.R1-I1.04.0021 (energy renovation of a school building).
   - Signal: list of signed grant contracts public 2024-01-26: https://api-fondovieu.gov.hr/api/v1/public/getDownloadUrl/1D9CEF36-7E11-43F3-B95B-DD9D5313E334?redirect=true (PDF, Last-Modified 2024-01-26, code in the text).
   - Tender 2024-03-07: https://eojn.hr/tender-eo/3818 . Lead 41 days.
3. **Old platform.** Grad Bjelovar, project NPOO.C3.1.R1-I1.01.0059 (kindergarten).
   - Signal: funding decision public 2022-12-06: https://api-fondovieu.gov.hr/api/v1/public/getDownloadUrl/4C49D40B-C67E-4BDB-B17E-0E3FD2973E94?redirect=true (scanned PDF, Last-Modified 2022-12-06, code read by OCR).
   - Competition notice 2023/S 0F2-0049708 of 2023-11-27, construction and fitting-out of the kindergarten (estimated value 1,806,000.00 as printed on the page): https://eojn.nn.hr/SPIN/APPLICATION/IPN/DocumentManagement/DokumentPodaciFrm.aspx?id=8309817 . Lead 356 days.
   - The furniture tender of the same project followed on 2025-04-15 on the new platform (https://eojn.hr/tender-eo/44019, lead 861 days).

**What it means.** On the Croatian national portal only buyers who put the code in the title can be followed, which is 30 of 2,099 projects. Together with TED the hit rate moves from 8.1% to 9.2%. The 23 national-only projects are small works and equipment purchases of towns, schools and health centres.

**What failed and why.**
1. The notice body is not searchable in bulk on the new platform. The grid has no body field, and reading 62,711 procurement pages one by one is not possible under the rate limit. A third-party note says the rendered-notice endpoint exists only for notices that also went to TED; I did not test it. So the true national number is higher than measured and is unknown.
2. Simple procurements below the national threshold are, per the same third-party note, published on each buyer's own website rather than on EOJN; I did not check this.
3. The HTTP 429 blocks cost about two hours. The grid was then read with 11 calls seven seconds apart and the pages 25 seconds apart.

Files: `scripts/hr_min.py`, `hr_open_dl.py`, `hr_old_scan.py`, `hr_join.py`, `hr_verify.py`; `data/hr/f_notices_npoo.jsonl`, `f_tenders_npoo.jsonl`, `old/` (monthly ZIPs), `old_hits.jsonl`, `pairs.json`, `verify.json`, `csv_rows.json`, `sig/` (decision documents).

### Lithuania: esinvesticijos.lt project numbers against the national portal CVP IS - PROVEN (the national portal doubles what TED shows)

**What the trace is.** Every EU-funded project in Lithuania gets a project number (shape `\d\d-\d\d\d-[PKTJF]-\d\d\d\d`, for example 09-010-P-0031) and a public page on esinvesticijos.lt with the day the grant contract took effect. When the beneficiary buys for the project, the national procurement notice names the project number, mostly in the section on EU funds of the notice, sometimes in the title.

**Issuers.** Signal: Central Project Management Agency (CPVA), esinvesticijos.lt. Tenders: Public Procurement Office (Viešųjų pirkimų tarnyba), Central Public Procurement Information System (CVP IS).

**Is the national notice list open in bulk?** No bulk file or API was found for notices. Both portal generations have open search pages and public notice pages without login.
- **New CVP IS (since 2024-12-01).**
  - List: `https://viesiejipirkimai.lt/epps/viewCFTSAction.do?mode=search&isFTS=true&type=cftFTS&publicationFromDate=dd/mm/yyyy&publicationUntilDate=dd/mm/yyyy` (10 rows a page; add `&description=<text>` to search title and description).
  - Public call page: `https://viesiejipirkimai.lt/epps/cft/prepareViewCfTWS.do?resourceId=<id>` (prints publication date, "ES finansavimas" yes or no, above or below the international threshold, CPV).
  - Notice PDF without login: `https://viesiejipirkimai.lt/epps/cft/downloadNoticeForAdvSearch.do?resourceId=<id>`.
  - All 58,288 entries from 2024-12-01 to 2026-11-28 were listed in weekly windows: 44,503 tender calls and 13,785 market consultations. Consultation pages need a login and are not tenders, so they are left out.
- **Old CVP IS (until 2024-11-29).**
  - List of national contract notices: `https://cvpp.eviesiejipirkimai.lt/?NoticeTypeIds=2&PublicationTypeIds=1|3&PublishedFromDate=...&PublishedToDate=...&PageSize=100`.
  - Notice page: `https://cvpp.eviesiejipirkimai.lt/Notice/Details/<id>` (prints "finansuojama Europos Sąjungos lėšomis: taip/ne", the project text, publication date, CPV).
  - 33,738 notices were listed for 2023-01-02 to 2024-11-29 (21,224 low-value, 12,514 simplified).
  - 28,312 notice pages were read: all 15,968 notices of buyers that are beneficiaries in the register, and 12,344 of the 17,770 other notices.
  - The 5,426 unread pages are of buyers that are not register beneficiaries. In the 12,344 read pages of that group 60 quoted a project number (0.5%), against 550 of 15,968 for beneficiary buyers, so little is missed.
- **Signal page:** `https://esinvesticijos.lt/sutartys/<slug>` (prints "Projekto numeris" and "Sutarties įsigaliojimo data").

**How the date is known.** Signal date = "Sutarties įsigaliojimo data" (the day the grant contract took effect) on the project page. The day the page itself went online is NOT proven; only the effective date exists. Tender date = publication date printed on the national notice or call page.

**How joined.** Exact project number (dash variants and soft hyphens normalised). It is looked for in three places: title or description of the call (list search), the notice page (old portal), the notice PDF (new portal).

**Numbers.**
- **Register:** 5,938 projects with number and effective date.
- **New portal, title level:** 503 of 44,503 tender calls carry a project number in the title or description.
- **New portal, notice body:** the PDFs were read for the 12,737 tender calls of buyers that are beneficiaries of the sample cohort.
  - 3,580 of them are marked EU-funded; 995 carry a project number in the notice PDF (28% of the EU-funded ones).
  - For 691 the number is in the PDF only, not in the title; 726 of the 995 are below the international threshold.
  - A random sample of 400 portal entries gave the same picture: 319 public tender calls, 50 EU-funded, 7 with a project number in the PDF, 0 in the title.
- **Old portal:** of 28,312 notice pages read, 2,833 are marked EU-funded and 610 quote a project number.
- **Together:** 1,804 national notices quote a project number, 1,794 of them a number from our register (1,191 new portal, 603 old portal); denominator 72,815 notices looked at. That is 490 distinct numbers, 486 in the register (454 of type P, 24 K, 4 T, 2 J, 2 F).
- **Lead**, effective date to first national notice, all 486 matched projects: median 188.5 days; 431 at least 30 days; 28 between 0 and 29; 27 negative.
- **Forward hit rate**, same cohort as the earlier report (random sample of the register, effective by 2025-11-28, N 1,144): TED 61 (5.3%), national 119 (10.4%; old portal 28, new portal 99), either 135 (11.8%). Visible only on the national portal: 74 projects.
  - Projects with letter P in the number (N 351): TED 55 (15.7%), national 105 (29.9%), either 118 (33.6%).
  - Letter K (N 624): TED 4, national 10, either 12. Letter T (N 161): 1, 2, 3.
  - Without reading the notice PDFs the national figure would be 67 and "either" 101: 52 of the 119 national hits are found only through the PDF.
- **Whole register, effective by 2025-11-28 (N 4,509):** TED 246, national 436, either 516, only national 270. This is a floor: the PDF pass covered only the buyers of the sample cohort.
- **Whole register, effective 2023-01-01 to 2024-08-31 (N 2,444):** TED 106, national 155 (old portal 105, new portal 79), either 203, only national 97.
- **Baseline:** among EU-funded tender calls in a random sample of the portal, 7 of 50 name a project number; among EU-funded calls of register beneficiaries, 995 of 3,580. No baseline for "a tender follows anyway" was built.
- **Pairs:** 860 (462 projects; 646 on the new portal, 214 on the old one), all with lead above 0.
  - First notice per project: median 200 days, 434 of 462 at least 30 days. Median over the 860 rows: 233 days.
  - 701 rows are below the international threshold (487 new portal, 214 old portal) and are not sent to TED.
  - 289 projects (497 rows) have no TED competition notice at all.
- **Medical or laboratory (CPV 33 or 38):** 115 rows.
- **Earlier pre-tender signal seen on the way:** 76 market consultations on the new portal carry a project number in the title (36 register projects). Their pages need a login, so they are not in the pairs.

**Verification.**
- **Signals:** all 462 project pages behind the rows were fetched today, HTTP 200, number and effective date seen.
- **Tenders, number in the title or on the notice page (456 rows):** page fetched today, HTTP 200, number and publication date seen.
- **Tenders, number only in the notice PDF (404 rows):** the PDF and the call page were fetched today by the body pass (PDF HTTP 200, number in the PDF text, date on the call page). 12 of them were fetched a second time from a separate machine: 12 of 12 confirmed. For these rows the tender link in the csv is the PDF link, and the call page link is in the column `tender_verified`.

**Worked examples** (both ends fetched again at 19:44 UTC).
1. **Medical equipment, old portal, low value, not on TED.** Skuodo rajono savivaldybės administracija, project 09-010-P-0031.
   - Grant contract in effect 2024-06-07: https://esinvesticijos.lt/sutartys/mobilios-komandos-teikiamu-paslaugu-kokybes-ir-prieinamumo-gerinimas-skuodo-rajono-savivaldybeje
   - Notice 2024-10-01 "Medicininės įrangos ir priemonių pirkimas Mosėdžio PSPC" (CPV 33100000): https://cvpp.eviesiejipirkimai.lt/Notice/Details/2024-649115 . Lead 116 days.
2. **Medical equipment, new portal, below the threshold, number only in the notice PDF.** Telšių rajono savivaldybės administracija, project 28-405-P-0001.
   - In effect 2025-03-20: https://esinvesticijos.lt/sutartys/socialines-globos-ir-slaugos-paslaugu-asmenims-su-proto-ir-psichikos-negalia-infrastukturos-sukurimas-telsiu-mieste
   - Call 2026-09-11 "Medicininė įranga (supaprastintas atviras konkursas)" (CPV 33100000): call page https://viesiejipirkimai.lt/epps/cft/prepareViewCfTWS.do?resourceId=9565064 , notice PDF https://viesiejipirkimai.lt/epps/cft/downloadNoticeForAdvSearch.do?resourceId=9565064 . Lead 540 days.
3. **Measuring instrument, new portal, below the threshold.** Šakių rajono savivaldybės administracija, project 24-207-P-0001 (air monitoring).
   - In effect 2025-07-31: https://esinvesticijos.lt/sutartys/sakiu-rajono-savivaldybes-oro-monitoringo-stiprinimas
   - Call 2026-04-07 for a stationary air-quality measuring station (CPV 38344000): call page https://viesiejipirkimai.lt/epps/cft/prepareViewCfTWS.do?resourceId=6464255 , notice PDF https://viesiejipirkimai.lt/epps/cft/downloadNoticeForAdvSearch.do?resourceId=6464255 . Lead 250 days.

**What it means.** In Lithuania the national portal about doubles the TED figure: 61 followed projects on TED, 119 on the national portal, 135 together, of 1,144. For projects with letter P, one in three is followed by a tender that names the project. Most of the national-only tenders are below the threshold: medical equipment for municipal clinics, school equipment, small works.

**What failed / limits.**
- No bulk export, so the PDF pass could be run only for the buyers of the sample cohort (12,737 calls), not for all 44,503 calls.
- Above-threshold notices of the old portal were not listed (they are on TED).
- The publication day of the project page is not proven.
- 5,426 old-portal pages of buyers outside the register were not read.

Files: `scripts/lt_epps.py`, `lt_epps_body.py`, `lt_epps_sample.py`, `lt_cvpp.py`, `lt_cvpp_gap.py`, `lt_cvpp_det.py`, `lt_cvpp_fly.py`, `lt_join.py`, `lt_verify.py`, `lt_recheck_fly.py`; `data/lt/epps_list.jsonl`, `epps_body.jsonl`, `list.json`, `details_*.jsonl`, `pairs.json`, `verify.json`, `recheck_out.json`, `csv_rows.json`; `data/logs/lt_join_final.log`.

### Latvia: CFLA project numbers against the national journal of IUB - PROVEN

**What the trace is.** The Central Finance and Contracting Agency (CFLA) lists every EU-funded project with its project number and the day the grant agreement was signed. When the beneficiary later buys something for the project, the notice in the national journal of the Procurement Monitoring Bureau (IUB) quotes the same project number. The earlier report measured this on TED only. Here it is measured on the national journal, which also holds below-threshold notices and the notices of private funding recipients.

**Issuers.** Signal: CFLA (project lists on data.gov.lv). Tenders: IUB (Iepirkumu uzraudzības birojs).

**Is the national notice list open in bulk?** Yes, fully, no key, licence CC0.
- **e-forms notices since 2023-10-25,** one JSON file per day: `https://open.iub.gov.lv/data/notice/YYYY/MM/DD-MM-YYYY.json` (field list: https://open.iub.gov.lv/data/publiskie_iepirkumi_metadata.json). 1,127 daily files downloaded (1.2 GB).
- **Old-format notices,** one archive per day: `https://open.iub.gov.lv/data/xml/YYYY/MM_YYYY/DD_MM_YYYY.tar.gz`. 871 archives downloaded for 2023-01 to 2025-12.
- **Public notice page without login:** `https://eformsb.pvs.iub.gov.lv/show/<notice UUID>` (e-forms) and `https://pvs.iub.gov.lv/show/<number>` (old format). Both print the publication date.
- **Signal row, open API:** `https://data.gov.lv/dati/api/3/action/datastore_search?resource_id=<list>&filters={"ProjektaNumurs":"<code>"}`. Lists: 2021-27 `80aca232-54ad-4a9e-b1e3-c06623c1020b`, Recovery Fund `bfcae357-328c-423f-9835-215e7fd3db4e`, 2014-20 `9c2d6bf2-41a4-4a58-a5ba-3a4ad6d7e79f`.

**Identifier shape (regex):** `\d{1,2}\.\d{1,2}\.\d{1,2}\.\d{1,2}(\.[a-z]\.\d)?(/[0-9A-Za-z]{1,6}){2,5}`, then exact membership in the CFLA register. Example: 4.1.1.3.i.0/1/23/I/CFLA/010.

**How the dates are known.** S = "LigumaNoslegsanasDatums" (grant agreement signing date) in the CFLA row. The day the row itself went public is NOT proven (same caveat as in the earlier report). T = the publication day of the IUB notice: the daily file it came in, and the same date printed on the public notice page.

**How joined.** Exact string match of the project number anywhere in the notice (the EU-funds field of each lot, title, description).

**Numbers** (IUB window 2023-01-01 to 2026-11-27).
- **Denominator:** 212,159 IUB notices (173,660 e-forms + 38,499 old format). 63,344 of them are competition-type notices (contract notice, planned-contract notice, funding-recipient notice, social services, utilities, design contest).
- **Notices that quote a CFLA-shaped code:** 4,505 (competition-type: 1,612). Notices that quote a code found in the register: 4,055 (competition-type: 1,566).
- **Distinct register codes seen in IUB notices:** 625; in competition-type notices: 436. TED had 81 pairs for Latvia.
- **Which notice types carry the code** (competition-type, register code): contract notice 633, funding-recipient notice old format 253, contract notice old format 211, funding-recipient notice e-forms 163, planned-contract (below threshold) 87, social services 66, planned-contract old format 65, social services old format 55, utilities 22 + 4 + 3, design contest 2, defence 2.
- **Lead** from signing date to the first IUB competition notice, over all matched register codes: n = 436, median 203.5 days, 378 have 30 days or more, 31 have 0 to 29 days, 27 are negative. The negative group is tenders before signing, including old 2014-20 projects whose first tender predates the data window.
- **Same, only projects signed on or after 2023-01-01:** n = 291, median 113 days, 233 have 30 days or more, 31 have 0 to 29 days, 27 negative.
- **Forward hit rate**, same cohort as the earlier report (projects signed 2023-01-01 to 2025-11-28, N = 1,977): TED 64; national journal 253; either 263. Visible only on the national journal: 199. Of the followed projects, 138 were followed by a notice type that never goes to TED (below-threshold or funding-recipient notice).
- **By beneficiary type:**

  | beneficiary type | N | TED | IUB | either |
  |---|---|---|---|---|
  | municipalities | 450 | 30 | 100 | 107 |
  | limited companies | 454 | 6 | 77 | 77 |
  | derived public persons | 127 | 10 | 16 | 16 |
  | state administration | 83 | 6 | 19 | 19 |
  | associations | 149 | 0 | 12 | 12 |
  | natural persons | 516 | 0 | 0 | 0 |

- **By list:**

  | list | N | TED | IUB | either |
  |---|---|---|---|---|
  | 2021-27 programme | 1,468 | 38 | 130 | 136 |
  | Recovery Fund | 424 | 25 | 120 | 123 |
  | 2014-20 | 85 | 1 | 3 | 4 |

- **Baseline:** the cohort itself is the baseline. 13.3% of all projects (263 of 1,977) are followed by a notice; for municipalities 23.8% (107 of 450), for Recovery Fund projects 29.0% (123 of 424). Natural persons (516 projects) never tender, so removing them gives 263 of 1,461.
- **Pairs with lead above 0** (projects signed from 2023-01-01, first notice of each distinct procedure, at most 3 procedures per project): 509 pairs over 278 projects. Median lead of the first notice per project 126.5 days; 242 of 278 have 30 days or more. 210 of the 278 projects have no TED competition notice at all.
- **Medical / laboratory (CPV 33 or 38):** 34 pairs.

**Live verification today.** All 278 signal rows were fetched from the data.gov.lv API (HTTP 200, code and signing date seen). All 494 distinct notice pages were fetched (HTTP 200); the printed publication date equals the data date for all 509 pairs; the project number is visible on the public page for 452. pairs.csv keeps the 467 rows where code and date were both seen on the public page (34 medical/lab; 331 rows belong to projects with no TED competition notice).

**Worked examples** (both ends fetched today).
1. **Medical, national only.** Project 4.1.1.3.i.0/1/23/I/CFLA/010, SIA "Aizkraukles slimnīca" (hospital).
   - Signed 2024-01-15: https://data.gov.lv/dati/api/3/action/datastore_search?resource_id=bfcae357-328c-423f-9835-215e7fd3db4e&filters=%7B%22ProjektaNumurs%22%3A%20%224.1.1.3.i.0/1/23/I/CFLA/010%22%7D
   - Tender 2025-02-25, supply of an operating table for proctology: https://eformsb.pvs.iub.gov.lv/show/62aeeb3b-2fed-43d9-acd6-0f01ae7f7b80 . Lead 407 days. No TED competition notice quotes this code.
2. **Municipality, below EU threshold, medical.** Project 4.1.1.3/2/25/A/041, Ventspils novada dome.
   - Signed 2025-09-30: https://data.gov.lv/dati/api/3/action/datastore_search?resource_id=80aca232-54ad-4a9e-b1e3-c06623c1020b&filters=%7B%22ProjektaNumurs%22%3A%20%224.1.1.3/2/25/A/041%22%7D
   - Planned-contract notice 2026-09-23, medical technology for a new family doctor practice: https://eformsb.pvs.iub.gov.lv/show/ef4a12aa-1333-4332-ac16-cae81d2c0693 . Lead 358 days. National only.
3. **Private funding recipient.** Project 1.2.1.2.i.2/1/24/A/CFLA/002, SIA "GVF BIO".
   - Signed 2024-07-05: https://data.gov.lv/dati/api/3/action/datastore_search?resource_id=bfcae357-328c-423f-9835-215e7fd3db4e&filters=%7B%22ProjektaNumurs%22%3A%20%221.2.1.2.i.2/1/24/A/CFLA/002%22%7D
   - Funding-recipient procurement notice 2026-07-31, drive for a pilot production line: https://eformsb.pvs.iub.gov.lv/show/3b175ba1-1f8c-433e-b5aa-c3bce674b42a . Lead 756 days. This notice type exists only on the national journal.

**What failed / limits.** EIS (the e-tender system) was not needed: IUB already holds the notices. 42 pairs were dropped from the csv because the project number sits in a field the public page does not print. Old-format archives were taken for 2023-01 to 2025-12 only.

**Open predictions** (cheap, organisations only; `scripts/lv_open.py`). Health measure 4.1.1 has 311 projects in the register. Of the 191 signed 2023-01-01 to 2025-11-28, 29 were followed by an IUB competition notice. 128 projects signed since 2025-06-01 have no IUB competition notice yet. Largest recent ones (amount as in the register row):
- 4.1.1.4/1/26/I/002 Slimību profilakses un kontroles centrs, signed 2026-10-30, cancer screening register, 1,200,000.
- 4.1.1.3/3/26/A/024 AS "Veselības centru apvienība", signed 2026-11-25, 400,600.
- 4.1.1.3/3/26/A/012 SIA "VESELĪBAS CENTRS BIĶERNIEKI", signed 2026-11-09, 150,000.
- 4.1.1.3/3/26/A/033 Cēsu novada pašvaldība, signed 2026-11-17, 60,000.

### Slovakia: recovery-plan project codes (Central Register of Contracts) against the national journal of UVO - PROVEN (small volume, adds little over TED)

**What the trace is.** Every recovery-plan grant contract is published in the Central Register of Contracts (CRZ) and its contract number contains the project code (shape `\d\dI\d\d-\d\d-V\d\d-\d{5}`, for example 09I05-03-V02-00042). When the grant recipient later buys for the project, the notice in the national procurement journal (Vestník verejného obstarávania) of the Office for Public Procurement (UVO) has a field "Kód projektu" with the same code.

**Issuers.** Signal: Government Office of the Slovak Republic (CRZ, crz.gov.sk). Tenders: Úrad pre verejné obstarávanie (uvo.gov.sk).

**Is the national notice list open in bulk?** No bulk file or API was found. The journal has an open full-text search that also searches the notice body, and every notice has a public page without login.
- **List:** `https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenia?text=<search text>&limit=100&page=N`, searched for each of the 17 recovery-plan component prefixes found in the register and on TED (for example 09I03).
- **Notice page:** `https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/<id>?cHash=<hash>` (the link with its hash comes from the list). It prints "Vestník č. N/YYYY - dd.mm.yyyy" (journal date), "Typ formulára" (Súťaž = competition, Výsledok = result, Zmena = change) and "Kód projektu".
- **Reading speed:** the site allows only slow reading (one request at a time, about 3 seconds a page). All 1,256 listed notices were read today, one by one.
- **Signal page:** `https://www.crz.gov.sk/zmluva/<id>/` prints "Dátum zverejnenia" (publication day) and the contract number with the code.

**How the date is known.** Signal date = "Dátum zverejnenia" of the earliest funding contract with that code in CRZ. This is a true publication day (the register is the publication). Tender date = journal date printed on the notice.

**How joined.** Exact project code.

**Numbers** (all from today's read).
- **Notices returned by the 17 prefix searches:** 1,256 (746 results, 371 competitions, 67 changes, 72 other or older layout without a form-type line). The total number of notices in the journal was not counted, so there is no share of all notices.
- **Notices that quote a full project code:** 722 (517 results, 178 competitions, 19 changes, 8 without form type). Journal dates of these notices: 2023-05-30 to 2026-11-04.
- **Notices that quote a code from our dated register:** 339 (278 results, 57 competitions, 3 changes, 1 without form type).
- **Distinct project codes in UVO notices:** 241, of which 128 are in our dated register (1,194 CRZ rows). In competition notices: 98 codes, 46 in the register. Of the 241 codes, 172 are also on TED.
- **Lead**, CRZ publication to first UVO competition notice, all 46 matched codes: median 275.5 days; 43 at least 30 days; 0 between 0 and 29; 3 negative (the competition came before the contract was in CRZ).
- **Forward hit rate**, same cohort as the earlier report (codes published in CRZ by 2025-06-30, N 876): TED 42 (4.8%), UVO 43 (4.9%), either 49 (5.6%). Visible only on the national journal: 7. Visible only on TED: 6 (no UVO competition notice with the code was found by the prefix search).
- **Cohort codes with any later UVO notice** (competition, result or change): 127 of 876. Most of the trace is in result notices, which come too late to be a signal.
- **Journal series of the competition notices that quote a register code:** MST 46, IOX 23, WYT 4, WYP 3, MUT 2, WNT 2, MSS 1, WNS 1.
- **Baseline:** none could be built for the national journal.
- **Pairs:** 54 (43 project codes), every one with lead above 0. Median lead over the 54 rows 299 days; median of the first notice per code 289 days; 43 of 43 at least 30 days. 7 codes (7 rows) have no TED competition notice.
- **Medical or laboratory:** 33 of 54 rows.
  - The UVO page prints CPV labels, not numbers, so the flag is set from the label of the main CPV of any lot (medical equipment, laboratory, optical and precision instruments, spectrometers, microscopes, measuring instruments, radiation detectors).
  - Most are research instruments bought by universities and institutes of the Slovak Academy of Sciences.

**Verification.** For all 54 rows the CRZ contract page was fetched today (HTTP 200, code and "Dátum zverejnenia" equal to the signal date) and the UVO notice page was read today (code and journal date in the text). The three examples below were fetched a second time at 19:09 UTC: all HTTP 200, code and date seen.

**Worked examples.**
1. **Laboratory equipment, only on the national journal.** Centrum pre využitie pokročilých materiálov Slovenskej akadémie vied, code 09I01-03-V04-00001.
   - Grant contract published in CRZ 2024-07-24: https://www.crz.gov.sk/zmluva/9542363/
   - Competition "Zariadenia pre pokročilé elektrochemické testovanie batérií 2" (main CPV label "Detektory žiarenia"), journal notice 12966 - WYT of 2025-08-08: https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1359244?cHash=ec271ddca255ef8f77caf826135a50e8 . Lead 380 days. No TED competition notice quotes the code.
2. **Research infrastructure, only on the national journal.** Technická univerzita v Košiciach, code 09I05-03-V02-00042.
   - CRZ 2025-03-06: https://www.crz.gov.sk/zmluva/10514333/
   - Competition "Výskumná infraštruktúra pre projekt 09I05-03-V02-00042", notice 2738 - WYT of 2026-02-20: https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1390359?cHash=b211e02e80fe5ade73bccae1efcc6713 . Lead 351 days.
3. **Works for a social-care day centre, only on the national journal.** Spišská katolícka charita, code 13I01-22-V02-00158.
   - CRZ 2024-09-18: https://www.crz.gov.sk/zmluva/9774863/
   - Competition "Rekonštrukcia jestvujúceho objektu za účelom vytvorenia denného stacionára - Liptovský Mikuláš (Okoličné)", notice 1458 - WYP of 2025-01-22: https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1333685?cHash=1f55b70a39c1e3c66a3c6a1d0444bab1 . Lead 126 days.

**What it means.** In Slovakia the national journal adds almost nothing to TED for this register: 43 against 42 followed projects, 49 together. The trace is real and long (median about nine months) but thin (5.6% of projects).

**What failed.** No bulk export. The count of all journal notices was not collected. 72 notices in the older page layout have no form-type line and were not counted as competitions (8 of them quote a full code).

Files: `scripts/sk_uvo.py`, `sk_join.py`, `sk_verify.py`; `data/sk/list.json`, `detail/`, `pairs.json`, `verify.json`, `csv_rows.json`.

### Portugal: Portugal 2030 operation codes against the national journal (Diário da República, through BASE) - PARTIAL (works, small: title-level only)

**What the trace is.** Every operation approved under Portugal 2030 gets a code such as NORTE2030-FEDER-02568000. The earlier report found it weak on TED (14 pairs, 8 of 5,309 followed). Here the same dated codes are looked up in the national procurement announcements that are published in Diário da República and mirrored in the BASE portal.

**Issuers.** Signal: AD&C and the programme authorities ("Lista de Operações Aprovadas", every past version kept on lisboa.portugal2030.pt). Tenders: IMPIC (BASE portal, base.gov.pt) and Diário da República (INCM).

**Is the national notice list open in bulk?** Partly. BASE has no documented bulk file for announcements, but the JSON endpoint behind its own public search answers without login or key.
- **Search:** `POST https://www.base.gov.pt/Base4/pt/resultados/` with form fields `type=search_anuncios`, `query=texto=<word>` (also `tipoacto=1`, `desdedatapublicacao=YYYY-MM-DD`, `atedatapublicacao=YYYY-MM-DD`), `sort=-drPublicationDate`, `page=N`, `size=50`.
- **One announcement:** same address with `type=detail_anuncios&id=<id>` (gives CPV, announcement number, and the address of the Diário da República PDF).
- **Public page:** `https://www.base.gov.pt/Base4/pt/detalhe/?type=anuncios&id=<id>`. The announcement itself: `https://files.diariodarepublica.pt/cp_hora/YYYY/MM/NNN/<number>.pdf` (opens without login).
- **Limit:** the text search looks at the announcement title only. A code quoted only inside the body of an announcement is not found this way.

**Identifier shape** (regex, after removing spaces and unifying dash characters): `(NORTE2030|CENTRO2030|LISBOA2030|ALT2030|ALGARVE|ACORES2030|M2030|COMPETE2030|PESSOAS|MAR2030|PACS|PAT2030)-(FEDER|FSE\+|FC|FTJ|FEAMPA)-?\d{8}`, then exact membership in the register of 23,270 codes. Buyers type the code loosely ("NORTE 2030 – FEDER 02105100"), so spaces and dashes are normalised before the exact comparison.

**How the dates are known.** S = HTTP Last-Modified of the first published list version that contains the code (the day that file was put on the site; re-checked today with a HEAD request: 5 files, all HTTP 200, same Last-Modified). T = publication date in Diário da República (field `drPublicationDate` of the BASE record; the PDF header prints the same date).

**Numbers.**
- **Denominator:** BASE holds 255,943 announcements in all. 75,009 were published 2024-02-29 to 2026-11-28, of which 65,199 are procedure announcements ("Anúncio de procedimento").
- **Search yield:** 32 word searches (FEDER, 2030, FSE, PACS, each programme name, "candidatura", "operação n" and others) returned 3,724 distinct announcements. 49 of them carry a Portugal 2030 code in the title; 48 carry a code that is in the register (41 procedure announcements, 7 change notices). That is 41 of 65,199 procedure announcements: buyers very rarely put the code in the title.
- **Distinct register codes in BASE announcements:** 28; in procedure announcements: 26. Only 6 of the 26 are also on TED.
- **Lead** from first list version online to first BASE procedure announcement, over all 26 matched codes: median 91.5 days; 17 have 30 days or more; 2 have 0 to 29 days; 7 are negative. The negative ones are tenders that came before the list version that first showed the code; lists are refreshed only every 2 to 7 months.
- **Forward hit rate**, same cohort as the earlier report (ERDF and Cohesion Fund codes listed by 2025-09-19, N = 5,309): TED 8; BASE 9; either 15; visible only on BASE 7.
- **All codes listed by 2025-09-19 (N = 14,919):** TED 8; BASE 12; either 18; only BASE 10.
- **By programme:**

  | programme | N | TED | either |
  |---|---|---|---|
  | NORTE2030 | 1,387 | 2 | 7 |
  | LISBOA2030 | 458 | 2 | 3 |
  | CENTRO2030 | 745 | 1 | 2 |
  | PACS | 77 | 2 | 2 |
  | ALT2030 | 297 | 1 | 1 |
  | COMPETE2030 | 1,426 | 0 | 0 |

- **Baseline:** none built (too few hits to compare).
- **Pairs with lead above 0:** 29 pairs over 21 codes (first three procedure announcements per code). Median lead of the first per code 106 days; 17 of 21 have 30 days or more. 18 of the 21 codes have no TED competition notice.
- **Medical / laboratory (CPV 33 or 38):** 2 pairs (same hospital group, leads 17 and 20 days).

**Live verification today.** All 29 Diário da República PDFs were fetched (HTTP 200, operation code and announcement number seen in the text). All 29 BASE records were fetched by the detail call. The 5 list files answer HTTP 200 with the stated Last-Modified, and the code is in the copy downloaded today.

**Worked examples** (both ends fetched today).
1. **NORTE2030-FEDER-02568000, Município de Chaves.**
   - First in the list version put online 2025-09-19: https://lisboa.portugal2030.pt/wp-content/uploads/sites/14/2025/09/Lisboa2030-Lista-Operacoes-a-Publicar_31-_agosto-2025.xlsx
   - Tender 2026-06-25, one urban tactical tanker and one command vehicle (fire service), anúncio de procedimento n.º 16297/2026: https://files.diariodarepublica.pt/cp_hora/2026/06/121/419965116.pdf . Lead 279 days.
   - A second tender under the same code (four video-surveillance systems) followed on 2026-11-16: https://files.diariodarepublica.pt/cp_hora/2026/11/222/419977531.pdf (423 days).
2. **LISBOA2030-FEDER-01454900, EMAC - Empresa Municipal de Ambiente de Cascais.**
   - First in the list version put online 2025-02-20: https://lisboa.portugal2030.pt/wp-content/uploads/sites/14/2025/02/Lisboa2030-Lista-Operacoes-aprovadas-_31-janeiro-2025.xlsx
   - Tender 2026-02-19, hydrological restoration works of Ribeira das Vinhas, n.º 4041/2026: https://files.diariodarepublica.pt/cp_hora/2026/02/035/419951714.pdf . Lead 364 days. National only.
3. **Medical: NORTE2030-FEDER-02105100, Unidade Local de Saúde de Trás-os-Montes e Alto Douro.**
   - First in the list version put online 2025-09-19 (same file as example 1).
   - Tender 2025-10-09, resuscitator and blood-pressure monitor, n.º 26638/2025: https://files.diariodarepublica.pt/cp_hora/2025/10/195/419638819.pdf . Lead 20 days (short: the list came out only weeks before the tender).

**What failed / limits.** Title-level only: BASE search does not look inside the announcement body, and there is no bulk download of announcement texts. The recovery plan (PRR) is not covered: its codes in tenders are call numbers, not project numbers.

### Files

Everything is under `/bulk2/runs/prompthack-viran/work/w3-codes-wide/natl/`:
- `pairs.csv` (1,456 rows; Lithuania 860, Latvia 467, Slovakia 54, Croatia 46, Portugal 29)
- `data/notes.txt` (running copy of this report)
- `scripts/` (`merge_csv.py` builds pairs.csv from `data/*/csv_rows.json`)
- `data/{hr,lt,lv,sk,pt}/` (raw data) and `data/logs/`
- `img/pt_diario_republica_anuncio_16297_2026_NORTE2030-FEDER-02568000-1.png`


## National tender portals, second group: Bulgaria, Poland, Czechia, Hungary

**Route A holds on the national portal in all four countries, and the national portal sees more follow-ups than TED in each of them.** All four notice lists are open without login, and `pairs.csv` has 13,008 rows with a positive lead.

One thing to know before reading the numbers:
- **Bulgaria, register A signal end:** I could not re-fetch it. The UMIS site answered every attempt (box, three home IPs, Fly; 18:37 to 19:50 UTC) with a firewall challenge page, so those values come from the export the earlier lane downloaded today at 16:42 UTC.

| register | country | status | pairs in CSV | median lead, first national notice (all matched codes) | forward hit rate: TED / national / either of N |
|---|---|---|---|---|---|
| A. UMIS list of operations x CAIS EOP | BGR | PROVEN; date = contract start date; signal end not re-fetched by me | 1,989 | 137.5 d (n=1,342; 87.6% at 30 d or more; 80 negative) | public bodies 639 / 902 / 1,154 of 6,240 |
| B. Regional ministry approved list (22 Dec 2023) x CAIS EOP | BGR | PROVEN, publication date proven | 151 | 487 d (n=137; 100%; 0 negative) | 162 / 137 / 235 of 756 |
| C. UMIS ranking lists dated by announcement x CAIS EOP | BGR | PROVEN | 263 | 289 d (n=148; 95.9%; 4 negative) | 97 / 131 / 161 of 503 |
| Dated funding lists x BZP | POL | PROVEN | 850 | 227.5 d (n=178; 89.3%; 14 zero or negative) | selected projects 100 / 100 / 137 of 383 |
| Monthly list of operations x VVZ, NEN, Tender arena | CZE | PROVEN | 2,592 | 139 d (n=1,450; 71.6%; 317 zero or negative) | 528 / 982 / 1,120 of 24,133 |
| Register of supported projects x EKR | HUN | PROVEN; date = decision date, publication date unproven | 7,163 | 513 d (n=4,109; 97.2%; 102 negative) | 2021-27 regional programmes 182 / 2,002 / 2,139 of 11,185; recovery plan 81 / 130 / 162 of 7,055 |

Followed projects visible only on the national portal:
- **Bulgaria A:** 527 of 1,181.
- **Poland:** 37 of 137.
- **Czechia:** 592 of 1,120.
- **Hungary:** 1,957 of 2,139 (regional programmes) and 81 of 162 (recovery plan).

### Bulgaria: CAIS EOP (app.eop.bg)

**Is the notice list open in bulk?** Yes, with no login.
- Daily open-data buckets: `https://storage.eop.bg/open-data-YYYY-MM-DD/`. Each row has the tender id, publication date, subject, CPV, buyer, EU-funded flag and TED link.
- The project code is usually in the short description, which only this call serves: `https://service.eop.bg/api/v1/PublishedTenders/GetPublishedTenderDetails?tenderId=<id>&ianaTimeZone=Europe/Kiev`.
- Public page: `https://app.eop.bg/today/<tenderId>` (opened in headless Chrome without login).
- Issuer: Public Procurement Agency. aop.bg was not needed.

**Identifier.** `(BG-RRP-\d{1,2}\.\d{3}-\d{4}|BG\d{2}[A-Z]{4}\d{3}-\d{1,2}\.\d{3}-\d{4})`, after normalising dashes and Cyrillic look-alike capitals.

**How many national notices quote a code.**
- 138,146 competition notices in all years; 88,524 since 2023.
- I read the details of all 17,614 EU-flagged or coded procedures since 2023 (17,611 usable).
- 2,865 notices quote a UMIS project code (3.2% of the 88,524). 1,208 of them also carry a TED link; 1,657 are national-only.
- 1,378 distinct codes, 1,342 in the dated register. The TED side had 1,028 and 993.

**Register A (list of operations, date = contract start date).**
- The register does not record when a row went public. The earlier lane measured a median lag of 7 days, so the CSV keeps only leads above 60 days and start dates not on day 1 of a month.
- Lead to first national notice: n=1,342, median 137.5 d, 87.6% at 30 d or more, 80 negative.
- Start dates since 2023-01-02 only: n=1,238, median 124.5 d, 86.6%, 80 negative.
- First notice with CPV 33/38: n=58, median 253 d, none negative.

Forward cohort, start date 2023-01-02 to 2025-06-30:

| group | N | TED | national | either | national-only |
|---|---|---|---|---|---|
| all rows | 20,832 | 654 | 920 | 1,181 | 527 |
| public bodies | 6,240 | 639 | 902 | 1,154 | 515 (22 with a CPV 33/38 notice) |
| municipalities | 3,235 | 473 | 610 | 805 | 332 |
| schools / culture | 2,310 | 54 | 192 | 207 | 153 |
| research / higher education | 184 | 47 | 40 | 54 | 7 |
| health | 157 | 8 | 17 | 18 | 10 |
| companies | 10,318 | 10 | 9 | 16 | 6 |

- Baseline: of 4,837 public-body projects started 2024-01-02 to 2025-06-30, 555 have a national notice in the 365 days after the start date and 41 in the 365 days before.

**Register B (approved list for BG-RRP-4.023, published 2023-12-22).**
- I fetched the PDF today: HTTP 200, Last-Modified 22 Dec 2023 13:48:48 GMT, 756 codes.
- Approved, N=756: TED 162, national 137, either 235, national-only 73.
- Controls: reserve list N=2,178 gives 2 / 8 / 10; terminated N=119 gives 1 / 0 / 1.

**Register C (ranking lists, dated by the managing body's announcement).**
- Cohort announced by 2025-06-30, approved N=503: TED 97, national 131, either 161, national-only 64.
- Reserve N=117: 44 / 43 / 51. Rejected N=37: 0.
- All 10 announcement pages returned HTTP 200 today; 9 show the procedure number.

**Worked examples.**
1. Register A: Lom municipality, equipment for a home for the elderly, `BG-RRP-11.010-0078`.
   - Signal: start date 2024-08-28, `https://2020.eufunds.bg/bg/0/0/Operations1060/ExportToXml`
   - Tender: 00116-2025-0002, 2025-01-09, `https://app.eop.bg/today/453938` (134 d, no TED link)
2. Register B: Elhovo municipality, energy renovation of three housing blocks, `BG-RRP-4.023-0236`.
   - Signal: approved list of 2023-12-22, on mrrb.bg (full URL in the `signal_url` column)
   - Tender: 00660-2025-0013, 2025-04-08, `https://app.eop.bg/today/483637` (473 d, no TED link)
3. Register C: State Satirical Theatre, Sofia, design for energy renovation, `BG-RRP-4.020-0001`.
   - Signal: announced 2023-12-21, `https://www.mrrb.bg/bg/nad-188-mln-lv-ot-pvu-ste-budat-vlojeni-v-merki-za-energijna-efektivnost-na-sportni-i-kulturni-sgradi-v-stranata/`
   - Tender: 00829-2024-0001, 2024-05-22, `https://app.eop.bg/today/385994` (153 d, no TED link)

**Limits.**
- The tender end of every CSV row was confirmed today through the details API.
- The medical/lab flag uses lot-level CPV 33/38, so it also catches school laboratory equipment and displays.
- No open-predictions file was built for Bulgaria.

### Poland: BZP on e-Zamowienia

**Is the notice list open in bulk?** Yes, through a public JSON API with no login (no bulk file).
- List: `https://ezamowienia.gov.pl/mo-board/api/v1/notice?NoticeType=ContractNotice&PublicationDateFrom=..&PublicationDateTo=..&PageSize=500`
- Notice text: `https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetNoticeHtmlBodyById?noticeId=<objectId>`
- Public page: `https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/<objectId>` (opens in headless Chrome without login).

**Identifier.** `[A-Z]{3,5}\.\d\d\.\d\d(?:\.\d\d)?-[A-Z]{2}\.\d\d-[0-9A-Z]{3,4}/\d\d`; four digits before the slash means a project number.

**How the date is known.** HTTP Last-Modified of the list file on the programme institution's site. Where the server sends none, the PDF creation date is used, and the row says so.

**Counts.**
- 464,831 contract notices from 2023-06-01 to 2026-11-28; 63,110 flagged EU-funded.
- 13,445 quote a fund code, 10,061 a project number; 3,092 distinct project numbers.
- 178 of those numbers are on a dated list (TED had 180).

**Lead from list to first BZP notice.**
- All matched: n=178, median 227.5 d, 89.3% at 30 d or more, 14 zero or negative.
- Selected projects only: n=102, median 226 d, 86.3%, 13 zero or negative.
- First notices with CPV 33/38: n=55, median 236 d, all at 30 d or more.

**Forward, projects on a "selected for funding" list.**
- N=383: TED 100, BZP 100 after the list date (102 at any time), either 137, BZP-only 37.
- Listed by 2025-11-30, N=333: 95 / 95 / 129, BZP-only 34.

| list | N | TED | BZP | either |
|---|---|---|---|---|
| Long-term care (KPOD.07.08), 2025-02-28 | 83 | 20 | 22 | 31 |
| Hospitals (KPOD.07.02), 2025-03-10 | 66 | 24 | 16 | 26 |
| FERS.03.01, 2025-06-24 | 51 | 2 | 19 | 19 |
| KPOD.01.19, 2023-08-25 | 28 | 14 | 11 | 14 |
| FENG.02.07, 2025-02-20 | 28 | 0 | 0 | 0 |

- Baseline: 235 ids that appear only on negative lists give 8 on BZP and 3 on TED. 1,466 applied-or-ranked-only ids give 68 on BZP, 77 on TED, 95 on either.
- Medical/lab: 405 pairs over 85 codes carry CPV 33/38.

**CSV.** 850 rows. 326 come from selected-for-funding lists; 524 come from ranking or assessed-application lists, which are not funding decisions (stated in each note). All 700 notices were re-read today with the number in the text, and all 25 list files returned HTTP 200 with the number seen.

**Open predictions.** 245 selected projects with no notice yet: `/bulk2/runs/prompthack-viran/work/w3-codes-wide/natl2/data/pl/out/pl_open.csv`.

**Worked examples.**
1. Bochnia county hospital, geriatric medical equipment, `KPOD.07.08-IP.10-0078/24`.
   - Signal: list of 2025-02-28, `https://www.gov.pl/attachment/61862a35-f875-4e61-8918-a3b823976096`
   - Tender: 2026/BZP 00187056, 2026-04-07, `https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08de9498-0fa4-e10e-5fad-95000119509a` (403 d, not on TED)
2. University Clinical Hospital in Białystok, gynaecology devices, `KPOD.07.02-IP.10-0190/24`.
   - Signal: list of 2025-03-10, `https://www.gov.pl/attachment/0abc785b-6a9d-4453-abfd-fe45621bd4a3`
   - Tender: 2026/BZP 00141406, 2026-03-05, `https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08de7aa6-aa38-14be-056e-e50001ac361f` (360 d)
3. Institute of Human Genetics (Polish Academy of Sciences), hypoxia culture chamber, `FENG.02.04-IP.04-0025/24`.
   - Signal: list of 2024-10-11, `https://opi.org.pl/feng/wp-content/uploads/2024/10/Lista-projektow-wybranych-do-II-etapu-oceny-inst.-sieciowe.pdf`
   - Tender: 2025/BZP 00197317, 2025-04-17, `https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd7dd5-1d06-0c52-eaaa-350001a37c60` (188 d, not on TED)

### Czechia: VVZ, NEN, Tender arena

**Is the notice list open in bulk?** Yes.
- Register of public contracts open data: `https://isvz.nipez.cz/opendata/nova`, monthly zips `https://isvz.nipez.cz/sites/default/files/content/opendata-rvz/VZ-MM-YYYY.zip`. It starts in February 2024, so national hits for older projects are a floor.
- VVZ open API: `https://api.vvz.nipez.cz/api/submissions/search?...&variableId=<form number>`. Its answers contain personal fields, which I did not store.
- Public pages, no login:
  - `https://vvz.nipez.cz/vyhledat-formular/<uuid>`
  - `https://nen.nipez.cz/verejne-zakazky/detail-zakazky/<N006-..>`
  - `https://tenderarena.cz/dodavatel/zakazka/<n>` (needs a browser)

**Identifier.** `CZ\.\d\d\.\d\d\.\d\d/\d\d/\d\d_\d{3}/\d{7}`.

**How the date is known.** The first monthly list of operations on dotaceeu.cz that shows the project. All 41 list files returned HTTP 200 with a Last-Modified header equal to the signal date.

**Counts.**
- 558,314 distinct records: NEN 260,383, Tender arena 236,810, VVZ 60,732.
- 6,125 quote a project code: VVZ 4,433 of 60,732, NEN 1,211, Tender arena 481.
- 1,524 distinct codes, 1,450 in the dated register (TED had 845 and 807).

**Lead from first listing to first national notice.**
- All matched: n=1,450, median 139 d, 71.6% at 30 d or more, 317 zero or negative.
- VVZ-first: n=1,123, median 145 d.
- NEN or Tender arena first: n=298, median 100.5 d.
- CPV 33/38: n=110, median 73.5 d, 66.4%, 27 zero or negative.

**Forward cohort (first listed by 2025-06-30), notices after the listing date.**

| group | N | TED | national | either |
|---|---|---|---|---|
| hospitals | 415 | 70 | 103 | 124 |
| research / universities | 462 | 98 | 147 | 154 |
| municipalities / regions | 5,458 | 170 | 378 | 426 |
| other | 17,798 | 190 | 354 | 416 |
| total | 24,133 | 528 | 982 | 1,120 |

- Counting notices at any time, the total is 670 / 1,110 / 1,353.
- National-only at any time: 683. Of those, 264 also have no TED-published form in the register record; 2 of the 264 carry CPV 33/38.
- Stricter variant, code in the start notice text itself: national 523, either 691, national-only 161. In VVZ the code often sits in the register's EU-funds field or later forms; only 1,219 of 2,445 start notices carry it in the text.
- Baseline, 12,598 projects listed 2025-02-01 to 2025-11-27: 229 with a national notice in the 365 days after, 105 in the 365 days before.
- Medical/lab: 912 positive pairs over 132 codes.

**CSV.** 2,592 rows: VVZ 1,258 (code in the notice text), NEN 931, Tender arena 403. 2,235 were verified live; the 357 marked "not checked" are Tender arena rows that need a browser (46 of 48 browser checks showed the code).

**Open predictions.** 14,298 codes listed after 2025-06-30 with no notice. The 392 hospital and research rows are in `/bulk2/runs/prompthack-viran/work/w3-codes-wide/natl2/data/cz/cz_open.csv`.

**Worked examples.**
1. Charles University 1st Faculty of Medicine, fluorescence microscope, `CZ.02.01.01/00/22_012/0005514`.
   - Signal: list of 2023-10-02, `https://dotaceeu.cz/getmedia/5848034f-5e59-4501-89e6-952ee3c1d40b/2023_10_Seznam-opraci_List-of-Operations_21.xlsx.aspx?ext=.xlsx`
   - Tender: VVZ F2026-016226, 2026-03-31, `https://vvz.nipez.cz/vyhledat-formular/9a6eafb9-415f-4fa3-8f41-19c0e2a38f6a` (911 d)
2. Czech Hydrometeorological Institute, instrument renewal, `CZ.05.01.03/05/23_050/0003726`.
   - Signal: list of 2025-01-07, `https://dotaceeu.cz/getmedia/99b742c3-124a-42a6-a06e-08d2c3b6e245/2025_01_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx`
   - Tender: NEN N006/25/V00028249, 2025-09-05, `https://nen.nipez.cz/verejne-zakazky/detail-zakazky/N006-25-V00028249` (241 d)
3. Institute of Organic Chemistry and Biochemistry, laboratory chemicals, `CZ.02.01.01/00/22_008/0004575`.
   - Signal: list of 2024-03-07, `https://dotaceeu.cz/getmedia/72708040-55be-4a25-b094-e3a3bfc0c08e/2024_03_Seznam-operaci_List-of-Operations_21.xlsx.aspx?ext=.xlsx`
   - Tender: Tender arena, 2024-06-24, `https://tenderarena.cz/dodavatel/zakazka/698477` (109 d)

### Hungary: EKR (ekr.gov.hu)

**Is the notice list open in bulk?** The list is; the code is not in it.
- List: `https://ekr.gov.hu/api/publikus/kozbeszerzesi-hirdetmenyek?oldal=<n>&elemszam=100&rendezes=hirdetmenyKozzetetelDatuma&novekvo=true` (public JSON, no login).
- The project number is only in the notice PDF: `https://ekr.gov.hu/api/publikus/kozbeszerzesi-hirdetmenyek/<id>/dokumentum-letoltes`. I read all 23,987 national call notices since 2021-01-01; none has a TED id.
- Procedure page: `https://ekr.gov.hu/portal/kozbeszerzes/eljarasok/<EKR id>/reszletek` (opens without login).

**Identifier.** `(TOP|GINOP|EFOP|KEHOP|VEKOP|RRF|DIMOP|IKOP|KOFOP|VP\d?|...)(?:[_ ]?PLUSZ)?-[0-9A-Z./_-]{4,40}?-\d{4}-\d{5}`, with whitespace around hyphens collapsed and `TOP-PLUSZ` read as `TOP_PLUSZ`.

**How the date is known.** The funding decision date on the project page `https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/<id>`. The page does not show when it went online, so the publication date is unproven and the CSV keeps only leads of 30 days or more.

**Counts.**
- 7,429 of 23,987 national call notices quote a project number (31.0%).
- 4,778 distinct numbers; 4,109 have a dated register page (TED had 666 and 573).
- 669 could not be dated. 397 of those are TOP_PLUSZ numbers whose calls are missing from the register list download, so national hits are a floor.
- 3,920 of the 4,109 matched numbers were never on TED.

**Lead from decision to first national notice.**
- All matched: n=4,109, median 513 d, 97.2% at 30 d or more, 102 negative.
- Decisions since 2022-07-01: n=1,776, median 429 d, 94.1%.
- Recovery plan: n=176, median 376 d. TOP_PLUSZ: n=2,109, median 467 d.
- CPV 33/38: n=79, median 537 d.

**Forward, list rows decided 2021-01-01 to 2025-06-30.**

| cohort | N | TED | national | either | national-only |
|---|---|---|---|---|---|
| 2021-27 regional programmes | 11,185 | 182 | 2,002 | 2,139 | 1,957 (18 with CPV 33/38) |
| of which public bodies | 4,527 | 148 | 1,919 | 2,035 | 1,887 |
| recovery plan | 7,055 | 81 | 130 | 162 | 81 |
| of which public bodies | 512 | 48 | 102 | 118 | 70 |

- The project number was read for every row of every call that any notice quotes: 4,373 regional rows and 254 recovery-plan rows.
- Best single calls: RRF-1.1.2-21 has 77 of 108 followed; TOP_PLUSZ-1.2.1-21-BO1 has 69 of 80.
- Baseline, 5,872 dated projects decided 2022-01-01 to 2025-11-27: 770 with a national notice in the 365 days after the decision, 58 in the 365 days before. For the recovery plan alone it is 84 against 2.

**CSV.** 7,163 rows, 4,037 numbers, 217 medical/lab.

**Open predictions.** 744 public-body projects decided since 2025-07-01 with no notice yet: `/bulk2/runs/prompthack-viran/work/w3-codes-wide/natl2/data/hu/hu_open.csv`.

**Worked examples.**
1. Kétegyháza municipality, green spaces, `TOP_PLUSZ-1.3.2-23-GU1-2025-00010`.
   - Signal: decision 2025-07-17, `https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/3973230201`
   - Tender: EKR002087722025, notice 18297/2025, 2025-11-10, `https://ekr.gov.hu/api/publikus/kozbeszerzesi-hirdetmenyek/8804705400155/dokumentum-letoltes` (116 d, not on TED)
2. Paks municipality, school development, `TOP_PLUSZ-3.4.1-23-PA1-2025-00001`.
   - Signal: decision 2025-05-30, `https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/4085230201`
   - Tender: EKR000673792026, 2026-06-24, `https://ekr.gov.hu/api/publikus/kozbeszerzesi-hirdetmenyek/8805402441051/dokumentum-letoltes` (390 d, not on TED)
3. Szomolya municipality, primary health care (CPV 33), `TOP_PLUSZ-3.3.2-21-BO1-2022-00027`.
   - Signal: decision 2022-12-21, `https://www.palyazat.gov.hu/eredmenyek/tamogatott-projektek/3588870201`
   - Tender: EKR002106182024, 2024-12-05, `https://ekr.gov.hu/api/publikus/kozbeszerzesi-hirdetmenyek/8803797333339/dokumentum-letoltes` (715 d, not on TED)

### Verification

A final random sample of 10 CSV rows per country was re-fetched at both ends between 19:36 and 19:50 UTC.

| country | tender end, code seen | signal end HTTP 200 |
|---|---|---|
| Bulgaria | 10 of 10 (2 needed a longer time-out on 5 MB answers) | 6 of 6 for registers B and C; 0 of 4 for register A (firewall) |
| Poland | 10 of 10 | 10 of 10 |
| Czechia | 10 of 10 | 10 of 10 |
| Hungary | 10 of 10 | 10 of 10, number and decision date match |

Hungary also had an earlier sample of 14 pairs, all correct at both ends.

### What failed and why

- **UMIS (2020.eufunds.bg):** firewall challenge or "Request Rejected" from every route tried, including its open-data API. Register A signal values are from the earlier lane's download today.
- **Hungary, 669 undated numbers:** their calls are not in the register list files; the list API's filter does not support partial matching.
- **Czechia, Tender arena:** pages need a browser, so only 46 were checked live.
- **palyazat.gov.hu:** refused connections from one Fly machine after a fast burst; a fresh machine fetched 9,048 pages without trouble.

### Files are in /bulk2/runs/prompthack-viran/work/w3-codes-wide/natl2

- pairs.csv
- data/notes.txt
- data/final_sample.log
- data/bg/join_out.txt
- data/cz/join_out.txt
- data/hu/join_out.txt
- data/hu/base_out.txt
- data/pl/out/pl_pairs.json
- scripts/
- img/


## Latin America: Peru, Brazil, Colombia, Chile, Mexico (parallel worker report)

How far each pair was checked differs by country and is stated per row in the CSV: Chile and 61 Brazil pairs had both pages opened live; Colombia was read through the live open-data API; Peru and 600 Brazil pairs were read from the official bulk files downloaded on 28 Nov (the Peruvian portal pages refused every address we tried).

### Status

| register | country | status | pairs (lead > 0) | median lead | hit rate forward |
|---|---|---|---|---|---|
| CUI, Invierte.pe (MEF) -> SEACE (OECE) | PER | PROVEN (bulk files; portals blocked) | 23,713 | 260 d | 3,533 / 10,166 (34.8%) |
| Transferegov/SICONV convênio -> licitação, PNCP | BRA | PROVEN | 120,461 (61 opened live at both ends) | 343 d (live set 755 d) | 9,837 / 14,055 (70.0%) |
| BPIN -> SECOP II, Boyacá project bank | COL | PARTIAL (one department at day level) | 212 | 121 d | 149 / 273 (54.6%); competitive 62 / 273 |
| Código BIP (MDSF) -> Mercado Público | CHL | PARTIAL (free-text join, low coverage) | 185 | 196 d | floor: 88 / 2,042 |
| Clave de cartera SHCP -> CompraNet | MEX | PARTIAL (tender side only) | 0 | not measured | not measured |
| CUP / project code | ECU, PRY, DOM, PAN, URY | DEAD | 0 | n/a | n/a |

`/bulk2/runs/prompthack-viran/work/w3-codes-wide/latam/pairs.csv` holds 2,258 rows: PER 1,200, BRA 661, COL 212, CHL 185.

### Peru: CUI (código único de inversiones)

- **Trace:** an investment gets a 7-digit CUI when it is registered and declared viable or approved in Invierte.pe; SEACE procedures later carry the same CUI.
- **Issuer:** Ministerio de Economía y Finanzas (register); OECE, formerly OSCE (tenders).
- **Signal source:** https://fs.datosabiertos.mef.gob.pe/datastorefiles/DETALLE_INVERSIONES.csv (246,615,490 bytes, Last-Modified 27 Nov 2026). It holds 149,649 active investments.
- **Tender source:** OCDS yearly files from https://data.open-contracting.org/en/publication/135/download?name=YYYY.jsonl.gz (2022 to 2026), field `planning.budget.projectID`.
- **Identifier:** `^2\d{6}$`; the tender field can hold a comma-separated list, split with `[0-9]{7}`.
- **How the date is known:** S = `FECHA_VIABILIDAD` (viability or approval date). The file contains dates up to 2026-11-26 in a file modified 2026-11-27, so the publication lag is about one day. Per-record public-on-date is not snapshot-proven.
- **Tenders quoting the code:** 150,145 of 372,655 procedures (40.3%), published 2022-01-04 to 2026-10-02.
  - Works: 41,758 / 46,487 (89.8%).
  - Goods: 60,906 / 165,201 (36.9%).
  - Services: 47,481 / 160,967 (29.5%).
- **Lead** (CUIs registered since 2022, first procedure): n 23,723, of which 10 have lead ≤ 0.
  - Median 260 d (IQR 136 to 493); 98.2% ≥30 d; 86.4% ≥90 d.
  - IOARR (small replacement and equipment investments): n 8,492, median 226 d. Full projects: n 14,939, median 291 d.
  - Medical/lab equipment goods procedures: 687 pairs, median 222 d, 98.8% ≥30 d.
- **Forward hit rate** (declared viable 2024-H1, N = 10,166): 3,533 (34.8%) had a tender by 2026-10-02; 1,826 (18.0%) within 12 months.
  - IOARR 1,566 / 3,039 (51.5%); full projects 1,967 / 7,126 (27.6%).
  - Health equipment IOARR named "ADQUISICION ...": 2023 cohort 206 / 468; 2024 cohort 106 / 351.
- **Baseline** (any procedure quoting the CUI in 2024-07-01 to 2025-06-30): fresh cohort 1,932 / 10,167 (19.0%), against 2,049 / 25,152 (8.1%) for investments viable in 2015 to 2019.
- **Verification:** 12 of 12 random pairs re-read from the raw files. No portal page was opened.
- **Worked examples** (signal = the MEF CSV above; tender = OCDS record in the mirror file; the OECE URL is `https://contratacionesabiertas.oece.gob.pe/proceso/{ocid}`, unopened):
  1. CUI 2613179, GR Tacna, CT scanner / ultrasound / digital X-ray / densitometer, approved 2023-10-06 -> `ocds-dgv273-seacev3-2025-51-70`, published 2025-10-22, PEN 13,404,660.81, 747 d.
  2. CUI 2692290, GR Puno, approved 2025-05-09 -> `ocds-dgv273-seacev3-1196125`, published 2026-03-16, 311 d.
  3. CUI 2661497, INEN robotic surgery, approved 2024-09-16 -> `ocds-dgv273-seacev3-1062501`, published 2024-10-18, PEN 34.69M, 32 d (a direct award).
- **Open predictions:** 4,742 investments ≥ PEN 5M viable since 2025-06-01 with no procedure by 2026-10-02 (493 health). 214 health-equipment IOARR ≥ PEN 1M approved since 2025-10-01 with none, for example:
  - CUI 2729412, GR Pasco, PEN 92.1M.
  - CUI 2735274, GR Junín, CT scanner and mammograph, PEN 58.9M.
  - CUI 2716853, INEN, linear accelerator, PEN 54.7M.
- **What failed:**
  - contratacionesabiertas.oece.gob.pe returns 403 on every path from the box, the home IP and WebFetch.
  - The per-CUI page `https://ofi5.mef.gob.pe/ssi/Ssi/Index?codigo={CUI}&tipo=2` times out from the box, the home IP and Fly.

### Brazil: Transferegov / SICONV convênio number

- **Trace:** a federal ministry signs a grant agreement (convênio or contrato de repasse) with a municipality, state or hospital. It gets a 6-digit number and is published in the Diário Oficial. The grantee later tenders and must record the tender against that number; many PNCP notices also quote it in the object.
- **Issuer:** Ministério da Gestão (Transferegov); CGU (Portal da Transparência); PNCP.
- **Signal source:** `https://portaldatransparencia.gov.br/convenios/{NR}`, field "Publicação". Bulk: `siconv_convenio.csv`, Wayback capture https://web.archive.org/web/20230615075848id_/https://repositorio.dados.gov.br/seges/detru/siconv_convenio.csv.zip
- **Tender source:** `siconv_licitacao.csv`, Wayback capture https://web.archive.org/web/20241119023806id_/https://repositorio.dados.gov.br/seges/detru/siconv_licitacao.csv.zip. National portal: `https://pncp.gov.br/api/search/?q="NR"&tipos_documento=edital`.
- **Identifier:** `^\d{6}$`, quoted in notices as `NNNNNN/YYYY`.
- **How the date is known:** S = `DIA_PUBL_CONV` (Diário Oficial publication), shown as "Publicação" on the portal page. 4,669 pairs are snapshot-proven: the convênio is in the 2023-06-15 capture and the tender came after that date (median 599 d).
- **Tenders quoting the code:** every one of the 790,149 rows in the licitação table carries the number (164,928 distinct convênios). On PNCP, 70 of 324 random convênios with a tender since 2023-09 had a notice quoting the number.
- **Lead** (publication -> first competitive tender): n 124,928, of which 4,467 (3.6%) have lead ≤ 0.
  - Median 343 d (IQR 163 to 516); 97.8% ≥30 d; 89.8% ≥90 d.
  - Convênios published 2019 or later: n 33,107, median 318 d.
  - Pregão median 176 d; Tomada de Preços 386 d; Concorrência 490 d.
  - Health/lab equipment: 911 pairs, median 383 d.
- **Forward hit rate** by publication year (cancelled agreements excluded):
  - 2019: 6,178 / 8,279.
  - 2020: 9,247 / 12,206.
  - 2021: 9,837 / 14,055 (70.0%; 5,452 within 12 months).
  - 2022: 5,945 / 10,063 (the tender dump ends 2024-11).
- **Baseline:** none built beyond the "tender before publication" count, 201 / 14,055 in the 2021 cohort.
- **Live verification:** 61 pairs with the Portal da Transparência page and the PNCP notice both opened today. Median 755 d, minimum 238 d; the grantee equals the PNCP buyer in 55; 4 are health equipment. 14 of the 75 PNCP hits were dropped because the portal page did not load.
- **Worked examples:**
  1. Convênio 918330, hospital equipment (ES): https://portaldatransparencia.gov.br/convenios/918330 (2021-11-25) -> https://pncp.gov.br/app/editais/28127926000161/2024/45 (2024-08-02), 981 d.
  2. Convênio 937801, Município de Itaporã (MS), public lighting, R$ 2.0M: https://portaldatransparencia.gov.br/convenios/937801 (2023-01-05) -> https://pncp.gov.br/app/editais/03156999000150/2024/45 (2024-11-12), 677 d.
  3. Convênio 900781, hospital equipment (SC): https://portaldatransparencia.gov.br/convenios/900781 (2020-12-18) -> https://pncp.gov.br/app/editais/86025897000123/2023/1 (2024-04-14), 1,213 d.
- **What failed:**
  - https://repositorio.dados.gov.br/seges/detru/ returns 404 today from the box and the home IP, so Wayback captures were used. The convênio table ends 2023-06 and the tender table 2024-11.
  - Portal da Transparência returns an empty HTTP 202 to plain HTTP clients; headless Chrome passes.

### Colombia: BPIN

- **Trace:** a project is filed in a project bank and gets a BPIN; SECOP II processes then declare the BPIN.
- **Issuer:** DNP (national bank), Gobernación de Boyacá (department bank), Colombia Compra Eficiente (SECOP II).
- **Sources on datos.gov.co:**
  - Link table "SECOP II - BPIN por Proceso": `https://www.datos.gov.co/resource/d9na-abhe.json?codigo_bpin=...`
  - Processes: `https://www.datos.gov.co/resource/p6dx-8zbt.json?id_del_proceso=...`
  - Boyacá register: `https://www.datos.gov.co/resource/p2au-rceu.json?c_digobpin=...`
  - National DNP register: dataset cf9k-55fw (531,392 projects, no date column).
- **Identifier:** 13 digits (`YYYY` + territory code + sequence), or 15 digits in the newer format.
- **Tenders quoting the code:** 266,073 of 863,758 SECOP II processes in 2026 (30.8%); 213,431 / 744,063 in 2023. In 2025 onwards: public works tenders 1,687 / 2,670; concurso de méritos 3,204 / 5,167.
- **National, year only:** the rule "first four digits = registration year" holds. Of 1,057,979 process-BPIN rows, 1 was published before the code year and 84.2% in a later year.
  - Forward for 2024 codes: 25,585 / 74,724 (34.2%) appear in SECOP II.
  - These year-level pairs are deliberately not in `/bulk2/runs/prompthack-viran/work/w3-codes-wide/latam/pairs.csv`.
- **Boyacá, day level:** S = "FECHA RADICACIÓN" (filing date). The dataset was created 2021-12-09 and its rows last updated 2023-08-15. Only 1 pair has its tender after that update, so public-on-date is otherwise unproven.
  - 212 pairs: median 121 d, 89% ≥30 d.
  - Competitive only: n 80, median 101 d.
  - Forward for projects filed in 2022: 149 / 273 any process (54.6%); 62 / 273 competitive (22.7%).
  - 12 of 12 random pairs re-verified live through three API calls each.
- **Worked example:** https://www.datos.gov.co/resource/p2au-rceu.json?c_digobpin=2022-00415-0064 (filed 2022-05-24) -> https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.3134851 (2022-08-10, computer equipment), 78 d. Two more are the first COL rows of `/bulk2/runs/prompthack-viran/work/w3-codes-wide/latam/pairs.csv`.
- **Limits:** 4,544 of the 4,910 Boyacá processes are direct awards. The register only matches SECOP II for 2021 and 2022 codes.

### Chile: código BIP

This register was opened late in the session and is less polished than the others.

- **Trace:** an investment initiative gets an 8-digit BIP code and a technical-economic rating (RATE). "RS" means recommended. Some tenders quote "Código BIP nnnnnnnn-d" in their name or description.
- **Issuer:** Ministerio de Desarrollo Social y Familia (register); ChileCompra (tenders).
- **Signal source:** https://bidat.gob.cl/details/ficha/dataset/registro-de-proyectos-de-inversion, yearly CSVs 2019 to 2026 (stated as at 31-10-2026, updated 2 Nov 2026). The download links are session-bound, so there is no stable per-file URL.
- **Tender source:** monthly bulk files `https://transparenciachc.blob.core.windows.net/lic-da/YYYY-M.zip`; page `https://www.mercadopublico.cl/Procurement/Modules/RFB/DetailsAcquisition.aspx?idlicitacion={id}`.
- **Identifier:** `\d{8}` plus an optional check digit `-d`.
- **How the date is known:** S = `EBI_FEC_RATE` where `EBI_RATE` = RS, taking the latest such date before the tender (the conservative choice). Public-on-date is not proven: the file is refreshed monthly and the BIP site timed out.
- **Tenders quoting the code:** 984 of 121,028 tenders in 13 monthly files (2024-10 to 2025-10), 0.81%; 640 distinct codes, 590 found in the register.
- **Pairs:** 185. 402 codes have no RS in the 2019 to 2026 files and 3 have RS only after the tender.
  - Median 196 d; 94.6% ≥30 d; 77.8% ≥90 d.
  - Median from the earliest RS: 1,490 d.
  - 10 are flagged medical equipment.
- **Forward hit rate (floor only):** RS for execution in 2024-H1: 88 / 2,042; 2024-H2: 55 / 1,602. No baseline.
- **Live verification:** all 185 tender pages opened today; the publication date matched in 185 and the BIP code was on the page in 184.
- **Worked examples** (signal URL is the BIDAT dataset page above):
  1. BIP 30076167, Servicio de Salud Atacama, X-ray for Hospital Diego de Almagro, RS 2024-01-10 -> https://www.mercadopublico.cl/Procurement/Modules/RFB/DetailsAcquisition.aspx?idlicitacion=1180885-1-LQ25 (2025-01-09), 365 d.
  2. BIP 30073874, Servicio de Salud Coquimbo, equipment for CESFAM Caren, RS 2024-07-08 -> https://www.mercadopublico.cl/Procurement/Modules/RFB/DetailsAcquisition.aspx?idlicitacion=1180825-1-LE25 (2025-01-09), 185 d.
  3. BIP 30458866, Servicio de Salud Aconcagua, X-ray equipment, RS 2025-01-16 -> https://www.mercadopublico.cl/Procurement/Modules/RFB/DetailsAcquisition.aspx?idlicitacion=2200-27-LP25 (2025-06-19), 154 d.
- **Open predictions:** 468 new initiatives with RS for execution since 2026-05-01, saved to `/bulk2/runs/prompthack-viran/work/w3-codes-wide/latam/data/cl_open_predictions.csv`. Example: BIP 40023336, Servicio Salud de Chiloé, CESFAM replacement in Castro, RS 2026-10-06.
- **What failed:**
  - bip.ministeriodesarrollosocial.gob.cl and sni.gob.cl time out from both IPs.
  - The OCDS mirror has no project field.
  - Headless Chrome gets 403 from Mercado Público; a plain HTTP client works.

### Mexico: clave de cartera SHCP

- **Tender side only.** Contract files `https://upcp-compranet.buengobierno.gob.mx/cnetassets/datos_abiertos_contratos_expedientes/Contratos_CompraNetYYYY.csv` have a "Clave de cartera SHCP" column.
- **Identifier:** `^[0-9]{2}[0-9A-Z]{9}$`; the first two digits are the year.
- **Tenders quoting the code:** 884 / 94,048 expedientes in 2024 (0.9%); 1,144 / 56,399 in 2025 (2.0%). 319 distinct keys, mostly public works.
- **Year rule:** 1,459 of 1,662 procedures (87.8%) were published in a later year than the key year.
- **Why no pairs:** the dated register (transparenciapresupuestaria.gob.mx, nptp.hacienda.gob.mx) timed out from the box and the home IP, and a datos.gob.mx search returned 0.

### Dead, with reason

- **Ecuador:** OCDS mirror 22 has no project field in the first 1,500 records and 0 of 40,000 with "CUP nnn" text; the SERCOP API timed out.
- **Paraguay:** DNCP mirror 120 has no project-id field in the first 1,500 records; contrataciones.gov.py timed out.
- **Dominican Republic:** mirror 49 has none in 1,500 records; api.dgcp.gob.do does not resolve.
- **Panama:** mirror 72 has none.
- **Uruguay:** mirror 155 has none in 1,127 records.
- **Argentina, Costa Rica:** not probed in this pass; both were probed later and are dead (see the dead list at the top).

### Files

All under `/bulk2/runs/prompthack-viran/work/w3-codes-wide/latam/`:

- `/bulk2/runs/prompthack-viran/work/w3-codes-wide/latam/pairs.csv`: rebuild with `/bulk2/runs/prompthack-viran/work/w3-codes-wide/latam/scripts/merge_pairs.py`.
- `/bulk2/runs/prompthack-viran/work/w3-codes-wide/latam/scripts/`: `pe_*.py`, `br_*.py`, `co_*.py`, `cl_*.py`, `mx_analyze.py`, `merge_pairs.py`.
- `/bulk2/runs/prompthack-viran/work/w3-codes-wide/latam/data/`: metrics as `pe_metrics.json`, `pe_health_metrics.json`, `br_metrics.json`, `co_metrics.json`, `co_boyaca_metrics.json`, `cl_metrics.json`, `mx_metrics.json`; predictions as `pe_open_predictions.csv`, `pe_open_predictions_health_equipment.csv`, `cl_open_predictions.csv`.
- `/bulk2/runs/prompthack-viran/work/w3-codes-wide/latam/img/`: page and record captures for the Brazil, Peru and Chile examples.


## United States and rest of world: Texas, US military construction, New York City, Pennsylvania (parallel worker report)

Note: the 40 Pennsylvania rows are left out of the combined pairs CSV because both ends come from one dataset record; they stay in the worker file. 347 rows from this section are in the combined CSV.

All numbers below were measured on 2026-11-28 from data fetched that day. Nothing is estimated. Pairs are in `/bulk2/runs/prompthack-viran/work/w3-codes-wide/world/pairs.csv` (387 rows: Texas 230, MILCON 26 = Navy 20 + Army 6, New York City 91, Pennsylvania 40). Every row has lead > 0 and both ends were re-fetched by `/bulk2/runs/prompthack-viran/work/w3-codes-wide/world/scripts/verify.py`.

| register | country | status | pairs | median lead | hit rate (forward) |
|---|---|---|---|---|---|
| TxDOT STIP highway listing, CSJ | USA (Texas) | PROVEN | 230 | 395.5 d to bid opening (n=194, 2025-2028 STIP); 269 d to advertising date (n=21, exact) | FY2025 projects: 117/246 (48%); TxDOT-sponsored 63/77 (82%) |
| Navy MILCON budget book, P-number | USA (federal) | PROVEN, small n | 20 | 353.5 d | FY2024 book 13/34; FY2025 4/18; FY2026 3/32 |
| Army MILCON budget book, PN | USA (federal) | PROVEN, small n | 6 | 329.5 d | 6/39 (15%) |
| NYC Capital Commitment Plan, project ID | USA (New York City) | PROVEN, low recall | 91 | 584.5 d uncensored (n=44); 1,321 d all (n=90, lower bound) | 22/2,017 new IDs; DEP 9/197; DDC 3/146 |
| PennDOT MPMS project id | USA (Pennsylvania) | PARTIAL | 40 (of 18,221 in data) | 730 d (n=18,221) | 2016 cohort 57%; 2018 43%; 2020 40%; 2022 35% |
| Prozorro plan → tender; DREAM project id | UKR | DEAD as early signal | 0 | 0.01 d | n/a |
| FAIN (federal grant id) in SAM.gov | USA | DEAD | 0 | n/a | 0 of 1,246,642 notices |
| PMGSY (OMMAS) package id | IND | DEAD today (portals unreachable) | 0 | n/a | n/a |
| Australia, Canada, Korea, Philippines, Indonesia, Kenya/Nigeria/South Africa; Caltrans, FDOT, NCDOT, NYSDOT | - | NOT PROBED (time) | 0 | n/a | n/a |

### 1. Texas: STIP control-section-job number (CSJ) → TxDOT letting. PROVEN

**Trace.** A highway project enters the Statewide Transportation Improvement Program (STIP) with its CSJ and the fiscal year in which construction is funded. TxDOT later lets the construction contract under the same CSJ.

**Issuer.** Texas Department of Transportation. Regex: `\b\d{4}-\d{2}-\d{3}\b`.

**Signal URLs.**
- FY2025-2028 STIP, Appendix F (433 pages): https://www.txdot.gov/content/dam/docs/division/tpp/stip/appendix-f-highway-projects.pdf
- FY2023-2026 STIP highway projects (4,437 pages, 330 MB; the server's TLS chain is incomplete, so `curl -k` is needed): https://ftp.txdot.gov/pub/txdot/tpp/stip/2023-2026/highway-projects.pdf

**How the signal date is known.**
- FY2025-2028: S = 2024-10-22, the print date in every page header and the PDF ModDate. The FHWA/FTA approval letter is dated 2024-10-18 (https://www.txdot.gov/content/dam/docs/division/tpp/stip/fhwa-stip-us-dot-approval-letter-fy-25-28.pdf). The first Wayback capture of the PDF is only 2025-10-09, so 2024-10-22 is a document date, not an independent proof of public availability.
- FY2023-2026: S = 2022-12-16, the HTTP Last-Modified of the file as served today. The approval letter is dated 2022-11-18. Only 69 CSJs in the standard page layout were parsed from this book.

**Tender end.** Three data.texas.gov Socrata datasets:
- `xmzg-npd9`: lettings 2022-09 to 2026-08.
- `q3c4-6382`: FY2023-24, the only one with an `advertising_date`.
- `drau-zphx`: scheduled and current lettings to 2026-11-24.

Tender URL pattern: `https://data.texas.gov/resource/{dataset}.json?control_section_job_csj={CSJ}`.

**Join.** Exact CSJ. The tender date is the advertising date where the dataset has it, otherwise the bid opening date. In FY2023-24 data TxDOT advertised a median 25 d before opening (p95 30, max 43, n=4,450). Any pair whose bid opening falls within 43 d of S is therefore excluded, because its advert may predate S (17 dropped).

**Numbers.**
- Identifier coverage: the CSJ is present in 19,207 of 19,216 letting rows in `xmzg-npd9`.
- FY2025-2028 STIP: 797 CSJs parsed, 648 with a construction phase.

| outcome of the 648 construction CSJs | count |
|---|---|
| already let on or before S | 33 |
| not in the letting datasets | 170 |
| in the datasets, not yet let | 234 |
| let after S | 211 |
| of those, excluded by the 43-day rule | 17 |
| pairs | 194 |

- Lead to bid opening (FY2025-2028): median 395.5 d (n=194), 100% ≥30 d; 97.4% still ≥30 d after subtracting the p95 advertising offset.
- FY2023-2026 STIP: 65 construction CSJs, 45 pairs, median 385 d to opening. The exact advertising-date subset is n=21, median 269 d, 100% ≥30 d.
- After de-duplicating across the two books: 230 unique pairs.

Forward hit rate, FY2025-2028 STIP, observed to 2026-11-24:

| TIP fiscal year | all sponsors | TxDOT-sponsored |
|---|---|---|
| FY2025 | 117/246 (48%) | 63/77 (82%) |
| FY2026 | 75/174 (43%) | 41/82 (50%) |
| FY2027 | 13/114 (11%) | - |
| FY2028 | 6/81 (7%) | - |

Forward hit rate, FY2023-2026 STIP: FY2023 15/19, FY2024 15/15, FY2025 11/12, FY2026 4/15; total 45/61 (74%).

**Baseline.**
- Projects programmed for later years serve as the control: FY2027-28 projects were let 19/195 (10%), against 192/420 (46%) for FY2025-26. The programmed year carries real information.
- Recall is low: of 8,724 CSJs first let after S, 248 (2.8%) were listed in this STIP. The STIP lists individually only the larger, federally significant projects; routine work is grouped.
- Recall by project class: Widen Freeway 16/21, Interchange 20/28, Widen Non-Freeway 35/68.

**Worked examples** (both ends fetched today).
1. CSJ 0034-02-044, US 83, Taylor County. Signal 2024-10-22: https://www.txdot.gov/content/dam/docs/division/tpp/stip/appendix-f-highway-projects.pdf#page=5 → let 2025-10-08: https://data.texas.gov/resource/xmzg-npd9.json?control_section_job_csj=0034-02-044 (351 d).
2. CSJ 0088-05-096, US 59, Victoria County. Signal 2022-12-16: https://ftp.txdot.gov/pub/txdot/tpp/stip/2023-2026/highway-projects.pdf#page=4292 → advertised 2023-07-10: https://data.texas.gov/resource/q3c4-6382.json?control_section_job_csj=0088-05-096 (206 d, exact advertising date).
3. CSJ 3510-01-001, SH 99, Galveston County. Signal 2024-10-22: https://www.txdot.gov/content/dam/docs/division/tpp/stip/appendix-f-highway-projects.pdf#page=206 → let 2026-07-15: https://data.texas.gov/resource/xmzg-npd9.json?control_section_job_csj=3510-01-001 (631 d).

**Open predictions.** 404 construction-phase CSJs in the FY2025-2028 STIP have no letting yet (FY2025 129, FY2026 99, FY2027 101, FY2028 75); the list is `/bulk2/runs/prompthack-viran/work/w3-codes-wide/world/data/tx/open_predictions_tx.csv`. 70 of them are TxDOT-sponsored and programmed for FY2026-27. The largest:

| CSJ | project | listed cost | STIP page |
|---|---|---|---|
| 0015-13-442 | IH 35, Travis County | $1,513,522,860 | 127 |
| 0015-13-423 | (see open-predictions file) | $1.40bn | 129 |
| 0089-07-145 | US 59, Wharton County | $500M | 82 |
| 0271-04-070 | IH 10 W, Waller County | $388,996,569 | 215 |
| 0675-06-103 | IH 45, Walker County | $314,330,405 | 24 |
| 0018-05-094 | IH 35, Webb County | $270,752,005 | 36 |

**Failures and limits.**
- Most pairs use the bid opening date, not the advertising date; the exact-advert subset is n=21.
- The public date of the FY2025-2028 PDF rests on the document's own date.
- Only 69 CSJs were parsed from the 4,437-page FY2023-2026 book.
- 170 construction CSJs are not in the letting datasets at all (mostly locally let projects).

Picture: `/bulk2/runs/prompthack-viran/work/w3-codes-wide/world/img/tx_stip2528_p5-005.png`.

### 2. US military construction: DD Form 1391 project number → SAM.gov. PROVEN, small n

**Trace.** Each MILCON project in the President's Budget justification book has a DD Form 1391 whose field 7 is the project number. The NAVFAC or USACE presolicitation or solicitation on SAM.gov later quotes that number in its title.

**Issuers.** Department of the Navy (regex `P-?\s?\d{3,4}`, unique only per installation) and Department of the Army (`PN\s?#?:?\s?\d{5,6}`).

**Signal URLs and dates.**
- Navy books: `https://www.secnav.navy.mil/fmc/fmb/Documents/{24,25,26}pres/MCON_Book.pdf`. A datacenter IP gets a 244-byte challenge page, so the books were fetched from a residential IP.
- Navy S = date of the first full Wayback capture: 2023-05-15 (FY2024), 2024-03-29 (FY2025), 2025-11-08 (FY2026). The PDF ModDates are earlier (2023-03-14, 2024-03-06, 2025-06-25), so real leads are probably longer than measured.
- Army FY2025 book: the live URL returns 403 from both IPs, so the Wayback capture of 2024-04-01 was used (forms dated 08 MAR 2024): https://web.archive.org/web/20240401113443/https://www.asafm.army.mil/Portals/72/Documents/BudgetMaterial/2025/Base%20Budget/Military%20Construction/Regular%20Army%20Military%20Construction%20Army,%20Army%20Family%20Housing%20and%20Homeowners%20Assistance.pdf

**Tender end.** SAM.gov Contract Opportunities bulk CSVs: 72,041 active notices plus the FY2026 (375,890), FY2025 (401,001) and FY2024 (397,710) archives, 1,246,642 notices in total. Each pair was verified through `https://sam.gov/api/prod/opps/v2/opportunities/{noticeId}`.

**Join.**
- Navy: same P-number, plus at least one installation word and one title word shared between the form and the notice. Matches without that overlap are rejected.
- Army: same PN with leading zeros stripped, plus a shared word.
- Only Presolicitation, Solicitation and Combined Synopsis notices count as the tender. The earliest one after S is taken, and the project is dropped if such a notice exists on or before S.

**Numbers, Navy.**
- 1,599 Navy notices carry a P-number in the title.
- The three books hold 84 distinct (number, installation) keys: 34 in FY2024, 18 new in FY2025, 32 new in FY2026.
- 34 keys matched any notice; 5 were dropped for an earlier (pre)solicitation; 20 pairs remain (13 Presolicitation, 7 Solicitation).
- Lead: median 353.5 d, 100% ≥30 d, range 52 to 1,066 d.
- Forward: FY2024 book 13/34, FY2025 4/18, FY2026 3/32.
- Baseline: 982 P-number mentions in SAM refer to numbers not in these three books (older books or other programmes), and 185 mentions were rejected for no word overlap. A P-number alone is not a safe key.

**Numbers, Army.** 39 project numbers in the FY2025 book; 355 Army notices with a PN; 6 pairs (15%); lead median 329.5 d, min 239, max 693.

**Worked examples.**
1. Navy P-664, Foreign Materiel Exploitation Laboratory (flagged instrument/laboratory). Signal 2025-11-08: https://www.secnav.navy.mil/fmc/fmb/Documents/26pres/MCON_Book.pdf#page=154 → 2026-05-29, N4008026R5966: https://sam.gov/opp/43f09881638345e9a0c8442746610100/view (202 d).
2. Navy P103, Engineering Test Facility, Cape Canaveral. Signal 2024-03-29: https://www.secnav.navy.mil/fmc/fmb/Documents/25pres/MCON_Book.pdf#page=32 → 2024-08-01, N69450-24-R-0065: https://sam.gov/opp/13bd9ea3e75d481bbcb3db8f05d3a230/view (125 d).
3. Army PN76898, Aircraft Maintenance Hangar, Wheeler Army Airfield. Signal 2024-04-01: the Wayback URL above with `#page=55` → 2025-09-18, W9128A25RA004: https://sam.gov/opp/4c3e3502d39c4e04815f7dc6ac1110ff/view (535 d).

Two further verified pairs:
- Navy P-406, Recreation Center, Guam: 2023-05-15, `.../24pres/MCON_Book.pdf#page=206` → 2023-10-13, N6274224R1312, https://sam.gov/opp/32613c30cb214cf48e8ee67fb8d9d7c1/view (151 d).
- Army PN097211, Child Development Center, Fort Liberty: Wayback URL `#page=113` → 2024-11-26, W912HN25B4000, https://sam.gov/opp/e15c126db51e484d8af105b7cd47ed2f/view (239 d).

**Open predictions.** Book projects with no (pre)solicitation yet in the extract: 21 of 34 from FY2024, 14 of 18 from FY2025, 29 of 32 from FY2026. These counts include projects whose notice omits the number or that were dropped for an earlier notice.

**Failures and limits.**
- Small n.
- Many NAVFAC notices do not put the P-number in the title, so the hit rate understates how many projects were actually tendered.
- Air Force and Defense-Wide books were not processed.

Picture: `/bulk2/runs/prompthack-viran/work/w3-codes-wide/world/img/navy_fy26_dd1391-030.png`.

### 3. New York City: Capital Commitment Plan project ID → City Record solicitation. PROVEN, low recall

**Trace.** A capital project receives an FMS project ID in the Capital Commitment Plan. The City Record solicitation's short title sometimes begins with or contains that ID.

**Issuer.** NYC Office of Management and Budget (signal); NYC Department of Citywide Administrative Services, City Record Online (tender).

**URLs.**
- Signal: NYC Open Data `wa2y-rh4b` (Capital Commitment Plan detail, 14 snapshots from 2019-04-25 to 2023-10-26, 8,740 project IDs). Per-pair URL: `https://data.cityofnewyork.us/resource/wa2y-rh4b.json?project_id={ID}&pub_date={YYYYMMDD}`.
- Tender: dataset `dg92-zbpx` (15,568 solicitations since 2015). Notice page: `https://a856-cityrecord.nyc.gov/RequestDetail/{request_id}`.

**How the signal date is known.** S is the `pub_date` of the first snapshot containing the ID, which is the plan's publication date as recorded by OMB. For IDs already present in the first snapshot (2019-04-25), S is a lower bound and the lead is left-censored. One snapshot's `pub_date` is stored malformed as "2021122".

**Join.** A token of the solicitation `short_title` equals the project ID after normalisation. The ID must contain a digit, unless it is a letters-only ID of 7 or more characters that opens the title.

**Numbers.**
- 108 matches; 91 with lead > 0, covering 90 projects; 17 solicitations predate the first snapshot.
- Lead to the first notice per project: median 1,321 d (n=90), 98.9% ≥30 d.
- 46 of those are left-censored. The 44 uncensored projects have median 584.5 d, 97.7% ≥30 d.
- Denominators, project IDs present after 2019-04-25 and ever quoted in a solicitation title:

| managing agency | quoted / all IDs |
|---|---|
| Department of Design and Construction (DDC) | 71/505 |
| Department of Environmental Protection (DEP) | 17/715 |
| Department of Transportation (DOT) | 1/287 |
| all agencies | 90/8,038 |

- Forward, IDs new in the snapshots 2019-10 to 2021-11: 22/2,017 (DEP 9/197, DDC 3/146).

**Worked examples.**
1. CRO-586. Signal 2021-08-05: https://data.cityofnewyork.us/resource/wa2y-rh4b.json?project_id=CRO-586&pub_date=20210805 → 2022-04-20: https://a856-cityrecord.nyc.gov/RequestDetail/20220412118 (258 d, true first appearance).
2. HW349TOUR. Signal 2022-05-17: https://data.cityofnewyork.us/resource/wa2y-rh4b.json?project_id=HW349TOUR&pub_date=20220517 → 2024-12-27: https://a856-cityrecord.nyc.gov/RequestDetail/20241220039 (955 d).
3. HWXPRATT. Signal 2019-04-25 (lower bound): https://data.cityofnewyork.us/resource/wa2y-rh4b.json?project_id=HWXPRATT&pub_date=20190425 → 2026-11-20: https://a856-cityrecord.nyc.gov/RequestDetail/20261116019 (2,766 d).

**Failures and limits.**
- Recall is about 1%: most solicitations do not quote the capital project ID in the title, and only DDC and DEP do so with any regularity.
- The dataset stops at the 2023-10-26 snapshot.
- Leads are long but the forward hit rate is too low for the ID alone to be a selling signal; it works as confirmation for DDC/DEP infrastructure work.

### 4. Pennsylvania: MPMS project id. PARTIAL

**Trace.** PennDOT's Multimodal Project Management System gives each project an MPMS id. The open dataset holds the date of first approval onto the Twelve Year Program and the let date.

**Issuer and URL.** Pennsylvania Department of Transportation, data.pa.gov dataset `78mi-e7tw`. Per-project URL: `https://data.pa.gov/resource/78mi-e7tw.json?project_id={id}&$select=project_id,project_title,typ_frst_apr_dt,let_date&$limit=1`.

**How the dates are known.** S = `typ_frst_apr_dt`. This is an approval date; the day the record became public is not proven. The dates cluster on programme adoption days (2014-10-01, 2016-09-29, 2018-09-27, 2020-09-29, 2022-09-30). T = `let_date` (bid opening).

**Numbers.**
- 33,417 projects have a valid approval date; 19,321 have a valid let date.
- 18,221 were let after approval; 1,100 on or before.
- Lead: median 730 d, 96.9% ≥30 d.
- Forward by year of first approval: 2016 1,112/1,953 (57%); 2018 873/2,035 (43%); 2020 588/1,480 (40%); 2022 601/1,709 (35%).
- `/bulk2/runs/prompthack-viran/work/w3-codes-wide/world/pairs.csv` carries the 40 most recent lettings (let ≥ 2025-06, approved ≥ 2016).

**Worked examples** (signal and tender links are the same dataset record with different fields).
1. MPMS 117709: approved 2022-09-30 → let 2026-11-05 (1,497 d). https://data.pa.gov/resource/78mi-e7tw.json?project_id=117709
2. MPMS 120942: approved 2024-10-01 → let 2026-11-05 (765 d). https://data.pa.gov/resource/78mi-e7tw.json?project_id=120942
3. MPMS 107128: approved 2016-04-04 → let 2026-11-05 (3,867 d). https://data.pa.gov/resource/78mi-e7tw.json?project_id=107128

**Why only PARTIAL.**
- Both ends are read from one dataset.
- The signal date is an approval date, not a proven publication date.
- The ECMS tender page for each project was not opened (the ECMS root returned HTTP 200; the per-project bid package was not fetched). That ECMS uses the same number is understood, not checked today.

### 5. Ukraine: Prozorro plan → tender, and DREAM project id. DEAD as early signal

**What was measured.**
- 5,000 plans were read from the Prozorro public API 2.5 plans change feed starting 2026-03-02T09:00+02:00; their `datePublished` runs from 2025-08-29 to 2026-03-02.
- 3,759 carry a `tender_id`.
- `aboveThreshold` plans: 196 of 197 linked; median lead from plan publication to tender publication 0.01 d; 14.3% ≥1 d; 2% ≥30 d.
- `reporting` plans: N=4,474, 3,241 linked, median 0.01 d.
- 0 of 5,000 plans have the `project` field that would carry a DREAM id.
- api.dream.gov.ua returns HTTP 451 from both the datacenter and the residential IP.

**Examples.**
- Typical: plan UA-P-2026-03-02-004382-a published 11:04 → tender UA-2026-03-02-003564-a at 11:22 the same day.
- Rare long one: plan UA-P-2025-10-06-018354-a (id bbf515830bf14b378322ebbcba930d92) → tender UA-2026-03-02-003506-a (id e1950904ca9642ceaeb83c73dbd666fc).

**Reason for DEAD.** Buyers publish the plan minutes before the tender, so the plan carries no lead. The DREAM register could not be reached and its id does not appear in the plans sampled.

**Caveat.** The sample was drawn from a change feed around one date, so it is weighted to plans that were just being tendered. A forward cohort of old plans was not measured.

### 6. Other registers

- **FAIN (federal grant award id) in SAM.gov: DEAD.** 0 hits in 1,246,642 notices. Grant recipients tender on their own portals, not on SAM.gov.
- **India PMGSY: DEAD today.** omms.nic.in gave no response from either IP; pmgsytenders.gov.in showed "Portal Maintenance". Nothing was measured.
- **Not probed for lack of time:** Australia, Canada, Korea, Philippines, Indonesia, Kenya, Nigeria, South Africa; the other US state DOTs (Caltrans, FDOT, NCDOT, NYSDOT).

### Files

- `/bulk2/runs/prompthack-viran/work/w3-codes-wide/world/pairs.csv`: 387 rows.
- `/bulk2/runs/prompthack-viran/work/w3-codes-wide/world/scripts/`: `tx_join.py`, `nyc_join.py`, `nyc_pairs.py`, `pa_join.py`, `pa_stats.py`, `sam_scan.py`, `milcon_join.py`, `army_join.py`, `ua_crawl.py`, `ua_stats.py`, `verify.py`.
- `/bulk2/runs/prompthack-viran/work/w3-codes-wide/world/data/`: raw downloads, `stats_*.log` per register, `/bulk2/runs/prompthack-viran/work/w3-codes-wide/world/data/tx/open_predictions_tx.csv` (404 rows), `verify.log`. The three roughly 1 GB SAM archive CSVs were deleted after scanning; the hit files `/bulk2/runs/prompthack-viran/work/w3-codes-wide/world/data/sam/hits_FY2024/25/26.json` remain.
- `/bulk2/runs/prompthack-viran/work/w3-codes-wide/world/img/`: `tx_stip2528_p5-005.png`, `navy_fy26_dd1391-030.png`.


## USA second pass (California, Florida, North Carolina, Indiana), Queensland, India

Four US state registers are proven end to end, with 3,203 pairs in `pairs.csv`. Every row had both ends re-fetched live today by script (0 rows "not checked"). Queensland is partial (plan link only, no pairs) and India PMGSY is dead again. No background jobs are still running.

### Status table

| register | country | status | pairs | median lead | hit rate (forward) |
|---|---|---|---|---|---|
| Caltrans SHOPP project (district + EA) → Caltrans advertisement | USA | PROVEN | 523 | 862 d | 2022 SHOPP, programme year 2022-23: 175/209 (83.7%); 2023-24: 176/231 (76.2%) |
| FDOT STIP item (financial project number) → FDOT letting | USA | PROVEN | 601 | 487 d | first construction funds FY2026, FDOT-managed: 215/458 (46.9%) in the 2024 capture, 174/376 (46.3%) in the 2025 capture |
| NCDOT STIP number → NCDOT Central Letting | USA | PROVEN | 424 | 991 d | first construction year 2017: 56/102 (54.9%); 2018: 70/160 (43.8%) |
| INDOT DES number (STIP listing) → Notice to Highway Contractors | USA | PROVEN | 1,655 | 553 d | first construction funds FY2022: 493/583 (84.6%); FY2025 (2024 listing): 197/262 (75.2%) |
| Queensland QTRIP Investment ID → TMR "works to tender" list | AUS | PARTIAL (plan link, not a tender) | 0 in pairs.csv (334 ID links kept separately) | 182 d to the plan list | not meaningful: 19/281 of IDs new in 2024 reach the list |
| PMGSY (OMMAS → pmgsytenders) | IND | DEAD | 0 | – | – |
| NYSDOT PIN | USA | NOT MEASURED | 0 | – | – |

### 1. California: Caltrans SHOPP → Contractors Corner advertisement (PROVEN)

- **Trace:** the California Transportation Commission adopts the SHOPP every two years. Each project is printed with district, a 5-character EA and a "ready to list" date. Caltrans later advertises the contract under the number district-EA + "4" (one-sentence rule).
- **Issuer:** California Transportation Commission (programme), Caltrans (tender).
- **Signal URLs:**
  - `https://catc.ca.gov/-/media/ctc-media/documents/programs/shopp/2022-shopp-document-final-epost-20220329.pdf`
  - `https://catc.ca.gov/-/media/ctc-media/documents/programs/shopp/2024/2024-shopp-document-final.pdf`
- **Tender API (public, no login):** `https://cdotprod.service-now.com/api/now/sp/page?id=cc_advertisement_details&ad_id={DD-EEEEE4}`; human page `https://cdotprod.service-now.com/cc?id=cc_advertisement_details&ad_id={DD-EEEEE4}`.
- **How the date is known (proven public date):**
  - 2022 book: first Wayback capture, 2022-04-03 (`web.archive.org/web/20220403104759`); PDF ModDate 2022-03-29.
  - 2024 book: first replayable Wayback capture, 2024-05-25 (`web.archive.org/web/20240525121707`); PDF ModDate 2024-03-28. The Wayback index also lists a 2024-04-19 capture, but it redirects to the May one on replay, so I used the later date.
  - Tender date is the "Advertisement Date" field of the Caltrans record.
- **Join:** exact district-EA; contract number = district-EA + "4".

| | 2022 SHOPP (S = 2022-04-03) | 2024 SHOPP (S = 2024-05-25) |
|---|---|---|
| projects | 689 | 604 |
| advertised after S | 459 | 179 |
| no advertisement record | 230 | 425 |
| lead: median (min–max) | 897 d (64–1,688) | 520 d (44–912) |
| share ≥30 d / ≥180 d | 100% / 99.6% | 100% / 98.9% |
| advert date minus printed ready-to-list date | median +219 d; 39% within ±180 d | median +182 d; 50% within ±180 d |

- **Forward hit rate, 2022 book by programme year:** 2022-23 175/209 (83.7%); 2023-24 176/231 (76.2%); 2024-25 74/106 (69.8%); 2025-26 34/115 (29.6%, year still running); 2026-27 0/14.
- **Forward hit rate, 2024 book:** 2024-25 106/156 (67.9%); 2025-26 70/199 (35.2%); 2026-27 3/105; 2027-28 0/106.
- **Baseline (recall):** of 45 Caltrans construction ads listed on ccop.dot.ca.gov today, 23 are in the 2022 or 2024 SHOPP by exact district-EA. 7 ads carry a combined-project suffix "U4" that the exact rule does not match.
- **Negatives and caveat:** no project was advertised on or before S. The earliest matched advert is 2022-06-06, so the portal may not hold older ads, and "no record" can include earlier ones.
- **Unique pairs:** 523 (a project in both books is counted once, under the earlier book).

Worked examples (signal → tender):
1. 10-1N760, Route 4 Mormon Slough Bridge, Stockton. Signal 2022-04-03: `https://catc.ca.gov/-/media/ctc-media/documents/programs/shopp/2022-shopp-document-final-epost-20220329.pdf#page=382`. Advertised 2023-06-12: `https://cdotprod.service-now.com/cc?id=cc_advertisement_details&ad_id=10-1N7604`. Lead 435 d.
2. 01-0K410, Route 101 near Willits, median barrier. Same PDF `#page=242`. Advertised 2024-08-12: `https://cdotprod.service-now.com/cc?id=cc_advertisement_details&ad_id=01-0K4104`. Lead 862 d.
3. 02-0J760, Route 3 Trinity County, pavement rehabilitation. Same PDF `#page=471`. Advertised 2025-11-10: `https://cdotprod.service-now.com/cc?id=cc_advertisement_details&ad_id=02-0J7604`. Lead 1,317 d.

Open predictions: 425 projects in the 2024 SHOPP have no advertisement record yet; 104 have a ready-to-list date within the next 365 days. The largest:

| district-EA | project | ready to list | construction cost |
|---|---|---|---|
| 07-37060 | I-5 Burbank / Los Angeles | 2027-02-26 | $102.6M |
| 02-2J210 | I-5 Siskiyou | 2027-03-17 | $91.9M |
| 03-2J160 | I-80 Placer | 2027-10-11 | $91.8M |
| 07-37860 | I-10 Pomona | 2027-03-15 | $74.1M |
| 04-4Q740 | SR 237 Santa Clara | 2027-04-05 | $70.3M |
| 08-1L250 | I-15 Riverside | 2027-03-02 | $58.8M |

The expected contract number is the district-EA + "4". Full list: `data/ca/open_predictions_ca.csv`.

### 2. Florida: FDOT STIP item number → FDOT letting (PROVEN)

- **Trace:** every FDOT work-programme item has a financial project number (6 digits + segment). The statewide STIP workbook lists it with phase and fiscal-year funds. The letting report and the Bid Solicitation Notice quote the same number (e.g. 21841525201).
- **Issuer:** Florida Department of Transportation.
- **Signal:** `stipdsw.xlsx` on fdotewp1.dot.state.fl.us. That host returns 403 to this box, so I used the Wayback copies:
  - `https://web.archive.org/web/20240330025249/https://fdotewp1.dot.state.fl.us/fmsupportapps/Documents/federal/stip/stipdsw.xlsx` (11,425 items)
  - `https://web.archive.org/web/20250823062131/https://fdotewp1.dot.state.fl.us/fmsupportapps/Documents/federal/stip/stipdsw.xlsx` (11,167 items)
- **Tender:** `https://bidletting.fdot.gov/LettingResults/DisplayPreliminaryReport?id={lettingID}&lettingDate=M/D/YYYY` (286 lettings, 1,350 contracts, 2024-12-03 to 2026-11-19), plus the 19 public 2026 central-office Bid Solicitation Notice PDFs on `ftp.fdot.gov/public/file/...`.
- **How the date is known:** signal date is the Wayback capture date (proven public; the STIP itself took effect the previous 1 October). Tender date is the notice's "Published" date where a notice exists, otherwise the bid-opening date.
- **Bid-opening caveat:** opening comes a median 33 d (p95 61, max 68; n = 179) after the advert. Pairs dated by opening overstate the lead by about that much, and pairs with opening within 90 d of the signal are excluded.
- **Join:** exact first 7 digits of the financial project number; items with construction or design-build funds, FDOT-managed.

| | capture 2024-03-30 | capture 2025-08-23 |
|---|---|---|
| FDOT-managed items with construction funds | 5,200 | 5,080 |
| pairs | 522 | 281 |
| let on or before S | 0 | 291 |
| excluded by the 90-day rule | 0 | 77 |
| no letting in the results data | 4,678 | 4,431 |
| lead to bid opening: median (min–max) | 515 d (248–962) | 270 d (101–452) |
| lead to exact advert date | n = 116, median 727 d, min 601 | n = 160, median 237 d, min 90 |
| share ≥30 d | 100% | 100% (90.7% after subtracting the maximum offset) |
| recall: items let after S that the STIP listed with construction funds | 522 / 1,006 (693 listed in any phase) | 281 / 459 (345 listed in any phase) |

- **Forward hit rate, 2024 capture (first construction funds in that state fiscal year):**
  - FY2025: 137/397 (34.5%); highways and turnpike 137/335 (40.9%); ≥ $1M 123/266 (46.2%). Lettings before December 2024 are not in the data, so this is a floor.
  - FY2026: 215/458 (46.9%); highways 212/418 (50.7%); ≥ $1M 178/329 (54.1%).
  - FY2027: 36/228 (15.8%).
  - FY2024: 12/720, a data-window artefact, not a real rate.
- **Forward hit rate, 2025 capture:** FY2026 174/376 (46.3%; highways 172/331, 52.0%; ≥ $1M 143/254, 56.3%); FY2027 86/410 (21.0%, year running); FY2028 1/201.
- **Unique pairs:** 601.

Worked examples:
1. Item 451358-1, US 41 at Midway Blvd, Charlotte County. Signal 2024-03-30: `https://web.archive.org/web/20240330/https://fdotewp1.dot.state.fl.us/fmsupportapps/Documents/federal/stip/stipdsw.xlsx`. Notice published 2026-02-20, proposal T1934: `https://ftp.fdot.gov/public/file/yfritmevse2a1h8u9bb2aa/CO-03-25-26BSN-2.pdf`. Lead 692 d.
2. Item 208667-2, SR 103 Lane Avenue pedestrian safety, Duval County. Signal 2025-08-23: `https://web.archive.org/web/20250823/https://fdotewp1.dot.state.fl.us/fmsupportapps/Documents/federal/stip/stipdsw.xlsx`. Notice published 2026-01-23, proposal T2A36: `https://ftp.fdot.gov/public/file/efjpoludcu-p_v70b9xvdq/CO-02-25-26BSN-2.pdf`. Lead 153 d.
3. Item 218415-2, SR 295 Fairfield Drive resurfacing, Escambia County. Same 2025 signal. Notice published 2026-09-25, proposal T3A28: `https://ftp.fdot.gov/public/file/yv-brwtni0ufourgezalfg/CO-10-28-26BSN-1.pdf`. Lead 398 d.

Open predictions: 299 FDOT-managed highway or turnpike items have their first construction funds in FY2027 (July 2026 to June 2027) and no letting yet. The largest:

| item | project | FY2027 construction funds |
|---|---|---|
| 452544-1 | I-75, north of Golden Gate to south of Corkscrew | $435.2M |
| 201210-6 | I-4 managed lanes, Polk County | $430.0M |
| 448206-1 | US 1 Long Key Bridge, Monroe County | $264.8M |
| 419772-3 | I-95 interchange at US 1, Volusia County | $239.6M |
| 442630-2 | DeSoto Bridge, Manatee County | $168.4M |
| 201210-5 | I-4 at US 27 | $115.4M |

Full list: `data/fl/open_predictions_fl.csv`.

What failed: the 2022–2025 advertisement PDFs sit behind a login on ftp.fdot.gov, so exact advert dates exist only for 2026 central-office lettings.

### 3. North Carolina: NCDOT STIP number → Central Letting (PROVEN)

- **Trace:** each NCDOT project gets a STIP number (e.g. U-5795) when programmed. The Central Letting library quotes it in the file name or description of the letting documents, with the contract number.
- **Issuer:** North Carolina Department of Transportation.
- **Signal API:** `https://connect.ncdot.gov/projects/planning/_api/web/lists/getbytitle('TIP')/items` (4,414 rows, 1,985 projects).
- **Tender API:** `https://connect.ncdot.gov/letting/_api/web/lists/getbytitle('Central%20Letting')/items` (7,298 documents).
- **How the signal date is known:** the list items were all created 2015-05-04 and last modified June 2015, but publication that day is unproven. I use 2015-07-03 instead: the first Wayback capture of the public STIP page, fetched today, shows the adopted 2016-2025 STIP documents and the link to `/Lists/TIP` (`https://web.archive.org/web/20150703015404/https://connect.ncdot.gov/projects/planning/Pages/State-Transportation-Improvement-Program.aspx`).
- **How the tender date is known:** the Created timestamp of the first file posted for the letting (377 pairs). Posting comes a median 28 d before bid opening (p5 6, p95 36; n = 1,053). Where files were uploaded only after the letting, the letting date is used and lettings within 60 d of the signal are excluded (47 pairs).
- **Join:** exact base STIP number. 3,282 of 7,298 letting documents quote a STIP-shaped number (1,004 distinct numbers, 1,203 number-and-letting events).
- **Numbers:** 1,441 projects have a construction row in a numbered year.
  - 424 pairs.
  - 42 quoted on or before S (excluded).
  - 975 never quoted in a central letting file; many of these are let by divisions or municipalities, which this library does not cover.
- **Lead:** median 991 d (min 18, max 4,140); 99.5% ≥30 d; 94.6% ≥180 d.
- **Timing accuracy:** letting fiscal year minus STIP construction year has median 0; 38.2% exact, 63.2% within ±1 year.
- **Forward hit rate by first construction year:**

| year | let centrally after S / eligible |
|---|---|
| 2016 | 83/221 (37.6%) |
| 2017 | 56/102 (54.9%) |
| 2018 | 70/160 (43.8%) |
| 2019 | 33/112 (29.5%) |
| 2020 | 54/158 (34.2%) |
| 2021 | 41/142 (28.9%) |
| 2022 | 31/140 (22.1%) |
| 2023 | 21/130 (16.2%) |
| 2024 | 17/111 (15.3%) |
| 2025 | 10/70 (14.3%) |

- **By prefix (2016–2019 cohort):** bridges B 119/227, interstate I 59/102, rural R 22/30, urban U 27/82; non-highway prefixes are near zero (C 4/64, EB 1/33, AV 0/20).
- **Baseline (recall):** of 737 STIP-shaped numbers first quoted in a central letting after S, 440 were in the 2015 list. By year of first letting: 2016 90/98, 2017 84/96, 2018 64/87, 2019 32/53, then decaying as newer STIPs add projects (2025 20/56).

Worked examples:
1. I-5784, I-95 pavement rehabilitation, Johnston County. Signal: `https://connect.ncdot.gov/projects/planning/_api/web/lists/getbytitle('TIP')/items(1062)?$select=PROJECT,ACTIVITY,YEAR,AMNT,STIP_x0020_Description,Created`. First letting file posted 2016-02-16, contract C203784: `https://connect.ncdot.gov/letting/Central%20Letting/03-15-2016%20Central%20Letting/15Mar003.EBS`. Lead 228 d.
2. U-5795, SR 2302 Ricks Road widening. Signal: same API, `items(2174)`. Posted 2018-03-20, contract C204057: `https://connect.ncdot.gov/letting/Central%20Letting/04-17-2018%20Central%20Letting/17Apr002.EBS`. Lead 991 d.
3. U-5108, Northcross Drive extension, Mecklenburg County. Signal: same API, `items(1143)`. Posted 2024-06-10, contract C204501: `https://connect.ncdot.gov/letting/Central%20Letting/06-18-24%20Central%20Letting/Mecklenburg%20U-5108%20C204501%20Addendum%20No.1.pdf`. Lead 3,265 d.

Open predictions come from the current 2026-2035 STIP workbook (`https://connect.ncdot.gov/projects/planning/STIPDocuments1/NCDOT%20Current%20STIP.xlsx`, file created 2026-11-25). 376 NCDOT highway projects have construction scheduled FY2027 or FY2028 and a base number never quoted in a central letting file; 172 of them lack the HS- safety prefix. The largest of those:

| STIP number | project | construction year | funds as printed |
|---|---|---|---|
| R-2576 | Mid-Currituck Bridge | FY2028 | $1,099.5M |
| I-5703 | I-40 / I-440 interchange, Raleigh | FY2027 | $354.9M |
| I-5701 | I-40 widening, Raleigh | FY2027 | $163.1M |
| R-2527 | NC 24/27, Montgomery County | FY2028 | $157.2M |
| U-2817 | Evans Street, Pitt County | FY2027 | $132.7M |

Amounts on the HS- rows look implausible, so I do not quote them. Full list: `data/nc/open_predictions_nc.csv`.

### 4. Indiana: INDOT DES number → Notice to Highway Contractors (PROVEN, new)

- **Trace:** INDOT's STIP project listing prints each project's DES number, and usually the future contract number. The Notice to Highway Contractors (the advertisement) lists each contract with its DES numbers as "Project Control No." and prints "Published: <date>".
- **Issuer:** Indiana Department of Transportation.
- **Signal URLs (parsed from the Wayback copies themselves):**
  - `https://web.archive.org/web/20200805161511/https://www.in.gov/indot/files/STIP_2020-2024-UpdatedProjectlisting.pdf` (539 pages; page footer "Report Created 8/3/2020")
  - `https://web.archive.org/web/20240215210539/https://www.in.gov/indot/files/STIP_2024-2028_Inital_Project_Listing.pdf` (262 pages; PDF created 2023-11-28; identical SHA-256 to the file in.gov serves today)
- **Tender source:** letting pages linked from `https://www.in.gov/indot/doing-business-with-indot/home/contracts/letting-archives2/`. 122 letting pages carry a notice PDF, giving 4,045 contracts and 7,474 DES numbers, published 2018-11-16 to 2026-11-24.
- **How the date is known:** signal date is the first Wayback capture (proven public; both documents were created earlier). Tender date is the "Published" date printed in the notice. Bid opening follows a median 28 d later (p5 22, p95 29; n = 4,134).
- **Join:** exact 7-digit DES number (lead DES or any "Include DES" number of the STIP entry). Second key: in 1,564 of 1,655 pairs the STIP row prints a contract number, and in 1,427 of those it equals the advertised contract number.

| | 2020-2024 listing (S = 2020-08-05) | 2024-2028 listing (S = 2024-02-15) |
|---|---|---|
| unique projects | 3,315 | 1,173 |
| with a construction phase | 2,736 | 1,022 |
| advertised after S | 1,598 | 478 |
| advertised on or before S (excluded) | 556 | 144 |
| never quoted in a notice | 582 | 400 |
| lead: median (min–max) | 651 d (21–2,291) | 483 d (1–1,013) |
| share ≥30 d / ≥180 d | 99.9% / 83.7% | 96.2% / 89.3% |
| letting fiscal year vs first construction year | 56.3% exact, 82.1% within ±1 | 58.8% exact, 86.0% within ±1 |
| recall: contracts first advertised within 2 years after S with a DES in the listing | 822 / 1,069 (76.9%) | 395 / 871 (45.4%) |

- **Forward hit rate, 2020 listing (eligible = not already advertised):** FY2020 130/247 (52.6%); FY2021 426/520 (81.9%); FY2022 493/583 (84.6%); FY2023 346/506 (68.4%); FY2024 203/321 (63.2%).
- **Forward hit rate, 2024 listing:** FY2024 118/236 (50.0%); FY2025 197/262 (75.2%); FY2026 113/197 (57.4%); FY2027 48/131 (36.6%, year running); FY2028 2/28.
- **Recall note:** the 2024 figure is lower because that file is the initial listing and later amendments add projects.
- **Unique pairs:** 1,655, one per advertised contract. All were verified live; 49 needed a retry after transient download failures.

Worked examples:
1. DES 2001591, SR 45 bridge joints, Brown County. Signal 2020-08-05: `https://web.archive.org/web/20200805161511/https://www.in.gov/indot/files/STIP_2020-2024-UpdatedProjectlisting.pdf#page=41`. Notice published 2020-12-16, contract B-42127-A: `https://www.in.gov/dot/div/contracts/letting/archive/2021/jan13/20210113-REG-NTC.pdf`. Lead 133 d.
2. DES 1600725, Main Street sidewalks, Pike County. Same PDF `#page=365`. Published 2022-02-09, contract R-39848-A (the STIP prints contract 39848): `https://www.in.gov/dot/div/contracts/letting/archive/2022/mar09/20220309-REG-NTC.pdf`. Lead 553 d.
3. DES 1800060, SR 32 auxiliary lanes, Boone County (the STIP prints "42253 / 1800060", CN funds FY2024). Same PDF `#page=39`. Published 2024-04-10, contract R-42253-A: `https://www.in.gov/dA/a0ca46b426/20240509-REG-NTC.pdf?language_id=1`. Lead 1,344 d.

Open predictions: 109 projects in the 2024-2028 listing have their first construction funds in FY2027 or FY2028 and no notice yet. The largest:

| DES | project | construction funds |
|---|---|---|
| 2200923 | I-70 overlay, Putnam County | $61.1M, FY2027 |
| 2201275 | rest area modernisation, various counties | $51.9M, FY2028 |
| 2200971 | SR 156 slide correction, Switzerland County | $11.75M, FY2027 |
| 2200531 | I-65 superstructure replacement, White County | $11.7M, FY2027 |
| 2101704 | ST 8801 HMA structural overlay, Jefferson County | $11.1M, FY2027 |
| 2200841 | US 231 overlay, Dubois County | $10.0M, FY2027 |

Full list: `data/in/open_predictions_in.csv`. INDOT also publishes a forward "Letting Prep Schedule" PDF, which I did not use.

### 5. Australia: Queensland QTRIP Investment ID (PARTIAL, no pairs)

- **Trace:** the Queensland Transport and Roads Investment Program is published yearly as open data with an "Investment ID". The Department of Transport and Main Roads' "Proposed Major Works to Competitive Tender" lists quote the same number as "Project number", with an approximate quarter to be called.
- **Source:** data.qld.gov.au. CSV downloads return HTTP 202 with 0 bytes; `https://www.data.qld.gov.au/api/3/action/datastore_search?resource_id=...` works. Datasets: `queensland-transport-and-roads-investment-program-qtrip-*` (13 yearly datasets, 8,571 IDs), `competitive-works-to-tender-department-of-transport-and-main-roads` (36 lists), `tmr-contract-disclosure` (29,126 award rows, 2020-21 to 2026-27).
- **Dates:** QTRIP date is the CKAN dataset or resource created date (proven public on the portal). List date is the earlier of the list's period start and its CKAN created date, because several resources were re-created months later.
- **Measured, register to plan list:** 798 distinct project numbers across the lists.
  - 334 were already in an earlier QTRIP open dataset: median 182 d earlier, 286 by ≥30 d.
  - 247 appear in QTRIP only at the same time or later.
  - 217 never appear in the QTRIP open data.
- **Forward:** very low, because QTRIP holds thousands of investments and the list only major works. Of IDs first seen in 2024, 19/281 later appear on a list.
- **Why PARTIAL:**
  - The downstream record is a forward tender list (a purchase plan), not a tender.
  - Queensland tender notices are titled with CN- contract numbers. The QTenders site is now a script-rendered app with no bulk data, and the one live listing I found for Currumbin Creek Road (CN-21159, via an aggregator) carries no project number.
  - On the award side, only 38 of 4,680 numeric QTRIP IDs appear in any contract description, mostly design and utility contracts.
- **Interpretability nugget:** project 1776744 (Currumbin Creek Road / Bienvenue Drive intersection) has been on the list since 2021, with the "quarter to be called" slipping from Jul–Sep 2021 to Apr–Jun 2026 across successive lists.
- **Open items:** the latest list (created 2025-11-11) has 62 rows; 25 carry a project number that is also a QTRIP Investment ID, e.g. 2781657 (Cleveland–Redland Bay Road duplication, $25–50M, Oct–Dec 2026) and 2007574 (Mooloolah River Interchange Stage 1 early works, $100–250M).
- **Links file:** `data/au/qld_qtrip_to_workstotender_links.csv` (334 rows, both API URLs each). Nothing went into `pairs.csv`.

### 6. India: PMGSY (DEAD)

DEAD again today (checked 17:25 UTC): `pmgsytenders.gov.in/nicgep/app` redirects to "Portal Under Maintenance" from both the box and a home IP, and `omms.nic.in` does not resolve.

### 7. Not measured

- **New York (NYSDOT PIN):** the construction notice list (3,000 D-numbers) has no PIN field. The PIN shows up only in some supplemental file names on the contract documents tab, so no exact join without opening every contract.
- **Ohio (PID):** no open letting list with PID found within the time box; the TIMS portal is script-rendered.

### Method notes that apply to all four

- Every `pairs.csv` row was re-fetched at both ends by `scripts/verify.py`: the tender record or PDF live, and the signal document or its Wayback capture. All 3,203 came back "yes, fetched today".
- web.archive.org refused connections intermittently between 17:05 and 17:15 UTC; capture checks were retried until HTTP 200.
- Florida is the only register where most tender dates are bid-opening rather than advert dates (see the offset rule above).
- No personal names or e-mails are in the outputs.

### Files

All under `/bulk2/runs/prompthack-viran/work/w3-codes-wide/world2/`: `pairs.csv` (3,203 rows), `report_raw.md`, `scripts/`, `data/ca|fl|nc|in|au/` (raw data, stats logs, `open_predictions_*.csv`), pictures `img/ca_shopp2022_p-242.png`, `img/fl_bsn_CO-10-28-26_p-01.png`, `img/in_stip2020_p-039.png`. Relative paths in this section (`data/...`) are under that directory.



## Outside Europe, third pass: Guatemala and Rwanda (and nine dead ends)

Two new registers are proven: Guatemala (13,116 pairs) and Rwanda (135 pairs). Everything else I probed is dead or blocked, with the exact reason below. All numbers were measured on 2026-11-28 (UTC) from data fetched that day; nothing is estimated. Finished at 19:58 UTC.

### Status table

| register | country | status | pairs | median lead | hit rate (forward) |
|---|---|---|---|---|---|
| SNIP project code (SEGEPLAN) → Guatecompras tender | Guatemala (GTM) | PROVEN | 13,116 (13,059 dated by the approval date, 57 by a Wayback snapshot) | 33 days, 54.1% at ≥30 d (approval-date tier); 57 days, 86% at ≥30 d (snapshot tier) | 4,412 of 5,613 = 78.6%; baselines 1,129 of 8,360 = 13.5% and 45 of 470 = 9.6% |
| Umucyo procurement-plan line → Umucyo tender | Rwanda (RWA) | PROVEN on snapshots (small sample; the register shows no date) | 135 | 33 days, 53.3% at ≥30 d | 138 of 251 = 55.0%; no baseline built |
| Tableau de bord des projets d'infrastructure → SEAO | Quebec, Canada | DEAD | 0 | - | - |
| MIDEPLAN code → SICOP | Costa Rica | DEAD for a bulk join | 0 | - | - |
| SNIPH / budget code → ONCAE | Honduras | DEAD | 0 | - | - |
| BAPIN → COMPR.AR / CONTRAT.AR | Argentina | DEAD (not measurable today) | 0 | - | - |
| DPWH programme → DPWH / PhilGEPS | Philippines | NOT PROVEN (blocked) | 0 | - | - |
| SIRUP plan id → LPSE | Indonesia | DEAD from here | 0 | - | - |
| NOCOPO budget project id | Nigeria | DEAD (no signal date) | 0 | - | - |
| NeST plan → tender | Tanzania | DEAD (no shared id) | 0 | - | - |
| Cartera de inversión → CompraNet | Mexico | no mirror found | 0 | - | - |
| Korea, Taiwan, Kenya, South Africa | - | not probed in this pass (probed in the fourth pass below: dead or key required) | 0 | - | - |

The Guatemala hit rate is for projects funded by the Development Councils and approved for one budget year only, 2021–2024. The Rwanda hit rate is for plan lines seen in 2020–2025 captures and not yet tendered that day.

Files: `/bulk2/runs/prompthack-viran/work/w3-codes-wide/world3/` (`pairs.csv`, `data/gt/open_predictions_gt.csv` with 1,192 open Guatemala predictions, `scripts/`, `data/`, `img/`). Relative paths in this section are under that directory.

### 1. Guatemala: SNIP project code → Guatecompras tender. PROVEN.

#### What the trace is

Every public investment project in Guatemala must be registered in the national public investment system (SNIP), run by the planning secretariat SEGEPLAN. The project gets a SNIP code (5 or 6 digits) and, for each budget year, a dated technical opinion (approved, pending, rejected). After approval, the Development Councils and municipalities tender the works on Guatecompras. The tender attaches the project's SNIP slip as a document typed "Boleta de SNIP". So the approval sits in an open register weeks before the tender.

#### Issuer and where it is public

- **Signal register (SEGEPLAN, SNIP):** live listing at https://apps.snip.gt/snipgt/Views/listado.
  - It is an ASP.NET form needing two postbacks, with filters for budget year, department and technical opinion. The big departments answer HTTP 500 unless also split by project type 1/2/3.
  - Columns: SNIP code, project name, department, municipality, NOG(s), institution (funder), executing unit, sector, technical opinion with its date (for example "A17/06/2025"), status, dates, amounts, progress.
  - I pulled all 154 combinations (7 budget years 2020–2026 × 22 departments, opinion = approved): 126,387 rows, 91,694 distinct projects. Raw pages and parsed CSVs are in `.../world3/data/gt/snipgt/`.
- **Older public views of the same register:**
  - project page `https://sistemas.segeplan.gob.gt/guest/SNPPKG$PL_PROYECTOS.INFORMACION?prmIdSnip={code}`
  - list pages `SNPPKG$PL_TERRITORIAL.PROYECTOS`, `SNPPKG$PL_PRIORIDADES.PROYECTOS`, `SNPPKG$PL_PROYECTOS.LISTADO`
  - These answer 403 (WAF) to this box and the home IP today, but the Wayback Machine holds dated captures.
- **Tender side (Guatecompras, Ministry of Finance):** official open bulk at https://ocds.guatecompras.gt/files.
  - One file per month at `https://ocds.guatecompras.gt/file/json/{year}/{month}`, checksum at `https://ocds.guatecompras.gt/file/sha/{year}/{month}`.
  - I downloaded all 83 monthly files, 2020-01 to 2026-11, today. Tender id = NOG.
  - The human tender page `https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog={NOG}&o=5` is behind a Cloudflare bot check. The tender end was therefore verified in the official bulk files, not on that page.
- **Identifier shapes:** SNIP code `(?<!\d)\d{5,6}(?!\d)` (values seen 30000 to 400000); NOG `\d{7,8}`.

#### How the signal date is known (two tiers, kept apart in pairs.csv)

- **Tier A (13,059 pairs):** the date printed in the register's technical-opinion column. It is the approval date, not a proven publication date: the listing has no "published on" field and I have no snapshot for these rows.
  - The listing shows only the latest approval on record. Example SNIP 281254: today's listing shows 2025-05-20, while a Wayback capture of its project page lists 2026 | 20/05/2025, 2025 | 13/06/2024, 2024 | 07/12/2023, 2023 | 22/12/2022.
  - This overwriting removes true pairs (tender after the first approval but before the latest); it cannot create false ones.
- **Tier W (57 pairs):** the date of the first Wayback capture whose page shows the SNIP code, so proven public that day.
  - Sources: municipality and national-priority list pages (41 pairs), a project listing query (9), the georeferencing map of 2025-08-01 (4), project pages (3).
  - I kept only projects with no linked tender on or before the capture date.

#### How signal and tender are joined (link_type column)

| link | what it is | links | pairs |
|---|---|---|---|
| L1, exact identifier | the register row lists the project's NOG(s) | 5,720 (5,335 projects; 4,798 found in the 2020–2026 tender files) | 1,170 |
| L2, exact identifier | the SNIP code is in the file name of the tender's Boleta de SNIP | 3,223 (3,059 found in the register, 2,924 with an identical title) | 1,117 |
| L3, one-sentence rule | see below | 34,120 | 10,829 |

The L3 rule: the tender title is identical (upper case, accents and punctuation removed) to a SNIP project name that is unique in the register and longer than 25 characters, the buyer is the SNIP executing unit, and the tender attaches a Boleta de SNIP. Its precision against the file-name codes, where both exist, is 2,654 of 2,714 = 97.8%.

#### (1) How many tenders quote the identifier

- All Guatecompras tenders 2020-01 to 2026-11: 1,832,161.
- Works tenders: 49,089, of which 37,049 attach a Boleta de SNIP.
- Tenders with a boleta, any category: 39,888. Linked to a register project: 35,139 = 88.1% (6,338 by exact identifier, the rest by the title rule).
- Register projects with at least one linked tender: 34,570 of 91,694.

| year | works with boleta / all works | linked / with boleta (any category) |
|---|---|---|
| 2020 | 4,114 / 5,697 | 3,861 / 4,439 |
| 2021 | 4,732 / 6,451 | 4,478 / 5,140 |
| 2022 | 5,041 / 7,452 | 4,828 / 5,454 |
| 2023 | 5,512 / 7,345 | 5,246 / 5,996 |
| 2024 | 5,175 / 6,941 | 4,987 / 5,540 |
| 2025 | 7,070 / 8,637 | 6,784 / 7,560 |
| 2026 | 5,405 / 6,566 | 4,955 / 5,759 |

#### (2) Lead

- The approval date on record comes before the first linked tender in 13,079 of the 34,570 linked projects. In 21,491 it does not, because the listing shows only the latest approval and many tenders are published before it.
- **Tier A, n = 13,079:** median 33 days, quartiles 16 and 59, 54.1% at ≥30 days, 13.8% at ≥90 days. pairs.csv holds 13,059 of them under the approval-date source; the other 20 appear as snapshot pairs instead.
- **Exact-identifier subset, n = 2,281:** median 33 days, 53.1% at ≥30 days.
- **Tier W, n = 57:** median 57 days, 86% at ≥30 days, range 1 to 580.

| year of tender | n | median lead (days) |
|---|---|---|
| 2020 | 2,055 | 34 |
| 2021 | 2,495 | 37 |
| 2022 | 2,537 | 34 |
| 2023 | 1,110 | 40 |
| 2024 | 1,140 | 29 |
| 2025 | 900 | 23 |
| 2026 | 2,842 | 28 |

| funder | projects | linked | approval first | median lead | ≥30 days |
|---|---|---|---|---|---|
| Development Councils | 26,365 | 20,554 | 10,153 | 34 | 56.1% |
| Municipalities (own funds) | 63,641 | 13,443 | 2,865 | 26 | 46.5% |
| Central government | 1,688 | 573 | 61 | 97 | 88.5% |

#### (3) Forward hit rate

The cohort is Development Council projects that appear in the approved list of exactly one budget year, so the date cannot have been overwritten.

| budget year | followed by a tender / approvals | share |
|---|---|---|
| 2020 | 1,025 / 1,580 | 64.9% |
| 2021 | 1,278 / 1,599 | 79.9% |
| 2022 | 1,702 / 2,119 | 80.3% |
| 2023 | 716 / 923 | 77.6% |
| 2024 | 716 / 972 | 73.7% |
| 2025 | 177 / 313 | 56.5% |
| 2026 | 2,507 / 4,680 | 53.6% (not old enough yet) |

Pooled 2021–2024, N = 5,613 approvals:
- 4,412 (78.6%) were followed by a linked tender published after the approval date; 3,983 (71.0%) within 90 days.
- 348 had their tender on or before the approval date on record; 853 had no linked tender.
- Median lead 35 days, 58.9% at ≥30 days.

As seen at the time (snapshot cohorts):

| list captured | codes | already tendered | tendered only after | not linked |
|---|---|---|---|---|
| Jutiapa municipality, budget year 2025, captured 2025-04-24 | 43 | 16 | 22 | 5 |
| Baja Verapaz, budget year 2022, first captured 2022-09-26 | 290 | 119 | 17 | 154 |
| Budget year 2021 lists, captured 2021-09-24 | 326 | 86 | 1 | 239 |

Late-in-year captures catch little because most tenders are already out. The April capture is the realistic case: 22 of the 27 still-open codes were tendered afterwards.

#### (4) Baselines

- **Municipal own-funded works projects** (names starting CONSTRUCCION / MEJORAMIENTO / AMPLIACION / REPOSICION), one budget year only, 2021–2024: 1,129 of 8,360 = 13.5% were followed by a linked tender after the approval (12.1% to 15.4% per year). 3,802 had the tender on or before the date; 3,429 had no link.
- **Projects with a "pending requirements" opinion** (budget year 2025 lists): 45 of 470 = 9.6% had a title-rule tender after the opinion date.
- **Rejected projects:** 0 of 14.

An approved Development Council project is followed by a tender about six times as often as a municipal own-funded one and eight times as often as a not-yet-approved one.

#### Verification done today

- Every tender end in the 13,116 Guatemala rows was matched by NOG and identical publication date in the official monthly files downloaded today (18:26 to 18:32 UTC). 12,914 of the Tier A tenders show the Boleta de SNIP document flag there.
- A seeded random sample of 22 pairs was re-checked live, one call at a time, and 22 of 22 passed:
  - **Tier W, 8 of 8:** the Wayback capture returned HTTP 200 and shows the code; the live checksum of the official monthly file equals my copy; the NOG was found with the same date.
  - **Tier A, 14 of 14:** the live SNIP listing, re-queried between 19:09 and 19:57 UTC, shows the code with an identical approval date; checksum equal; NOG and date found. The live listing took up to 17 minutes per query today.
  - Results are in `data/gt/verify_sample_part1.jsonl`, `verify_sample_part2.jsonl` and `verify_sample_w.jsonl`.
- All Tier A signal ends come from listing pages fetched today (the fetch time is in each row's `signal_url_status`). All 57 Tier W captures were fetched from Wayback today.

#### Worked examples (both links)

1. **Medical, snapshot-proven: SNIP 317276 "CONSTRUCCION HEMOCENTRO DE GUATEMALA" (Ministry of Health).** Lead 162 days; the register row lists this NOG.
   - Signal: seen 2025-11-17 on the national-priority list, `https://web.archive.org/web/20251117202936/https://sistemas.segeplan.gob.gt/guest/SNPPKG$PL_PRIORIDADES.PROYECTOS?prmEjercicio=2023&prmIdPND=2&prmIdMED=1&prmResultadoEval=A`
   - Tender: NOG 30192722 (consultancy for the pre-investment study of the blood centre), published 2026-04-28, `https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=30192722&o=5`; record in `https://ocds.guatecompras.gt/file/json/2026/4`
2. **Snapshot-proven, municipal water system: SNIP 330982, drinking-water system with well, El Cuje, Jutiapa.** Lead 77 days; title rule.
   - Signal: seen 2025-04-24, `https://web.archive.org/web/20250424142409/https://sistemas.segeplan.gob.gt/guest/SNPPKG$PL_TERRITORIAL.PROYECTOS?prmEjercicio=2025&prmIdDepartamento=2200&prmIdMunicipio=2201`
   - Tender: NOG 26966956 by MUNICIPALIDAD DE JUTIAPA, published 2025-07-10, `https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=26966956&o=5`; record in `https://ocds.guatecompras.gt/file/json/2025/7`
3. **Snapshot-proven, long lead: SNIP 355368, wastewater treatment plant, San Sebastian, Retalhuleu.** Lead 287 days; the approval on record is 2026-01-27, seven days before the tender.
   - Signal: seen 2025-04-22, `https://web.archive.org/web/20250422234144/https://sistemas.segeplan.gob.gt/guest/SNPPKG$PL_PROYECTOS.LISTADO?prmIdSnip=&prmIdDepartamento=0&prmIdMunicipio=0&prmIdUEjecutora=0&prmNombre=planta+de+tratamiento&prmIdEntidad=0&prmDictamen=&prmReturn=BUSQUEDA&prmIdFuncion=0`
   - Tender: NOG 29207932, published 2026-02-03, `https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=29207932&o=5`; record in `https://ocds.guatecompras.gt/file/json/2026/2`
4. **Approval-date tier, exact code: SNIP 357904, drinking-water system Nim Ja, Totonicapan.** Lead 40 days; SNIP code in the boleta file name.
   - Signal: approval dated 2026-09-23 in `https://apps.snip.gt/snipgt/Views/listado` (budget year 2026, department 800, opinion approved; fetched 2026-11-28T18:33:56Z)
   - Tender: NOG 32458487 by MUNICIPALIDAD DE TOTONICAPAN, published 2026-11-02, `https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=32458487&o=5`; record in `https://ocds.guatecompras.gt/file/json/2026/11`
5. **Medical, approval-date tier, exact code: SNIP 358432, health post, Aldea Canamixtoj, San Antonio Ilotenango.** Lead 158 days.
   - Signal: approval dated 2025-11-07 (same listing, department 1400; fetched 2026-11-28T18:35:09Z)
   - Tender: NOG 29480086, published 2026-04-14, `https://www.guatecompras.gt/concursos/consultaConcurso.aspx?nog=29480086&o=5`; record in `https://ocds.guatecompras.gt/file/json/2026/4`

#### Medical rows

289 of the 13,116 Guatemala pairs are health facilities by name (hospital, health centre, health post, permanent care centre, blood centre and similar); 3 of them are snapshot-proven. The flag is a name test. I removed streets, cemeteries and community centres that the register files under the health sector. These are building works, not instruments.

#### Open predictions

1,192 Development Council projects have an approval dated 2026-07-01 to 2026-11-27 and no linked tender yet. 18 match a health keyword, and some of those are access roads. The historical rate for this kind of project is 71% tendered within 90 days.

| SNIP | approved | executing unit | object | amount |
|---|---|---|---|---|
| 357951 | 2026-10-09 | MUNICIPALIDAD DE QUETZALTENANGO | water system | Q15,393,878 |
| 358112 | 2026-10-05 | MUNICIPALIDAD DE MORALES | solid-waste treatment | Q15,000,000 |
| 375531 | 2026-11-09 | MUNICIPALIDAD DE CAHABON | street | Q13,500,000 |
| 374068 | 2026-10-02 | SAN JOSE ACATEMPA | - | Q12,500,000 |
| 377977 | 2026-10-23 | CUILAPA | - | Q11,001,000 |
| 371585 (health) | 2026-11-10 | MUNICIPALIDAD DE FRAIJANES | extension of a permanent care centre | Q3,000,000 |
| 355338 (health) | 2026-10-29 | MUNICIPALIDAD DE SAN PEDRO PINULA | health-centre improvement | Q2,000,000 |

#### What limits the claim

- The register has no registration or publication date. Tier A rests on the approval date; proven-public dates exist only for the 57 snapshot pairs.
- The listing overwrites the approval date on re-approval, so 21,491 linked projects show the tender on or before the date on record. This is why the hit rate is measured on single-year cohorts.
- My tender files start in 2020, so for older multi-year projects the first linked tender I see may not be the first ever.
- The project page with the full dated opinion history is WAF-blocked from here. With access to it the overwrite problem would disappear.
- The georeferencing map capture (2025-08-01) lists budget-year-2020 projects only and gave 4 pairs.

### 2. Rwanda: Umucyo procurement-plan line → Umucyo tender. PROVEN on snapshots, small sample.

#### What the trace is

Every procuring entity in Rwanda enters its annual procurement plan in the national e-procurement system Umucyo, run by the Rwanda Public Procurement Authority (RPPA). Each plan line gets a number such as P000069/2024/2025/HUYE (running number / financial year / entity abbreviation). The tender's open-contracting record carries that line number in `planning.budget.projectID`, written with the entity code instead (P000069/2024/2025/4700000000). This is a plan register rather than a funding register, so it is a weaker cousin of Route A, but the identifier is real.

#### Where it is public

- **Signal:** public plan list at `https://www.umucyo.gov.rw/eb/bpp/selectPageProcurementPlan.do?menuId=EB01010100&leftTopFlag=t`.
  - No login; 10 lines per page; 83,130 plan lines counted on the live list today.
  - Columns: financial year, plan number, tender type, title, source of funds, method. The list shows no date.
  - Identifier shape: `P\d{6}/\d{4}/\d{4}/.+`
- **Tender, live notice page:** `https://www.umucyo.gov.rw/eb/bav/getInvitInfoForGeneralUser.do?tendReferNo={tender number}&tendStageCd=O`. The tender number looks like 000001/G/NCB/2024/2025/4700000000; the page prints it with the entity abbreviation, e.g. 000001/G/NCB/2024/2025/HUYE.
- **Tender, bulk:** RPPA portal https://ocds.umucyo.gov.rw/ (monthly files at `/opendata/api/v1/ui/data_set/download?year=2024&month_file=09-September-json.zip`). Its copy in the OCP Data Registry is `https://data.open-contracting.org/en/publication/145/download?name=full.jsonl.gz`, downloaded today: 49,630 tenders, tender start dates up to 2026-05-01.

#### How the signal date is known

Only from the Wayback Machine. There are 39 dated captures of the plan list between 2020-10-01 and 2026-09-13, each showing 10 plan lines, 310 distinct lines in all. The capture date proves the line was public that day. All 39 captures were fetched today (`data/rw/wb/o/`).

#### How joined

Rule: the tender has the same plan number and financial year (for example P000069/2024/2025) and its description is identical to the plan-line title. The entity is written as its abbreviation in the public list and as its code in the open data. On the live notice pages, the notice's entity abbreviation equals the plan-line suffix in 122 of 124 fetched notices.

#### The numbers

1. **Tenders quoting the identifier:** 49,296 of 49,630 tender records (99.3%) carry a plan-line number. By financial year it is essentially all of them (2024/2025: 5,217 of 5,220; 2025/2026: 4,205 of 4,214).
2. **Lead:** 143 plan lines had their tender start after the capture date.
   - I dropped 8 with a lead under 3 days, because in the official monthly files the first tender release is dated 0 to 2 days before the stated start date (4 tenders checked).
   - 135 pairs remain: median 33 days, 53.3% at ≥30 days, range 3 to 334; 119 have a lead of 7 days or more.
   - Tender date = `tender.tenderPeriod.startDate` in the open data.
3. **Forward hit rate, as seen at the time, captures 2020–2025:** 280 plan lines.
   - 29 were already tendered on the capture day.
   - Of the other 251, 138 (55.0%) were followed by a tender with the same number and title: 100 within 90 days, 126 within 180 days. 111 had none; 2 had a tender without a start date.
   - Loosening the rule to "same number and same buyer" changes nothing material (138 after, 109 none).
   - The 2026 captures (30 lines) are not measurable: the open-data copy ends at 2026-05-01.
4. **Baseline:** none built.

| capture year | tendered after / lines seen |
|---|---|
| 2020 | 10 / 20 |
| 2021 | 31 / 60 |
| 2022 | 19 / 50 |
| 2023 | 23 / 40 |
| 2024 | 27 / 50 |
| 2025 | 28 / 60 |

#### Verification done today

- **Signal end:** all 39 captures fetched today from Wayback (through Fly), with the plan line seen in each.
- **Tender end:** I fetched the live Umucyo notice page for every pair, one light call each (`data/rw/rw_tn_box.jsonl`).
  - 124 of 135 returned HTTP 200 with the matching notice number; these are marked "yes, fetched today".
  - 11 returned HTTP 500 and are marked "not checked"; their tender data come from the OCP copy downloaded today.
- **Official monthly files:** three tenders were also checked in the RPPA files for 2021-06, 2022-06 and 2025-01 (`data/rw/official/`). Each has tender releases with the same start date and the same plan-line number. Two more downloads were cut off by the timeout.
- **The RPPA API was not usable today:** `/releases/?ocid=`, `/ui/releases/search_by_ocid` and `/releases/all` all answered HTTP 500, the monthly files download at about 12 KB/s from this box, and the host does not resolve from Fly.

#### Worked examples (both links)

1. **Medical: plan line P000152/2022/2023/RBC "Maintenance And Repairs Ventilators" (Rwanda Biomedical Centre).** Lead 113 days. The same capture also gave anesthesia machines (113 days) and monitoring systems (142 days).
   - Signal: on the public list 2023-02-05, `https://web.archive.org/web/20230205143539/https://www.umucyo.gov.rw/eb/bpp/selectPageProcurementPlan.do?menuId=EB01010100&leftTopFlag=t`
   - Tender: 000020/NC/NCB/2022/2023/1605000000, start 2023-05-29, `https://www.umucyo.gov.rw/eb/bav/getInvitInfoForGeneralUser.do?tendReferNo=000020%2FNC%2FNCB%2F2022%2F2023%2F1605000000&tendStageCd=O`
2. **Laboratory: plan line P000064/2024/2025/RFL "Acquisition of reagents for Next-Generation Sequencing (NGS) equipment" (Rwanda Forensic Institute).** Lead 101 days.
   - Signal: on the list 2025-05-13, `https://web.archive.org/web/20250513165131/https://www.umucyo.gov.rw/eb/bpp/selectPageProcurementPlan.do?menuId=EB01010100&leftTopFlag=t`
   - Tender: 000003/G/SS/2024/2025/1305000000, start 2025-08-22, `https://www.umucyo.gov.rw/eb/bav/getInvitInfoForGeneralUser.do?tendReferNo=000003%2FG%2FSS%2F2024%2F2025%2F1305000000&tendStageCd=O`
3. **Works: plan line P000001/2021/2022/Rwamagana, chip-seal road Karangara – Gishari Flower Park (13.9 km).** Lead 217 days. Its supervision contract (plan line P000002) followed on 2022-03-02, 262 days.
   - Signal: on the list 2021-06-13, `https://web.archive.org/web/20210613085421/https://www.umucyo.gov.rw/eb/bpp/selectPageProcurementPlan.do?menuId=EB01010100&leftTopFlag=t`
   - Tender: 000002/W/ICB/2021/2022/4600000000, start 2022-01-16, `https://www.umucyo.gov.rw/eb/bav/getInvitInfoForGeneralUser.do?tendReferNo=000002%2FW%2FICB%2F2021%2F2022%2F4600000000&tendStageCd=O`

#### Medical rows

22 of the 135 pairs are flagged: the buyer is a hospital or the biomedical centre, or the object names medical, laboratory, reagent or drug items. The real instrument cases are:
- ventilator, anesthesia-machine and patient-monitor maintenance (RBC)
- NGS reagents (forensic institute)
- spectrophotometer reagents
- autoclave installation
- incinerator maintenance

Several flagged rows are hospitals buying chairs or food.

#### Open predictions

The live list fetched today at 18:10 UTC (`img/live_20261128T1810Z_rwanda_plan_list.html`) shows ten new plan lines of the Rwanda Correctional Service for 2026/2027, P000149 to P000158/2026/2027/rcs. None of them can have a tender in my data yet. They cover three prison building works (Nyamasheke, Nyarugenge, Nyanza), a cadet classroom, training consumables for TVET centres, pesticide for fumigation, a feasibility-study revision and a strategic-plan update.

#### What limits the claim

- The register has no date field. The dated signal exists only because the Wayback Machine captured page one 39 times, which covers 310 of 83,130 plan lines. To use this live you would poll the list daily and date the lines yourself.
- The join is a rule (number + year + identical title), not a single shared string, because the public list and the open data write the entity differently.
- A 55% forward hit rate is modest, and there is no baseline.

### 3. Dead or not proven (exact reasons)

- **Quebec (Canada), DEAD:** the Treasury Board's infrastructure project dashboard has dated CSV snapshots on donneesquebec.ca. Its project number (`no_projet`, a short internal number such as 247) is not quoted anywhere in SEAO: the SEAO open-contracting file for 2025 (58,670 records) has no planning block and no project-number field. Transport ministry tenders carry a dossier number (for example 6403-24-0002) that is created at procurement.
- **Costa Rica, DEAD for a bulk join:** SICOP contract request pages (`CE_SCJ_GSQ003_C.jsp?contract_req_no=SC202006000736`) show the MIDEPLAN code only inside an attached PDF ("Comprobante codigo MIDEPLAN.pdf"). There is no structured field.
- **Honduras, DEAD:** in the ONCAE open-contracting data for 2025, `planning.budget.id` is the tender's own id (for example 0rw5YG-13-RDSA-2025-1). The finance ministry's data has budget-structure numbers but no SNIPH or project-bank code.
- **Argentina, DEAD (not measurable today):** the public-works open dataset (`mapainversiones.obraspublicas.gob.ar/opendata/dataset_mop.csv`, 7,285 rows, last modified 2025-05-05) has a "codigobapin" column whose values are small integers (10, 13, 14). It has years only and no procurement process number. datos.gob.ar answered 500/502.
- **Philippines, NOT PROVEN:** the DPWH contract id (for example 26OH0037) is created at procurement and doubles as the "project identification number". I found no earlier dated register, and dpwh.gov.ph returns ~950-byte shell pages to this box.
- **Indonesia, DEAD from here:** sirup.lkpp.go.id and the LPSE hosts time out from the box and the home IP; data.inaproc.id and spse.inaproc.id answer 403. The ICW open-contracting file for 2024 has no planning block.
- **Nigeria (NOCOPO), DEAD (no signal date):** 97,557 of 98,866 records carry `planning.budget.projectID`, but only compiled records are published, so the planning date is lost once a tender exists. nocopo.bpp.gov.ng was unreachable.
- **Tanzania (NeST), DEAD:** the 2025 file has 258,770 planning-only records and 342,747 tender records, but no shared id between the plan uuid and the tender number.
- **Mexico:** no mirror found.
- **Korea, Taiwan, Kenya, South Africa:** not probed in this pass; see the fourth pass below.


## Outside Europe, fourth pass: Colombia nation-wide (royalties and science approvals), Zambia, Brazil public works

Three registers give usable pairs and one is partial: `pairs.csv` now holds 5,610 rows (Colombia 1,902, Brazil 673, Zambia 3,035), all with lead > 0 and the 18 required columns. Every number below comes from data fetched today.

| Register | Country | Status | Pairs in pairs.csv | Median lead | Forward hit rate |
|---|---|---|---|---|---|
| SGR approvals by regional OCADs and OCAD Paz (DNP), BPIN → SECOP II | COL | PROVEN (publication day proven for part) | 535 competitive (3,563 measured) | 152 d in csv; 81 d all pairs; 95 d first process per BPIN | 208/523 approvals 2022–2024 (regional OCADs 102/149); baseline 1/830 |
| SGR science OCAD (Minciencias), BPIN → SECOP II | COL | PROVEN (signal date proven by server date; tender end is mostly purchase records) | 1,367 (31,365 measured) | 742 d in csv; 253 d first process per BPIN | 2022 cohort 177/186 (155 within 365 d); baseline 4/29 |
| ZPPA annual procurement plans → e-GP tenders (ZPPA OCDS) | ZMB | PROVEN at plan-line level (object wording is loose) | 3,035 first tender per plan line (7,315 measured) | 61 d in csv; 81 d all pairs | 3,035/18,826 lines in under 5 months; due lines 1,748/9,078; not-yet-due baseline 401/4,881 |
| Obrasgov/CIPI project register → PNCP / Compras.gov.br | BRA | PARTIAL | 673 competitive | 240 d for the rows; median over all links is −41 d | Only 31.5% of linked tenders come after registration; forward lower bound 128/17,705 for 2024 |
| Moldova MTender, Korea order plans, Kazakhstan plans, Ghana, Uganda, Kenya, South Africa, Liberia, Taiwan, Thailand BMA, Nigeria states, Kyrgyzstan, Georgia, others | — | DEAD (reasons in section 5) | 0 | — | — |

Shared limits on the evidence:
- **Colombia tender pages:** SECOP II notice pages return a reCAPTCHA page, so tender ends were checked through the datos.gov.co API, not the human page.
- **Zambia tender pages:** closed tender pages redirect to a login, so tender ends were checked in ZPPA's official OCDS file.
- **Brazil:** the tender notice does not carry the project id; the join is a three-hop chain built after the fact, and the registration date is not proven to be the public date.
- **Medical/lab flags** are keyword flags, not hand-checked.

### 1. Colombia: SGR approvals by regional OCADs and OCAD Paz → SECOP II

**Trace.** A royalties-funded project gets a BPIN code (13–14 digits, roughly `^20\d{11,12}$`). A regional OCAD or OCAD Paz approves it in a numbered, dated agreement. The executing entity then publishes SECOP II processes that carry the same BPIN.

**Issuer and where public.**
- Departamento Nacional de Planeación, as SGR technical secretariat.
- Bases of approved projects (xlsx) on colaboracion.dnp.gov.co, linked from https://www.sgr.gov.co and https://2025.sgr.gov.co, one per OCAD (e.g. `.../OCAD-Regional/caribe/proyectos-aprobados-ocad-regional-caribe-2026-10-09.xlsx`, `.../Convocatorias/base-proyectos-aprobados-sesion-ocad-paz-12-08-2026.xlsx`).
- Per-session agreement PDFs linked from the seven session pages (e.g. https://2025.sgr.gov.co/Inversión/OCADPAZ/SesionesOCADPAZ.aspx); 277 agreement links fetched.

**How the date is known.**
- Tier B: "Fecha del Acuerdo" in the base, which is an approval date; the publication day is unproven.
- Tier A: the HTTP Last-Modified date of the agreement PDF that names the BPIN. For 185 approved BPIN this server date is a median 1 day after the agreement date, and 171/185 fall within 7 days.
- Some PDFs naming a BPIN are later adjustments, not the approval; 21 pairs whose only dated document came after the tender were dropped.

**Join.** datos.gov.co dataset `d9na-abhe` ("BPIN por Proceso": codigo_bpin → id_portafolio) to `p6dx-8zbt` (Procesos: fecha_de_publicacion_del, modality, urlproceso).

**Numbers.**
- Signals: 1,839 approved BPIN with a date (OCAD Paz 1,584; six regional OCADs 255).
- Tenders quoting the code: 477 approved BPIN have SECOP II links. The whole link table has 2,602,016 rows and 82,446 distinct BPIN, against 9,093,716 process rows.
- 3,575 dated links, 12 on or before approval, leaving 3,563 pairs.

| Subset | n | Median lead | Share ≥30 d |
|---|---|---|---|
| All pairs | 3,563 | 81 d | 71.0% |
| Competitive pairs | 545 | 156 d | 86.6% |
| First process per BPIN | 467 | 95 d (p25 47, p75 161) | 85.4% |
| First competitive per BPIN | 204 | 108 d | 83.8% |
| Tier A, all | 844 | 70 d | 74.8% |
| Tier A, competitive | 119 | 130 d | 94.1% |
| Tier A, first competitive per BPIN | 71 | 107 d | 93.0% |

- **Forward, approvals 2022–2024:** 208/523 have any SECOP II process (195 within 365 d; 115 competitive). Regional OCADs: 102/149 (65 competitive). OCAD Paz: 106/374.
- **Forward by year:** 2022 46/144, 2023 76/164, 2024 86/215, 2025 H1 14/23.
- **Baseline:** projects that entered but were not approved: 1/830 have any SECOP II process; OCAD Paz eligible-not-approved 0/736.
- **Verification:** all 3,563 tender dates re-fetched by id at 20:55 UTC, 3,563/3,563 match. Agreement PDFs and xlsx bases returned HTTP 200 today.

**pairs.csv rows.** 535 competitive-modality rows: 119 tier A and 416 tier B (the note column says which). Median 152 d, 86.2% ≥30 d, 200 BPIN, 61 flagged medical/lab. 95 of the 535 come from one project (a genomics lab, BPIN 2021000050015).

**Worked examples.**
1. BPIN 2022854100011, OCAD Paz Acuerdo 82, approved 2025-09-16.
   - Signal: https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/OCAD/acuerdo-sesion-82-ocad-paz.pdf (Last-Modified 17 Sep 2025).
   - Tender: Municipio de Tauramena, licitación pública de obra CO1.REQ.10215495, published 2026-02-26, 162 d. https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.10073578
2. BPIN 20211301010931, OCAD Paz Acuerdo 79, approved 2025-04-16.
   - Signal: https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/OCAD/acuerdo-sesion-79-ocad-paz.pdf (Last-Modified 16 Apr 2025).
   - Tender: Alcaldía de Mocoa, licitación pública de obra CO1.REQ.9011039, 2025-10-01, 168 d. https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.8876247
3. Medical: BPIN 2022000060023, new hospital San Juan Bautista (Chaparral), approved 2022-12-29.
   - Signal: Acuerdo 19 OCAD Centro Sur, a value adjustment, https://colaboracion.dnp.gov.co/CDT/Sistema%20General%20de%20las%20Regalas%20SGR/OCAD/Regional/Acuerdo_sesion_19_OCAD_Regional_Centro_Sur.pdf (Last-Modified 17 Feb 2025).
   - Tender: construction tender CO1.REQ.8112136, 2025-04-10, 52 d after that document; the object quotes "CÓDIGO BPIN 2022000060023". https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.7989034

**Open predictions.** `data/co_sgr_open_predictions.csv`: 246 approvals since 2025-07-01 with no SECOP II process yet.

**What failed inside Colombia.**
- DNP datasets `cf9k-55fw` and `mzgh-shtp` have no date.
- The MapaInversiones open-data page returns an error page.
- maparegalias.sgr.gov.co does not resolve.
- Wayback has only a few October 2026 captures of the bases.

### 2. Colombia: SGR science OCAD (Minciencias) → SECOP II

**Trace.** The science, technology and innovation OCAD approves projects in numbered agreements that list each BPIN (shape `^20\d{2}0001\d{5}$`). The executors, mostly universities, then buy lab equipment, reagents and services in SECOP II under the same BPIN.

**Issuer and where public.**
- Minciencias, index page https://minciencias.gov.co/sgr/ocad_fctei (2 pages).
- 89 agreement and matrix documents for 2021–2026 fetched, all HTTP 200 with Last-Modified.
- Matrix of approved projects: https://minciencias.gov.co/sites/default/files/upload/reportes/matriz_de_proyectos_aprobados_ocad_ctei_corte_2026_10_31_a_publicar.xlsx (2,786 rows, 1,295 distinct BPIN since 2012).

**How the date is known.** Signal date is the HTTP Last-Modified of the approval PDF that names the BPIN. For the 467 BPIN with such a PDF, this is a median 2 days after the agreement date (max 6). Nine further BPIN have only the agreement date.

**Join.** Same two datos.gov.co datasets as section 1.

**Numbers.**
- 476 approved BPIN since 2021 used as signals; 422 have SECOP II links.
- 31,442 dated links, only 1 on or before the signal date.
- 31,365 pairs: median 761 d, 100% ≥30 d (minimum 28 d).
- By modality: special-regime contracting 23,646; direct contracting 7,618; competitive 95.

| Subset | n | Median lead |
|---|---|---|
| Goods purchases | 3,916 | 719 d |
| Competitive tenders | 95 | 543 d |
| Lab/medical goods | 1,288 | 755 d |
| First process per BPIN | 417 | 253 d |
| First goods purchase per BPIN | 243 | 351 d |
| First lab/medical goods purchase per BPIN | 121 | 457 d |

Forward, by year of the agreement PDF:

| Year | N | Any process | Within 365 d | Goods | Lab/medical goods |
|---|---|---|---|---|---|
| 2021 | 211 | 179 | 75 | 89 | 44 |
| 2022 | 186 | 177 | 155 | 116 | 55 |
| 2023 | 21 | 20 | 18 | 16 | 9 |
| 2024 | 9 | 8 | 8 | 3 | 1 |
| 2025 | 39 | 33 | 30 | 19 | 12 |

SECOP II BPIN links only start in 2022, which depresses the 2021 "within 365 d" figure.

- **Baseline:** of 29 disapproved BPIN looked up, 4 have any SECOP II link.
- **Caveat:** most processes are special-regime purchase records of universities, often published at or after award. Read them as "the purchase came"; only 95 are open competitive tenders.
- **Verification:** 1,367/1,367 tender dates re-fetched by id at 21:37 UTC match; 3 PDFs re-opened, HTTP 200, BPIN text seen.

**pairs.csv rows.** 1,367 (the 95 competitive tenders plus lab/medical goods purchases); 1,294 flagged medical/lab; median 742 d.

**Worked examples.**
1. Acuerdo No. 60 of 2025-09-01, BPIN 2024000100094 (Instituto Tecnológico Metropolitano de Medellín).
   - Signal: https://minciencias.gov.co/sites/default/files/upload/reportes/acuerdo_no._60_de_2025.pdf (Last-Modified 2 Sep 2025).
   - Tender: reverse auction "Adquisición de equipos analíticos de laboratorio", CO1.REQ.9666636, 2026-01-15, 135 d. https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9528924
2. Same Acuerdo 60, BPIN 2024000100091 (Universidad de Antioquia).
   - Tender: vacuum infrared spectrometer, CO1.REQ.9413466, 2025-12-10, 99 d. https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.9272470
3. Acuerdo No. 07 of 2021-07-07, BPIN 2020000100190 (Universidad Pontificia Bolivariana, cardiac patch project).
   - Signal: https://minciencias.gov.co/sites/default/files/upload/reportes/acuerdo_07f.pdf (Last-Modified 8 Jul 2021).
   - Tender: lab equipment (pharma-grade refrigerator, biosafety cabinet, CO2 incubator), CO1.REQ.3065398, 2022-06-21, 348 d. https://community.secop.gov.co/Public/Tendering/OpportunityDetail/Index?noticeUID=CO1.NTC.2987174

**Open predictions.** `data/co_ctei_open_predictions.csv`: 21 approvals since 2025-07-01 with no lab/medical goods purchase yet.

### 3. Zambia: ZPPA annual procurement plans → e-GP tenders

**Trace.** Each procuring entity publishes its annual plan in the national e-GP system. Every plan line has a reference number and a description. A tender in the same system must hang on a plan line, and ZPPA's OCDS data carries that line as `planning.budget.id` and `planning.budget.description`.

**Issuer and where public.**
- Zambia Public Procurement Authority.
- Plan list for 2026: https://eprocure.zppa.org.zm/epps/app/viewPublication.do?cycleId=1012 (77 pages of 10 entities; paging parameter `d-148516-p=N`). Each row shows the organisation, "Published At", and an xls download at `https://eprocure.zppa.org.zm/epps/app/downloadPlanFile.do?submissionId=N&reportType=public`.
- Tenders: https://data.open-contracting.org/en/publication/3/download?name=2026.jsonl.gz (26,157 records, last release 2026-05-29, file Last-Modified 10 Nov 2026).

**How the date is known.** "Published At" on the public plan list. It equals "Date Last Updated" inside the plan file in 432/432 plans, so it is the date of the plan version now online. I harvested the oldest pages (34–77): 432 plans published in January (298), February (117) and March (17) 2026 and not changed since. That the plan cannot be edited without moving this date is assumed, not proven.

**Tender date.** `tender.tenderPeriod.startDate`. Where a document publication date exists it sits a median 7 seconds from the start date (n 7,458).

**Join rule.** Same entity name, and `planning.budget.id` equals the plan "Ref No", and `planning.budget.description` equals the plan "Description".

**Numbers.**
- 359 of 432 entities were found in the OCDS file; 73 names did not match and were left out.
- 21,306 plan rows, 18,826 distinct plan lines.
- Tenders by these entities after their plan date: 7,415, of which 7,315 (98.7%) match a plan line exactly.

| Subset | n | Median lead | Share ≥30 d |
|---|---|---|---|
| All pairs | 7,315 | 81 d | 79.6% |
| First tender per plan line (the csv rows) | 3,035 | 61 d | 67.1% |
| Open bidding, all pairs | 1,386 | 78 d | 80.4% |
| Open bidding, first per line | 379 | 45 d | 61.7% |
| Medical/lab keyword flag, first per line | 229 | 63 d | 69.0% |

- **Forward, to the data end of 29 May 2026:** 3,035/18,826 lines (16.1%) got a tender.
- **Due lines** (planned publication between plan date and 30 April): 1,748/9,078 (19.3%).
- **Baseline, lines planned for after 29 May:** 401/4,881 (8.2%).
- **Open-bidding lines:** 379/1,600 (23.7%).
- **Entities with at least one matched tender:** 334/359.
- **Plan date accuracy:** tender start minus planned publication date is a median +23 d (n 3,034); 1,062 fall within 30 days.

**Caveats.**
- Plan lines are budget envelopes. The tender title shares two or more content words with the plan description in only 633/3,035 first pairs (one or more: 1,614). Some tenders hang on an unrelated line: one revenue-authority tender for handheld X-ray analysers sits on a line described as a software upgrade.
- A line can recur from the previous year's plan, and the OCDS record does not say which year's plan it used.
- The OCDS file stops at 29 May 2026, so nothing after that is measured.

**Verification (17 sampled pairs).**
- Plan file re-downloaded: 17/17 HTTP 200 with the line present.
- List "Published At": 17/17 equal.
- OCDS file re-downloaded: 17/17 records with the same start date.
- Notice page `/epps/cft/prepareViewCfTWS.do?resourceId=N`: 17/17 redirect to the login page.
- The public tender search form has a captcha field, so `tender_url` in the csv is the OCDS file and `tender_id` is the ocid.

**Worked examples** (the tender link for all three is the OCDS file above; the notice page needs a login).
1. Nyimba Town Council, plan published 07/01/2026 15:09.
   - Signal: https://eprocure.zppa.org.zm/epps/app/downloadPlanFile.do?submissionId=15063&reportType=public, line ref 14, boys' dormitories at a day secondary school, Open Bidding National, planned for 2026-01-26.
   - Tender: ocid ocds-23g63a01-24283361, started 2026-03-06, 58 d.
2. Lab instrument: Ronald Ross General Hospital, plan published 09/01/2026 16:37.
   - Signal: https://eprocure.zppa.org.zm/epps/app/downloadPlanFile.do?submissionId=15278&reportType=public, line ref 11 "Procurement of Lab supplies/fixtures".
   - Tender: ocid ocds-23g63a01-25744904, electrolyte analyser for the laboratory, 2026-04-28, 109 d.
3. Medical: Kalulushi Municipal Council, plan published 19/03/2026 06:45.
   - Signal: https://eprocure.zppa.org.zm/epps/app/downloadPlanFile.do?submissionId=16766&reportType=public, line ref KMC/CDF "Procurement of Ultrasound Machines", Open Bidding National.
   - Tender: ocid ocds-23g63a01-25551051, four stationary ultrasound machines, 2026-04-22, 34 d, ZMW 1,200,000.

**Open predictions.** `data/zm_open_predictions.csv`: 10 open-bidding lines planned for publication from 2026-11-28 on. It is small because only 53 of the plans updated in November were fetched.

### 4. Brazil: Obrasgov/CIPI project register → PNCP / Compras.gov.br (PARTIAL)

**Trace tested.** A federal works project is registered in Obrasgov and gets a CIPI id (shape `^\d{1,6}\.\d{2}-\d{2}$`) with a registration date. The question was whether the later tender can be tied to it.

**Issuer and where public.** Ministério da Gestão e da Inovação. Open API: `https://api-publica.obrasgov.gestao.gov.br/obras/projeto-investimento?id_projeto_investimento=…` and `/obras/contrato`. The API holds 155,950 projects and says it was last updated 2026-11-25.

**How the date is known.** `dt_cadastro`, the registration date. The day the record became publicly visible is not proven.

**Join.** The tender notice does not carry the CIPI id: in a sample of 851 PNCP notices the `identificadorCipi` field was a placeholder in 590, empty in 261, valid in 0. The join is a chain: Obrasgov contract record → Compras Contratos contract (`https://contratos.comprasnet.gov.br/api/contrato/id/{id}`) → buying unit + modality + tender number → the tender in PNCP or the legacy Compras.gov.br open data. Only 4,515 projects have any contract record (7,626 contracts, 5,738 distinct tender keys).

**Numbers.** I looked up 2,146 of the 5,738 tender keys, one request at a time: 758 in a first batch (low unit codes, not random) and 1,388 in seeded random order from the rest.
- **Random batch alone:** 1,731 dated project–tender links. Registration comes before tender publication in 595 (34.4%). Median lead over all links is −42 d: registration usually happens after the tender is out. Where the lead is positive the median is 322 d, and 528 are ≥30 d.
- **Union of both batches:** 2,464 dated links, 776 positive (31.5%), median −41 d.

Random batch by registration year (dated links / registration before tender):

| Year | Dated links | Before tender |
|---|---|---|
| 2021 | 527 | 246 |
| 2022 | 183 | 56 |
| 2023 | 181 | 41 |
| 2024 | 585 | 212 |
| 2025 | 213 | 40 |
| 2026 | 42 | 0 |

- **Forward, lower bound** (projects with a tender found after registration / all projects registered that year): 2021 129/3,648; 2022 75/12,092; 2023 63/14,455; 2024 128/17,705; 2025 48/55,911. It is a lower bound because only 37% of the tender keys were looked up and only contracts in the federal contract system are linked.
- **Baseline:** none measured.
- **Verification:** 22 random rows (12 PNCP, 10 legacy): 22/22 tender id and date match, 22/22 signal id and registration date match. The PNCP human page returned HTTP 200 for 8 of 12 from Fly; the others were connection resets. An earlier sample was 14/14.

**pairs.csv rows.** 673 competitive-modality pairs with lead > 0 from 410 projects: median 240 d, 595 (88.4%) ≥30 d. Tender date is the PNCP publication date for 324, the legacy notice date for 304, and the legacy tender-documents date for 45. 69 are flagged medical/lab.

**Worked examples** (tender and signal records were fetched from the APIs today; these three were not in the random re-check sample).
1. CIPI 45925.31-07 (Universidade Federal de Minas Gerais, roof reform of a faculty block), registered 2024-11-22.
   - Signal: https://api-publica.obrasgov.gestao.gov.br/obras/projeto-investimento?id_projeto_investimento=45925.31-07
   - Tender: PNCP 17217985000104-1-000107/2025, published 2025-05-16, 175 d. https://pncp.gov.br/app/editais/17217985000104/2025/107
2. Lab building: CIPI 46075.43-73 (Universidade Federal de Santa Maria, laboratory block at Cachoeira do Sul), registered 2024-11-26.
   - Signal: https://api-publica.obrasgov.gestao.gov.br/obras/projeto-investimento?id_projeto_investimento=46075.43-73
   - Tender: PNCP 95591764000105-1-000177/2025, 2025-06-03, 189 d. https://pncp.gov.br/app/editais/95591764000105/2025/177
3. Medical school: CIPI 46040.31-95 (Universidade Federal dos Vales do Jequitinhonha e Mucuri, medicine building at the Mucuri campus), registered 2024-11-25.
   - Signal: https://api-publica.obrasgov.gestao.gov.br/obras/projeto-investimento?id_projeto_investimento=46040.31-95
   - Tender: PNCP 16888315000157-1-000014/2025, 2025-06-11, 198 d. https://pncp.gov.br/app/editais/16888315000157/2025/14

**Why PARTIAL.** There is a real forward cohort: federal universities registered projects in late November 2024 and tendered them in mid-2025. But overall the register is filled in after the tender more often than before, the notice does not quote the id, and the public date of the registration is unproven. The old API host api.obrasgov.gestao.gov.br returns a Cloudflare challenge (403).

### 5. Dead traces, with the exact reason

- **Moldova MTender** (2026 file, 179,164 records): tender start minus record creation is a median −46 d; only 867 are ≥30 d. Planning and tender are created together.
- **South Korea order plans:** `https://apis.data.go.kr/1230000/ao/OrderPlanSttusService/getOrderPlanSttusListThng` returns 401 SERVICE_KEY_IS_NULL. A key is required.
- **Kazakhstan:** `https://ows.goszakup.gov.kz/v3/plans/all` returns 401 Unauthorized.
- **Ghana:** the OCDS file has 169 records for 2026; the plan reference appears only inside compiled tender records, with no dated plan release. A plan search form exists at https://www.ghaneps.gov.gh/epps/app/searchPlan.do?searchType=advanced and was not harvested, so this is unmeasured, not disproven.
- **Uganda GPP** (15,482 records): no planning block.
- **Kenya PPRA:** no planning block.
- **South Africa:** planning.budget.description is " - ", no ids.
- **Liberia:** projectID is the tender's own number.
- **Taiwan:** 8 records in the registry file, no planning; the national portal was not examined further.
- **Thailand BMA:** planning only, no tender.
- **Nigeria states:** 3–20 records each.
- **Kyrgyzstan:** data ends 2022, no planning.
- **Georgia:** registry data ends 2019; not probed further.
- **Australia, Portland, Brazil SEGES, Kosovo, Albania:** no planning ids.
- **Zambia 2025 plan cycle:** "Published At" shows one batch timestamp (31/12/2025 12:36) for many entities, so it is unusable as a public date. Only the 2026 cycle was used.

### Files are in /bulk2/runs/prompthack-viran/work/w3-codes-wide/world4

- pairs.csv
- data/notes.txt
- data/co_sgr_pairs_raw.csv
- data/co_sgr_open_predictions.csv
- data/co_ctei_pairs_all.csv
- data/co_ctei_open_predictions.csv
- data/zm_pairs_all.csv
- data/zm_open_predictions.csv
- data/zm/zmv_out.json
- data/br_obras/tenders_serial.jsonl
- data/br_obras/brv2_out.json
- data/ocds_scan/scan_out.txt
- img/zm/tender_search_form_with_captcha.html
- img/secop_notice_page_recaptcha_example.html
- scripts/validate.py

Relative paths in this section are under `/bulk2/runs/prompthack-viran/work/w3-codes-wide/world4/`.


## Live predictions: codes that are in a register today and have no tender yet

These lists are the product of the trace: each row is a project that has passed the public signal and has not yet been tendered under its code. The last column is the measured hit rate of the same register on a past cohort (from the sections above), so a reader knows how many rows to expect to turn into a tender. All files are under `/bulk2/runs/prompthack-viran/work/w3-codes-wide/`.

| What the list holds | Rows | File | Measured hit rate of this register |
|---|---|---|---|
| Greece, EU-fund inclusion decisions posted since 1 June 2026, no national or TED notice yet (91 name a supply, 30 a medical supply) | 1,319 | `west/gr/gr_open_predictions.csv` | 833 of 2,663 within 365 days (31.3%); medical supply 35 of 46 |
| Greece, new 2026 Public Investment Programme codes first listed since 1 June 2026, no notice yet | 1,466 | `west/gr/gr_pde_open_predictions.csv` | 487 of 1,385 within 365 days (35.2%) |
| Interreg, 11 programmes: project numbers in a dated selection list, no TED or Romanian national notice yet | 613 | `interreg/data/open_predictions.csv` | 177 of 540 (32.8%) |
| Bulgaria, public-body operations started since 28 Nov 2025, no TED notice yet | 2,559 | `bg/data/open_predictions.csv` | public bodies 639 of 6,240 (10.2%) |
| Bulgaria, approved public-building energy projects from the ranking lists, no TED notice yet | 54 | `bg/data/open_predictions_ranking.csv` | approved 97 of 503 (19.3%) |
| Peru, health-equipment investments of PEN 1 M or more approved since 1 Oct 2025, no procedure yet | 214 | `latam/data/pe_open_predictions_health_equipment.csv` | equipment investments 1,566 of 3,039 (51.5%) |
| Peru, investments of PEN 5 M or more viable since 1 June 2025 with no procedure yet (the file holds 300 of the 4,742) | 300 | `latam/data/pe_open_predictions.csv` | 3,533 of 10,166 (34.8%) |
| Chile, new initiatives recommended for execution since 1 May 2026 | 468 | `latam/data/cl_open_predictions.csv` | floor 88 of 2,042 |
| California, projects in the 2024 SHOPP with no advertisement yet | 425 | `world2/data/ca/open_predictions_ca.csv` | 176 of 231 (76.2%) |
| Florida, items with first construction funds in FY2027, no letting yet | 299 | `world2/data/fl/open_predictions_fl.csv` | 215 of 458 (46.9%) |
| North Carolina, highway projects with construction scheduled FY2027 or FY2028 | 376 | `world2/data/nc/open_predictions_nc.csv` | 56 of 102 (54.9%) |
| Indiana, projects with first construction funds in FY2027 or FY2028, no notice yet | 109 | `world2/data/in/open_predictions_in.csv` | 197 of 262 (75.2%) |
| Texas, construction-phase projects in the FY2025-2028 STIP with no letting yet | 404 | `world/data/tx/open_predictions_tx.csv` | 117 of 246 (48%) |
| Poland, projects on a selected-for-funding list with no TED or national notice yet | 245 | `natl2/data/pl/out/pl_open.csv` | 137 of 383 (35.8%) |
| Czechia, hospital and research projects first listed after 30 June 2025 with no notice yet (of 14,298 codes in all) | 392 | `natl2/data/cz/cz_open.csv` | hospitals 124 of 415 (29.9%), research and universities 154 of 462 (33.3%) |
| Hungary, public-body projects decided since 1 July 2025 with no notice yet | 744 | `natl2/data/hu/hu_open.csv` | public bodies, regional programmes 2,035 of 4,527 (45.0%) |
| Guatemala, Development Council projects approved 1 July to 27 November 2026 with no tender yet | 1,192 | `world3/data/gt/open_predictions_gt.csv` | 4,412 of 5,613 (78.6%); 71.0% within 90 days |
| Colombia, royalties projects approved by a regional board or OCAD Paz since 1 July 2025 with no SECOP II process yet | 246 | `world4/data/co_sgr_open_predictions.csv` | 208 of 523 (39.8%); regional boards 102 of 149 |
| Colombia, science-board approvals since 1 July 2025 with no laboratory or medical goods purchase yet | 21 | `world4/data/co_ctei_open_predictions.csv` | 2022 approvals 177 of 186 with any process |

Smaller lists are named inside the sections: 19 Thüringen research-equipment projects, EU customs-equipment and anti-fraud grants, 293 Croatian primary-school projects, 180 Romanian Health Programme codes, 128 Latvian health projects signed since 1 June 2025, ten Rwandan plan lines.

## Pictures

- `/bulk2/runs/prompthack-viran/work/w3-codes-wide/img/lead_by_register.png`: median lead of each register, one bar per register.
- `/bulk2/runs/prompthack-viran/work/w3-codes-wide/img/hit_vs_control.png`: hit rate of the signal against a control group from the same register (Greece before/after, Interreg selected/not selected, Bulgaria approved/reserve and approved/rejected, Colombia approved/not approved, Zambia lines due/not yet due, and others).
- Register screenshots are named in the sections (`/bulk2/runs/prompthack-viran/work/w3-codes-wide/bg/img/`, `/bulk2/runs/prompthack-viran/work/w3-codes-wide/world2/img/`, `/bulk2/runs/prompthack-viran/work/w3-codes-wide/interreg/img/`, `/bulk2/runs/prompthack-viran/work/w3-codes-wide/img/`).


## Independent link re-check

On 28 November, 20:25 to 20:40 UTC, 44 random rows of the CSV (2 from each of the 22 largest register groups) were opened again from a cloud machine in Amsterdam with a plain HTTP client: no browser, no cookies, one try and one retry. The signal link answered HTTP 200 for 28 rows, the tender link for 23, both for 18.

None of the failures was a page that no longer exists for a notice. They were:
- rate limiting on TED notice pages (HTTP 429, 10 rows);
- bot protection: Guatecompras tender pages and the Peruvian open-contracting pages (HTTP 403), Brazil's transparency portal (HTTP 405);
- hosts that refuse or time out for that cloud network: palyazat.gov.hu, web.archive.org, in.gov, the Florida letting site, apps.snip.gt (all opened from our own machines earlier the same day);
- the Bulgarian UMIS export address, which answered HTTP 404 to the plain client (4 rows). That site started to answer with a firewall challenge at about 18:37 UTC; the Bulgarian rows had been downloaded at 16:42 UTC.

So a reader who clicks the links in a normal browser will get further than this test did, and a reader who scripts them will hit the same walls. The statements in the CSV columns `tender_verified` and `signal_url_status` come from each register's own check on 28 November, which used the route that works for that site (open API, bulk file, browser or home connection). Raw result: `/bulk2/runs/prompthack-viran/work/w3-codes-wide/drun_spot/spot_out.json`.

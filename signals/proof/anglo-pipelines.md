# UK (and Anglo) statutory pipeline notices joined to the tender by exact identifier

Written 2026-11-28 by the anglo-pipelines researcher. Everything checked on 2026-11-28 unless marked "not checked".

## Verdict
**PROVEN for the UK (England, Wales, Northern Ireland bodies on Find a Tender); PARTIAL elsewhere.** The UK1 pipeline notice and the later UK4 tender notice share the same OCID, so the join is exact and needs no matching. For medical and laboratory CPV (33, 38): 484 pipeline lines, 108 followed by a tender notice with the same OCID, median 185 days. Conversion is 61% for NHS Supply Chain and 15% for other NHS bodies. **Viran already ingests these notices**: its sample has 21 Find a Tender "Pipeline notice" records under notice_type prior_info. The new parts are the exact OCID chain, the stated next-notice date with a measured slip, and a per-buyer confidence. Australia also has an exact link (the AusTender ATM names its "APP Reference"), but the publication dates of plan items are not dated, so no rate was measured there.

## Rule
1. **UK.** A Find a Tender notice of type UK1 (pipeline) or UK2/UK3 with CPV 33 or 38 and no UK4 yet means a tender notice with **the same OCID** is expected around `tender.communication.futureNoticeDate`. Expect the tender a median of 40 days **after** that stated date (n=103, 38% within ±30 days, 17% early). Confidence by buyer: NHS Supply Chain 61%, other buyers 27%, other NHS trusts and health bodies 15% (CPV 33/38 lines at least 6 months old). A line whose stated date is more than 90 days past with nothing filed is mostly dead (81 of 322 converted).
2. **Who to contact:** the contact point in the UK1 notice (`parties[buyer].contactPoint`, usually a category or procurement mailbox). For NHS Supply Chain, the named category tower (for example "Diagnostic and Capital Equipment"). Act before the stated date: UK2 market engagement usually opens between UK1 and UK4, and that is when the specification is written.

## Sources
- **Bulk data (used):** Open Contracting Data Registry, publication 41, "United Kingdom: Find a Tender Service", compiled OCDS releases per year: https://data.open-contracting.org/en/publication/41/download?name=2025.jsonl.gz and `...name=2026.jsonl.gz` (46 MB and 81 MB, retrieved 2026-11-28; the registry re-crawls weekly from the official API). 124,130 OCIDs, of which 92,045 carry at least one Procurement Act notice.
- **Fields:** `ocid`; `planning.documents[]` and `tender.documents[]` with `noticeType` (UK1 pipeline, UK2 preliminary market engagement, UK3 planned procurement, UK4 tender, UK5 transparency/direct award, UK6 contract award, UK7 contract details), `id` (notice number) and **`datePublished` (that is how the signal date is known: the official publication timestamp, also shown as "Published" on the notice page)**; `tender.communication.futureNoticeDate` (the buyer's stated date for the next notice); `tender.items[].additionalClassifications` (CPV); `tender.value`; `parties[]` (buyer, contact point, UK_CA_TYPE).
- **Original UK1 release (for the slip):** https://www.find-tender.service.gov.uk/api/1.0/ocdsReleasePackages/<notice-id>. The compiled record keeps only the latest futureNoticeDate, so the date stated at UK1 time is read from the UK1 release itself.
- **Notice pages:** https://www.find-tender.service.gov.uk/Notice/<notice-id>. They show "UK1: Pipeline notice", the OCID and "Published <date>". Checked by hand on 2026-11-28 for 025124-2025, 033869-2025, 058649-2026 and 058972-2026: same OCID, dates as in the table. FTS returns HTTP 403 to this box's datacenter IP, so they were fetched through the home-IP SOCKS proxy.
- **Viran dataset:** `/bulk2/runs/prompthack-viran/hf/notices.parquet`, source `uk_find_a_tender`: 172 prior_info rows (21 Pipeline, 39 Planned procurement, 112 Preliminary market engagement), 126 competition rows. The raw payload holds the OCID, so Viran could make the same join today.
- **Australia:** AusTender Annual Procurement Plans, e.g. https://www.tenders.gov.au/App/Show/4fdc9ea2-9dd7-b623-2ce6-67947907f0f0 (CSIRO) and its spreadsheet `/App/Download/<id>`. Fields: Agency Reference, Category (UNSPSC), Estimated Date of Approach to Market (quarter, with "Original:" when it moved), Status (As published / Amended / **To Market** / Withdrawn), ATMs, Last Updated. The ATM page has **"APP Reference"**, for example https://www.tenders.gov.au/Atm/Show/<id> for CSIRORFT2026013. The site blocks datacenter IPs (CloudFront 403), so pages were fetched via the home IP.

## Measured numbers (UK, CPV 33/38, Find a Tender, notices 2025-02-24 to 2026-11-28)
- **Pipeline lines (UK1), CPV 33/38:** 484. Followed by a UK4 tender notice with the same OCID: **108 (22%)**. Lines published before 2026-05-28 (at least 6 months to convert): 435, of which 103 (24%) have a UK4 and 105 have any later procurement notice (UK4/UK5/UK6/UK7).
- **Lead UK1 to UK4:** median **185 days** (p25 84, p75 271), n=108.
- **Slip against the buyer's own stated date** (UK4 date minus futureNoticeDate in the original UK1 release):
```
== slip (UK4 date minus date stated in the original UK1 release): n 103 median 40 p25 1 p75 87 within +-30d 39 within +-60d 58 early 18
```
  Buyers are optimistic: the tender typically lands about 6 weeks after the date they state. Use stated date +0 to +90 days as the window.
- **Confidence by buyer group** (CPV 33/38 UK1 lines published before 2026-05-28; columns: group, n, with UK4, % with UK4, with any later procurement notice):
```
('Other NHS / health bodies', 239, 36, 15.0, 36)
('Other buyers', 144, 39, 27.0, 40)
('NHS Supply Chain (SCCL)', 46, 28, 61.0, 29)
('Universities / research', 6, None, None, None)
```
- **By stated-date status** (all CPV 33/38 UK1 lines; columns: status, n, with UK4): ('no stated date', 20, None); ('stated date in future', 70, None); ('stated date passed <90d ago', 72, 27); ('stated date passed >90d ago', 322, 81)
- **Share of tenders that had a pipeline line first:** CPV 33/38 UK4 tender notices since 2025-02-24 from buyers that have ever filed a UK1: 587. Of these, **108 (18%)** had a UK1 with the same OCID first, and **277 (47%)** had a UK1, UK2 or UK3 first. Buyers that never filed a UK1: 503 tenders, 89 (18%) with a UK2 or UK3 first.
- **All CPV, all buyers:** 8,526 OCIDs carry a UK1. Per monthly cohort, 15-40% got a UK4 under the same OCID; see `measure.py` output.
- Cohorts: UK1 notices bunch at the statutory annual publication (May 2025: 4,063 of all UK1 notices; May 2026: 1,702) plus a trickle of updates.
- **Fuzzy add-on:** another 39 of the 435 lines old enough to judge got a tender from the same buyer under a *new* OCID with a similar title (Jaccard >= 0.5, `pairs_medlab.csv`, link type "same buyer + title", not hand-checked). Upper bound 142/435 = 33%.
- **Misses:** most of the 70-85% without a tender are framework call-offs, ESPO-style consortium renewals, or plans dropped. Universities hardly file UK1 notices (6 lines in CPV 33/38), so for university instruments this source is thin; see uk-research-equipment.md.

## Cases (24, all exact shared OCID; signal = UK1 publication date)
URL pattern: https://www.find-tender.service.gov.uk/Notice/<id>. "Slip" = UK4 date minus the date the UK1 notice itself stated; "not fetched" = the UK1 release was not pulled.

| # | Buyer, object (CPV) | Pipeline notice UK1 (signal) | Stated tender date in UK1 | Tender notice UK4 | Days UK1 to UK4 | Slip vs stated | Link |
|---|---|---|---|---|---|---|---|
| 1 | Queen's University Belfast: 260114 - The Supply, Delivery, Installation, Commissioning and Maintenance of a High-Resolution Digital Pathology Scanner, including ancillary/consumables Items. (33100000) | 2026-06-22 [058649-2026](https://www.find-tender.service.gov.uk/Notice/058649-2026) | 2026-06-23 | 2026-06-23 [058972-2026](https://www.find-tender.service.gov.uk/Notice/058972-2026) | 1 | 0 d | exact shared OCID ocds-h6vhtk-06ba66 |
| 2 | Mid and South Essex NHS Foundation Trust: Southend Day Surgery Unit Managed Services Operator (31211110, GBP 85.4m) | 2025-05-23 [025838-2025](https://www.find-tender.service.gov.uk/Notice/025838-2025) | 2025-06-02 | 2025-06-02 [028990-2025](https://www.find-tender.service.gov.uk/Notice/028990-2025) | 10 | 0 d | exact shared OCID ocds-h6vhtk-05041d |
| 3 | SUPPLY CHAIN COORDINATION LIMITED: Angiography, Hybrid Theatres, Capital Equipment, Related Accessories and Services (33100000, GBP 600.0m) | 2025-05-22 [025124-2025](https://www.find-tender.service.gov.uk/Notice/025124-2025) | 2025-05-29 | 2025-06-19 [033869-2025](https://www.find-tender.service.gov.uk/Notice/033869-2025) | 28 | 21 d | exact shared OCID ocds-h6vhtk-051ea6 |
| 4 | NHS Blood and Transplant: Red Cell Genotyping (PA2023) (33000000, GBP 2.0m) | 2025-05-22 [025155-2025](https://www.find-tender.service.gov.uk/Notice/025155-2025) | 2025-10-08 | 2025-08-01 [045100-2025](https://www.find-tender.service.gov.uk/Notice/045100-2025) | 71 | -68 d | exact shared OCID ocds-h6vhtk-051ec0 |
| 5 | NHS Blood and Transplant: Supply and Support of HLA Rapid Typing Systems (PA23) (33100000, GBP 2.1m) | 2025-05-22 [024604-2025](https://www.find-tender.service.gov.uk/Notice/024604-2025) | 2026-01-02 | 2025-08-01 [045335-2025](https://www.find-tender.service.gov.uk/Notice/045335-2025) | 71 | -154 d | exact shared OCID ocds-h6vhtk-051d08 |
| 6 | Mid South Essex NHS Foundation Trust: Anatomical Pathology Automation (33124100, GBP 33.3m) | 2025-05-21 [024023-2025](https://www.find-tender.service.gov.uk/Notice/024023-2025) | 2025-06-06 | 2025-08-06 [046453-2025](https://www.find-tender.service.gov.uk/Notice/046453-2025) | 77 | 61 d | exact shared OCID ocds-h6vhtk-051b20 |
| 7 | NHS Blood and Transplant: Supply and Maintenance of Donation Equipment (33192300, GBP 6.9m) | 2025-05-22 [024895-2025](https://www.find-tender.service.gov.uk/Notice/024895-2025) | 2025-06-15 | 2025-08-13 [048439-2025](https://www.find-tender.service.gov.uk/Notice/048439-2025) | 83 | 59 d | exact shared OCID ocds-h6vhtk-04f829 |
| 8 | Defence Equipment and Support: Explosive Material Identification Procurement Project (38433300, GBP 8.0m) | 2025-05-09 [020053-2025](https://www.find-tender.service.gov.uk/Notice/020053-2025) | 2025-08-01 | 2025-08-01 [045386-2025](https://www.find-tender.service.gov.uk/Notice/045386-2025) | 84 | 0 d | exact shared OCID ocds-h6vhtk-050fb0 |
| 9 | SUPPLY CHAIN COORDINATION LIMITED: Respiratory Solutions (33100000, GBP 131.0m) | 2025-05-22 [025190-2025](https://www.find-tender.service.gov.uk/Notice/025190-2025) | 2025-07-04 | 2025-09-29 [060693-2025](https://www.find-tender.service.gov.uk/Notice/060693-2025) | 130 | 87 d | exact shared OCID ocds-h6vhtk-051edd |
| 10 | Ministry of Defence: Provision of Armed Forces Compulsory Drug Testing (38434000, GBP 15.0m) | 2025-05-19 [022814-2025](https://www.find-tender.service.gov.uk/Notice/022814-2025) | 2025-07-19 | 2025-10-10 [063967-2025](https://www.find-tender.service.gov.uk/Notice/063967-2025) | 144 | 83 d | exact shared OCID ocds-h6vhtk-051776 |
| 11 | SUPPLY CHAIN COORDINATION LIMITED: Patient Temperature Management 2027 (33140000, GBP 150.0m) | 2025-09-25 [059907-2025](https://www.find-tender.service.gov.uk/Notice/059907-2025) | 2026-01-02 | 2026-03-17 [024047-2026](https://www.find-tender.service.gov.uk/Notice/024047-2026) | 173 | 74 d | exact shared OCID ocds-h6vhtk-05a29a |
| 12 | Norfolk County Council: Norfolk Coroner Post Mortem CT Scanning Service (33115100, GBP 20.0m) | 2025-05-24 [027285-2025](https://www.find-tender.service.gov.uk/Notice/027285-2025) | 2025-08-28 | 2025-11-24 [076435-2025](https://www.find-tender.service.gov.uk/Notice/076435-2025) | 184 | 88 d | exact shared OCID ocds-h6vhtk-04f8ee |
| 13 | SUPPLY CHAIN COORDINATION LIMITED: Medical Electrodes, CTG Monitoring and Gels (33121100, GBP 14.0m) | 2026-04-21 [036054-2026](https://www.find-tender.service.gov.uk/Notice/036054-2026) | 2026-10-22 | 2026-10-22 [099871-2026](https://www.find-tender.service.gov.uk/Notice/099871-2026) | 184 | 0 d | exact shared OCID ocds-h6vhtk-068746 |
| 14 | SUPPLY CHAIN COORDINATION LIMITED: Clinical and Pathology Microscopes and Related Accessories and Services 2026 (33100000, GBP 83.0m) | 2025-10-31 [070203-2025](https://www.find-tender.service.gov.uk/Notice/070203-2025) | 2026-02-19 | 2026-05-13 [044040-2026](https://www.find-tender.service.gov.uk/Notice/044040-2026) | 194 | 83 d | exact shared OCID ocds-h6vhtk-05d852 |
| 15 | SUPPLY CHAIN COORDINATION LIMITED: In-Vitro Diagnostics, Point of Care Testing & Pathology Services Project_1717 (33124100, GBP 703.1m) | 2026-03-13 [023200-2026](https://www.find-tender.service.gov.uk/Notice/023200-2026) | 2026-09-16 | 2026-10-22 [100209-2026](https://www.find-tender.service.gov.uk/Notice/100209-2026) | 223 | 36 d | exact shared OCID ocds-h6vhtk-066a54 |
| 16 | SUPPLY CHAIN COORDINATION LIMITED: Dental Equipment, Consumables & Solutions (33110000, GBP 338.4m) | 2026-01-29 [008201-2026](https://www.find-tender.service.gov.uk/Notice/008201-2026) | 2026-07-22 | 2026-09-17 [088191-2026](https://www.find-tender.service.gov.uk/Notice/088191-2026) | 231 | 57 d | exact shared OCID ocds-h6vhtk-06125f |
| 17 | SUPPLY CHAIN COORDINATION LIMITED: Pulse Oximetry, Capnography and Related Monitoring Technologies (33140000, GBP 250.0m) | 2026-02-23 [016226-2026](https://www.find-tender.service.gov.uk/Notice/016226-2026) | 2027-10-06 | 2026-10-22 [099985-2026](https://www.find-tender.service.gov.uk/Notice/099985-2026) | 241 | -349 d | exact shared OCID ocds-h6vhtk-065a78 |
| 18 | SUPPLY CHAIN COORDINATION LIMITED: Diagnostic and Capital Equipment and Related Accessories and Services (31211110, GBP 4,325.8m) | 2026-01-29 [008207-2026](https://www.find-tender.service.gov.uk/Notice/008207-2026) | 2026-09-11 | 2026-09-28 [091367-2026](https://www.find-tender.service.gov.uk/Notice/091367-2026) | 242 | 17 d | exact shared OCID ocds-h6vhtk-061262 |
| 19 | SUPPLY CHAIN COORDINATION LIMITED: Cardiac and Pulmonary Diagnostics and Exercise (Stress) Testing Solutions (33100000, GBP 76.7m) | 2025-05-30 [028670-2025](https://www.find-tender.service.gov.uk/Notice/028670-2025) | 2026-01-06 | 2026-02-10 [012136-2026](https://www.find-tender.service.gov.uk/Notice/012136-2026) | 256 | 35 d | exact shared OCID ocds-h6vhtk-052960 |
| 20 | SUPPLY CHAIN COORDINATION LIMITED: Infusion Pumps, Administration Sets and Associated Products 2026 (33100000, GBP 324.0m) | 2025-05-22 [025119-2025](https://www.find-tender.service.gov.uk/Notice/025119-2025) | 2025-09-24 | 2026-02-02 [009171-2026](https://www.find-tender.service.gov.uk/Notice/009171-2026) | 256 | 131 d | exact shared OCID ocds-h6vhtk-051ea3 |
| 21 | SUPPLY CHAIN COORDINATION LIMITED: External Defibrillation Equipment, Consumables and Support Services (33140000, GBP 160.0m) | 2026-01-29 [008202-2026](https://www.find-tender.service.gov.uk/Notice/008202-2026) | 2026-08-30 | 2026-10-16 [097737-2026](https://www.find-tender.service.gov.uk/Notice/097737-2026) | 260 | 47 d | exact shared OCID ocds-h6vhtk-061260 |
| 22 | Sellafield Limited: Provision of Laboratory Consumables and Chemicals (24000000, GBP 7.7m) | 2025-11-18 [074715-2025](https://www.find-tender.service.gov.uk/Notice/074715-2025) | 2026-03-03 | 2026-08-21 [079790-2026](https://www.find-tender.service.gov.uk/Notice/079790-2026) | 276 | 171 d | exact shared OCID ocds-h6vhtk-05e32d |
| 23 | SUPPLY CHAIN COORDINATION LIMITED: Total Cardiology and Vascular Solutions (33000000, GBP 9,424.2m) | 2025-05-22 [024848-2025](https://www.find-tender.service.gov.uk/Notice/024848-2025) | 2026-01-28 | 2026-03-18 [024865-2026](https://www.find-tender.service.gov.uk/Notice/024865-2026) | 300 | 49 d | exact shared OCID ocds-h6vhtk-051dc3 |
| 24 | Secretary of State for Health and Social Care acting as part of the Crown through UK Health Security Agency: Culture media in UKHSA regional and reference laboratories (33696000, GBP 16.4m) | 2025-05-23 [026438-2025](https://www.find-tender.service.gov.uk/Notice/026438-2025) | 2025-08-11 | 2026-07-01 [061579-2026](https://www.find-tender.service.gov.uk/Notice/061579-2026) | 404 | 324 d | exact shared OCID ocds-h6vhtk-0522e0 |

## Open predictions (public now, no UK4/UK5/UK6/UK7 under the OCID in the 2026-11-28 snapshot; short lead first)
Window = stated date to stated date +90 days (the measured slip). Confidence: use the buyer-group rate above (NHS Supply Chain ~60%, NHS trusts ~15%).

| Buyer | Object | Value | Pipeline notice (date, URL) | Stated tender date | OCID | Notices so far |
|---|---|---|---|---|---|---|
| Imperial College Healthcare NHS Trust | Managed Equipment Services | GBP 1,000.0m | 2026-06-02 [051805-2026](https://www.find-tender.service.gov.uk/Notice/051805-2026) | 2026-11-01 | ocds-h6vhtk-06ab46 | UK1 UK2 |
| Oxford University Hospitals NHS Trust | Pathology Managed Equipment Service (MES) – South 4 Pathology Network | GBP 150.0m | 2026-06-09 [054473-2026](https://www.find-tender.service.gov.uk/Notice/054473-2026) | 2026-12-01 | ocds-h6vhtk-06b135 | UK1 UK2 |
| SUPPLY CHAIN COORDINATION LIMITED | Technology Enabled Community Care (TECC) | GBP 15.0m | 2025-05-22 [025193-2025](https://www.find-tender.service.gov.uk/Notice/025193-2025) | 2026-12-01 | ocds-h6vhtk-051edf | UK1 |
| SUPPLY CHAIN COORDINATION LIMITED | Procedure Consumables 2027 | GBP 233.7m | 2026-02-23 [016221-2026](https://www.find-tender.service.gov.uk/Notice/016221-2026) | 2026-12-14 | ocds-h6vhtk-065a74 | UK1 UK2 |
| SUPPLY CHAIN COORDINATION LIMITED | Renal Replacement Therapies Services Technologies and Consumables | GBP 600.0m | 2026-02-16 [014040-2026](https://www.find-tender.service.gov.uk/Notice/014040-2026) | 2027-01-08 | ocds-h6vhtk-065565 | UK1 UK2 |
| CAMBRIDGE UNIVERSITY HOSPITALS NHS FOUNDATION TRUST | Digital Pathology Solution: Digital Scanning, Image Management, AI Quality Control, AI Diagnostic Integration Framework, Storage and Teleconsultation | GBP 5.0m | 2026-07-14 [066195-2026](https://www.find-tender.service.gov.uk/Notice/066195-2026) | 2027-01-15 | ocds-h6vhtk-06cac9 | UK1 UK2 |
| SUPPLY CHAIN COORDINATION LIMITED | Airway Management Products and Associated Equipment | GBP 250.0m | 2026-04-20 [035603-2026](https://www.find-tender.service.gov.uk/Notice/035603-2026) | 2027-01-30 | ocds-h6vhtk-068643 | UK1 UK2 |
| SUPPLY CHAIN COORDINATION LIMITED | Neuromodulation Devices and Associated Products | GBP 455.3m | 2026-03-06 [020487-2026](https://www.find-tender.service.gov.uk/Notice/020487-2026) | 2027-02-01 | ocds-h6vhtk-06645d | UK1 UK2 |
| Ministry of Justice | X-Ray Baggage Scanners | not stated | 2025-05-23 [025964-2025](https://www.find-tender.service.gov.uk/Notice/025964-2025) | 2027-02-01 | ocds-h6vhtk-05216e | UK1 |
| Mid and South Essex NHS Foundation Trust | Managed Service for Catheterisation Lab, Cardio Thoracic Centre and Vascular | not stated | 2026-09-04 [084031-2026](https://www.find-tender.service.gov.uk/Notice/084031-2026) | 2027-02-16 | ocds-h6vhtk-067499 | UK1 UK2 |
| SUPPLY CHAIN COORDINATION LIMITED | Managed Equipment & Clinical Service Solutions | GBP 2,147.0m | 2026-02-05 [010670-2026](https://www.find-tender.service.gov.uk/Notice/010670-2026) | 2027-02-17 | ocds-h6vhtk-064964 | UK1 UK2 |
| Sheffield Teaching Hospitals NHS Foundation Trust | Enteral Nutrition, Pumps, Associated Maintenance, Consumables and Home Delivery Service | GBP 17.9m | 2026-05-22 [048260-2026](https://www.find-tender.service.gov.uk/Notice/048260-2026) | 2027-02-22 | ocds-h6vhtk-06a239 | UK1 UK2 |
| NHS England | Continuous Glucose Monitoring Devices | GBP 1,418.5m | 2025-08-13 [048459-2025](https://www.find-tender.service.gov.uk/Notice/048459-2025) | 2027-04-01 | ocds-h6vhtk-05872b | UK1 |
| Leeds and York Partnership NHS Foundation Trust, trading as North of England NHS Commercial Procurement Collaborative ("NOE CPC") | Radiopharmaceuticals and Related Consumables | GBP 70.0m | 2026-08-20 [079418-2026](https://www.find-tender.service.gov.uk/Notice/079418-2026) | 2027-06-01 | ocds-h6vhtk-06e884 | UK1 UK2 |

Plus Australia: **CSIRO plan line CSIRORFT2026021 "CSIRO Laboratory Gas Panel"** (UNSPSC 41100000, multi-agency panel, planned Quarter 2 2026/27 = Oct-Dec 2026, status "As Published", last updated 8-Jul-2026, https://www.tenders.gov.au/App/Show/4fdc9ea2-9dd7-b623-2ce6-67947907f0f0). An ATM quoting "APP Reference: CSIRORFT2026021" is due now. Its sibling CSIRORFT2026022 "Labware and Chemicals Panel" (same quarter) has already gone "To Market".

Total open CPV 33/38 UK1 lines with no later procurement notice: 373. For 283 of them the stated date has already passed, so most will never convert. The table keeps devices, diagnostics and lab lines with a stated date from 2026-11-01 to 2027-06-30.

## Other countries
| Country | Source | Exact link to tender | Dated? | Status today |
|---|---|---|---|---|
| UK (FTS, Procurement Act 2023) | UK1/UK2/UK3 on Find a Tender, OCDS | yes, same OCID | yes, datePublished | **measured** |
| Scotland | Public Contracts Scotland; Scottish bodies publish above-threshold notices on FTS too (NHS NSS appears as a buyer) | OCID when on FTS | yes | not checked separately; PCS forward plans not checked |
| Wales | NHS Wales Shared Services Partnership files UK1 on FTS: 40 CPV 33/38 lines, 11 with a UK4 | yes, same OCID | yes | measured within UK numbers |
| Australia (Commonwealth) | AusTender Annual Procurement Plan, mandatory under the Commonwealth Procurement Rules; spreadsheet per agency at /App/Download/<id> | **yes, the ATM page carries "APP Reference: <Agency Reference>"**, and the plan line turns "To Market" with the ATM title | planned quarter (with "Original:" quarter when moved); the line's publication date is not shown and "Last Updated" is overwritten; Wayback has some APP pages (CSIRO 2025-10-30, 2026-01-16) | 7 agency plans downloaded (CSIRO, Health, ANSTO, Defence, BoM, GA, DISR): 262 lines, 112 "To Market", 85 "Amended". Only 5 are lab or medical (UNSPSC 41/42): the Commonwealth buys few instruments, and hospitals buy through the states. Exact case: CSIRORFT2026013 filter weighing system, planned Q3 2025/26, ATM published 4-Mar-2026 (https://www.tenders.gov.au/Atm/Show/<id> via the APP page). Signal date **not proven** |
| Australia (states) | NSW Health and Victoria VHBA equipment replacement lists | n/a | n/a | not checked |
| Ireland | eTenders PINs, HSE capital plan | n/a | n/a | not checked |
| New Zealand | GETS "Future Procurement Opportunities", Pharmac FPOs | n/a | n/a | not checked (procurement.govt.nz page moved or needs RealMe) |
| Canada | CanadaBuys tender notice open data (open.canada.ca dataset 6abd20d4-...) | n/a | n/a | not checked |
| NHS capital allocation lists (CDC, diagnostic capital, LINAC) | DHSC/NHSE press releases | no identifier | yes | not checked in depth. The 3 Nov 2026 DHSC press release gives totals (125 scanners) but no list by trust and device |

## Limits
- Viran already has UK pipeline notices as "prior_info". The value here is the OCID chain, the slip-corrected date and the confidence per buyer type. The notice itself is not new to them.
- futureNoticeDate in the compiled data is the latest value. Slips use the original UK1 release where fetched.
- A conversion counts only when the buyer reused the OCID. A tender under a new OCID counts as a miss unless the fuzzy title match caught it.
- Lines from May 2026 are only 6 months old; many have stated dates in 2027.
- The CPV 33/38 filter includes medicines (33600000) and consumables. The case table keeps devices, lab and diagnostics.

## How to rerun
```
S=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/anglo-pipelines
W=/bulk2/runs/prompthack-viran/work/anglo-pipelines
PY=/bulk2/runs/prompthack-viran/venv/bin/python
for y in 2025 2026; do curl -sL -o $W/odr/$y.jsonl.gz "https://data.open-contracting.org/en/publication/41/download?name=$y.jsonl.gz"; done
cd /tmp
python3 -I $S/build.py $W/odr $S/fts_ocids.csv          # one row per OCID: first date of each UK notice type, CPV, buyer, stated date
$PY -I $S/measure.py $S/fts_ocids.csv                   # conversion, lead, share of tenders with a pipeline line
$PY -I $S/pairs.py $S/fts_ocids.csv $S/pairs_medlab.csv # exact OCID pairs + same-buyer/title fallback
# original UK1 releases (FTS blocks datacenter IPs; fetched via curl --socks5-hostname 127.0.0.1:1084, 1.2 s apart)
$PY -I $S/confidence.py $S $W/fts_uk1                   # confidence by buyer, slip vs stated date
$PY -I $S/cases_md.py $S <uk1 ids> <open uk1 ids>       # tables above
```

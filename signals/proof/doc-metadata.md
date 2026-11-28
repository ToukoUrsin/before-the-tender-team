# Tender-document metadata (creation date, authoring organisation)

Researcher: doc-metadata. Written 28 Nov 2026; everything below was measured that day unless marked "not checked".

## Verdict

**DEAD as an early-warning signal; PARTIAL as an explainer.** File metadata becomes public only when the documents are published with the notice, so it never fires before the tender. It does measure the hidden drafting lead (specs are typically written 2 to 8 weeks earlier, sometimes 6 to 18 months), and in about 3% of procedures (8 of 248 with Office files) it names an outside consultancy or law firm. That answers "whom should we contact" for the next cycle. No real case of documents sitting in a public folder before the notice was found.

## Rule (what still works)

1. *Drafting-lead rule (explanatory):* when a notice appears, read the creation date of its Word/Excel specification. If the spec was created 30 or more days before the notice (true for 42% of procedures with a freshly drafted spec), the buyer was already working on the purchase then. Upstream signals (market consultation, budget, board decision) should be searched in that window. Use it to calibrate other signals, not to predict.
2. *Who-shaped-it rule:* if the docx/xlsx "Company" field (docProps/app.xml) is not the buyer and not a software default, the named organisation took part in writing the documents. Contact it for that buyer's next purchase cycle. That can be a procurement consultancy (Significant, Tender People, Praetor d.o.o.), a law firm (Van Doorne) or another hospital whose spec was reused (Radboudumc, LUMC, VUmc).

## Sources (exact; how the date is known)

| Portal | Country | How files were fetched | Notice date from |
|---|---|---|---|
| TenderNed open API: list 'https://www.tenderned.nl/papi/tenderned-rs-tns/v2/publicaties?cpvCodes=33000000-2&typePublicatie=AAO' (and 38000000-5), document list '/publicaties/{id}/documenten', file '/documenten/{docId}/content' | NL | no login; up to 4 files per notice, initial documents first | 'publicatieDatum' in the API |
| e-JN file API 'https://www.enarocanje.si/api/datoteka/get?id=...' (URL from Viran's notices.parquet documents_url) | SI | zip with the full tender documents | Viran notices.parquet published_at |
| udbud.dk 'api.udbud.dk/udbud/vedhaeftning/...' | DK | direct | Viran published_at |
| acingov via BASE ('acingov.pt/.../donwloadProcedurePiece/...') | PT | direct zip | Viran published_at |
| KIMDIS 'cerpp.eprocurement.gov.gr/khmdhs-opendata/notice/attachment/...' | GR | direct PDF | Viran published_at |
| deutsche-evergabe 'DownloadTenderFiles.ashx' | DE | zip; only 2 notices, no readable Office/PDF metadata | Viran published_at |

Fields read: PDF '/CreationDate', '/ModDate', XMP create date (pypdf, nothing rendered); OOXML 'docProps/core.xml' dcterms:created/modified, 'docProps/app.xml' Company/Application (Python zipfile, nothing opened otherwise). Personal-name fields (Author, lastModifiedBy) were read but not stored or reported. Viran's documents.parquet holds only extracted text and a filename, with no original files and no metadata, so it could not be used directly (only 28 of 55,393 texts contain metadata strings).

## Measured numbers

1,313 documents with readable metadata from 449 procedures (NL 165, SI 118, GR 95, PT 53, DK 16, DE 2), downloaded 28 Nov 2026. Lead = notice date minus earliest creation date in the file.

- **PDF creation date is useless for lead:** median 2 days, 71% within 7 days (n=641). PDFs are exported right before upload. Greek KIMDIS PDFs: median -1 day (signed on publication).
- **Word/Excel created date:** n=453 non-boilerplate files. 177 (39%) were created more than a year before, which means a reused template or the previous cycle's file. Of the 276 created within the last year: median 10 days, 75th percentile 59 days; 92 (33%) at least 30 days, 50 (18%) at least 90 days.
- **Per procedure** (oldest fresh Office spec, n=170): median 16 days; 71 (42%) at least 30 days; 44 (26%) at least 90 days.
- By portal (all non-boilerplate files incl. reuse), median lead: NL CPV33 22 d, NL CPV38 7 d, SI 12 d, PT 3 d, DK 2 d, GR -1 d.
- **Outside organisation in Company field:** 248 procedures have Office files, 116 (47%) fill Company. Of those:
  - most name the buyer itself or a predecessor;
  - another public buyer's template appears in 4 procedures (UMCG file with Company LUMC; Amsterdam UMC spine implants with Radboudumc; VU Amsterdam / FI&P; Waterproef / Aeves Benefit, not checked);
  - a private consultancy or law firm appears in **8 procedures (3.2%)**: Praetor d.o.o. x4 (SI national lab NLZOH x3, Slovenian hospital association ePRO), Van Doorne N.V. x2 (Amsterdam UMC), Significant x1 (Bevolkingsonderzoek Nederland mammography), Tender People x1 (Carmelcollege);
  - unclear roles: Indea d.o.o. x2 (Slovenian MoD), Het NIC B.V. x1, PC Support x1.
  - Software defaults ("Microsoft", "HP", "Grizli777", "Recipe") occur and must be filtered out.
- **Documents public before the notice:** in TenderNed doc lists for 187 notices (1,817 docs), 6 docs predate the notice, and all 6 are prior information notices or their attachments (known signal). Zero new early documents.
- Web: one candidate of a draft RFQ in a hospital's WordPress uploads folder ('oys.fi/sairaanhoidon_palvelukeskus/wp-content/uploads/sites/30/2025/01/pohde-tarjouspyyntoluonnos-2026_2027.pdf', "tarjouspyyntöluonnos" = draft RFQ, Pohde wellbeing county FI). It now returns 404, has no Wayback copy, and its subject and final notice are unresolved, so it does not count as a case.

## Cases (document date → notice; the document date was NOT public until the notice)

Link type for all: exact (the dated file is part of the tender's own document set). Days = notice minus creation date. TenderNed download URLs start with https://www.tenderned.nl/papi/tenderned-rs-tns/v2.

| Doc created | Document (download URL) | Notice | Notice URL | Days | Note |
|---|---|---|---|---|---|
| 2026-09-25 | Specs of current mobile screening units, .../publicaties/447504/documenten/15181631/content | 2026-11-04 Bevolkingsonderzoek NL, mammography systems | https://www.tenderned.nl/aankondigingen/overzicht/447504 | 40 | PvE xlsx Company = **Significant** (procurement consultancy), created 2016-10-10; a PIN (EF07) was published 2026-09-10 |
| 2025-01-28 | Erasmus MC PvE sterilisers, .../publicaties/442534/documenten/14959787/content | 2026-10-02 Erasmus MC, sterilisers CSA | https://www.tenderned.nl/aankondigingen/overzicht/442534 | 612 | |
| 2017-09-01 | PvEW slide scanners pathology (Company: VU medisch centrum), .../publicaties/435558/documenten/14656017/content | 2026-08-06 Amsterdam UMC, digital slide scanners | https://www.tenderned.nl/aankondigingen/overzicht/435558 | 3,261 | file reuse; the previous AMC tender was 2022-10-07 (TenderNed 275036) |
| 2025-05-20 | Suitability requirements, spine implants (Company: **Radboudumc**), .../publicaties/436078/documenten/14670856/content | 2026-08-13 Amsterdam UMC, spine implants | https://www.tenderned.nl/aankondigingen/overzicht/436078 | 450 | another hospital's file; anti-collusion form Company = **Van Doorne N.V.** (law firm) |
| 2025-11-21 | PvE chemicals and lab articles, .../publicaties/430320/documenten/14478215/content | 2026-06-25 Fontys, chemicals and lab articles | https://www.tenderned.nl/aankondigingen/overzicht/430320 | 216 | lab consumables |
| 2026-10-13 | Draft loan agreement, ventilators, .../publicaties/449187/documenten/15262117/content | 2026-11-13 Erasmus MC, NICU/PICU ventilators | https://www.tenderned.nl/aankondigingen/overzicht/449187 | 31 | market consultations 2025-09-25 and 2026-07-01 preceded it (known RFI) |
| 2020-10-07 | PvE open stapling (Company UMCG), .../publicaties/432297/documenten/14555788/content | 2026-07-08 UMCG, open stapling | https://www.tenderned.nl/aankondigingen/overzicht/432297 | 2,100 | reuse; earlier UMCG stapling tenders 2025-03-16 and 2025-09-17 |
| 2021-02-17 | PvE 3 lots, children's beds, .../publicaties/421848/documenten/14084138/content | 2026-04-19 Erasmus MC, children's beds | https://www.tenderned.nl/aankondigingen/overzicht/421848 | 1,887 | reuse; market consultation 2023-03-08 |
| 2026-03-19 | Technical documentation, dialysis consumables (zip), https://www.enarocanje.si/api/datoteka/get?id=NTMwNjI1O1JELW5hamVtLnppcA | 2026-05-22 SB Jesenice hospital | https://www.enarocanje.si/#/pregled-objav/1084879 | 64 | main tender document created 2026-03-05 (78 d) |
| 2025-10-22 | Technical specs, dressing material (zip), https://www.enarocanje.si/api/datoteka/get?id=NDIyNDQ1O3JhenBpc25hIGRva3VtZW50YWNpamEuemlw | 2026-01-09 Valdoltra orthopaedic hospital | https://www.enarocanje.si/#/pregled-objav/971245 | 79 | repeat tender ("ponovitev"); instructions created 2025-05-08 (246 d) |
| 2024-01-17 | Technical specs (zip), https://www.enarocanje.si/api/datoteka/get?id=NTUzMjgwOzQwMS0xOC0yMDI2LTMgUmF6cGlzbmEgZG9rdW1lbnRhY2lqYS56aXA | 2026-06-04 Univ. Ljubljana Biotechnical Faculty | https://www.enarocanje.si/#/pregled-objav/1109254 | 869 | reuse |
| 2026-09-14 | ePRO specifications (Company **Praetor d.o.o.**), https://www.enarocanje.si/api/datoteka/get?id=NjE1MDkyO0pOIHBlcmt1dGFuZSBhb3J0bmUgemFrbG9wa2VfcG9wcmF2ZWsuemlw | 2026-09-22 Slovenian hospital association (corrigendum) | https://www.enarocanje.si/#/pregled-objav/1176507 | 8 | consultancy fingerprint |
| 2026-05-14 | Tender documentation JN19/26 (zip), https://www.enarocanje.si/api/datoteka/get?id=NTcxMDMzO0pOMTlfMjYtanVsaWogb2JqYXZhLnppcA | 2026-07-10 Jožef Stefan Institute | https://www.enarocanje.si/#/pregled-objav/1128958 | 57 | research institute |
| 2025-11-17 | Tender documentation, PPE (zip), https://www.enarocanje.si/api/datoteka/get?id=NDIwMjA1O1JELnppcA | 2025-12-23 UKC Ljubljana | https://www.enarocanje.si/#/pregled-objav/968342 | 36 | |

None of these is a forecast: on the "doc created" date nothing was public.

## Open predictions

0. Metadata cannot produce them. The only forward use is the consultancy and reuse lineage (e.g. NLZOH buys through Praetor; Amsterdam UMC reuses Radboudumc and VUmc specs). That says whom to talk to, not when.

## Other countries

The metadata exists in any country whose portal serves the original files without login. Tested today: NL (TenderNed open API: best), SI (e-JN file API), DK (udbud.dk), PT (acingov via BASE), GR (KIMDIS; PDFs are signed on the day, so no lead), DE (deutsche-evergabe zips; too few). Not checked: US SAM.gov attachments, Japan, South-East Asia, and the login-walled portals (Mercell/Doffin, tarjouspalvelu, PLACE FR).

## Limits

- PDFs are exported at upload, so only Office originals carry a real date. 39% of Office files are templates over a year old, which mixes template age with drafting time.
- Company is filled in under half the files and is often an internal abbreviation. Outside-organisation classification was done by hand. Praetor's and Indea's line of business is not checked (Praetor appears on Slovenian procurement-conference speaker lists). Significant and Tender People are procurement advisers (consultancy.nl). Van Doorne has a procurement-law practice (vandoorne.com).
- The sample is biased: CPV 33/38 first, 4 files per notice in NL, 6 per zip in SI. The NL run was stopped early (~165 of ~300 notices).
- Notice dates for SI/PT/DK/GR come from Viran's dataset and were not cross-checked against the portal.

## How to rerun

    W=/bulk2/runs/prompthack-viran/work/doc-metadata; S=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/doc-metadata
    cd $W && uv venv venv && VIRTUAL_ENV=$W/venv uv pip install pypdf duckdb
    cd /tmp
    $W/venv/bin/python -I $S/tenderned.py $W/nl-33 33000000-2 250      # NL medical; 4th arg 'nodl' rebuilds rows from cache only
    $W/venv/bin/python -I $S/tenderned.py $W/nl-38 38000000-5 200      # NL lab
    for s in enarocanje udbud base_pt kimdis deutsche_evergabe; do $W/venv/bin/python -I $S/direct.py $s $W/$s 120; done   # enarocanje output dir was 'si'
    $W/venv/bin/python -I $S/analyze.py $W $S/out        # writes $S/out_docs.csv + distributions
    $W/venv/bin/python -I $S/calc_numbers.py $S/out_docs.csv
    $W/venv/bin/python -I $S/cases.py $S/out_docs.csv
    $W/venv/bin/python -I $S/nl_early.py $W              # documents dated before their notice
    $W/venv/bin/python -I $S/scan_company.py $W          # Company field census

Per-document table: /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/doc-metadata/out_docs.csv (1,313 rows).

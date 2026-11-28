# Digital exhaust: the same tender, public earlier somewhere else

Researcher: portal-lag-exhaust. Written 2026-11-28. Everything below was measured or fetched today unless marked "not checked".

## Verdict

PARTIAL. Portal lag (national portal or dispatch before TED) is real but only 1 to 2 days, and dead as a new signal. The nearest variant that works is buyers' own published procurement calendars and plans. It is PROVEN with 69 dated pairs at three buyers: Universiteit Utrecht (34, median 122 days), Västra Götalandsregionen (29, median 217 days, 22 of them medtech) and Uppsala universitet (6). The calendars miss most one-off instrument purchases, which go by direct-award notice (VEAT).

## Variants tested

| Variant | Status | Lead |
|---|---|---|
| National portal before TED (Viran's dataset, 2,653 pairs) | real, small | median 1 to 2 days in NO, DE, HU, EE, CY, CZ, AT; 0 elsewhere; TED first in IT |
| eForms dispatch date vs TED publication (12,601 notices) | real, small | median 1 day, p90 4, Friday dispatches 3.4 |
| Buyer procurement calendars and plans (UU, VGR, Uppsala) | **proven, 69 pairs** | median 122 to 217 days |
| "Extern remiss" (draft documents out for comment, VGR, on TED as a PIN) | real, short-lead, but it is a PIN, which Viran already has | weeks |
| Enumerable or draft IDs on e-tendering platforms; sitemaps and RSS | not tested. Draft records are not public, so probing them is out of bounds. A public feed can beat TED by at most the 1 to 4 day dispatch gap | n/a |
| Mercell `expectedPublicationDate` field in Viran's raw data | dead: empty in all 385 rows | n/a |

## Rule

1. Portal lag (speed only): read the national portal, not TED. In NO, DE, HU, EE, CY, CZ and AT the national notice is out 1 to 2 days before TED (median). In IT, TED comes first.
2. Calendar rule: if a buyer's public tender calendar lists an item with a planned quarter, expect a TED notice (open procedure or VEAT) from that buyer for that object. Measured at Utrecht: 34 of about 49 listed items got a TED notice after the listing, median 122 days later. The buyer's own reliability label ("Hoog / Midden / Laag") is a free confidence score. Contact: the buyer's procurement office (UU: Inkoop- en aanbestedingsteam, the contact named on the calendar page), and the faculty that owns the instrument.
3. The same rule holds for Västra Götalandsregionen (VGR), a large Swedish medtech buyer. Its yearly "Upphandlingsplan" PDF names devices and planned start dates. 29 rows were followed by a TED notice, 22 of them medtech, lab or drugs, a median 203 days after the plan date (2026-02-11). The plan's "Startdatum" is when the buyer's internal process starts: the TED notice came a median 198 days after it. Contact: VGR Koncernkontoret, Inköp och upphandling (category teams named in the plan), and the clinic that uses the device.

## Sources

- Viran's dataset `/bulk2/runs/prompthack-viran/hf/notices.parquet`. Procedures are grouped by `tender_id`; dates are `published_at`, read as Europe/Brussels days. For TED rows, `raw."dispatch-date"` (eForms BT-05, the day the buyer sent the notice) and `raw."publication-date"` are used.
- Utrecht University tender calendar: https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender (English: /en/organisation/practical-matters/information-for-suppliers/tender-calendar). It is an HTML table with columns Onderwerp, Aard, Type (Europees/Nationaal), Publicatie (kwartaal + jaar), and Mate van betrouwbaarheid publicatiedatum (Hoog/Midden/Laag). The page has no date of its own. **How we date it:** Internet Archive snapshots taken by the archive, not requested by us (CDX: `https://web.archive.org/cdx/search/cdx?url=uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender*&output=json&collapse=digest`). There are 12 distinct captures, 2024-12-06 to 2026-08-12; 8 have parsed tables. We fetched the live page today. The "signal date" is the first capture that shows the row, so the real public date is that day or earlier, and every lead below is a lower bound.
- Tenders: TED search API, query `buyer-name ~ ("Universiteit Utrecht") AND publication-date>=20240601`, 213 notices, cached at `/bulk2/runs/prompthack-viran/work/portal-lag-exhaust/tedcache/uu.json`.

## Measured numbers

### Part 1a. Same procedure on a national portal and on TED (Viran's dataset)

There are 5,619 procedures with notices from more than one source. Of these, 2,653 competition notices and 286 prior-information notices are paired with a TED row. Lead = TED day minus national day (positive means the national portal was first).

Overall: median 0 days. The national portal was first in 42% of pairs, at least 3 days earlier in 10%, and at least 7 days earlier in 0%.

| Country | Portal | n | national first % | same day % | TED first % | median lead (days) | p90 | max |
|---|---|---|---|---|---|---|---|---|
| NO | doffin | 257 | 99.0 | 1.0 | 0.0 | 2.0 | 4.0 | 38 |
| DE | bkms | 165 | 93.0 | 0.0 | 7.0 | 2.0 | 3.0 | 4 |
| FR | atexo_fr | 25 | 80.0 | 20.0 | 0.0 | 2.0 | 4.0 | 5 |
| CZ | ezak_cz | 14 | 93.0 | 7.0 | 0.0 | 2.0 | 4.0 | 4 |
| HU | ekr | 90 | 99.0 | 1.0 | 0.0 | 1.0 | 3.0 | 3 |
| EE | rhr | 71 | 99.0 | 0.0 | 1.0 | 1.0 | 3.0 | 4 |
| CY | epps_cy | 38 | 100.0 | 0.0 | 0.0 | 1.0 | 3.0 | 4 |
| IT | soresa | 10 | 60.0 | 40.0 | 0.0 | 1.0 | 1.0 | 1 |
| DE | deutsche_evergabe | 8 | 50.0 | 38.0 | 13.0 | 0.5 | 3.0 | 3 |
| FI | hilma | 376 | 30.0 | 70.0 | 0.0 | 0.0 | 2.0 | 677 |
| FR | boamp | 200 | 44.0 | 56.0 | 0.0 | 0.0 | 2.0 | 28 |
| SE | mercell | 194 | 19.0 | 81.0 | 0.0 | 0.0 | 1.0 | 3 |
| SE | eavrop | 172 | 45.0 | 28.0 | 27.0 | 0.0 | 2.0 | 4 |
| LT | epps_lt | 171 | 9.0 | 80.0 | 12.0 | 0.0 | 0.0 | 4 |
| NL | tenderned | 153 | 31.0 | 69.0 | 0.0 | 0.0 | 2.0 | 3 |
| BE | e_publicatie | 133 | 0.0 | 71.0 | 29.0 | 0.0 | 0.0 | 0 |
| IE | etenders_ie | 124 | 35.0 | 61.0 | 4.0 | 0.0 | 3.0 | 4 |
| RO | seap_ro | 105 | 0.0 | 100.0 | 0.0 | 0.0 | 0.0 | 0 |
| FR | fra_place | 69 | 43.0 | 54.0 | 3.0 | 0.0 | 3.200000000000003 | 67 |
| DK | eu_supply | 46 | 15.0 | 67.0 | 17.0 | 0.0 | 1.0 | 2 |
| PT | base_pt | 28 | 0.0 | 93.0 | 7.0 | 0.0 | 0.0 | 0 |
| INTL | eu_ft | 28 | 0.0 | 100.0 | 0.0 | 0.0 | 0.0 | 0 |
| PL | platformazakupowa | 28 | 0.0 | 100.0 | 0.0 | 0.0 | 0.0 | 0 |
| SE | clira | 15 | 0.0 | 93.0 | 7.0 | 0.0 | 0.0 | 0 |
| NO | eu_supply | 9 | 0.0 | 89.0 | 11.0 | 0.0 | 0.0 | 0 |
| CZ | nen | 6 | 17.0 | 83.0 | 0.0 | 0.0 | 0.5 | 1 |
| IT | pvl | 68 | 4.0 | 1.0 | 94.0 | -1.0 | -1.0 | 119 |
| FR | achatpublic | 36 | 6.0 | 42.0 | 53.0 | -1.0 | 0.0 | 2 |

Large negative or positive outliers are mostly data artefacts, not real leads. In e_publicatie (BE), epps_lt (LT), eu_supply (DK) and achatpublic (FR), `published_at` looks like a later update or crawl date (the national row is 15 to 130 days *after* TED), so those portals' rows are not usable for dating. Italy is genuinely TED first: the national publicity platform (PVL) publishes a median 1 day after TED, in 94% of pairs.

### Part 1b. eForms dispatch date vs TED publication (12,601 TED notices in the dataset)

Gap = publication minus dispatch: median 1 day, mean 1.9, p90 4, 99% within 5 days. Notices dispatched on a Friday wait 3.4 days on average; Monday to Wednesday, 1.3 to 1.6 days. A supplier who reads only TED is therefore 1 to 4 days behind a buyer who publishes nationally on the dispatch day. The gap is the same in every country (median 1 or 2 days; LU 3).

| Country | n | median | mean | p90 | % ≥5 d |
|---|---|---|---|---|---|
| FI | 1176 | 1.0 | 1.69 | 3.0 | 1.0 |
| PL | 1107 | 1.0 | 1.62 | 3.0 | 1.0 |
| DE | 927 | 1.0 | 1.79 | 3.0 | 1.0 |
| RO | 746 | 1.0 | 2.68 | 4.0 | 4.0 |
| NO | 687 | 1.0 | 2.35 | 4.0 | 2.0 |
| CZ | 683 | 1.0 | 1.57 | 3.0 | 1.0 |
| SE | 671 | 2.0 | 1.95 | 4.0 | 1.0 |
| ES | 670 | 1.0 | 1.61 | 3.0 | 1.0 |
| NL | 591 | 1.0 | 2.48 | 4.0 | 2.0 |
| DK | 573 | 2.0 | 1.97 | 4.0 | 2.0 |
| FR | 550 | 2.0 | 2.1 | 4.0 | 1.0 |
| LT | 507 | 1.0 | 1.66 | 3.0 | 1.0 |
| BE | 405 | 1.0 | 1.87 | 4.0 | 0.0 |
| IE | 390 | 2.0 | 2.19 | 4.0 | 2.0 |
| PT | 380 | 2.0 | 2.52 | 4.0 | 3.0 |
| IT | 372 | 1.0 | 1.88 | 4.0 | 2.0 |
| BG | 347 | 1.0 | 1.69 | 4.0 | 1.0 |
| HU | 321 | 2.0 | 1.94 | 4.0 | 1.0 |
| HR | 281 | 1.0 | 1.95 | 4.0 | 1.0 |
| LV | 208 | 1.0 | 1.92 | 3.0 | 0.0 |
| EL | 195 | 1.0 | 1.7 | 4.0 | 1.0 |
| EE | 170 | 1.0 | 1.71 | 4.0 | 0.0 |
| AT | 160 | 1.0 | 2.14 | 4.0 | 1.0 |
| SK | 102 | 1.0 | 1.72 | 3.9000000000000057 | 0.0 |
| IS | 97 | 2.0 | 2.09 | 4.0 | 2.0 |
| SI | 87 | 1.0 | 1.7 | 4.0 | 0.0 |
| CY | 82 | 1.0 | 1.55 | 3.0 | 0.0 |
| LU | 69 | 3.0 | 2.7 | 4.0 | 7.0 |
| MT | 47 | 2.0 | 2.06 | 4.0 | 0.0 |

**Conclusion for Part 1:** a speed gain of 1 to 4 days. Viran already reads about 90 national portals, so this is not a new signal.

### Part 2. Utrecht University calendar → TED

- Calendar rows with a dated capture before 2026-08-13: about 58 rows, about 49 distinct objects after merging renamed rows.
- **34 were followed by a TED notice after the first capture**, on the same object from the same buyer: 32 hand-matched, 2 inferred. Lead: median 122 days, min 7, max 328; 25 of 34 at least 30 days.
- 11 rows had their TED notice *before* the first capture (the archive captured the page too late, so they are neither proof nor a miss). Examples: Multireactor Test Systeem, Hotels, Binnenbewegwijzering, Confocal microscope, 3D printer, Veevoer.
- About 15 rows have no TED notice found by 2026-11-28: Gradko buisjes, NEN3140, HPC cluster, Fytotron, Labinrichting The Bridge, ERM, Sustainability Game, Boeken, Smart Area EMS, Batterijopslag (national), Nieuwbouw Diergeneeskunde, Renovatie Trans, Telefonie, Kantoorartikelen, Onderhoud buitenruimte. Some may be under the EU threshold, run by a consortium (SURF) or still pending. **Conversion ≈ 34/49 = 69%.**
- The other direction: of 57 distinct UU competition notices and VEATs on TED from 2025-01 to 2026-10, 22 were matched to an earlier calendar row in our pair list. **The calendar misses most one-off instrument VEATs.** Only 3 of 15 notices with CPV 33/38 were listed in time (hip implants, X-ray microscope, pipette tips). Not listed: EPR spectrometers, mass spectrometers, cryo-TEMs, a dual-beam SEM, confocal microscopes (2), climate chambers and others. This is because VEATs for unique instruments skip planning.
- Confidence label vs outcome: all 7 rows ever marked "Hoog" have a UU TED notice. 2 came after the listing (Heupimplantaten 20 days, Renovatie Academiegebouw 7 days), 4 came before the first capture, and Pipetpunten was "Laag" when it was first seen. "Laag" rows make up most of the not-found list. The sample is too small for a rate.


### Part 2b. Västra Götalandsregionen "Upphandlingsplan 2026–2027" → TED

- Source: https://mellanarkiv-offentlig.vgregion.se/alfresco/s/archive/stream/public/v1/source/available/sofia/rs6082-777419440-1224/native/Upphandlingsplan%202026-2027.pdf. A 28-page PDF in VGR's public records archive. PDF metadata: CreationDate 2026-02-05, ModDate 2026-02-05. The server's `Last-Modified` header is Wed, 11 Feb 2026 14:09:54 GMT, and we use **2026-02-11** as the signal date. The Internet Archive has no capture, so the date rests on the document metadata and the server header. Categories: Bild- och funktionsmedicin, Laboratoriemedicin, Läkemedel, Medicinska specialiteter, Opererande specialiteter, Hjälpmedel, IT, FM and others. Spring 2026 rows have Startdatum and Slutdatum; autumn 2026 to spring 2027 rows have a half-year.
- Tenders: TED query `buyer-name ~ ("Västra Götalandsregionen") AND publication-date>=20260101`, 477 notices (`tedcache/vgr.json`).
- Medtech, lab and drug rows with a spring-2026 start (Bild 4, Lab 3, Läkemedel 3, Medicinska spec. 15, Opererande 10, so 35 rows): **22 got a TED contract notice or VEAT after 2026-02-11** (2 of them inferred). For 3 more, so far only an RFI, hearing or "extern remiss" has appeared (Lungfunktionsmätning, Manuell diagnostisk mätutrustning, Peritonealdialys förbrukning). 10 have nothing on TED yet: Mobila c-bågar, Ultraljud för radiologi, Patientnära hematologi, Defibrillatorer, Hjärtklaffar/annuloplastik, Hjärtlungmaskiner, Digitala hembesök, Läkemedelsautomat i hemmiljö, Mobilt CTG, Nycklad förbrukning OCT. **So 22/35 = 63% reached a contract notice within 9.5 months, or 71% counting RFIs.** FM rows on page 8: 7 of 12.
- Lead from plan date to notice: medtech median 203 days; all 29 pairs: median 217, min 13, max 282.
- The other direction: of 81 VGR medtech and lab notices (CPV 33/38) from 2026-02-12 to 2026-11-26, only 19 match a row in this plan. Most of the rest (for example PET/DT-system 660622-2026, Patientmonitoreringssystem 164336-2026, Blodgassystem 226355-2026) probably sit in the previous plan, "Upphandlingsplan juli 2025 till dec 2026" (dated 250701). That file returned HTTP 403 to us and was not read. **This is not counted as a miss.**

| # | Plan row (category, planned start) | Signal date | Signal URL | Tender | Tender date | Days | Link type |
|---|---|---|---|---|---|---|---|
| V1 | Panoramaröntgen (Bild- och funktionsmedicin, start 2026-01-23) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/171097-2026 | 2026-03-12 | 29 | exact title |
| V2 | Teleradiologi Elektiv (Bild- och funktionsmedicin, start 2026-01-01) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/605830-2026 | 2026-09-02 | 203 | exact title |
| V3 | Patientnära analysutrustning – HbA1c och urinanalyser (Laboratoriemedicin, start 2026-03-02) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/641762-2026 | 2026-09-17 | 218 | same buyer, same object |
| V4 | Produkter för provtagning och provtransport (Laboratoriemedicin, start 2026-04-06) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/728288-2026 | 2026-10-21 | 252 | same buyer, same object (RFI 181070-2026 on 2026-03-16 first) |
| V5 | Läkemedelsautomater – VNL (Läkemedel, start 2026-01-01) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/277994-2026 | 2026-04-23 | 71 | same buyer, same object |
| V6 | Pumpar för TPN och Gammaglobulin samt APO morfin (Läkemedel, start 2026-01-05) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/373279-2026 | 2026-06-01 | 110 | exact title |
| V7 | Rekvisitionsläkemedel 2027 (Läkemedel, start 2026-01-31) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/354567-2026 | 2026-05-26 | 104 | exact title |
| V8 | HLR dockor (Medicinska specialiteter, start 2026-01-05) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/638666-2026 | 2026-09-16 | 217 | exact title |
| V9 | Hostmaskiner – mekaniska in- och exsufflatorer (Medicinska specialiteter, start 2026-01-13) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/432152-2026 | 2026-06-25 | 134 | exact title |
| V10 | Pulsoximetri (Medicinska specialiteter, start 2026-06-01) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/129766-2026 | 2026-02-24 | 13 | inferred (CN "Pulsoximetri för hemmiljö" covers only the home part) |
| V11 | Slangset och oxygenatorer för vuxna avsedd för hjärtlungmaskin (Medicinska specialiteter, start 2026-01-01) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/396801-2026 | 2026-06-10 | 119 | same buyer, same object |
| V12 | Ventilatorer för hemsjukvård (Medicinska specialiteter, start 2026-01-12) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/372529-2026 | 2026-06-01 | 110 | exact title (RFI 90193-2026 on 2026-02-09 first) |
| V13 | Anestesi och intensivvårdsmaterial (Opererande specialiteter, start 2026-02-01) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/584620-2026 | 2026-08-25 | 195 | exact title |
| V14 | Dränage och sugprodukter (Opererande specialiteter, start 2026-05-01) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/779835-2026 | 2026-11-10 | 272 | exact title (RFI 311978-2026 on 2026-05-06 first) |
| V15 | Endoskopi Stel förbrukning URO/Prokto/Rekto/TEM (Opererande specialiteter, start 2026-01-31) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/808130-2026 | 2026-11-20 | 282 | exact title |
| V16 | Endoskopisk operationsrobot (Opererande specialiteter, start 2026-04-13) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/777212-2026 | 2026-11-09 | 271 | same buyer, same object (VEAT da Vinci 5 for heart surgery) |
| V17 | Implantatsystem för skelettförankrad protes (Opererande specialiteter, start 2026-03-01) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/711906-2026 | 2026-10-15 | 246 | inferred (CN "Osseointegration") |
| V18 | Kirurgiska instrument och haksystem (Opererande specialiteter, start 2026-02-01) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/419800-2026 | 2026-06-18 | 127 | exact title |
| V19 | Ortopediska höft- och knäledsimplantat (Opererande specialiteter, start 2026-04-01) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/805139-2026 | 2026-11-19 | 281 | exact title (RFI 397960-2026 on 2026-06-10 first) |
| V20 | Regional anestesi och centrala infarter (Opererande specialiteter, start 2026-01-12) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/681543-2026 | 2026-10-05 | 236 | exact title |
| V21 | Sportmedicin (Opererande specialiteter, start 2026-04-01) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/766120-2026 | 2026-11-04 | 266 | exact title (RFI 397025-2026 on 2026-06-10 first) |
| V22 | Sterila engångsset och instrument (Opererande specialiteter, start 2026-04-13) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/290750-2026 | 2026-04-28 | 76 | exact title |
| V23 | Livsmedel färsk fisk (FM-tjänster, start 2026-02-02) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/339130-2026 | 2026-05-18 | 96 | exact title |
| V24 | Elmateriel och belysning (FM-tjänster, start 2026-04-01) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/678027-2026 | 2026-10-02 | 233 | exact title |
| V25 | Fönsterputs (FM-tjänster, start 2026-04-01) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/654780-2026 | 2026-09-23 | 224 | exact title |
| V26 | Renrumskläder (FM-tjänster, start 2026-02-03) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/653417-2026 | 2026-09-22 | 223 | same buyer, same object |
| V27 | Stora maskiner och tillbehör (FM-tjänster, start 2026-03-02) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/650892-2026 | 2026-09-22 | 223 | exact title |
| V28 | Transport av paket och gods (FM-tjänster, start 2026-03-02) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/628138-2026 | 2026-09-11 | 212 | exact title |
| V29 | Avyttring fordon (FM-tjänster, start 2026-02-01) | 2026-02-11 | VGR plan PDF (above) | https://ted.europa.eu/en/notice/-/detail/705645-2026 | 2026-10-13 | 244 | exact title |

### Part 2c. Uppsala universitet "Upphandlingsplan" on its procurement page → TED

- Source: https://www.uu.se/kontakt-och-organisation/kontakta-universitetet/upphandling, an HTML table (Område / Planerad start för upphandlingsprocessen / Planerad avtalsstart). It is dated by the Internet Archive capture https://web.archive.org/web/20251014194644/https://www.uu.se/kontakt-och-organisation/kontakta-universitetet/upphandling, which shows "Upphandlingsplan 2025-2026" with 44 rows. The live page says "Senast uppdaterad 3 augusti 2026".
- TED query `buyer-name ~ ("Uppsala universitet") AND publication-date>=20250101`: 84 notices.
- 6 rows were followed by a TED notice after 2025-10-14 (median 338 days), all same buyer and same object by title. One row (Digital mediabevakning) was published before the capture. The rest were not found on TED. Many are probably under the EU threshold or are call-offs from national frameworks. Not checked: Reagenser Illumina, Serviceavtal Illumina, Protein arrayer, Radionuklider, Laboratorieprodukter Life Science.
- Every one of Uppsala's 2025–2026 instrument tenders (ToF-SIMS, HAXPES, confocal microscopes ×3, LC-MS, SEMs, flow cytometer, ICP-MS, spatial multiomics, X-ray system and others) was **absent** from the plan. The plan holds frameworks, not one-off instruments.

| # | Plan row (planned start) | Signal date | Signal URL | Tender | Tender date | Days | Link type |
|---|---|---|---|---|---|---|---|
| U1 | Gaser (Våren 2025) | 2025-10-14 | https://web.archive.org/web/20251014194644/https://www.uu.se/kontakt-och-organisation/kontakta-universitetet/upphandling | https://ted.europa.eu/en/notice/-/detail/206758-2026 | 2026-03-25 | 162 | same buyer, same object |
| U2 | Restauratör – Carolina Rediviva (Våren 2025) | 2025-10-14 | https://web.archive.org/web/20251014194644/https://www.uu.se/kontakt-och-organisation/kontakta-universitetet/upphandling | https://ted.europa.eu/en/notice/-/detail/131968-2026 | 2026-02-25 | 134 | same buyer, same object |
| U3 | Fotografitjänster (Våren 2026) | 2025-10-14 | https://web.archive.org/web/20251014194644/https://www.uu.se/kontakt-och-organisation/kontakta-universitetet/upphandling | https://ted.europa.eu/en/notice/-/detail/596937-2026 | 2026-08-31 | 321 | same buyer, same object |
| U4 | Cateringtjänster (Våren 2025) | 2025-10-14 | https://web.archive.org/web/20251014194644/https://www.uu.se/kontakt-och-organisation/kontakta-universitetet/upphandling | https://ted.europa.eu/en/notice/-/detail/640954-2026 | 2026-09-17 | 338 | same buyer, same object |
| U5 | Bussresor (Våren 2026) | 2025-10-14 | https://web.archive.org/web/20251014194644/https://www.uu.se/kontakt-och-organisation/kontakta-universitetet/upphandling | https://ted.europa.eu/en/notice/-/detail/665614-2026 | 2026-09-28 | 349 | same buyer, same object |
| U6 | Profil- och presentartiklar (Våren 2025) | 2025-10-14 | https://web.archive.org/web/20251014194644/https://www.uu.se/kontakt-och-organisation/kontakta-universitetet/upphandling | https://ted.europa.eu/en/notice/-/detail/689789-2026 | 2026-10-07 | 358 | same buyer, same object |

## Cases

Signal = first Internet Archive capture of the UU calendar that shows the row. Tender = TED notice. All tender URLs follow the pattern https://ted.europa.eu/en/notice/-/detail/<pub>.

| # | Calendar row (planned Q / reliability) | Signal date | Signal URL | Tender | Tender date | Days | Link type | Lab/med |
|---|---|---|---|---|---|---|---|---|
| 1 | MRI Linac apparaat (Q4 2024 | Laag) | 2024-12-06 | https://web.archive.org/web/20241206225829/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/780482-2024 | 2024-12-19 | 13 | same buyer, same object (VEAT "Elekta Linac") | yes |
| 2 | Heupimplantaten (Q2 2025 | Hoog) | 2025-05-16 | https://web.archive.org/web/20250516043353/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/362862-2025 | 2025-06-05 | 20 | same buyer, same object (VEAT "Implants for total hip prothesis") | yes |
| 3 | Hematology analyzer (Q3 2025 | Laag) | 2025-07-08 | https://web.archive.org/web/20250708163833/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/840833-2025 | 2025-12-17 | 162 | same buyer, same object (VEAT "geautomatiseerde hemocytometrie analyzer"; calendar renamed the row to this in Jan 2026) | yes |
| 4 | X-ray Microscope (Q2 2026 | Midden) | 2026-04-17 | https://web.archive.org/web/20260417024217/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/368476-2026 | 2026-05-29 | 42 | same buyer, same object (VEAT "X-ray microscoop") | yes |
| 5 | Pipetpunten (Q2 2026 | Laag) | 2026-04-17 | https://web.archive.org/web/20260417024217/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/675572-2026 | 2026-10-01 | 167 | same buyer, same object (CN "Pipetpunten en Plastic volumepipetten") | yes |
| 6 | Elabjournal / Electronic Laboratory Notebook (Q3 2025 | Laag) | 2025-07-08 | https://web.archive.org/web/20250708163833/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/374044-2026 | 2026-06-01 | 328 | same buyer, same object (CN "Electronic Laboratory Notebook"); row named ELN from 2026-01-21 | yes |
| 7 | Labinrichting SL2 (Q4 2025 | Midden) | 2026-01-21 | https://web.archive.org/web/20260121092608/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/188015-2026 | 2026-03-18 | 56 | same buyer, same object (CN vaste labinrichting; earlier CN 775142-2025 of 2025-11-21 predates the row) | yes |
| 8 | Isolatoren (re-listed Q2 2025) (Q2 2025 | Midden) | 2025-05-16 | https://web.archive.org/web/20250516043353/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/471690-2025 | 2025-07-18 | 63 | same buyer, same object (CN "EA Isolatoren"; first CN 701927-2024 predates the first snapshot) | yes |
| 9 | Verhuisdiensten (Q1 2025 | Midden) | 2024-12-06 | https://web.archive.org/web/20241206225829/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/177230-2025 | 2025-03-19 | 103 | same buyer, same object |  |
| 10 | Gas en elektriciteit voor 2026 en verder (Q1 2025 | Midden) | 2024-12-06 | https://web.archive.org/web/20241206225829/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/127602-2025 | 2025-02-26 | 82 | same buyer, same object |  |
| 11 | Onderhoud natte koeltorens (Q1 2025 | Midden) | 2024-12-06 | https://web.archive.org/web/20241206225829/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/14995-2025 | 2025-01-10 | 35 | same buyer, same object |  |
| 12 | Mediadiensten (Q1 2025 | Midden) | 2024-12-06 | https://web.archive.org/web/20241206225829/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/19828-2025 | 2025-01-13 | 38 | same buyer, same object |  |
| 13 | Onderwijscentrum ADD Binnenstad (Q1 2025 | Midden) | 2024-12-06 | https://web.archive.org/web/20241206225829/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/193452-2025 | 2025-03-26 | 110 | same buyer, same object |  |
| 14 | Datacenter (Q2 2025 | Midden) | 2024-12-06 | https://web.archive.org/web/20241206225829/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/153154-2025 | 2025-03-10 | 94 | same buyer, same object |  |
| 15 | Onderhoud Koelinstallaties (Q2 2025 | Laag) | 2024-12-06 | https://web.archive.org/web/20241206225829/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/375929-2025 | 2025-06-11 | 187 | same buyer, same object |  |
| 16 | Onderhoud PV panelen (Q2 2025 | Laag) | 2024-12-06 | https://web.archive.org/web/20241206225829/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/459296-2025 | 2025-07-15 | 221 | same buyer, same object |  |
| 17 | Repository omgeving voor 2 collecties (Q1 2025 | Midden) | 2024-12-06 | https://web.archive.org/web/20241206225829/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/223303-2025 | 2025-04-07 | 122 | inferred (CN "Hosting ... DSpace") |  |
| 18 | Realisatie Van Unnik (Q1 2025 | Midden) | 2024-12-06 | https://web.archive.org/web/20241206225829/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/44929-2025 | 2025-01-22 | 47 | inferred (CN "bouwteam project Uniek") |  |
| 19 | Renovatie Transcomplex - ontwerpdiensten (Q1 2025 | Midden) | 2024-12-06 | https://web.archive.org/web/20241206225829/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/679496-2025 | 2025-10-16 | 314 | same buyer, same object |  |
| 20 | Groenonderhoud buitenruimte (Q2 2025 | Midden) | 2025-05-16 | https://web.archive.org/web/20250516043353/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/582289-2025 | 2025-09-05 | 112 | same buyer, same object |  |
| 21 | Multifunctionals (Q3 2025 | Midden) | 2025-05-16 | https://web.archive.org/web/20250516043353/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/708766-2025 | 2025-10-27 | 164 | same buyer, same object |  |
| 22 | Onderhoud camerabewakingssystemen (Q3 2025 | Laag) | 2025-05-16 | https://web.archive.org/web/20250516043353/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/561156-2025 | 2025-08-28 | 104 | same buyer, same object |  |
| 23 | Lockdown browser software (Q3 2025 | Laag) | 2025-05-16 | https://web.archive.org/web/20250516043353/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/845187-2025 | 2025-12-18 | 216 | same buyer, same object (VEAT blokkeersoftware) |  |
| 24 | Elektrische veiligheidsinspecties (Q3 2025 | Midden) | 2025-07-08 | https://web.archive.org/web/20250708163833/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/535845-2025 | 2025-08-18 | 41 | same buyer, same object |  |
| 25 | Realisatie SL2 (Q3 2025 | Midden) | 2025-07-08 | https://web.archive.org/web/20250708163833/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/549203-2025 | 2025-08-22 | 45 | same buyer, same object |  |
| 26 | Ruimte-inventarisatie & Asset- en onderhoudsmanagement software (Q3 2025 | Laag) | 2025-07-08 | https://web.archive.org/web/20250708163833/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/820720-2025 | 2025-12-10 | 155 | same buyer, same object (RIOM) |  |
| 27 | Onderhoud gasdetectie- en gasdistributiesystemen (Q4 2025 | Laag) | 2025-07-08 | https://web.archive.org/web/20250708163833/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/162994-2026 | 2026-03-09 | 244 | same buyer, same object |  |
| 28 | Realisatie Kassencomplex BoTu (Q1 2026 | Laag) | 2026-01-21 | https://web.archive.org/web/20260121092608/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/376198-2026 | 2026-06-02 | 132 | same buyer, same object |  |
| 29 | Renovatie Janskerkhof 13-13a (Q1 2026 | Midden) | 2026-01-21 | https://web.archive.org/web/20260121092608/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/766716-2026 | 2026-11-04 | 287 | same buyer, same object |  |
| 30 | Renovatie Academiegebouw (Q2 2026 | Hoog) | 2026-04-17 | https://web.archive.org/web/20260417024217/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/281873-2026 | 2026-04-24 | 7 | same buyer, same object |  |
| 31 | Keuring en reiniging zuurkasten (Q2 2026 | Laag) | 2026-04-17 | https://web.archive.org/web/20260417024217/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/631594-2026 | 2026-09-14 | 150 | same buyer, same object |  |
| 32 | Onderhoud bouwkundig (Q2 2026 | Laag) | 2026-04-17 | https://web.archive.org/web/20260417024217/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/619216-2026 | 2026-09-08 | 144 | same buyer, same object |  |
| 33 | Citrix beheer (Q3 2026 | Laag) | 2026-04-17 | https://web.archive.org/web/20260417024217/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/620296-2026 | 2026-09-09 | 145 | same buyer, same object |  |
| 34 | Bibliotheekinformatiesysteem (Q3 2026 | Midden) | 2026-04-17 | https://web.archive.org/web/20260417024217/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender | https://ted.europa.eu/en/notice/-/detail/635040-2026 | 2026-09-15 | 151 | same buyer, same object (Library Management System) |  |

## Open predictions (UU live calendar, fetched 2026-11-28)

Rows that are still listed and have no matching UU TED notice up to 2026-11-23 (checked against the 213 cached notices):

- Afvalinzameling en -verwerking. Europees, Q4 2026, Laag.
- Bezettingsgraadmetingen met sensoren. Europees, Q4 2026, Midden.
- Batterijopslag op USP. Nationaal, Q4 2026, Laag. It has been on the calendar since 2026-01-21 (then Q1 2026).
- Training Nederlandse taalvaardigheid. Europees, Q4 2026, Laag. Possibly related to the VEAT "NT2-onderwijs" 328625-2026 of 2026-05-13 (not checked).
- ICT-contractering. Europees, Q1 2027, Midden.
- Ongediertebestrijding. Europees, Q1 2027, Laag.
- Trans renovatie-realisatie. Europees, Q1 2027, Laag. Listed since 2026-04-17 as Q2 2026.

Still listed but already published: Pipetpunten (TED 675572-2026, 2026-10-01), Upgrade van NMR-microscoop (VEAT 782277-2026, 2026-11-10; no capture before then, so not counted), Detachering participatiebanen (689300-2026), Onderhoud gasdistributie (700973-2026), Biologisch veevoer (646984-2026). So the live page is not cleaned, and the rule must drop rows already matched on TED.

Short-lead (Q4 2026): 4 rows, expected by about 2026-12-31. None is a lab or medical object.


### Open predictions: Västra Götalandsregionen (plan dated 2026-02-11, no contract notice found on TED by 2026-11-26)

On target for Viran's clients, planned start in the second half of 2026, so due now:
- **Magnetresonans (MRI 1.5T and 3T)**, Opererande specialiteter, H2 2026.
- **Ortopediska frakturimplantat**, H2 2026. RFIs 669168-2026 (2026-09-29) and 682768-2026 (2026-10-05) are out, so the contract notice is likely within weeks.
- Autoklaver & service, H2 2026. Invasiv tryckmätning, H2 2026.
- Kontrastinjektorer till angiografi, H2 2026. Bildplattescanners (Folktandvården), H2 2026. Kombinationsutrustning CBCT/panoramaröntgen, H2 2026.
- Inkubatorer för laboratoriebruk, H2 2026. Patientnära analyser, manuella snabbtester, H2 2026 (RFI 700414-2026 "F-Hb och Strep A", 2026-10-12).
- CRRT maskin och förbrukning, Urinblåsescanners, Utrustning för nattlig andningsregistrering: H2 2026.
- Spring 2026 rows not yet out (overdue): Mobila c-bågar, Ultraljud för radiologi, Patientnära analysutrustning hematologi, Defibrillatorer, Hjärtlungmaskiner. Manuell diagnostisk mätutrustning had an "Extern remiss" (draft tender documents) on 2026-10-08 (695571-2026), so its contract notice is short-lead, within weeks.
- H1 2027: Linjäracceleratorer/strålbehandlingsutrustning, Anestesiarbetsstationer (incl. MR), Autotransfusion, Transportventilator, Basutrustning för patologi, System för immunhematologi, Patientnära koagulation, Ultraljud för kardiologi, Mini c-båge.

### Open predictions: Uppsala universitet

- **Instrument och apparater för laboratorier (framework)**, planned start autumn 2026, contract start 2027-09-01. Listed since at least 2025-10-14, still listed 2026-11-28, no TED notice yet. Expected within about 3 months.
- IT - Datorkluster och lagring, planned spring 2026, contract 2027-01-01. Not on TED yet, so overdue.

## Other countries (where the same source exists)

- NL: universities and hogescholen publish an "aanbestedingskalender" or "inkoopkalender". Hogeschool Leiden's policy says one is set each year (not checked whether it is public). Commercial aggregators (tenderview.ai "tenderkalender", aanbestedingskalender.nl) already sell something called a "tender calendar". Not checked whether they scrape buyer calendars or only notices.
- SE: proven here for VGR and Uppsala. Others publish too: Region Halland "Upphandlingsplan 2026/27" (medtech rows such as Patientövervakning MR and neonatal ventilators; the URL from search returned 404 today), Region Jämtland Härjedalen and Region Gotland (plans attached to board agendas), Luleå kommun "Planerade upphandlingar", and SLU (a two-year plan).
- SE, continued: regions and central purchasing bodies publish yearly upphandlingsplaner as PDFs. Region Skåne has 2020 to 2026 (https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2026.pdf, returned HTTP 403 to our server and was not read). Adda (https://www.adda.se/globalassets/2.-upphandling-ramavtal/8.-upphandlingsplan-2026/adda_upphandlingsplan_2026_a4_webb_ny.pdf, HTTP 200) and Kammarkollegiet SIC (avropa.se upphandlingsplan) also publish them. Not matched to tenders yet.
- FI, DK, DE, UK: not checked by this researcher (see the calendar-and-events researcher).

## Limits

- Portal-lag numbers depend on Viran's `published_at`, which for some portals is a crawl or update date (BE, LT, DK eu_supply, FR achatpublic).
- Calendar signal dates come from archive captures, which are irregular (gaps of up to 4 months), so leads are lower bounds and some pairs are lost.
- Pairs are hand-matched by title. "Inferred" means the names differ.
- Three buyers only. The conversion rates (UU 69%, VGR medtech 63%) are not general. The VGR TED query matches the buyer name "Västra Götalandsregionen" only, so notices filed under a hospital name could be missed, which would make our miss count too high. Rows can come from earlier captures that we did not parse (3 captures had no table).
- The calendar misses one-off instrument purchases (most go by VEAT).

## How to rerun

```
cd /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/portal-lag-exhaust
PY=/bulk2/runs/prompthack-viran/venv/bin/python
$PY -I lag.py          # Part 1a -> lag_by_portal.csv, lag_by_country.csv, pairs.csv
$PY -I dispatch.py     # Part 1b -> dispatch_gap_by_country.csv
# UU calendar: CDX list, then each capture saved as https://web.archive.org/web/<ts>id_/<url> into
#   /bulk2/runs/prompthack-viran/work/portal-lag-exhaust/uu_wayback/<ts>.html
$PY -I parse_tables.py /bulk2/runs/prompthack-viran/work/portal-lag-exhaust/uu_wayback uu_calendar_snapshots.json
$PY -I tedq.py uu 'buyer-name ~ ("Universiteit Utrecht") AND publication-date>=20240601'
$PY -I tedq.py vgr 'buyer-name ~ ("Västra Götalandsregionen") AND publication-date>=20260101'
$PY -I tedq.py uppsala 'buyer-name ~ ("Uppsala universitet") AND publication-date>=20250101'
# VGR plan: curl the PDF URL into se_plans/, then pdftotext -layout; pairs are in vgr_pairs.json
# Uppsala: archive capture 20251014194644 parsed with parse_tables.py -> uppsala_plan_snapshots.json
```
The pair matching is by hand. The pairs are in `uu_pairs.json`, next to the scripts.

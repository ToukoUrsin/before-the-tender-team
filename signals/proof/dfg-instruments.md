# DFG large-instrument grants (GEPRIS) -> German university instrument tender

Checked 28 Nov 2026. Scripts: `hackathon/signals/proof/dfg-instruments/`. Data: `/bulk2/runs/prompthack-viran/work/dfg-instruments/`.

## Verdict

PARTIAL. The link works: an approved DFG instrument (university + instrument name in GEPRIS) is followed by a TED tender for the same instrument from the same university, often within the grant year. But GEPRIS shows only the funding **year**, and backward publication dates are not archived. So per-case lead time can be proven only where a dated DFG call or press release exists (2 medtech chains below), or from now on by polling GEPRIS weekly.

## Rule

1. **Watchlist rule.** Each week, pull every new GEPRIS project in programme "Forschungsgroßgeräte" (FUGG, Art. 91b GG) and "Großgeräteinitiative". Each project names the university, the clinic or institute, and the instrument (e.g. "3T Magnetresonanztomograph (FUGG)", Köln). Expect a TED supply tender (or a VEAT, a notice of a planned direct award to one named supplier) for that instrument from the same university or its university hospital. 2024 cohort: tenders came a median of 351 days after 1 Jan of the grant year, interquartile range 252 to 410 days. 2025 cohort: median 291 days, with 5 of 56 published before 1 Jan of the grant year.
2. **DFG-initiative rule.** When the DFG publishes a call for a "Großgeräteinitiative" (dated, on dfg.de) and later the awarded sites (university press releases), the DFG itself tenders the instruments as buyer "Deutsche Forschungsgemeinschaft e.V.", quoting the grant file number "INST nnn/nnn-1". Seen 93 to 262 days after the award press release.
3. **Who to contact.** The applicant institute or clinic named in GEPRIS (it writes the specification), and the university's central procurement office (Zentrale Vergabestelle) or the university hospital's purchasing department (Einkauf). For initiatives, the DFG's procurement unit in Bonn (group "WGI"). The instrument value is known in advance: FUGG starts at about EUR 200k at universities, which is close to the EU threshold, so most of these purchases reach TED.

## Sources

- **GEPRIS API**, no key: `POST https://gepris.dfg.de/backend/project/search` with body `{"query_string":"*","dfg_verfahren_1":["FUGG"],"from":0,"size":50}`. Fields: `prj_id`, `prj_titel` (instrument), `prj_beginn_jahr` (funding year), `bt_ins_json` (university and institute), `prj_verfahren`. 6,003 FUGG projects; 263 "Gerätebezogene Förderung" projects (`dfg_verfahren_1:["GBF"]`, including 137 Großgeräteinitiative projects). By year: 2024: 236, 2025: 278, 2026: 413.
  - Date: funding year only. "Datenstand" (data as of) is shown via `GET /backend/project/age`; it said 25.11.2026 today. `GET /backend/general/homepage` gives monthly counts of new projects: Jun 2026 625, Jul 475, Aug 566, Sep 302, Oct 438. So a weekly diff gives a first-seen date. That is the forward pipeline.
  - Backward dates: the Wayback Machine has only 1 of 143 matched project pages (CDX lookups). Old GEPRIS had monthly "new projects" pages (`gepris.dfg.de/gepris/suche/projekt/august_2024` etc.). Wayback has them, but only the first page of 10 results. Not enough for a backtest.
- **DFG calls (dated):** "Information for Researchers" No. 9, 29 Jan 2024, clinical hyperpolarisers https://dfg.de/en/news/news-topics/announcements-proposals/2024/ifr-24-09 ; No. 5, 16 Jan 2025, multimodal MPI https://www.dfg.de/en/news/news-topics/announcements-proposals/2025/ifr-25-05 (page dates read today).
- **Award announcements (dated):** Kiel NorthPole hyperpolariser, 15 Apr 2025, https://www.mitarget.org/2025/04/great-news-for-quantum-enthusiasts-dfg-to-fully-fund-northpole-project-with-3-5-me/ ; Lübeck MPI-CT-hyperthermia scanner, EUR 4.3m, press release dated 15 Dec 2025, https://www.imte.fraunhofer.de/en/press-media/pressreleases/DFG_approves_innovative_MPI_scanner_for_Luebeck.html
- **TED.** Search API full text (`FT ~ ("Deutsche Forschungsgemeinschaft")`, `buyer-name ~ ("Deutsche Forschungsgemeinschaft")`, `FT ~ ("Art. 91b")`): 6,049 cached notices. Local TED mirror `/bulk2/runs/prompthack-viran/ted` (Aug 2024 to Nov 2026, still building, some months missing): 68,585 German supply notices.
- **Identifiers in tenders.** "INST 90/1482-1 FUGG" style DFG file numbers. 65 TED notices since Oct 2023 quote one, almost all with the DFG as buyer. University-run tenders rarely quote it; they write "DFG GG", "Forschungsgroßgerät nach Art. 91b GG" or "Großgeräte der Länder". GEPRIS does not show INST numbers, so no exact key join.

## Measured numbers

- GEPRIS FUGG to TED, matched on same university city and instrument title (overlap score at least 0.8), against the local TED mirror (68,585 German supply notices, Aug 2024 to Nov 2026, with gaps):
  - 2024 grants: 40 of 236 (17%) have a matched TED notice; 0 before 1 Jan 2024; median 351 days after 1 Jan of the grant year.
  - 2025 grants: 56 of 278 (20%); 5 before 1 Jan 2025; median 291 days.
  - 2026 grants: 47 of 413 (11%), still open.
  - Only 29 of the 143 matched tender texts name the DFG, a Großgerät, an INST number or FUGG. The rest are linked by same buyer and same object only. Precision not hand-measured; spot checks show some false matches on generic titles ("Massenspektrometer", "Mass Spectrometer").
  - The 17 to 20% is a lower bound. The mirror has missing months; title matching is strict; some purchases go via national portals or as VEATs; part of the 2024 cohort was tendered before Aug 2024.
- Tenders without a GEPRIS signal: 134 German supply notices in the TED data name a DFG Großgerät, Großgeräte der Länder or an INST number. Many belong to the Länder programme "Großgeräte der Länder", which GEPRIS does not list (e.g. Uniklinik Aachen SPECT/CT, LINAC, 3T MRT; MHH X-ray workstations). Not quantified.
- Counter-signal: Uniklinik Köln tenders say "Der Zuschlag kann erst nach Zuwendung der finanziellen Mittel (DFG/Land NRW) erfolgen", i.e. the award waits for the grant. So some tenders are published before the grant is public.
- DFG as buyer: 671 TED notices with buyer "Deutsche Forschungsgemeinschaft e.V."; 65 instrument notices quote an INST number (2023 to 2026).

## Cases

Signal date = public date where one exists; otherwise the GEPRIS funding year (marked). TED URL = https://ted.europa.eu/en/notice/-/detail/<number>.

| # | Signal (date) | Signal URL | Tender (date) | Tender URL | Days | Link type |
|---|---|---|---|---|---|---|
| 1 | Kiel NorthPole clinical hyperpolariser award announced (2025-04-15); GEPRIS 553594132, Großgeräteinitiative 2025; call 2024-01-29 | mitarget.org link above; https://gepris.dfg.de/gepris/projekt/553594132 | DFG tenders 4 hyperpolarisers on the same day (2025-12-12): 826293-2025 "Clinical PHIP-based Hyperpolarisers" INST 40/698-1; 827551-2025 INST 37/1317-1; 828072-2025 INST 257/747-1; 828873-2025 INST 222/1585-1 | https://ted.europa.eu/en/notice/-/detail/826293-2025 | 241 (683 from the call) | Same programme and object: 4 GEPRIS awards (Ulm 553580453, Tübingen 553592366, Aachen 553593000, Kiel 553594132) and 4 tenders. Which INST number belongs to which site: not checked |
| 2 | Lübeck MPI-CT-hyperthermia scanner approved, press release (2025-12-15) | imte.fraunhofer.de link above | DFG CN "Device for MPI-CT-Hyperthermia", INST 392/204-1 (2026-03-18); contract award notice 350514-2026 (2026-05-22); VEAT "MPI instrument" INST 392/204-1, 606772-2026 (2026-09-03) | https://ted.europa.eu/en/notice/-/detail/185650-2026 | 93 | Same object (tender title equals the press-release instrument) |
| 3 | Würzburg SMPI (Southern Germany MPI centre), GEPRIS 572602692, Großgeräteinitiative 2026; call 2025-01-16 | https://gepris.dfg.de/gepris/projekt/572602692 | DFG VEAT "MPI-Tomograph für Proben bis 30cm", INST 93/1174-1 (2026-09-16) | https://ted.europa.eu/en/notice/-/detail/638098-2026 | 608 from the call | Inferred (INST 93 = Würzburg not checked) |
| 4 | FAU Erlangen 4D-STEM camera, GEPRIS 536748771 (2024); tender quotes "Genehmigung ... (INST 90/1482-1 FUGG) vom 5.1.2024" | https://gepris.dfg.de/gepris/projekt/536748771 | CN (2024-07-08) | https://ted.europa.eu/en/notice/-/detail/404770-2024 | 185 from approval (approval date not public) | Tender text names the grant and its approval date |
| 5 | Universität Siegen probe station, GEPRIS 575378950 (2025) | https://gepris.dfg.de/gepris/projekt/575378950 | CN (2025-12-11), text: "im Rahmen des DFG-Großgeräteprogramms", budget EUR 466,000; re-run 119711-2026, 176844-2026 | https://ted.europa.eu/en/notice/-/detail/824535-2025 | 344 from 1 Jan 2025 (year-level) | Tender text names DFG programme + same object |
| 6 | Uni Rostock dual-line femtosecond laser for multiphoton microscope, GEPRIS 567866377 (2025) | https://gepris.dfg.de/gepris/projekt/567866377 | VEAT, Universitätsmedizin Rostock, "INST 264/261-1 FUGG" (2025-12-23) | https://ted.europa.eu/en/notice/-/detail/857749-2025 | year-level | Tender text names the grant + same object |
| 7 | Uniklinik Erlangen IR hyperspectral microscope, GEPRIS 552405662 (2025) | https://gepris.dfg.de/gepris/projekt/552405662 | CAN "Forschungsgroßgerät nach Art. 91b GG" (2025-10-31) | https://ted.europa.eu/en/notice/-/detail/721901-2025 | year-level | Tender text names the programme + identical title |
| 8 | RPTU uPLC triple-quad MS, GEPRIS 549465473 (2024; first Wayback capture 2025-10-17) | https://gepris.dfg.de/gepris/projekt/549465473 | CAN "DFG GG uPLC ..." (2024-11-26) | https://ted.europa.eu/en/notice/-/detail/721310-2024 | year-level | Tender text names DFG GG + identical title |
| 9 | RPTU laser cladding machine, GEPRIS 547272909 (2025) | https://gepris.dfg.de/gepris/projekt/547272909 | CN "DFG GG Laserauftragschweißanlage" (2025-06-25) | https://ted.europa.eu/en/notice/-/detail/408801-2025 | year-level | Tender text names DFG GG + same object |
| 10 | Uni Köln preclinical PET/CT, GEPRIS 573088104 (2026) | https://gepris.dfg.de/gepris/projekt/573088104 | Uniklinik Köln CN "PET/CT", award pending "Zuwendung (DFG/Land NRW)" (2026-08-10) | https://ted.europa.eu/en/notice/-/detail/553570-2026 | 221 from 1 Jan 2026 (year-level) | Tender text names DFG + same buyer and object |
| 11 | Uni Köln preclinical SPECT/CT, GEPRIS 573088252 (2026) | https://gepris.dfg.de/gepris/projekt/573088252 | Uniklinik Köln CN "SPECT/CT" (2026-08-13) | https://ted.europa.eu/en/notice/-/detail/561411-2026 | 224 (year-level) | Tender text names DFG + same buyer and object |
| 12 | Uni Köln multiphoton microscope, GEPRIS 569361386 (2026) | https://gepris.dfg.de/gepris/projekt/569361386 | Uniklinik Köln CN (2026-05-27) | https://ted.europa.eu/en/notice/-/detail/360382-2026 | 146 (year-level) | Tender text names DFG + same buyer and object |
| 13 | TU München additive PCB manufacturing, GEPRIS 568740589 (2026) | https://gepris.dfg.de/gepris/projekt/568740589 | CN, "Finanzierung ... aus Mitteln der DFG" (2026-03-27) | https://ted.europa.eu/en/notice/-/detail/213983-2026 | 85 (year-level) | Tender text names DFG + same object |
| 14 | Charité 5-laser flow cytometer, GEPRIS 576786112 (2025) | https://gepris.dfg.de/gepris/projekt/576786112 | Charité CN (2026-01-30) | https://ted.europa.eu/en/notice/-/detail/71176-2026 | year-level | Same buyer and object (inferred) |
| 15 | Freiburg multiplex immunofluorescence platform, GEPRIS 559178177 (2025) | https://gepris.dfg.de/gepris/projekt/559178177 | Uniklinik Freiburg CAN (2025-10-22) | https://ted.europa.eu/en/notice/-/detail/696998-2025 | year-level | Same buyer and object (inferred) |
| 16 | Kiel 4D high-resolution fluorescence microscope, GEPRIS 579563494 (2026) | https://gepris.dfg.de/gepris/projekt/579563494 | CAU Kiel CN (2026-07-31) | https://ted.europa.eu/en/notice/-/detail/531938-2026 | 211 (year-level) | Same buyer and identical title (inferred) |
| 17 | Greifswald 6-laser flow cytometer, GEPRIS 575845467 (2026) | https://gepris.dfg.de/gepris/projekt/575845467 | Universitätsmedizin Greifswald VEAT (2026-08-20) | https://ted.europa.eu/en/notice/-/detail/577925-2026 | 231 (year-level) | Same buyer and object (inferred) |

All 143 matched pairs: `pairs_gepris_ted.csv` (column `dfg_named` = tender text names DFG, a Großgerät, INST or FUGG).

## Open predictions

`open_predictions_2026.csv`: 195 GEPRIS FUGG 2026 lab or medical instruments with no matched TED tender yet. Expected window: rest of 2026 to end of 2027 (2025 cohort median 291 days after 1 Jan of the grant year). Medtech examples:
- Uni Köln, 3T MRT (573088363); Uni Ulm, 3 Tesla MRT replacement (584399948); Charité, whole-body 3T multinuclear MR with hyperpolariser (589719660); Uni Greifswald, 0.55T low-field MRT (584586978); Freiburg, next-generation low-field MRT (581746004).
- Uni Ulm preclinical 11.7T small-animal MRT (584786972), Charité 7T preclinical MR electronics upgrade (585305733), Uni Duisburg-Essen 7T MRT upgrade (576575784), Uni Münster cyclotron modernisation (584871736).
- Uni Ulm micro-CT (583909281, 594993293), Greifswald µCT (584146663), MHH confocal (578471712), Freiburg 5-laser cell sorter (582518926), Leipzig laboratory-medicine LC-MS (584879128).
- DFG initiatives: MPI call 2025, with Lübeck and Würzburg already tendered; other awarded sites, if any, not checked.

## Other countries

Same mechanism, named instrument grants to public buyers (all not checked today):
- US: NIH S10 shared-instrumentation awards (RePORTER API, exact award date); NSF MRI (award API).
- UK: UKRI Gateway to Research equipment grants.
- Switzerland: SNSF R'Equip (P3 database).
- Finland: Research Council of Finland FIRI decisions.
- EU: ESFRI roadmap.
- Japan: KAKEN lists grants but no instrument programme like FUGG (not checked).
- Germany also has "Großgeräte der Länder" (state-funded, DFG-reviewed); it is not in GEPRIS but appears in tender texts.

## Limits

- GEPRIS gives a year, not a date; per-project publication dates before today cannot be proven (Wayback holds 1 of 143 project pages). Lead times above are measured from 1 Jan of the grant year, an assumption, not a public date.
- Some tenders come before the grant (Köln "award only after funding").
- Matching is title + city, not a shared key; the INST number in tenders is not in GEPRIS.
- The local TED mirror was still building (missing months), so match rates are lower bounds.
- Precision of the 143 matches is not hand-measured; 29 have the DFG named in the tender.

## How to rerun

```
cd /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/dfg-instruments
python3 -I harvest_gepris.py /bulk2/runs/prompthack-viran/work/dfg-instruments/gepris/fugg_all.json FUGG
python3 -I harvest_gepris.py /bulk2/runs/prompthack-viran/work/dfg-instruments/gepris/gbf_all.json GBF
python3 -I gepris_table.py /bulk2/runs/prompthack-viran/work/dfg-instruments/gepris/fugg_all.json /bulk2/runs/prompthack-viran/work/dfg-instruments/gepris/fugg.csv
python3 -I tedq.py 'buyer-name ~ ("Deutsche Forschungsgemeinschaft")' 5000      # TED API, cached
/bulk2/runs/prompthack-viran/venv/bin/python -I rate.py          # GEPRIS x local TED mirror -> rate_matches.json
python3 -I export_pairs.py pairs_gepris_ted.csv
/bulk2/runs/prompthack-viran/venv/bin/python -I verify.py pairs_gepris_ted.csv 553570-2026
python3 -I lead.py open_predictions_2026.csv
/bulk2/runs/prompthack-viran/venv/bin/python -I pairs.py         # tenders naming DFG Großgerät, with GEPRIS candidates
```
Forward pipeline: run harvest_gepris.py weekly and diff the IDs; the first-seen date is the signal date.

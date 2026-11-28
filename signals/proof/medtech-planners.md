# Precursor purchase: med-tech / lab planning services before equipment tenders

Researched 28 Nov 2026 (40-min box). Everything below was checked that day on TED data unless marked "not checked".

## Verdict
PARTIAL: real, dated same-object pairs exist and the planner firm is a named contact, but it is almost only a German signal on TED, and as a buyer-level rule it adds little lift (DE 52% vs 31% baseline; all countries 53% vs 49%) and covers only 2.8% of equipment tenders.

## Rule
1. A hospital, university or research body publishes on TED a planning-services notice (CPV 71*) whose title/description names medical-technology or lab planning (German: "Fachplanung Medizintechnik", "Anlagengruppe 7 / medizin- und labortechnische Anlagen", "Laborplanung", "MTP-Planung"; Nordic: "medicinteknisk", "sairaalalaite"). If the title names a device or a device room (biplane angiography, linear accelerator, hybrid OP, central sterilisation/ZSVA/AEMP), expect that device's tender from the same buyer in about 12 months (Reutlingen case: 377 days). If it names a building ("Neubau Bettenhaus", "Erweiterung Institut"), expect capital-equipment tenders 1-3.5 years later (median per class below).
2. Contact the winning planning firm (award notice, field winner name). It writes the equipment specification (HOAI LPH 6-7 = tender documents for KG 474 "medizin- und labortechnische Anlagen").

## Sources
- TED notices, CPV 71*, read from the local TED mirror `/bulk2/runs/prompthack-viran/ted/notices` (TED monthly bulk XML packages, 2023-01 to 2026-11; built by another researcher that day). Signal date = TED publication date (`pub_date`, OJ S issue). That is the date it was public. URL: https://ted.europa.eu/en/notice/-/detail/<pub_number>.
- Fields used: `title`, `description`, `lot_titles`, `lot_descriptions` (planning text), `cpvs`, `buyer_name`, `winner_names` (planner firm, on award notices), `form_type`/`notice_type`.
- Equipment side: same mirror, contract notices only, either a capital-equipment CPV (3311 imaging; 33162/331922/33167 operating theatre; 33191 sterilisation; 39180/39181 lab furniture; 3851-3854, 3843, 3891, 3895, 3312 lab and analysers) or a device word in the title. German hospital new builds often tender equipment as KG 474 lots under works CPV 45215140 (Ortenau Achern angiography 551060-2024 did), so CPV alone misses them.
- TED search API (full-text, 2018+) for older candidates: `/bulk2/runs/prompthack-viran/work/medtech-planners/tedcache/p_de.jsonl` (2,643 hits for Medizintechnik/Labortechnik/Laborplanung, CPV 71) and `p_nord.jsonl` (438). The API returns no description for pre-2023 notices, so these were not text-checked and are not in the rates.
- Viran's dataset (documents.parquet): equipment tender documents that name the planner. Examples: Asklepios Klinik Schwalmstadt RDG-E tender (bkms:DE:43b9df76-..., 2026-07-13). Its drawing title block says "FACHPLANER Ing.-Büro ... HOSPITAL PLANUNGEN ... Medizintechnik" (medplan4u.de). CHdN Ettelbruck MRI replacement (pmp:LU:545909_2602673, 2026-10-11) carries "FACHPLANUNG MEDIZINTECHNIK". Uniklinik Bonn radiography (ted 406295-2026) has a "Fachplaner (extern)" field in the plan. So the documents confirm that a med-tech planner sits between planning and device tender. Only 2 of 55k documents name one in a parseable way, though.

## Measured numbers (mirror, text-checked planning notices, hospital/research buyers)
- Text-checked med-tech/lab planning notices 2023-01..2026-11: 643 notices (DEU 608, CZE 25, LUX 3, AUT 2, FRA 2, POL/SWE/FIN 1 each).
- Cohort: buyers whose first such notice came 2023-01..2024-06 (>= 29 months of follow-up). n=105. 56 (53%) later published a capital-equipment contract notice on TED by 2026-11. Median 120 days to the first one (any object; mostly unrelated routine buys).
- Median days from planning notice to first later tender of that class: imaging 213 (n=43), lab analysers/instruments 278 (n=30), sterilisation 348 (n=18), lab furniture 352 (n=10), operating theatre 450 (n=16).
- Baseline: same buyer types with CPV 71 notices but no med-tech/lab planning text: 49% (604/1,241). Germany only: signal 52.5% (53/101) vs baseline 31% (115/368). Lift 1.7x in DE, about none overall.
- Coverage: of 12,815 capital-equipment contract notices by hospital/research buyers 2025-07..2026-11, 353 (2.8%) came from a buyer with an earlier text-checked planning notice. Most equipment tenders have no such signal (replacements need no planner).
- Same-object pairs found automatically (title-token overlap between planning and equipment notice, same buyer): 19 candidates. Most are planning-to-planning (several lots). Hand check: 2 exact same-object device pairs (below).

## Cases
Link types: SO = same buyer and same object named in both titles; SB = same buyer only (object differs or unclear); INF = inferred.

| # | Signal date | Signal (planning notice) | Tender date | Tender | Days | Link |
|---|---|---|---|---|---|---|
| 1 | 2023-06-20 | Kreiskliniken Reutlingen, "Einbau einer biplanen Angiographieanlage, Fachplanung Medizintechnik (§55 HOAI)" https://ted.europa.eu/en/notice/-/detail/367500-2023 | 2024-07-01 | "Biplane Angiographieanlage" https://ted.europa.eu/en/notice/-/detail/389361-2024 | 377 | SO |
| 2 | 2023-06-20 | Max-Planck-Gesellschaft, "MPI für biologische Kybernetik, Erweiterung Institut: Laborplanung" (AG 7, KG 474/611/612) https://ted.europa.eu/en/notice/-/detail/367199-2023 | 2026-11-16 | "MPI biologische Kybernetik Tübingen, Erweiterung Institut (Neubau): Autoklaventechnik" (3 pass-through + 2 pass-box autoclaves) https://ted.europa.eu/en/notice/-/detail/795615-2026 | 1245 | SO |
| 3 | 2023-03-03 | Universitätsklinikum Magdeburg, "Austausch Linearbeschleuniger 2 - Generalplaner" (AG 7 medizin- und labortechnische Anlagen) https://ted.europa.eu/en/notice/-/detail/128179-2023 (award 253165-2023, planner Büro Tina Kaiser Architektin.Ingenieure) | 2026-10-22 | "Tomo-Therapie-Gerät" (direct-award pre-notice) https://ted.europa.eu/en/notice/-/detail/732353-2026 | 1329 | INF (radiotherapy unit replacement; the tender does not cite the linac project) |
| 4 | 2023-03-03 | same as 3 | 2023-11-27 | "Röntgenverifikationssystem" (CPV 38582000) https://ted.europa.eu/en/notice/-/detail/718598-2023 | 269 | INF |
| 5 | 2023-09-06 | Universitätsklinikum Düsseldorf, "Labor- und Medizintechnikplanung (KG 474, KG 612) - Neubau ZETT" https://ted.europa.eu/en/notice/-/detail/537813-2023 | 2024-06-05 | "Massenzytometer ... Installation im Neubau ab KW 10/2025" https://ted.europa.eu/en/notice/-/detail/331462-2024 | 273 | INF (the tender says "Neubau" without naming which one) |
| 6 | 2024-06-28 | Universitätsklinikum Münster, "Neubau Infektionsstation ... P15 Planung der Medizintechnik" https://ted.europa.eu/en/notice/-/detail/386540-2024 | 2025-05-26 | "1.5-T Magnet-Resonanz-Tomograph" https://ted.europa.eu/en/notice/-/detail/337564-2025 | 332 | SB |
| 7 | 2023-07-07 | Universitätsklinikum Essen, planning incl. Laborplanung (LPH 1-8) https://ted.europa.eu/en/notice/-/detail/411440-2023 | 2024-03-28 | "Modernisierung MRT-Zentrum OZ II - Integration zweier 3T-MRT" https://ted.europa.eu/en/notice/-/detail/185739-2024 | 265 | SB |
| 8 | 2024-07-05 | Klinikum Aschaffenburg-Alzenau, Generalplanung Wahlleistungsstation incl. Fachplanung TGA + Medizintechnik (planner ash sander.hofrichter architekten GmbH) https://ted.europa.eu/en/notice/-/detail/400901-2024 | 2025-06-18 | "Röntgenanlagen ... Neubau OP" https://ted.europa.eu/en/notice/-/detail/391985-2025 ; sterilisers 392274-2025 | 348 | SB (different project) |
| 9 | 2024-11-19 | Rems-Murr-Kliniken, Generalplanung incl. Medizintechnikplanung https://ted.europa.eu/en/notice/-/detail/703578-2024 | 2025-09-08 | "RMK SD BA1 Neubau Funktionsbau - Endoskopie-Aufbereitung" https://ted.europa.eu/en/notice/-/detail/582861-2025 ; HF-Kabine 244903-2026 (2026-04-10) | 293 | SB (link to the same building not checked) |
| 10 | 2026-04-22 | Klinikum Saarbrücken, planning incl. "Betriebsorganisation und Medizintechnik" https://ted.europa.eu/en/notice/-/detail/275590-2026 | 2026-11-11 | "Klinikum_SB_MRT_2026" https://ted.europa.eu/en/notice/-/detail/786266-2026 | 203 | SB |
| 11 | 2023-05-15 | Schwarzwald-Baar-Klinikum, "TGA-MT-Planung, Fachplanung Medizintechnik ZNA" (planner MTP GmbH) https://ted.europa.eu/en/notice/-/detail/286931-2023 | 2026-02-05 | "Saalvernetzung OP-Säle (OP-DVMS)" https://ted.europa.eu/en/notice/-/detail/84807-2026 | 997 | SB |
| 12 | 2026-08-10 | Klinikum Dortmund, "Fachplanung Medizintechnik + medizinische IT" https://ted.europa.eu/en/notice/-/detail/552920-2026 | 2026-09-25 | "PET/CT-Scanner" https://ted.europa.eu/en/notice/-/detail/661294-2026 | 46 | SB (too soon to be caused by the planner) |

Misses: Lausitzer Seenland Klinikum tendered planning for a hybrid OP + high-end angiography (242427-2023, 2023-04-24; 378725-2023). No device tender found on TED by 2026-11 (it may sit below threshold, be under a framework, or be tendered nationally; not checked). Ortenau Klinikum Achern tendered its angiography, OP tables and lab benches as KG 474 lots (551060-2024, 581432-2024, 582350-2024, Sep 2024). Its med-tech planning predates the 2023 mirror and was not found.

Device-room precursor (second test): case 1 (biplane angiography room), case 3 (linac exchange) and the Lausitz hybrid OP are planning notices that name the device room. 2 of 3 were followed by the device tender (377 and 1329 days). n is too small for a rate.

## Open predictions (public now, no capital-equipment tender from that buyer yet)
Full list: `hackathon/signals/proof/medtech-planners/out/forward.csv` (87 buyers; 50 with the planner firm named). The buyer filter is a name regex, so some rows are noise (e.g. Siegen swimming pool, Greifswald theatre, both matched "Universitäts-"); the selection below was read by hand. Selection:

| Planning notice (date, TED) | Buyer and object | Planner to contact | Expected |
|---|---|---|---|
| 2024-07-01 390283-2024 (award 762759-2024, 2024-12-13) | Thüringen-Kliniken Saalfeld, Neubau Bettenhaus with ZNA, Fachplanung Medizintechnik | SGP3 Dr. Scholz Gesamtplan GmbH | ZNA/imaging/OR equipment 2027-28 (site-management planning tendered 2026-05) |
| 2024-06-25 374475-2024 (award 119682-2025, 2025-02-24) | Uniklinik Bonn, Zahnklinik Neubau Zentralsterilisation, MTP-Planung | award notice (not read) | sterilisers / washer-disinfectors, 2026-27 |
| 2023-09-06 537813-2023 (award 163000-2024) | Uniklinik Düsseldorf, Neubau ZETT (animal research facility), lab + med-tech planning | award notice (not read) | cage washers, autoclaves, lab furniture 2026-28 |
| 2024-06-28 386540-2024 (award 665138-2024) | UK Münster, Neubau Infektionsstation + Therapiebereich | award notice (not read) | ICU/isolation equipment 2026-27 |
| 2024-04-02 193351-2024 | Krankenhaus Martha-Maria Nürnberg, Erweiterung/Sanierung, TA Anlagengruppe 7 | FC-LifeScience GmbH | 2026-27 |
| 2025-02-27 131606-2025 | Herzzentrum Dresden, Medizinplanungsleistungen | Sana-Medizintechnisches Servicezentrum GmbH; sander.hofrichter architekten | cardiology/OR 2026-28 |
| 2025-12-23 856678-2025 (award 509804-2026, 2026-07-23) | Krankenhaus Porz, EKZ 2.0, Medizintechnik LPH 5-8 | SBR Behrens + Rumpf | LPH 6-7 = equipment specs now; tenders 2027 |
| 2026-01-23 53034-2026 | Elisabeth Klinikum Schmalkalden, ZNA to INZ | mtp Planungsges. f. Medizintechnik mbH | 2027 |
| 2026-07-17 497531-2026 | Ostalbkreis clinics, TA Anlagengruppe 7 (Medizin- und Labortechnik) | Teamplan GmbH | 2027-28 |
| 2026-11-17 799297-2026 | Vermögen und Bau BW (university building), TA incl. lab/med-tech | TCON Ingenieurgesellschaft; Teamplan GmbH | 2028+ |
| 2026-10-02 678073-2026 / 717270-2026 | DRK Schwesternschaft hospital, "Fachplanung Medizintechnik, Teilprojekt 1.5 Zentralisierung Angiographie" and 1.4 Endoskopie | not yet awarded | angiography system, about 12 months after award (Reutlingen pattern) |
| 2025-03-13 162939-2025 | MPI Evolutionäre Anthropologie Leipzig, Neubau, Laborplanung | IFG Ingenieurbüro für Gesundheitswesen GmbH | lab furniture/autoclaves 2027-29 (MPI Kybernetik took 41 months) |
| 2024-11-28 725524-2024 | Leibniz-Institut für Virologie, Laborplanung | dr. heinekamp Labor- und Institutsplanung GmbH | 2026-28 |

No short-lead (days or weeks) predictions: the shortest real same-object lead is 377 days.

## Other countries
- On TED this is a German (and Czech) phenomenon. HOAI makes "Fachplanung Medizintechnik / Anlagengruppe 7" a separately tendered professional service. AT and CH have the same concept (CH on simap.ch; CHUV in Viran's data), but TED shows only 2 Austrian notices.
- Nordics: 1 FIN and 1 SWE text-checked notice. Region Skåne buys "projektledare med kompetens inom medicinteknisk utrustning" (648768-2023, Tyréns Sverige AB; again 4699-2025). Finland folds equipment planning into large hospital alliance/design contracts (e.g. OYS 2030 options, HUS Kiinteistöt consulting framework in Viran's data). So this is not a separate signal there.
- UK: "equipping consultant" contracts are on Find a Tender after 2020, not TED. Not checked.
- FR "AMO équipements biomédicaux", IT "progettazione tecnologie biomediche", ES "equipamiento electromédico" exist as AMO/design lots. The TED full-text query for them was too loose (2,032 hits, mostly not planning) and was not finished.

## Limits
- Mirror covers 2023-01..2026-11 only. Long projects (>3 years) are cut off, and the cohort rate counts any later equipment tender from the buyer, not the planned project's.
- Buyer matching uses a normalised name. The same organisation under different names (e.g. "Max-Planck-Gesellschaft GV-Bauabteilung" vs "Abt. III") is missed unless matched by hand.
- Equipment tenders below EU thresholds, under frameworks/GPO (e.g. purchasing alliances), or by general contractors (MRT-Zentrum Essen was a GU tender) are invisible.
- The API candidate sets (2018-2022) were not text-checked. The FT operator matches single words, so "exklusiv Medizintechnik" also matches.

## How to rerun
```
cd /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/medtech-planners
V=/bulk2/runs/prompthack-viran/venv/bin/python
$V -I mirror_equip.py     # extract CPV 33/38/71/39180000 + device-titled 45* notices from the TED mirror
$V -I analyse.py          # planning→equipment pairs (pairs.csv, pairs.json)
$V -I measure.py          # cohort rate, baseline, per-class medians, coverage, forward.csv, measure.json
$V -I sameobj.py          # same-object candidate pairs (title tokens)
$V -I objsearch.py; $V -I objsearch2.py   # hand-check of named projects
python3 -I tedq.py p_de '(FT ~ "Medizintechnik" OR FT ~ "Laborplanung" ...) AND classification-cpv IN (71000000) AND publication-date >= 20180101'   # API, cached in /bulk2/.../tedcache
$V -I hf_scan.py; $V -I hf_planners.py   # Viran dataset: planning notices and planner names in documents
```
Outputs: `out/forward.csv`, `out/pairs.csv`, `out/measure.json`.

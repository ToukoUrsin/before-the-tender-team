# Satellite construction stage -> hospital equipment tenders (Sentinel-2)

Researcher: satellite-construction. Worked 28 Nov 2026, about 40 minutes. Everything below was measured that day unless marked "not checked".

## Verdict

PARTIAL: Sentinel-2 dates the start of groundworks to within 2-9 months with one plain rule and found 27 hospital building sites still under construction from OpenStreetMap tags alone. But equipment tenders follow the opening date, which hospitals publish themselves, not the date ground was broken. So the satellite signal is a long-range watchlist that is 2-5 years early, with a wide window. It is not a precise clock. On flagship hospitals it adds nothing over the published schedule.

## Rule

1. **Groundworks start:** use only June-September Sentinel-2 L2A pixels over the building polygon, with the cloud, shadow and snow classes (SCL) masked out. The rule fires at the first summer month where median NDVI is at most half the first summer's median, and the next valid summer month agrees. It only applies if the first summer's NDVI was at least 0.2, i.e. the plot was vegetated.
2. **Expect** a hospital's imaging tenders (MRI, CT, PET/CT, X-ray, mammography) about **27-31 months after groundworks** (n=1 hospital, Assi, with 5 imaging tenders), RFID and pharmacy automation in the same window, and loose furniture, beds and ICU devices **44-57 months after** (the last 0-12 months before opening).
3. **Who to contact:** the wellbeing services county or region that owns the hospital (Oma Häme / Kanta-Hämeen hyvinvointialue; HUS; Region Hovedstaden). Contact its medical-technology unit ("lääkintätekniikka", which ran Assi's commissioning) and the project's procurement team, about 6-12 months before the window opens.

The "envelope closed" rule (the summer the surface stops changing) is too coarse to use. It works on 2 of 5 finished sites (see below).

## Sources

- **Imagery:** Sentinel-2 L2A cloud-optimised GeoTIFFs, free and without login, through the Element84 STAC API https://earth-search.aws.element84.com/v1 (collection `sentinel-2-l2a`). Bands B02, B03, B04, B08 and B11 plus the SCL class layer. Each scene has a fixed acquisition datetime. Example: https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_34VFN_20210813_1_L2A has datetime 2021-08-13T10:03Z. **Caveat on "public on date X":** this archive item was created on 2026-08-17 (reprocessing baseline 05.00). Copernicus normally publishes a scene within about a day of acquisition, but the original publication date of each scene was **not checked**. The signal date used here is the acquisition date.
- **Site polygons:** OpenStreetMap through Nominatim and Overpass (way ids in `sites.json`). Under-construction sites were found automatically with the Overpass query `way["construction"="hospital"]` plus `landuse=construction` named sairaala/sjukhus/hospital/sygehus in FI, SE, DK, NO and EE: **27 ways**, saved in `/bulk2/runs/prompthack-viran/work/satellite-construction/osm_construction_hospitals.json`.
- **Tenders:** Viran's dataset (`hf/notices.parquet`, Hilma, TED and EU-Supply; regex on title and description for the building name). TED search API (Finland: 8,265 notices with medical/lab/furniture CPV since 2016; Denmark partial) cached in `/bulk2/runs/prompthack-viran/work/satellite-construction/ted/`.
- **Published schedules, for comparison (web, checked today):** Laakso infrastructure works began Dec 2022 and topped out 15.1.2026, main building due 2027 (STT release by the Laakso alliance, 16.1.2026, publisher 69819754 on sttinfo.fi). Bridge Hospital: site phase began 2018, handover by SRV to HUS on 30 June 2022 (https://hus.fi/en/newsroom/bridge-hospital-was-completed-schedule). Assi: operations began March 2026 (Oma Häme releases on sttinfo.fi). Nyt Hospital Nordsjælland: 6-year delay (Rigsrevisionen SR0423), move-in 2027 (Region H presentation, March 2025).

## Measured numbers

Rule results per site (`out/milestones.json`; plots `out/<site>.png`):

| Site | First-summer NDVI | Groundworks (rule) | Published start | Surface stable from | Published completion |
|---|---|---|---|---|---|
| Bridge Hospital, Helsinki | 0.236 | 2018-06 (change between scenes 2017-08-11 and 2018-06-02) | 2018 | 2022-07 | handover 2022-06-30: **match** |
| Assi, Hämeenlinna | 0.63 | 2021-08 (forest cleared between 2021-07-26 and 2021-08-13) | not checked | 2024-07 | opened Mar 2026: 20 months off |
| Laakso, Helsinki | 0.352 | 2023-06 (between 2022-09-09 and 2023-06-18) | Dec 2022: **match within the winter gap** | n/a (still building) | main building 2027 |
| Nyt Hospital Nordsjælland | 0.562 | 2020-06 (between 2019-09-22 and 2020-06-03) | not checked | n/a | move-in 2027 |
| Nova, Jyväskylä | 0.039 | none: plot already bare in 2017 | before 2017 | 2019-07 | opened Jan 2021: 18 months off |
| Kainuu (campus polygon) | 0.189 | none | 2017 (not checked) | 2023-07 | 2021: fails (whole campus, old buildings demolished) |
| Gødstrup (campus) | 0.149 | none: groundworks 2012, before Sentinel-2 | 2012 | 2025-07 | opened 2022: fails |
| NAU Aalborg (campus) | 0.14 | none: groundworks 2013, before Sentinel-2 | Oct 2013 | 2025-07 | 2025-26: roughly |
| SUH Køge (campus) | 0.131 | none | not checked | 2024-07 | not checked |

- **Groundworks rule:** fires on 4 of 4 sites that were vegetated when the Sentinel-2 series starts, and agrees with the published start on the 2 where that start was checked. In the Nordics only Jun-Sep scenes are usable, so a start that falls in winter is dated to a 9-month window. A start in summer is dated to about 2 weeks (Assi: 18 days).
- **Stability (completion) rule:** right for Bridge Hospital, 18-20 months early for Nova and Assi, wrong on campus polygons. Not usable.
- **Assi, the only site with a full equipment cycle in the data:** 10 named equipment notices, 252 to 1,726 days after the bare-soil scene. Imaging calls: 838, 839, 885 and 936 days (median about 862 days, about 28 months).
- **Buyer bursts (TED, Finland, competition notices with CPV 331/3314-3319/385/391):** Keski-Suomi (Nova): 7 in 2019, **19 in 2020**, 1 in 2021, which is the year before the Jan 2021 opening. Kanta-Häme (Assi): 2 in 2022, 14 in 2023, 25 in 2024, 23 in 2025. That is confounded by the 2023 wellbeing-county reform (Keski-Suomi and Kainuu also jump in 2023-24).
- **Imaging calls relative to opening (published dates):** Assi MRI/CT 2023-11-30, opening Mar 2026, so 27 months before. NHN MRI 2025-04-10 and PET/CT 2025-10-21, move-in 2027, so roughly 15-21 months before (exact month not checked). Relative to satellite groundworks: Assi 28 months, NHN 58-65 months. **The opening date predicts better than the groundworks date.**
- **Rate:** cannot be measured honestly. There are 4 sites with a groundworks signal and 3 with named equipment tenders. Misses: Bridge Hospital's and Nova's pre-opening equipment tenders on TED don't name the building (older notices carry only a CPV heading), so the link would be "inferred".

## Cases

Signal = date of the first Sentinel-2 scene showing the plot stripped (STAC item URL). Tender = notice that names the building. Link type for all: **tender text names the building (same buyer, same object)**.

| Site | Signal date | Signal URL | Tender date | Tender (URL) | Days | Link |
|---|---|---|---|---|---|---|
| Assi, Hämeenlinna | 2021-08-13 | https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_34VFN_20210813_1_L2A | 2022-04-22 | PIN imaging equipment for Ahvenisto hospital (Hilma 98976) https://www.hankintailmoitukset.fi/fi/public/procurement/69354/notice/98976/overview | 252 (8 mo) | tender text names the building |
| Assi | 2021-08-13 | same as row above | 2023-06-11 | RFID technologies in the new Ahvenisto hospital (Hilma 130653) https://www.hankintailmoitukset.fi/fi/public/procurement/89442/notice/130653/overview | 667 (22 mo) | tender text names the building |
| Assi | 2021-08-13 | same as row above | 2023-11-29 | PET/CT and SPECT/CT hybrid imaging + PET dispenser, TED 725037-2023 https://ted.europa.eu/en/notice/-/detail/725037-2023 | 838 (28 mo) | tender text names the building |
| Assi | 2021-08-13 | same as row above | 2023-11-30 | 3T and 1.5T MRI + CT, TED 727330-2023 (re-run 746021-2023) https://ted.europa.eu/en/notice/-/detail/727330-2023 | 839 (28 mo) | tender text names the building |
| Assi | 2021-08-13 | same as row above | 2023-12-15 | Hospital pharmacy picking-store automation (Hilma 3162) https://www.hankintailmoitukset.fi/fi/public/procedure/2700/enotice/3162/ | 854 (28 mo) | tender text names the building |
| Assi | 2021-08-13 | same as row above | 2024-01-15 | Conventional X-ray (natiivikuvaus) units, TED 26137-2024 https://ted.europa.eu/en/notice/-/detail/26137-2024 | 885 (29 mo) | tender text names the building |
| Assi | 2021-08-13 | same as row above | 2024-03-06 | Direct digital mammography, TED 136356-2024 https://ted.europa.eu/en/notice/-/detail/136356-2024 | 936 (31 mo) | tender text names the building |
| Assi | 2021-08-13 | same as row above | 2025-04-18 | Loose furniture, AWARD TED 256327-2025 (call date not checked) https://ted.europa.eu/en/notice/-/detail/256327-2025 | 1344 (44 mo) | tender text names the building |
| Assi | 2021-08-13 | same as row above | 2026-03-19 | ICU ultrasound (Hilma 44270) https://www.hankintailmoitukset.fi/fi/public/procedure/29520/enotice/44270/ | 1679 (55 mo) | tender text names the building |
| Assi | 2021-08-13 | same as row above | 2026-05-05 | Haemodialysis machines, VEAT TED 306904-2026 https://ted.europa.eu/en/notice/-/detail/306904-2026 | 1726 (57 mo) | tender text names the building |
| Hillerød NHN | 2020-06-03 | same as row above | 2025-02-17 | IT work desks for NHN, TED 104360-2025 https://ted.europa.eu/en/notice/-/detail/104360-2025 | 1720 (57 mo) | tender text names the building |
| Hillerød NHN | 2020-06-03 | same as row above | 2025-04-10 | 1.5T and 3T MRI for NHN, TED 234710-2025 https://ted.europa.eu/en/notice/-/detail/234710-2025 | 1772 (58 mo) | tender text names the building |
| Hillerød NHN | 2020-06-03 | same as row above | 2025-10-21 | PET/CT scanner for NHN, TED 691737-2025 (consultation PIN 529179-2025 on 2025-08-13) https://ted.europa.eu/en/notice/-/detail/691737-2025 | 1966 (65 mo) | tender text names the building |
| Hillerød NHN | 2020-06-03 | same as row above | 2026-03-16 | Furniture for NHN, TED 179165-2026 https://ted.europa.eu/en/notice/-/detail/179165-2026 | 2112 (69 mo) | tender text names the building |
| Hillerød NHN | 2020-06-03 | https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2A_33UUB_20200603_1_L2A | 2026-05-11 | Sound booths for audiology clinic, TED 322875-2026 https://ted.europa.eu/en/notice/-/detail/322875-2026 | 2168 (71 mo) | tender text names the building |
| Hillerød NHN | 2020-06-03 | same as row above | 2026-06-08 | Lab sample reception robot, TED 391176-2026 https://ted.europa.eu/en/notice/-/detail/391176-2026 | 2196 (72 mo) | tender text names the building |
| Laakso, Helsinki | 2023-06-18 | https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_35VLG_20230618_0_L2A | 2025-04-03 | Laakso joint hospital dose boxes (Hilma 22765) https://www.hankintailmoitukset.fi/fi/public/procedure/15456/enotice/22765/ | 655 (22 mo) | tender text names the building |
| Laakso | 2023-06-18 | same as row above | 2025-12-18 | Main-building office/common-area furniture, AWARD TED 843969-2025 https://ted.europa.eu/en/notice/-/detail/843969-2025 | 914 (30 mo) | tender text names the building |
| Laakso | 2023-06-18 | same as row above | 2026-04-14 | Psychiatric beds, TED 252438-2026 https://ted.europa.eu/en/notice/-/detail/252438-2026 | 1031 (34 mo) | tender text names the building |

19 pairs (10 Assi, 3 Laakso, 6 Nyt Hospital Nordsjælland). The Hillerød lags (about 6 years) show the main weakness: a delayed build stretches the clock, while the opening date still predicts the tenders.

## Open predictions

Each window comes from the **opening-based clock**: imaging 18-28 months before opening (Assi MRI/CT 27 months before its Mar 2026 opening; NHN MRI Apr 2025 and PET/CT Oct 2025 against a 2027 move-in), furniture and beds 0-12 months before. Satellite gives the groundworks date and finds the sites. "No tender yet" means no TED title match in my FIN and DNK extract (2016 to 27 Nov 2026) and no match in Viran's dataset, checked today.

| Site (buyer) | Satellite groundworks (scene) | Published | Equipment seen so far | Expected next | Window |
|---|---|---|---|---|---|
| Laakso joint hospital, Helsinki (HUS / City of Helsinki) | 2023-06 (https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_35VLG_20230618_0_L2A) | topped out 15.1.2026, main building 2027, whole hospital 2030 | dose boxes, furniture DPS, psychiatric beds | imaging (MRI/CT), lab automation, sterilisation for the main building | **now to end of 2026: short lead**, unless HUS buys through existing frameworks without naming Laakso |
| Kompassisairaala phase 2, Turku (Varha) | 2022-06 (https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_34VEN_20220606_0_L2A) | OSM opening_date 2028 (Varha's own date not checked) | none named | imaging, then furniture | imaging 2026-2027, furniture 2027-28 |
| BørneRiget, Copenhagen (Region Hovedstaden / Rigshospitalet) | 2021-06 (https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_33UUB_20210603_1_L2A) | opening not checked | none named in TED titles | imaging, paediatric equipment | not computable without an opening date; the Assi groundworks lag (28 months) has already passed, so this is a delay or the tenders don't name the building |
| Nyt Hospital Nordsjælland, Hillerød (Region H) | 2020-06 | move-in 2027 | MRI, PET/CT, furniture, audiology booths, lab robot | lab analysers, sterilisation, remaining clinical equipment | now to mid-2027 |
| OYS child-psychiatry new building, Oulu (Pohjois-Pohjanmaa) | not detectable (plot not vegetated in 2017) | OSM opening_date 2027 | none named | loose furniture | 2026-H2 to 2027-H1 |
| Nye Aker + Nye Rikshospitalet, Oslo (Helse Sør-Øst) | groundworks rule 2024-06 (first-summer NDVI 0.597) (https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_32VPM_20240603_0_L2A) | "Tett bygg" (weathertight shell) contract awarded 2026-02-26 (https://doffin.no/en/Notice/Details/2026-104043); OSM opening 2031 | ceiling pendants PQ 2026-07-06 (TED 463921-2026), surgical lamps PQ 2026-09-03 (TED 606426-2026) | imaging, lab, sterilisation | 2027-2029 |

Nye Aker cross-check: from the satellite groundworks scene (2024-06-03) to the first medical-equipment prequalification (2026-07-06, TED 463921-2026) is 763 days, about 25 months. That is close to Assi's 28 months to its imaging calls. So there are 2 hospitals with a groundworks-to-first-equipment-call lag of 25-28 months; Hillerød (58+ months, delayed project) is the outlier.

Side finding: Helse Sør-Øst's equipment prequalifications (pendants, lamps) came 4-6 months after the award of the weathertight-shell contract. That is the tender cascade, not satellite, and it is closer to the "roof closed" clock than any index I measured.

The rule also flagged Kouvola (2019 groundworks, surface stable 2022). The OSM construction tag there is probably stale (the building looks finished), so it is not a prediction.

## Other countries

Sentinel-2 covers the whole planet every 5 days, free. OSM `construction=hospital` tags exist worldwide, but coverage is uneven: good in Europe and Japan, patchy in South-East Asia (not checked). The same pipeline therefore runs unchanged in the US, Japan and South-East Asia. In the tropics, cloud cover cuts valid scenes, and Sentinel-1 radar would be the next step (not tried). For lab buildings at universities the rule is the same, but the plots are smaller (fewer than 50 pixels at 10 m), which makes the dates noisier (not tried).

## Limits

- Big public hospitals announce groundbreaking, topping-out and handover in press releases. For those, the satellite only confirms what is already public. It adds value where no schedule is published (private hospitals, smaller regional hospitals, non-EU countries) and as an automatic slippage check (Hillerød: green in 2019, bare in 2020, opening 2027).
- Equipment tenders key off the opening date, not the construction start. The construction-start-to-tender lag spans 8 months (imaging PIN) to 6 years (delayed Hillerød). Calibration is n=1 (Assi) for imaging.
- Winter (snow, low sun) blanks October to April in the Nordics. Campus polygons mix old and new buildings and fail. Building footprints work.
- Signal date = acquisition date. Element84 items were reprocessed in 2026 (`created` 2026-08-17), so per-scene first publication dates are not checked.
- The NDBI index drifts between processing baselines (Bridge Hospital 2024), so it is not used in rules.

## How to rerun

```
cd /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/satellite-construction
# 1. monthly Sentinel-2 series per site polygon (sites.json = OSM ways + geometry)
uv run --with rasterio --with pystac-client --with numpy python -I s2series.py sites.json /bulk2/runs/prompthack-viran/work/satellite-construction/s2 assi laakso
# 2. explicit milestone rules + PNG plots + monthly CSVs
uv run --with pandas --with matplotlib --with numpy python -I milestones.py /bulk2/runs/prompthack-viran/work/satellite-construction/s2 out assi laakso siltasairaala nova kainuu godstrup nau hillerod koge
# 3. exact first bare scene per site
python3 -I first_scene.py /bulk2/runs/prompthack-viran/work/satellite-construction/s2
# 4. tenders naming each building (Viran dataset) and TED buyer counts
/bulk2/runs/prompthack-viran/venv/bin/python -I viran_named.py
python3 -I ted_fetch.py FIN DNK && python3 -I ted_named.py /bulk2/runs/prompthack-viran/work/satellite-construction/ted/FIN.jsonl && python3 -I buyer_years.py /bulk2/runs/prompthack-viran/work/satellite-construction/ted/FIN.jsonl
```

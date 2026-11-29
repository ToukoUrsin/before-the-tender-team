# Orbit, state of the art: reading the phase of a building site from free satellites, and what the phase says about tenders

Lane w3-orbit-sota. Written 28 Nov 2026. Free and open data only. "Measured" means counted on the buildings named; "one case" means one building. Organisations only.

## The result in nine lines

1. **We can date the start of the works from orbit, with free data and fixed rules.** On 49 Nordic public buildings with a published ground-break or register start date, the orbit date is a median 0.2 months after the published one; 27 of 49 are within 6 months. A version that uses no hindsight at all gives the same (29 of 47 within 6 months). Against dated open aerial photos read by eye it is right at 9 of 13 sites. The rule gave a start date at 230 of the 233 sites we processed.
2. **Against the works award notice the orbit start is the better clock in the typical case, for medical and imaging tenders. It is not a rout.** Same buildings, leave-one-out, typical (median) miss of the predicted month of the first tender: medical or lab 10 months from orbit against 19 from the award (16 buildings); imaging 10 against 16 (9 buildings); any fit-out 15 against 19 (31 buildings). Predictions within 12 months: 9 against 6, 5 against 4, 14 against 11. But building by building the orbit clock is the closer one at only 7 of 16, 5 of 9 and 14 of 31, and the average miss is no better (20 against 19 months for medical or lab), because when the orbit start is wrong it is very wrong. Only imaging wins on every count (average miss 16 against 24 months).
3. **The orbit date exists where the paper date does not.** An award notice was found for 31 of the 58 test buildings and a works tender for 42; the orbit start for all 58. Against the works tender the orbit clock is closer at 26 of 42 buildings (any fit-out), 12 of 19 (medical or lab), 15 of 21 (furniture). It is as good as the ground-break date published by the owner (typical miss 13 against 12 months, 40 buildings), which is the date it stands in for.
4. **Imaging is the clean case.** At 10 of 11 buildings the first imaging tender (MRI, CT, X-ray) came after the works start was seen from orbit, a median 12 months later (middle half 9 to 29 months).
5. **Each purchase has its own place in the build.** First medical device tender: median 5 months after the works start. Lab equipment 6. Imaging 12. IT/AV 14. Furniture 18. Furniture is tied to the end, not the start: the first furniture tender comes at the published topping-out (typical miss 3 months, 6 of 8 buildings within 6 months) and a median 12 months before handover (typical miss 7 months, 21 buildings).
6. **The orbit clock loses to the award for IT/AV, lab equipment and furniture.** IT/AV: typical miss 15 months from orbit against 7 from the award (13 buildings). Lab equipment 25 against 10 (9). Furniture 26 against 18 (14).
7. **The later phases are only roughly visible at 10 m.** The rule we can apply at the time ("radar flat at its high for 6 months") fires a median 14 months before the published topping-out (3 of 19 within 6 months): the radar saturates once the first storeys and cranes stand. Read in hindsight the radar high is closer (median 2.5 months early, 5 of 18 within 6 months) and is a good furniture clock (typical miss 6 months, 24 buildings), but hindsight is no use to a supplier. "Radar quiet" is within 6 months of handover at 9 of 31 buildings. By the time a site is quiet, 34 of 37 buildings have already published their first fit-out tender: quiet means the window has closed.
8. **Height in metres is free for the past, not for today.** Dated 2 m stereo height models (ArcticDEM strips) show +5 m or more at 13 of 16 buildings a year or more after start, and +20 to +40 m at hospitals. The open archive stops in October 2024.
9. **Reverse search works as a watch list.** From 241 Finnish register buildings and 163 map-marked construction sites the list today holds 41 public buildings whose works were seen from orbit since January 2025 and that have no fit-out tender naming them (expected window open now for 25, still ahead for 16). The forward check: 22 public buildings on the no-tender list were looked up by hand on 28 Nov 2026. At 4 of them fit-out notices naming the building had been published after our signal date (Nye Rikshospitalet in Oslo, Tampere University's Noodi building, Elmo swimming hall in Vantaa, Pornainen multipurpose hall); the predicted window held at 2 and the tender came earlier at 2. 7 had opened with no notice at all (schools, day cares and one college building, furnished without a named call), 1 had tendered before the signal, and 10 are still live.

Robustness: if we add the 18 buildings whose tenders were matched by name to a whole campus and never reviewed (76 buildings in all), the orbit advantage over the award holds for imaging (13 against 22 months, 12 buildings) and medical devices (12 against 16, 16 buildings) and disappears for "medical or lab" together (26 against 22, 19) and for any fit-out (21 against 19, 39). The numbers above use only tenders that name the building and were collected by hand or reviewed.

Picture of lines 2 to 6: `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/pics/summary_clock.png`.

## What a supplier would do with it

- Keep a list of public building sites (register, OpenStreetMap, own leads). Each month, run the works-start rule on the free Sentinel scenes. It costs nothing and needs no press release, no local newspaper, no award notice and no register entry.
- The month the rule fires, open the account. For a hospital: expect the first medical or lab request or tender within 5 to 22 months (middle half; median 11) and the first imaging tender within 7 to 31 months (median 14). When the rule fired, the first medical or lab tender was still to come at 15 of 24 buildings; for imaging at 10 of 11; for furniture at 25 of 29; for IT/AV at 18 of 24.
- For furniture, do not use the start. Watch for the topping-out news and the planned handover date: the first furniture tender comes at topping-out, about 12 months before handover.
- Once the site has gone radar-quiet, stop waiting for a first tender: it has almost always been published already (34 of 37).
- False alarms to expect: at 18 of 58 buildings the first fit-out tender came before the works were visible (design-phase market dialogues, early framework call-offs). At 18 of 49 buildings the start date from orbit is more than 9 months off or missing, mostly rebuilt plots in a dense campus, where demolition and neighbouring works look like a start.

## Pictures

All under `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/pics/`, 2400 x 1350, dark ground, real pixels, every chip dated.

| Picture | What it shows |
|---|---|
| `summary_clock.png` | First tender of each kind on the orbit clock (58 buildings) and the miss of each clock |
| `watchboard.png` | Reverse search: the 4 forward hits with their notices, then the live leads (works seen from orbit since 2025, no fit-out tender yet) with the expected window |
| `timeline_t_assi.png` | Assi hospital (Ahveniston sairaala), Hämeenlinna, FI: phase timeline with tender ticks |
| `timeline_w577768880.png` | Tammisairaala (HUS Oak Hospital), Helsinki, FI: phase timeline with tender ticks |
| `timeline_livsvitenskapsbygget.png` | Livsvitenskapsbygget, University of Oslo, NO: phase timeline with tender ticks |
| `timeline_w1021630794.png` | New clinic and proton building, Radiumhospitalet, Oslo, NO: phase timeline with tender ticks |
| `timeline_w879982478.png` | Oslo storbylegevakt, NO: phase timeline with tender ticks |
| `timeline_t_hillerod.png` | Nyt Hospital Nordsjælland, Hillerød, DK: phase timeline with tender ticks |
| `timeline_w1193993441.png` | Salo hospital new buildings, FI: phase timeline with tender ticks |
| `timeline_t_kouvola.png` | Ratamokeskus, Kouvola, FI: phase timeline with tender ticks |
| `timeline_w1252906305.png` | Vaala prison, FI: phase timeline with tender ticks |
| `timeline_w841736301.png` | Linnanmaa fire station, Oulu, FI: phase timeline with tender ticks |
| `timeline_w233090072.png` | Sorrila school, Valkeakoski, FI: phase timeline with tender ticks |
| `timeline_t_siltasairaala.png` | Siltasairaala (HUS Bridge Hospital), Helsinki, FI: phase timeline with tender ticks |
| `timeline_sus2023.png` | New Stavanger University Hospital, NO: phase timeline with tender ticks |
| `timeline_drammen.png` | New hospital in Drammen, NO: phase timeline with tender ticks |
| `timeline_w1153857122.png` | Jorvi hospital new ward building, Espoo, FI: phase timeline with tender ticks |
| `timeline_t_laakso.png` | Laakso joint hospital, Helsinki, FI: phase timeline with tender ticks |
| `timeline_majakkasairaala.png` | Tyks Majakkasairaala, Turku, FI: phase timeline with tender ticks |
| `timeline_w972326861.png` | Helsingin luonnontiedelukio, Helsinki, FI: phase timeline with tender ticks |
| `timeline_w27129928.png` | Stadin ammattiopisto, Myllypuro campus, Helsinki, FI: phase timeline with tender ticks |
| `timeline_w714999854.png` | Tallinn Music and Ballet School, EE: phase timeline with tender ticks |
| `timeline_t_kompassi2.png` | Tyks Kompassisairaala, Turku, FI: phase timeline with tender ticks |
| `timeline_w618041614.png` | Piispanmäki multipurpose building, FI: phase timeline with tender ticks |
| `timeline_w741106007.png` | Varastokirjasto (repository library), FI: phase timeline with tender ticks |
| `timeline_w1137682965.png` | Narva Estonian State Gymnasium, EE: phase timeline with tender ticks |
| `timeline_w1374130890.png` | Nye Rikshospitalet (Gaustad), Oslo, NO (forward check: 13 notices after the signal, 2 before) |
| `timeline_w1315082667.png` | Tampere University, Noodi research building, FI (forward check: 4 notices after the signal) |
| `timeline_w239711036.png` | Pornainen multipurpose hall, FI (forward check: 4 notices after the signal, 1 just before) |
| `timeline_w1004773182.png` | Elmo swimming hall, Vantaa, FI (forward check: 1 title-named notice after the signal) |
| `arcticdem_height_trajectory.png`, `arcticdem_silta_chips.png` | Height in metres from dated 2 m stereo models, three hospitals; five dated height maps of Bridge Hospital |
| `embeddings_trajectory.png` | Yearly embedding change at four hospitals against their neighbours |
| `../ortho/tammisairaala_strip.png`, `siltasairaala_strip.png`, `delta_strip.png` (19 strips in all) | Open aerial photos, one per flight year, phase read by eye |
| `../ortho/mustamae_rg_lidar_height.png`, `delta_lidar_height.png` | Building height from Estonian open lidar, flight time to the minute |

How to read a timeline picture: top row = seven dated Sentinel-2 chips (10 m pixels, yellow = site outline). Coloured bar = phase from the fixed rules (works started, busy site, structure standing, radar quiet). Rows of ticks = tenders that name the building, one row per kind (dotted = prior notice or market dialogue). Orange line = radar brightness of the building footprint; red area = how much it changes from pass to pass. Blue dots = shadow index; yellow squares = height in metres from ArcticDEM where it exists. Dashed white lines = dates published by the owner or the building register. The phase bar shows what the rules saw; the dashed lines are the truth.

## The ideas, each with a verdict

Ranked by (how early) x (how sure) x (how few others can see it). "Early" is against the first fit-out tender. Counts are from this lane unless a source is named.

| # | Idea | Free source | How early | How often right | False alarms | Verdict |
|---|---|---|---|---|---|---|
| 1 | **Works start from orbit, two keys**: summer greenness of the plot falls to 60 % of its first summers for 2 months (Sentinel-2), or radar brightness moves 3 dB from its first-year level for 4 months (Sentinel-1) | Element84 earth-search (Sentinel-2 L2A), Microsoft Planetary Computer (Sentinel-1 RTC), no login | Rule fires a median 13 months before the first fit-out tender where it is still to come (40 of 58); 14 months before imaging (10 of 11) | Within 6 months of the published start at 27 of 49 buildings; 9 of 13 against aerial photos | 18 of 49 more than 9 months off or missed (rebuilt plots, phased campuses); first tender already out at 18 of 58 | **Works.** The lead signal of the lane |
| 2 | **Register start + orbit phase + no tender = watch list** (the reverse search) | Ryhti open building register (Finland; 241 public buildings started since June 2022 and not completed got a cube), OpenStreetMap construction sites, Hilma | Same as 1 | Hand check of 22 public buildings on the no-tender list: named fit-out notices after the signal at 4 (window right at 2, earlier at 2). Register buildings that do have a tender: after the signal at 15 of 22 | 7 of 22 opened with no notice naming them (schools, day cares, one college building); 1 of 22 tendered before the signal; 5 of 27 looked-up sites dropped (1 private, 3 owner unknown, 1 not a building); 48 of 241 register buildings could not be named | **Works as a list**, needs naming: the register has no name or owner |
| 3 | **The right clock per purchase**: medical and imaging from the works start, furniture from topping-out and handover, IT/AV and lab from the works award | Lag test on 58 buildings (this lane) | Medical 5, lab 6, imaging 12, IT/AV 14, furniture 18 months after the start (medians) | Typical miss 10 months for medical and imaging from the orbit start; 3 to 7 months for furniture from topping-out or handover | Wide tails: the middle half for medical devices runs from 5 months before the start to 17 after; for lab equipment from 25 before to 23 after | **Works**, and it is the interpretable part: a supplier can read it off one picture |
| 4 | **Height in metres from dated 2 m stereo models** | ArcticDEM strips, public bucket, no login, north of 60°N | Frame at full height about two years before completion at Bridge Hospital (one case) | +5 m or more at 13 of 16 buildings a year or more after start | About one single strip in five shows +5 m before any works; use two dates | **Works for the past, dead for today**: newest strip over any site is 7 Oct 2024 |
| 5 | **Yearly embeddings** (AlphaEarth, 64 numbers per 10 m pixel per year) | Source Cooperative mirror, no login, 2017 to 2025 | None: the year's file comes after the year ends | Site changes more than its neighbours in 75 of 102 works years; biggest jump inside the works at 25 of 28 buildings | 17 of 122 quiet years | **Works as a cheap label of the past**, not as a live signal |
| 6 | **Radar "+6 dB": a structure stands on the plot** | Sentinel-1 | Fires a median 9 months after the published start. By then the first medical or lab tender is out at 13 of 18 buildings; furniture still to come at 14 of 22, IT/AV at 12 of 20 | 141 of 233 sites reach it | Brownfield plots start bright and never gain 6 dB | **Partial**: a second key for furniture and IT, too late for medical |
| 7 | **Radar at its high = frame up** | Sentinel-1 | Meant to mark topping-out | The rule that can be applied at the time: 3 of 19 within 6 months of the published topping-out, median 14 months too early. In hindsight: 5 of 18, median 2.5 months early, and a typical miss of 6 months for the first furniture tender (24 buildings) | The radar level saturates when the first storeys and cranes stand | **Dead as a live topping-out detector at 10 m.** Good single cases in hindsight (Radiumhospitalet Oct 2022 against 24 Nov 2022; Salo Nov 2024 against 31 Oct 2024; Livsvitenskapsbygget June 2024 against 29 May 2024) |
| 8 | **Radar quiet = outside finished** | Sentinel-1 | None: 34 of 37 buildings had already tendered | Within 6 months of handover at 9 of 31; between the right aerial photos at 4 of 5 | Winter pauses look like quiet; the rule allows a site to wake up again | **Dead as a lead, useful as "window closed"** |
| 9 | **Shadow length as a height ruler** (Sentinel-2, differenced against the same season before the works) | Sentinel-2 | None: it comes after the first medical or lab tender at 16 of 21 buildings | 3 of 18 within 6 months of topping-out. As a clock it is the tightest orbit reading for medical or lab tenders (typical miss 8 months against 17 for the award, 15 buildings), but too late to warn | Noisy: a relative index, not metres | **Dead as a lead and for dating topping-out**, kept in the pictures as a visible confirmation that something tall stands |
| 10 | **Open aerial photos and lidar** read by eye | City and national services of Finland and Estonia, no key | None: one flight a year | 188 dated readings at 19 sites; a yearly flight skipped whole phases at 4 sites | None | **Ground truth, not a signal.** Lidar gives height to the decimetre: Mustamäe gymnasium 0 m (30 Apr 2021), 12 m (27 Apr 2022), 14 m (10 Apr 2023) |
| 11 | Night lights (VIIRS), surface heat (Landsat), car counting | 500 m, 100 m and 10 m pixels | - | Not run: one building is smaller than one pixel; cars need 50 cm | - | **Dead from free data** (literature and pixel size; see research/sota.md) |
| 12 | Radar coherence, persistent scatterers, ground-motion service | Needs a free login and heavy processing; the European service arrives 1 to 2 years late | - | Not run tonight | - | **Not tested.** The most promising untested idea for winter ground-break |
| 13 | Change-detection networks and other Earth-observation foundation models | Open weights exist; all are trained on 0.3 to 3 m imagery | - | Not run: no free imagery at that resolution with dates over the Nordics | - | **Blocked by imagery, not by models.** With paid 50 cm to 3 m data this is routine |

Full catalogue with links: `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/research/sota.md` (techniques, what the literature reports, what is open, ten ideas, what to tune).

## Worked cases: what we saw, what we predicted, what happened

The prediction for each building is a back-test: start month seen from orbit plus the median lag of the other buildings (the building itself left out). Tender rows are from the pairs file (case id first).

### Case 1. Tammisairaala (HUS Oak Hospital), Helsinki: first medical tender on the predicted month
- **Saw:** The plot lost its summer greenness for the second month running. Works start seen from orbit: 2021-05; rule fired with the scene of 2021-06-28 (https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_35VLG_20210628_0_L2A). Published start: 2021-01; topping-out 2023-05; handover or completion 2024-11-25.
- **Predicted** (from the other buildings only): first medical or lab tender in 2021-10 (middle half of the other buildings: 2020-05 to 2022-10); first any fit-out tender in 2022-04 (middle half of the other buildings: 2020-12 to 2022-12).
- **Happened:** first medical or lab tender 2021-10-20: 0.1 months from the predicted month, inside the window; first any fit-out tender 2021-10-20: 5.3 months from the predicted month, inside the window.
  - OS041: medical devices tender (Tietopyyntö: Tammisairaalan laitteiden hankinta) | 2021-10-20 | 114 days after the signal scene | https://www.hankintailmoitukset.fi/fi/public/procurement/59662/notice/84254/overview
  - OS043: IT / AV tender (H12-2021 HUS Henkilöturva Tammisairaalaan sekä järjestelmän huolto ja ylläpito) | 2022-05-20 | 326 days after the signal scene | https://www.hankintailmoitukset.fi/fi/public/procurement/71134/notice/101675/overview
- Check: open aerial photos show the plot untouched in September 2020 and cleared in June 2021. ArcticDEM: ground lowered by 4 to 5 m in February to August 2022, tallest part at +28 m on 10 April 2023 (topping-out published May 2023).
- Picture: `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/pics/timeline_w577768880.png`
### Case 2. Assi hospital, Hämeenlinna: start to the month, first medical tender 3 months from the predicted month (award clock: 31)
- **Saw:** Forest plot cleared; the orbit start month equals the published ground-break month (register start 2 July 2021). Works start seen from orbit: 2021-08; rule fired with the scene of 2021-09-27 (https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2A_34VFN_20210927_0_L2A). Published start: 2021-08; topping-out 2023-09-29; handover or completion 2025-09-30.
- **Predicted** (from the other buildings only): first medical or lab tender in 2022-01 (middle half of the other buildings: 2020-08 to 2023-01); first imaging tender in 2022-12 (middle half of the other buildings: 2022-06 to 2024-04).
- **Happened:** first medical or lab tender 2022-04-22: 3 months from the predicted month, inside the window (the works-award clock misses by 31.3 months); first imaging tender 2022-04-22: 7.7 months from the predicted month, outside the window (the works-award clock misses by 11.6 months).
  - OS050: imaging equipment tender (Ahveniston sairaalan kuvantamislaitteet) | 2022-04-22 | 207 days after the signal scene | https://www.hankintailmoitukset.fi/fi/public/procurement/69354/notice/98976/overview
  - OS051: medical devices tender (TIETOPYYNTÖ // Potilasvalvontamonitorien hankinta Assi-sairaalaan) | 2023-01-05 | 465 days after the signal scene | https://www.hankintailmoitukset.fi/fi/public/procurement/80586/notice/116930/overview
  - OS052: other fit-out tender (Kuntosalilaitteiden ja fysiatrian laitteiden hankinta) | 2025-05-12 | 1323 days after the signal scene | https://ted.europa.eu/en/notice/-/detail/299605-2025
- Later phases, one case: ArcticDEM +7 m on 9 August 2022 and +23 m on 24 May 2024; topping-out published 29 September 2023; the imaging calls (PET/CT, SPECT/CT and others) ran from November 2023 to March 2024, right after it; radar quiet from March 2025, handover 30 September 2025. The yearly embedding says the plot looks like the finished hospital from 2023 on.
- Picture: `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/pics/timeline_t_assi.png`
### Case 3. Siltasairaala (HUS Bridge Hospital), Helsinki: imaging dialogue three months from the predicted month
- **Saw:** Radar level of the footprint moved more than 3 dB for four months (a pit in a dense campus; no greenness to lose). Works start seen from orbit: 2018-02; rule fired with the scene of 2018-05-28 (https://planetarycomputer.microsoft.com/api/stac/v1/collections/sentinel-1-rtc/items/S1A_IW_GRDH_1SDV_20180528T155634_20180528T155659_022107_0263D7_rtc). Published start: 2018-01; handover or completion 2022-06-30.
- **Predicted** (from the other buildings only): first imaging tender in 2019-05 (middle half of the other buildings: 2018-11 to 2020-10); first medical or lab tender in 2018-07 (middle half of the other buildings: 2017-02 to 2019-07).
- **Happened:** first imaging tender 2019-02-12: 3.1 months from the predicted month, inside the window; first medical or lab tender 2019-02-12: 6.7 months from the predicted month, inside the window.
  - OS036: imaging equipment tender (TIETOPYYNTÖ/TEKNINEN VUOROPUHELU: RAPTOR-laitteistokokonaisuus sekä liikkuva TT-lait | 2019-02-12 | 260 days after the signal scene | https://www.hankintailmoitukset.fi/fi/public/procurement/14898/notice/17041/overview
  - OS037: medical devices tender (HUS, Siltasairaala, Osallistumishakemus KSL 1-KSL 2) | 2019-07-03 | 401 days after the signal scene | https://www.hankintailmoitukset.fi/fi/public/procurement/13900/notice/15875/overview
  - OS038: IT / AV tender (HUS Henkilöturva Siltasairaalaan ja Syöpätautien klinikalle, sekä järjestelmän huolto ja y) | 2020-12-10 | 927 days after the signal scene | https://www.hankintailmoitukset.fi/fi/public/procurement/43335/notice/60124/overview
  - OS039: other fit-out tender (HUS Siltasairaala KSL5 varastoautomaatit tarjouspyyntö) | 2021-06-19 | 1118 days after the signal scene | https://www.hankintailmoitukset.fi/fi/public/procurement/55360/notice/76207/overview
- Check: aerial photos show the plot untouched in July 2017 and a pit in May 2018. Height from 50 ArcticDEM strips: -3.8 m (pit) in May 2018, +10 to +19 m through summer 2019, full height (+20 m) by February to August 2020, then flat for two years until handover on 30 June 2022. The equipment tenders run during that flat stretch.
- Picture: `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/pics/timeline_t_siltasairaala.png`
### Case 4. New clinic and proton building, Radiumhospitalet, Oslo: imaging 6 months from the predicted month (award clock: 16)
- **Saw:** Radar level of the footprint moved more than 3 dB for four months. The start is seen 11 months after the published ground-break: a rebuilt plot inside a hospital campus. Works start seen from orbit: 2021-03; rule fired with the scene of 2021-06-29 (https://planetarycomputer.microsoft.com/api/stac/v1/collections/sentinel-1-rtc/items/S1B_IW_GRDH_1SDV_20210629T053050_20210629T053115_027567_034A71_rtc). Published start: 2020-04; topping-out 2022-11-24; handover or completion 2024-04-30.
- **Predicted** (from the other buildings only): first imaging tender in 2022-07 (middle half of the other buildings: 2021-12 to 2023-11); first furniture tender in 2022-08 (middle half of the other buildings: 2021-09 to 2024-12).
- **Happened:** first imaging tender 2022-01-11: 6 months from the predicted month, inside the window (the works-award clock misses by 16.3 months); first furniture tender 2022-09-27: 1.2 months from the predicted month, inside the window (the works-award clock misses by 9.9 months).
  - OS102: imaging equipment tender (Utstyrsanskaffelse 9103 MR 1,5 Tesla - Nytt klinikk- og protonbygg Radiumhospitalet) | 2022-01-11 | 196 days after the signal scene | https://doffin.no/notices/2022-314094
  - OS103: laboratory equipment tender (Utstyrsanskaffelse 9210 Sikkerhetskabinetter og avtrekkskap - Nytt klinikk- og pr | 2022-01-26 | 211 days after the signal scene | https://doffin.no/notices/2022-383088
  - OS104: furniture tender (Utstyrsanskaffelse 9810 Medisinske møbler - Nytt klinikk- og protonbygg Radiumhospitalet) | 2022-09-27 | 455 days after the signal scene | https://doffin.no/notices/2022-924917
- Later phases right to the month here (one case): radar at its high October 2022, topping-out published 24 November 2022; radar quiet April 2024, handover 30 April 2024.
- Picture: `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/pics/timeline_w1021630794.png`
### Case 5. Livsvitenskapsbygget (Life Science Building), University of Oslo: first medical tender on the predicted month; furniture and imaging followed topping-out instead
- **Saw:** Radar level of the footprint moved more than 3 dB for four months. Works start seen from orbit: 2019-11; rule fired with the scene of 2020-02-29 (https://planetarycomputer.microsoft.com/api/stac/v1/collections/sentinel-1-rtc/items/S1A_IW_GRDH_1SDV_20200229T053137_20200229T053202_031463_039F6E_rtc). Published start: 2019-02; topping-out 2024-05-29; handover or completion 2026-03-02.
- **Predicted** (from the other buildings only): first medical or lab tender in 2020-04 (middle half of the other buildings: 2018-11 to 2021-04); first furniture tender in 2021-04 (middle half of the other buildings: 2020-05 to 2023-04); first imaging tender in 2020-10 (middle half of the other buildings: 2020-08 to 2021-09).
- **Happened:** first medical or lab tender 2020-04-24: 0.1 months from the predicted month, inside the window (the works-award clock misses by 9.9 months); first furniture tender 2024-09-26: 41.1 months from the predicted month, outside the window (the works-award clock misses by 54.5 months); first imaging tender 2025-03-28: 53.5 months from the predicted month, outside the window (the works-award clock misses by 49.2 months).
  - OS114: medical devices tender (1105601 Livsvitenskapsbygget K921 Vask og sterilisering) | 2020-04-24 | 55 days after the signal scene | https://doffin.no/notices/2020-320090
  - OS115: other fit-out tender (1105601 Livsvitenskapsbygget K914.02 Sikkerhetskabinett) | 2020-07-01 | 123 days after the signal scene | https://doffin.no/notices/2020-376724
  - OS116: laboratory equipment tender (Invitasjon til markedsdialog om analysehall i Livsvitenskapsbygget) | 2022-11-01 | 976 days after the signal scene | https://doffin.no/notices/2022-967963
  - OS117: furniture tender (1105601 UiO Livsvitenskap brukerutstyr K911.02 Verkstedsinnredning) | 2024-09-26 | 1671 days after the signal scene | https://doffin.no/notices/2024-113692
- The build ran long (topping-out 29 May 2024, handover 2 March 2026). The first furniture tender came 4 months after topping-out and the first imaging dialogue 10 months after it: 4 to 5 years later than the start clock says. This is the pattern of line 5 above in one building.
- Picture: `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/pics/timeline_livsvitenskapsbygget.png`
### Case 6. Salo hospital, new buildings: start to the month, medical tender inside the window
- **Saw:** The plot lost its summer greenness; orbit start month equals the published ground-break month. Works start seen from orbit: 2023-05; rule fired with the scene of 2023-06-29 (https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2A_34VFM_20230629_0_L2A). Published start: 2023-05; topping-out 2024-10-31; handover or completion 2025-05-26.
- **Predicted** (from the other buildings only): first any fit-out tender in 2024-04 (middle half of the other buildings: 2022-12 to 2024-12); first medical or lab tender in 2023-10 (middle half of the other buildings: 2022-05 to 2024-10).
- **Happened:** first any fit-out tender 2023-09-12: 6.6 months from the predicted month, inside the window (the works-award clock misses by 0.5 months); first medical or lab tender 2024-05-05: 6.5 months from the predicted month, inside the window (the works-award clock misses by 7.6 months).
  - OS091: other fit-out tender (Salon sairaala uudisrakennus vedenjäähdytyskoneet) | 2023-09-12 | 75 days after the signal scene | https://ted.europa.eu/en/notice/-/detail/550521-2023
  - OS092: IT / AV tender (Salon sairaala hoitajakutsujärjestelmä) | 2024-01-25 | 210 days after the signal scene | https://ted.europa.eu/en/notice/-/detail/50325-2024
  - OS093: medical devices tender (Salon sairaalan uudisrakennuksen dialyysiosaston siirrettävät vesilaitteet, dialyysipi | 2024-05-05 | 311 days after the signal scene | https://www.hankintailmoitukset.fi/fi/public/procedure/7051/enotice/9198
- Radar at its high November 2024, topping-out published 31 October 2024.
- Picture: `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/pics/timeline_w1193993441.png`
### Case 7. Oslo storbylegevakt (emergency hospital, Aker): medical tender 3 months from the predicted month
- **Saw:** The plot lost its summer greenness. Seen 9 months after the published ground-break. Works start seen from orbit: 2020-05; rule fired with the scene of 2020-06-29 (https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2A_32VNM_20200629_0_L2A). Published start: 2019-08; handover or completion 2023-05.
- **Predicted** (from the other buildings only): first medical or lab tender in 2020-10 (middle half of the other buildings: 2019-05 to 2021-10); first imaging tender in 2021-09 (middle half of the other buildings: 2021-03 to 2023-01); first furniture tender in 2021-10 (middle half of the other buildings: 2020-11 to 2024-02).
- **Happened:** first medical or lab tender 2020-08-05: 2.6 months from the predicted month, inside the window (the works-award clock misses by 14.3 months); first imaging tender 2020-12-14: 9 months from the predicted month, outside the window (the works-award clock misses by 7.5 months); first furniture tender 2022-03-22: 5 months from the predicted month, inside the window (the works-award clock misses by 25.4 months).
  - OS110: medical devices tender (75750 US AKU Sterilavdelingen lavtemperatursterilisator) | 2020-08-05 | 37 days after the signal scene | https://doffin.no/notices/2020-362295
  - OS111: imaging equipment tender (75907 OUS Ny storbylegevakt Billeddannende utstyr MR) | 2020-12-14 | 168 days after the signal scene | https://doffin.no/notices/2020-383206
  - OS112: laboratory equipment tender (Operasjonsmikroskop til Oslo storbylegevakt) | 2021-05-05 | 310 days after the signal scene | https://doffin.no/notices/2021-322948
  - OS113: furniture tender (Møbler (løst inventar) til Oslo storbylegevakt) | 2022-03-22 | 631 days after the signal scene | https://doffin.no/notices/2022-302670
- Picture: `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/pics/timeline_w879982478.png`

### Three honest misses

### Miss 1. Nyt Hospital Nordsjælland, Hillerød: start right, tenders 2 to 4 years later than predicted
- **Saw:** Field plot cleared; start seen 5 months after the published one. Works start seen from orbit: 2020-05; rule fired with the scene of 2020-06-25 (https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_32VPH_20200625_0_L2A). Published start: 2019-12; topping-out 2023-06-27; handover or completion 2024-07.
- **Predicted** (from the other buildings only): first medical or lab tender in 2020-10 (middle half of the other buildings: 2019-05 to 2021-06); first imaging tender in 2021-04 (middle half of the other buildings: 2021-02 to 2022-03); first furniture tender in 2021-10 (middle half of the other buildings: 2020-11 to 2023-10).
- **Happened:** first medical or lab tender 2023-02-22: 28.1 months from the predicted month, outside the window; first imaging tender 2025-04-10: 47.9 months from the predicted month, outside the window; first furniture tender 2025-02-17: 39.9 months from the predicted month, outside the window.
  - OS001: laboratory equipment tender (Udbud af udstyr til TLA, kemi og immunkemi til Nyt Hospital Nordsjælland) | 2023-02-22 | 972 days after the signal scene | https://ted.europa.eu/en/notice/-/detail/110669-2023
  - OS003: medical devices tender (Transport robots for New Hospital North Zealand) | 2024-12-05 | 1624 days after the signal scene | https://ted.europa.eu/en/notice/-/detail/743943-2024
  - OS004: furniture tender (Arbejdsborde til IT-udstyr til Nyt Hospital Nordsjælland) | 2025-02-17 | 1698 days after the signal scene | https://ted.europa.eu/en/notice/-/detail/104360-2025
  - OS005: IT / AV tender (Udbud om kontrakt vedr. anskaffelse af Overfaldsalarmer til Nyt Hospital Nordsjælland) | 2025-03-25 | 1734 days after the signal scene | https://ted.europa.eu/en/notice/-/detail/190212-2025
- The build was slow (topping-out 27 June 2023, handover July 2024). The tenders followed the topping-out, not the start. A start clock cannot see a slow build; a height reading would.
- Picture: `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/pics/timeline_t_hillerod.png`
### Miss 2. New hospital in Drammen: the start itself is missed by almost four years
- **Saw:** A former industrial plot: nothing green to lose and the radar was bright from the beginning. The rule fired only when the structure stood (the radar level jumps between June and October 2023; weathertight was published for September 2023). Works start seen from orbit: 2023-07; rule fired with the scene of 2023-10-28 (https://planetarycomputer.microsoft.com/api/stac/v1/collections/sentinel-1-rtc/items/S1A_IW_GRDH_1SDV_20231028T054002_20231028T054027_050961_0624C3_rtc). Published start: 2019-10; handover or completion 2025-08-13.
- **Predicted** (from the other buildings only): first medical or lab tender in 2023-12 (middle half of the other buildings: 2023-01 to 2024-12); first imaging tender in 2024-11 (middle half of the other buildings: 2024-05 to 2026-03); first furniture tender in 2025-01 (middle half of the other buildings: 2024-01 to 2027-04).
- **Happened:** first medical or lab tender 2019-01-14: 59.3 months from the predicted month, outside the window (the works-award clock misses by 7.4 months); first imaging tender 2023-07-10: 16.1 months from the predicted month, outside the window (the works-award clock misses by 27.4 months); first furniture tender 2024-08-15: 5.3 months from the predicted month, inside the window (the works-award clock misses by 52 months).
  - OS105: furniture tender (K9816 Arbeidsstoler for medisinske miljø) | 2024-08-15 | 292 days after the signal scene | https://doffin.no/notices/2024-111657
- Picture: `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/pics/timeline_drammen.png`
### Miss 3. Tyks Kompassisairaala (psychiatric hospital), Turku: start right, no named tender for three years
- **Saw:** The plot lost its summer greenness; start to the month. Works start seen from orbit: 2022-05; rule fired with the scene of 2022-06-29 (https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2B_34VEN_20220629_0_L2A). Published start: 2022-06; handover or completion 2024-08.
- **Predicted** (from the other buildings only): first medical or lab tender in 2022-10 (middle half of the other buildings: 2021-05 to 2023-06).
- **Happened:** first medical or lab tender 2025-09-06: 34.6 months from the predicted month, outside the window (the works-award clock misses by 27.9 months).
  - OS095: medical devices tender (Älylääkekaapit ja -kärryt) | 2025-09-06 | 1165 days after the signal scene | https://www.hankintailmoitukset.fi/fi/public/procedure/19558/enotice/29377
  - OS096: other fit-out tender (Psykiatrian uudisrakennuksen II-vaiheen vedenjäähdytyskoneet ja lämpöpumput, tarjouskilp | 2026-06-05 | 1437 days after the signal scene | https://ted.europa.eu/en/notice/-/detail/386394-2026
- The hospital was handed over in August 2024 and opened that autumn. The first notice that names it is from September 2025. The equipment was bought some other way (frameworks or tenders that do not name the building). On a watch list this building would have sat as "no tender yet" until it opened: a false alarm.
- Picture: `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/pics/timeline_t_kompassi2.png`

## Forward cases: sites the list flagged, checked afterwards

These four are not among the 58 calibration buildings. Each stood on the reverse-search list as "works seen from orbit, no fit-out tender matched". On 28 Nov 2026 a sub-agent looked up 27 such sites by hand (22 turned out to be public buildings with a known owner). At these four it found notices that name the building and were published after our signal scene. The predicted window is the one the list had already attached: the rule-fire month plus the lags of the 40 calibration buildings where the first tender was still to come (middle half). All notice numbers, dates and titles below were found again in the local copies of the official notice data (TED bulk packages, Hilma notice list). This is 4 of 22, not a hit rate for the method: see the false alarms in the next section.

### Forward 1. Nye Rikshospitalet (Gaustad), Oslo: 13 equipment notices after the signal, the first 37 days after
- **Saw:** the plot lost its summer greenness. Works start seen from orbit 2025-05; rule fired with the Sentinel-2 scene of 2025-06-30 (https://earth-search.aws.element84.com/v1/collections/sentinel-2-l2a/items/S2C_32VNM_20250630_0_L2A). The radar shows little here; this is the greenness key alone.
- **Predicted:** first fit-out tender 2026-01 to 2027-04 (median 2026-07); for medical or lab 2025-11 to 2027-04.
- **Happened:** earlier than the window. After the signal, each naming Nye Rikshospitalet in the title, buyer Helse Sør-Øst RHF: transport robots 2025-08-06 (https://ted.europa.eu/en/notice/-/detail/515596-2025), washing and flushing decontaminators 2025-09-08, autoclaves 2025-09-25, bed and mattress washing 2025-11-25, cabinet and vehicle washers 2026-01-07, bed and storage automation 2026-02-27, endoscope washing 2026-03-31, ceiling pendants 2026-07-06, safety cabinets and fume hoods 2026-08-28 (pairs row OS109, 424 days, https://ted.europa.eu/en/notice/-/detail/594723-2026), surgical and examination lamps 2026-09-03, sterile goods transport 2026-11-23, and two more.
- **Said plainly:** two notices came before the signal (hyperbaric chambers 2024-09-26, pneumatic tube 2025-02-12), so the first medical tender was not predicted. Our matcher had missed all 15 because the map calls the site "Gaustad sykehus" and every notice says "Nye Rikshospitalet". Official ground-break date not retrieved.
- **What a supplier would do:** about 36 prior-information notices for this building announce calls still to come (the checking agent's count from TED). This account is open now.
- Picture: `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/pics/timeline_w1374130890.png`

### Forward 2. Tampere University, Noodi research building: lab furniture tender 208 days after the signal, inside the window
- **Saw:** radar level of the footprint moved more than 3 dB for four months. Works start seen from orbit 2025-02; rule fired with the Sentinel-1 scene of 2025-05-27 (https://planetarycomputer.microsoft.com/api/stac/v1/collections/sentinel-1-rtc/items/S1A_IW_GRDH_1SDV_20250527T155725_20250527T155750_059382_075EDE_rtc).
- **Predicted:** first fit-out tender 2025-12 to 2027-03 (median 2026-06).
- **Happened:** laboratory furniture 2025-12-21 (OS082, https://www.hankintailmoitukset.fi/fi/public/procedure/24827/enotice/37017), gas and conditions monitoring 2026-03-20 (OS083), laboratory cooling devices 2026-04-22 (OS084), surveillance cameras 2026-05-08 (OS085). Buyer Tampereen korkeakoulusäätiö sr. All four inside the window.
- **Said plainly:** the published start is June 2024, so the orbit start is 8 months late (the radar starts to rise in autumn 2024 and crosses the rule in February 2025). The link between the map outline and Noodi is medium confidence: the notices give Korkeakoulunkatu 7, the outline is at Korkeakoulunkatu 3. The matcher missed the notices because they use the nickname "Noodi".
- Picture: `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/pics/timeline_w1315082667.png`

### Forward 3. Pornainen multipurpose hall: equipment and AV calls 3 and 5 months after the signal
- **Saw:** radar moved 3 dB and then 6 dB. Works start seen from orbit 2025-09; rule fired with the Sentinel-1 scene of 2025-12-29 (https://planetarycomputer.microsoft.com/api/stac/v1/collections/sentinel-1-rtc/items/S1A_IW_GRDH_1SDV_20251229T155652_20251229T155717_062532_07D61A_rtc).
- **Predicted:** first fit-out tender 2026-07 to 2027-10 (median 2027-01).
- **Happened:** earlier than the window. Small sports equipment 2026-03-24 (85 days, https://www.hankintailmoitukset.fi/fi/public/procedure/29699/enotice/44555), AV system 2026-05-27 (OS073, 149 days, https://www.hankintailmoitukset.fi/fi/public/procedure/33341/enotice/50141; republished 2026-06-05 and 2026-06-22). Buyer Pornaisten kunta. The hall came into use in November 2026.
- **Said plainly:** a market survey for the gym equipment was published on 2025-12-19, ten days before the signal scene. A small sports hall is built in about a year; the window comes from hospitals and schools with longer builds, so it was too late here. These are small national notices, which is why the matcher missed them.
- Picture: `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/pics/timeline_w239711036.png`

### Forward 4. Elmo swimming hall, Vantaa: gym equipment request 21 months after the signal, and still a live lead
- **Saw:** plot cleared in 2022; works start seen from orbit 2024-10; rule fired with the Sentinel-1 scene of 2025-01-27 (https://planetarycomputer.microsoft.com/api/stac/v1/collections/sentinel-1-rtc/items/S1A_IW_GRDH_1SDV_20250127T155701_20250127T155726_057632_071A01_rtc). The works call (project management contract) is in Hilma on 2023-12-24, republished 2024-02-25.
- **Predicted:** first fit-out tender 2025-08 to 2026-11 (median 2026-02).
- **Happened:** a city-wide call for swimming hall gates and lockers that names Elmo in its text, 2026-03-12 (https://www.hankintailmoitukset.fi/fi/public/procedure/28909/enotice/43387); a request for information titled "Elmon kuntosalilaitteiden hankinta" (Elmo gym equipment) on 2026-11-03 (OS089, 645 days, https://www.hankintailmoitukset.fi/fi/public/procedure/39596/enotice/61046). Buyer Vantaan kaupunki. Inside the window, in its last month.
- **What a supplier would do:** the gym equipment call itself is not out yet and completion is planned for 2027. This is an open lead today.
- Picture: `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/pics/timeline_w1004773182.png`

## Reverse search: who entered a phase and has not tendered

Picture: `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/pics/watchboard.png`. Lists: `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/reverse.md` (readable), `reverse.json` (every row, with group), `reverse_checks.json` (counts), `research/watch_osm_check.md` (the hand check, with sources), `research/watchlist_named.md` (register buildings named).

How it is built. Two site lists with no tender information in them: (a) the Finnish open building register, public building classes, works started since June 2022 and not completed (241 with a cube; the register has no name or owner, a sub-agent named 193 of them from addresses, 133 public); (b) 163 construction sites drawn in OpenStreetMap (Finland 146, Sweden 8, Denmark 5, Norway 4). For each: the phase from the same fixed rules, then a join to every fit-out notice that names the building. A row is a lead when the works-start rule fired in January 2025 or later, the owner is public and no fit-out notice names the building. The expected window is the rule-fire month plus 7 to 22 months (median 13), from the 40 of 58 calibration buildings where the first tender was still to come.

What the scan shows, measured:
- Phase today, register buildings: outside finished (radar quiet) 96, structure standing or radar at its high 61, works started 33, no works seen 51. Map-marked sites: quiet 97, structure or high 45, works started 19, none 2.
- Entered a phase in 2026 with no fit-out tender matched: works started 27, structure on the plot 32, radar quiet 44.
- Orbit start against the register start, new buildings only: seen at 108 of 120; within 6 months at 49; orbit earlier by more than 6 months at 59; later at none. The orbit rule fires on site preparation, demolition and earlier changes on the plot; the register date is the formal start. For the 31 register leads on the list: within 6 months at 20, orbit earlier at 10, later at 1.
- Register buildings that do have a named fit-out tender and a start: 22; the tender came after the orbit signal at 15.

The forward check (the test of the list). 27 map-marked sites from the no-tender list were looked up by hand; 22 are public buildings with a known owner.

| Outcome | Count | Which |
|---|---|---|
| Fit-out notices naming the building, published after the signal | 4 | Nye Rikshospitalet, Noodi, Pornainen hall, Elmo swimming hall (cases above). Window right at 2, tender earlier than the window at 2 |
| First notice before the signal | 1 | Peijas hospital operating department, Vantaa (first notice 2023-04-13, signal 2026-06; three more lots in 2026) |
| Opened, no notice names it (false alarm of the list) | 7 | Ahvenisjärvi, Jäkärlä, Drumsö and Kontula schools; Puutarhatie and Lentola day cares; a Tampere University of Applied Sciences building |
| Still live: works seen, not open, no notice | 10 | Kaskia health and social centre (Turku), new care building at Skellefteå hospital, Malmi children's home, New Finnish Aviation Museum, Savonlinna sports hall, Taito-kampus (Turku), Takahuhti school B (Tampere), Vartiokylä school (Helsinki), Keltasirkunpolku and Pöllönkangas day cares |
| Dropped | 5 of 27 | 1 private, 3 owner not identified, 1 not a building (a training ground) |

Read by building type: the hits are a hospital, a university research building and two sports halls. None of the 11 schools and day cares in the check has a named notice (6 opened without one, 5 still live). So the list is a lead list for hospitals, health centres, universities, sports and culture buildings; for city schools and day cares expect furniture to come from framework agreements with no call that names the building. 30 of the 41 live leads are schools or day cares.

Live leads a medical or equipment supplier would open first (rule-fire month; expected first fit-out tender, middle half):

| Building | Buyer | Rule fired | Phase today | Expected first tender | Known opening |
|---|---|---|---|---|---|
| HUS Meilahti pharmacy, central kitchen and parking building, Helsinki | HUS Kiinteistöt Oy | 2025-03 | radar at its high | 2025-10 to 2027-01 | 2029-03 |
| Etelä-Karjala new health and social centre, Lappeenranta | Etelä-Karjalan hyvinvointialue | 2025-06 | structure on the plot | 2026-01 to 2027-04 | not found |
| Kaskia health and social centre, Turku | Varsinais-Suomen hyvinvointialue | 2026-05 | works started | 2026-12 to 2028-03 | 2027 |
| New care building, Skellefteå hospital | Region Västerbotten | 2026-07 | works started | 2027-02 to 2028-05 | 2029 or 2030 |
| Malmi children's home, Helsinki | City of Helsinki | 2026-01 | radar quiet | 2026-08 to 2027-11 | not found |
| New Finnish Aviation Museum, Vantaa | Suomen Ilmailumuseosäätiö sr | 2025-06 | structure on the plot | 2026-01 to 2027-04 | turn of 2027 to 2028 |
| Oulu swimming centre (Raksila) | City of Oulu | 2025-09 | radar at its high | 2026-04 to 2027-07 | not found |
| Malmi swimming hall extension, Helsinki | Urheiluhallit Oy | 2025-05 | radar at its high | 2025-12 to 2027-03 | not found |
| Savonlinna sports hall | City of Savonlinna | 2026-02 | radar quiet | 2026-09 to 2027-12 | not found |
| Taito-kampus vocational campus, Turku | Turun Taito-kampus Oy and City of Turku | 2026-06 | structure on the plot | 2027-01 to 2028-04 | 2028 |
| Suutarila multipurpose building, Helsinki | City of Helsinki | 2025-06 | structure on the plot | 2026-01 to 2027-04 | 2027-01 |

Notes on these rows: Kaskia is named in the text of two area-wide supply calls of its buyer (examination tables 2025-05-10, waste compactors 2025-12-12); no call of its own yet. The Skellefteå and Lappeenranta rows were checked in TED and Hilma only. The windows are for any fit-out tender; they come from 40 buildings and were right at 2 of the 4 forward cases, early at the other 2.

## How the phase is read (fixed rules, no training)

For every site we cut a small cube: every Sentinel-2 scene (10 m, 2016 to 2026) and every Sentinel-1 radar scene (all orbits) over the plot plus 300 m around it.

| Phase | Rule | Known when |
|---|---|---|
| Works started | Summer greenness of the plot at or below 60 % of its first summers for 2 valid months (Sentinel-2), or footprint radar level 3 dB or more away from its first-year level for 4 months (Sentinel-1). The earlier of the two if they are within 18 months | The last month of the run (1 to 3 months after the start month) |
| Busy site | Radar pass-to-pass change of the footprint at 2 dB or more for 2 months | Second month |
| Structure on the plot | Radar level 6 dB or more above the first year for 3 months | Third month |
| Radar at its high | Level flat within 1.5 dB for 6 months at its highest so far (no hindsight), or first month within 1.5 dB of the final level (hindsight, used in the pictures) | Sixth month, or at the end |
| Radar quiet | After the busiest month, pass-to-pass change back near its pre-works level for 6 months; the rule lets a site wake up again | Sixth month |

The footprint is found by the data: pixels within 80 m of the outline whose yearly radar level rises 4 dB or more in some year. That choice uses the whole series, so we also scored the start rule on the plain outline with no hindsight: same result (29 of 47 within 6 months against 27 of 49).

Truth: 49 buildings with published milestones (ground-break, foundation stone, topping-out, weathertight, handover, opening; 232 dated milestones with source links), collected by two sub-agents, and the fit-out notices that name each building (Hilma, Doffin, TED, riigihanked). The lag test runs on 58 buildings: 35 from these files and 23 from the sister lane whose tender chain had been reviewed there; 1,489 fit-out notices in all. 18 more buildings whose notices were matched to a whole campus by name and never reviewed are kept apart (the "76 buildings" robustness line). Files: `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/truth/truth_fi.json`, `truth_nordic.json`.

Test: for every building and every clock (works tender, works award, each orbit phase, each published milestone) the lag to the first tender of each kind, in months. A clock is good when the lag is the same from building to building. Leave-one-out: predict each building from the median lag of the others, report the typical (median) miss. Buildings whose works began before March 2017 are left out (no "before" in the satellite record). Tables: `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/lagtest_first.json` and `.txt`, `lagtest_enlarged.json`, `paired_extra.json` (win counts and averages), `phasetab.json`, `truthcheck.txt`, `orthocheck.json`.

## Where paid data would do better

- **Daily 3 m optical (Planet)**: the works start to the week instead of the month, and through the short Nordic summer gaps. Would cut the 1 to 3 months the rule needs to fire.
- **50 cm optical on request (Maxar, Airbus, BlackSky)**: cranes counted, floors counted, roof closed, facade panels, parking bays painted. This is what makes topping-out and "weathertight" visible, the two dates our free radar misses (3 of 19 for topping-out). Furniture and imaging follow exactly those dates.
- **25 to 50 cm radar (ICEYE, Capella, Umbra)**: the same in the dark Nordic winter and through cloud; floor-by-floor rise from layover.
- **Fresh stereo pairs**: the height curve of idea 4 for 2025 and 2026. The free archive ends in October 2024.
- **Commercial project databases**: names, owners and planned handover dates for the 48 register buildings we could not name.

None of it is needed for the claim that the works start can be dated from orbit and is a usable clock for medical and imaging tenders. It is needed to make the later phases as sharp as the start.

## Limits, said plainly

- 58 buildings carry the lag test, 24 with medical or lab tenders, 11 with imaging; the paired comparison with the award has 31, 16 and 9. The differences between clocks are medians over small groups; per building the orbit clock wins about half the pairs, and the average miss is no better than the award except for imaging.
- "First tender that names the building" misses purchases made through framework agreements and joint tenders that do not name it. The 23 sister-lane buildings were reviewed there, not re-opened here. With the 18 unreviewed buildings added, the orbit advantage holds only for imaging and medical devices.
- The works start is found well on green plots and badly on rebuilt hospital campuses: Drammen (seen 2023-07, ground-break 2019-10), Tyks Majakkasairaala (2019-06 against 2017-08), Nye Aker (2022-01 against 2024-03).
- The self-found footprint uses the whole series. The start rule was re-scored without it (same result); the later phases were not.
- "Radar at its high" and "radar quiet" are loose against published dates (3 of 19 and 9 of 31 within 6 months). The phase bars in the pictures show what the rules saw, not the truth; the dashed white lines are the truth.
- The shadow index is relative, not metres. Metres come only from ArcticDEM (to 2024) and Estonian lidar.
- Aerial photo phases were read by one reader. Register joins are automatic; 12 of 39 are flagged doubtful and their floor areas are not shown.
- The forward check is 4 hits among 22 hand-checked buildings, one reader, no web search (portal queries, owner pages, map history and the local notice copies only); Sweden and Norway from TED only. Two of the four hits had their first notice before or at the signal (Nye Rikshospitalet, Pornainen); one rests on a medium-confidence link (Noodi). The windows held at 2 of 4.
- The orbit rule fires earlier than the register start at about half the register buildings (59 of 108): on a watch list that is early warning, as a date it is not the formal start.
- Web facts in research/sota.md come from searches made on 28 Nov 2026.

## How to rerun

```
cd /bulk2/runs/prompthack-viran/work/w3-orbit-sota
python3 scripts/mkshards4.py ...        # site list -> jobs/<shard>/sites.jsonl   (mkshards.py .. mkshards5.py)
cd jobs/<shard> && drun -- bash run.sh  # cubes on Fly: every Sentinel-1/2 scene, about 1.5 to 4 minutes a site
python3 scripts/featall.py              # features and phases for every cube -> feat/, phase/
python3 scripts/sitetable.py            # joins phases, truth milestones, tenders -> site_table.json
python3 scripts/truthcheck.py; python3 scripts/orthocheck.py; python3 scripts/lagtest.py first; python3 scripts/phasetab.py
python3 scripts/pairs.py <pairs.csv>; python3 scripts/cases.py <pairs.csv>; python3 scripts/reverse.py
python3 scripts/mkrec.py <site id> ...  # timeline pictures;  python3 scripts/summary.py  # summary picture
```

## Files

- Pairs: `/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/w3-orbit-sota-pairs.csv` (123 rows. 116 are back-test rows from 60 buildings: signal = the scene on which the works-start rule fired, tender = the first tender of each kind that names the building and came after it (37 medical, lab or imaging; median lead 529 days, middle half 305 to 1,123; 80 tender links re-checked). 7 are forward-check rows from the 4 hand-checked sites, each found again by number, date and title in the local copies of the TED bulk packages and the Hilma notice list. All 56 signal links answered HTTP 200. Not in the file: the 37 first tenders (and 3 at the forward sites) that came before the signal).
- Pictures: `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/pics/`, aerial strips and lidar in `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/ortho/`.
- Data: `/bulk2/runs/prompthack-viran/work/w3-orbit-sota/site_table.json` (phases, milestones, tenders per building), `cases.json` (saw / predicted / happened per building), `reverse.json` and `reverse.md` (watch list), `reverse_checks.json`, `research/watch_osm_check.md` (hand check), `research/ted_check_nye_rikshospitalet.json` and `research/hilma_check_forward.json` (notice re-checks), `research/` (sota.md, ryhti_watchlist.json, watchlist_named.json, arcticdem_heights.json, alphaearth.json), `ortho/ortho_phases.json`, `truth/`.

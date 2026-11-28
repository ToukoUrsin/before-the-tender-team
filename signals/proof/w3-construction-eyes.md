# Eyes on the ground: reading a building site's stage from free dated pictures, and what tender follows

Lane: w3-construction-eyes. Final, 28 Nov 2026, 18:15 UTC.
Pictures and data: `/bulk2/runs/prompthack-viran/work/w3-construction-eyes/` (below: W). Pairs: `w3-construction-eyes-pairs.csv` (82 rows).

## The idea in one paragraph

A new hospital or school buys in a fixed order: first the equipment that is built into the walls, then scanners, then loose devices, furniture and cleaning. The order follows the building, not the calendar. So if you can see how far the building is, you know which tender is next. We tested free, public, dated pictures (city and national aerial photos, pilot crane notices, volunteer photos, street-level photos, site cameras), had a vision model answer the same fixed questions on every picture (hoarding? cranes? floors? roof closed? facade? cabins gone?), and tied each visible stage to the tenders that name the same building in Hilma, TED and Doffin.

**The one finding to remember:** at 5 hospitals in 2 countries (Helsinki x2, Hämeenlinna, Drammen, Stavanger), 32 of 32 imaging calls came once the frame was up in the newest picture taken before the call. With dated camera frames and owner films the first imaging call came 2.0, 2.7 and 6.9 months after the first frame showing the frame complete. Loose medical devices come later still: 16 of 17 with the roof closed and the cranes gone.

## What worked, what did not (verdict per idea)

| # | Idea | Verdict | Measured |
|---|---|---|---|
| 1 | Yearly city aerial pictures (Helsinki 5 cm, every year 2012 to 2026, open, no key) read by a vision model | WORKS | 33 pairs on 7 buildings, lead 15 to 517 days, median 144, counted from the day the picture was public. Model agreed with a second look on 80 of 90 pictures. |
| 1b | The same with the Dutch national yearly picture (PDOK, open, no key) | WORKS, slower | 4 buildings, 20 pictures, model agreed on 17. 6 pairs on 3 buildings (8 to 404 days), 1 miss. The picture is public 154 to 279 days after the flight. |
| 2 | Crane notices for pilots at hospital helicopter pads (Fintraffic, free dated PDFs) | WORKS | 9 of 9 hospital pads had notices; 12 pairs on 5 buildings, median lead 344 days; 4 of 18 crane sites were next-door false alarms. |
| 3 | The crane's "valid until" date in those notices = the builder's own date for the frame being done | WORKS, one case | Lahti: predicted topping-out 16 months ahead, right to within 3 weeks. |
| 4 | Volunteer photos on Wikimedia Commons (upload date = public date) | WORKS, patchy | 9 of 22 Nordic hospital projects had site photos; 14 pairs on 6 buildings, median lead 318 days. |
| 5 | OpenStreetMap edit history (day a site was first drawn as "construction") | WORKS, noisy | 3 pairs; earlier than the crane notice at 4 of 4 new sites, 2.5 years late at one. |
| 6 | Norway's open land register building status | WORKS as confirmation | 5 pairs, leads only 4 to 95 days. |
| 7 | Site camera archives (Enlapser frame archive, Wayback Machine as a time-lapse, owners' dated drone films) | WORKS where the camera is public | 6 hospitals with 6 or more dated frames, 133 frames. Oulu: 77 monthly frames 2021 to 2026. Model read all 133; it matched the written notes on 34 of 41 dated readings, 40 of 41 within one stage. 9 pairs, median 114 days. |
| 8 | Street-level photos (Mapillary, KartaView, Panoramax) | PARTLY | 24 of 69 sites have 4+ days with a camera pointed at the site, but the building was really in view in only 38 of 120 pictures read. Where it is in view it beats the aerial picture: ahead of the newest public aerial stage on 14 of 21 photo days, never behind. No counted pairs: Mapillary gives the day the photo was taken, not the day it went public. |
| 9 | Counting cranes from above | PLAUSIBLE | Model count matched a second look on 2 of 4 full-size checks; on the other 2 the count could not be settled. |
| 10 | Scanning a whole city: every building site, every year | WORKS as a cross-check | 89 sites, 519 pictures. First "work visible" year matched the sister lane's satellite ground-break date at 37 of 67 sites; the aerial picture was earlier at 19, later at 4. |
| 11 | Helsinki excavation notices (free text says "site hut water", "plot connections") | NOT PROVEN, promising | Only today's notices are served, so no past case can be shown. First dated copy saved today (`W/snapshots/kaivuilmoitus_2026-11-28.json`). |
| - | Dead or closed | DEAD | Oulu city aerial pictures (login), Finnish national aerial pictures (key), Hämeenlinna (blank tiles), Kajaani (wrong place), Norway's aerial pictures and crane register (login), Sweden and Denmark obstacle data (not open), Estonia (newest picture only, no yearly row), Turku and Kuopio (pictures open, public days not provable), Byggekamera archive (login), 13 Finnish Enlapser cameras (login), Panoramax in Finland (almost empty). Denmark's yearly aerial picture needs a free signup: not tested. |

Totals in the pairs file: 82 pairs, each with a public dated signal, a later tender and the same named building. 56 are medical devices or instruments. 19 buildings in Finland (66 pairs), Norway (8), the Netherlands (6) and Denmark (2). All 82 tenders were found on TED or in the Hilma index today.

How to read a pair: it shows the stage was public before the tender. With 8 to 50 calls per hospital, some call follows almost any date. The evidence that the stage PREDICTS the tender is the stage clock and the rule test below, which include the base rate (an untouched plot: 1 of 19).

## Idea 1 in detail: the yearly aerial picture as a stage clock

**Source.** The City of Helsinki flies the whole city every year and serves each year as its own map layer at 5 cm per pixel (`kartta.hel.fi/ws/geoserver/avoindata/wms`, layers `Ortoilmakuva_<year>_5cm`, licence CC BY 4.0, no key). The city's catalogue gives the flight days. One request per site and year returns the picture. Espoo, Vantaa, Turku, Kuopio and Jyväskylä serve the same kind of layers with fewer years.

**Reader.** A vision model (Claude Opus through the seat pool, no paid key) answers fixed questions on each picture: stage 0 to 6, tower cranes, share of roof closed, site cabins, scaffolding, landscaping, plus one sentence of evidence. Stage scale: 0 untouched or old use, 1 cleared and earthworks, 2 foundations, 3 frame rising, 4 roof closing, 5 fit-out (roof closed, cranes gone, cabins still there), 6 in use.

**How well the model held up when checked by eye.** The "eye" here is the research agent looking at each full picture itself in a separate pass. No human has reviewed these readings.
- 90 pictures of 18 sites: 74 exactly the same stage, 86 within one stage.
- The 4 big misses were all the same mistake: the OLD building on the plot read as "finished". 2 more were a gravel storage yard read as "cleared".
- Two time-order rules fix those: "finished before any work was seen = the old building" and "cleared, then untouched again = a storage yard". After the rules: 80 of 90 exact, 90 of 90 within one stage. The rules were tuned on these same 90 pictures.
- Blind check on 16 pictures from sites not looked at before: 9 exact, 13 within one stage, 14 of 16 agree on "work going on or not".
- Against dated press milestones (ground-break, foundation stone, topping-out, handover, opening): 33 of 36 before-and-after checks fit. The 3 misfits: Laakso's preparatory works of March 2022 were not visible in June 2022; Oodi was read as "fit-out" two weeks before its topping-out party; a campus that opened in January 2026 was still read as "fit-out" in April 2026.
- Crane counts: 4 pictures re-counted at full size. The model matched on 2; on the other 2 the count could not be settled (2 or 3 cranes; at least 1). At Laakso the pilot notice of March 2025 lists 5 cranes while the model saw 2 in the May 2025 picture; a street photo of November 2025 shows 3 jibs. Not resolved.
- Picture: `W/sheets/model_vs_eye.png`

**The stage clock.** 61 calls and requests for information whose TITLE names the building, 9 buildings (5 hospitals, a health centre, a care home, a library, a school), published before the building opened. Stage in the newest picture flown before the tender:

| Tender group | 1 cleared | 2 foundations | 3 frame rising | 4 roof closing | 5 fit-out |
|---|---|---|---|---|---|
| Fixed hospital equipment (ceiling units, built-in) | 4 | 2 | 2 | 1 | 1 |
| Imaging (MRI, CT, angiography) | - | - | 3 | 1 | 12 |
| Pharmacy and logistics automation | - | - | 2 | 1 | 2 |
| Medical devices and lab | 1 | - | - | - | 16 |
| Furniture and beds | 1 | - | 1 | 3 | 2 |
| IT and security systems | 1 | 1 | 2 | 1 | - |
| Cleaning, kitchen, services | - | - | - | - | 1 |

Reading: built-in equipment is tendered while the site is still earth and frame (8 of 10 at stage 1 to 3). Imaging comes when the frame is up and mostly at fit-out (16 of 16 at stage 3 or later). Loose medical devices come when the roof is closed and the cranes are gone (16 of 17 at stage 5). Picture: `W/sheets/stage_clock.png` (its right half shows the same table by what was PUBLIC at the time: half a stage earlier on average, 3.5 against 4.0).

**Tested as a rule.** "If the newest public picture shows work (stage 1 to 5), a tender whose title names the building follows within 12 months." Counted on 46 building-pictures that have been public for at least a year (9 buildings):
- stage 3 to 5 (frame up to fit-out): followed in 11 of 15
- stage 1 to 2 (earth and foundations): followed in 3 of 7
- stage 0 (untouched): followed in 1 of 19
- stage 6 (in use): followed in 2 of 5
So a picture showing a frame or a closed roof is right about 3 times in 4; an untouched plot almost never has a tender coming. The 4 misses at stage 3 to 5 were Jorvi and Tammisairaala (their tenders name the building only in the notice text), the library and the school (few named tenders at all). Counting tenders that name the building anywhere in the text: stage 3 to 5 followed in 12 of 17, stage 0 in 5 of 21.

**The honest catch: the picture is public months after the flight.** The city publishes each year's layer 57 to 225 days after the flight (catalogue publication days for 2015 to 2021; first Wayback Machine capture of the layer list for 2022 to 2025). All leads here are counted from the publication day. That turns several good-looking leads negative: the picture that showed Siltasairaala's frame was flown in April 2019 and went public on 12 July 2019, nine days AFTER the first fixed-equipment call.

## Idea 1b: the same method in the Netherlands

Source: `https://service.pdok.nl/hwh/luchtfotorgb/wms/v1_0`, one layer per year 2016 to 2026, no key. Flight days come from open photo-centre layers; public days from PDOK's own dated announcements. Details: `W/abroad/RESULT.md`.
- 4 buildings, 20 pictures, model agreed with a second look on 17 (1 unsettled, 2 different).
- 6 pairs on 3 buildings. Best: Imaging Center, Amsterdam UMC. The picture showing the frame went public 20 Mar 2018; the imaging equipment call (TED 134471-2018) came 28 Mar 2018. Sheet: `W/abroad/sheets/sheet_vumc_ic.png`
- That lead is 8 days: real but thin. The Dutch picture is public 154 to 279 days after the flight, slower than Helsinki. One miss: LAB42 Amsterdam, furniture tender 50 days before the frame picture went public.
- Denmark: one free signup away (tenders for 3 Danish hospitals are ready). Norway: login. Estonia: only the newest picture. Turku and Kuopio: pictures open, but the day they went public cannot be shown, so 0 pairs.

## Idea 7 in detail: site cameras give the clock by the month

Details and frames: `W/webcam/RESULT.md`, `W/webcam/manifest.csv` (133 dated frames).
- **Best find.** Public Enlapser (Raksakamera) players have a frame archive that can be asked by date without a login; the capture time is in the answer. Oulu University Hospital: one frame a month from May 2021 to November 2026, from excavation to finished facade, then the next building's pit and foundations. Sheet: `W/webcam/projector_oys-oulu-tulevaisuuden-sairaala.jpg`
- **Wayback Machine as a time-lapse** works only for plain image addresses: 4 of 15 camera addresses gave 6 or more months (Drammen, Västerås). Owners' dated drone films and news photos fill the gaps (Drammen, Stavanger, Assi, Laakso).
- **Model on camera frames.** The same fixed questions on all 133 frames (`W/webcam/model_stages.csv`). Against the sub-lane's written notes at Oulu, Drammen and Stavanger: 34 of 41 exact, 40 of 41 within one stage. The one big miss: the model read the empty plot in the foreground instead of the hospital behind it (Drammen, July 2023). Chosen press photos (inside views, tunnels) are not a series and read badly.
- **The clock from cameras.** 98 calls naming the building at Assi (Hämeenlinna), Drammen and Stavanger, each with a frame no older than 120 days. All 16 imaging calls came with the frame complete and the facade still going on; none earlier. 53 of 61 medical device and lab calls came at that same stage, 8 with the frame still rising. Picture: `W/sheets/webcam_clock.png`
- **First imaging call after the first frame showing the frame complete:** Assi 2.0 months (frame of 29 Sep 2023, the topping-out day; call 29 Nov 2023), Stavanger 2.7 months, Drammen 6.9 months. The frames are sparse, so these are upper bounds. The tender sub-lane found the same from press dates at Assi, Kainuu, Nova and the Children's Hospital: the first imaging call came a median 0.3 months before the topping-out day, and all four fall inside 3.2 months (`W/tenders/RESULT.md`).
- Oulu is left out of the count: one programme name covers several buildings at different stages, and the tenders do not say which.
- 9 pairs in the file (EYW), leads 42 to 603 days. 3 more were dropped: one with a 3-day lead, two service contracts.
- A trap: the Stavanger feed is frozen on a frame of 27 May 2025, so the day of retrieval must never be used as the picture's date.

## Idea 8 in detail: street-level photos

Details: `W/street/RESULT.md`, `W/street/stages.csv` (120 pictures read at 10 sites).
- **Coverage.** Mapillary 114,175 pictures at 60 of 69 sites, KartaView 5,948 at 31, Panoramax 940 at 14. 24 of 69 sites have 4 or more days with a camera pointed at the site during construction (big city sites 13 of 20, small-town sites 11 of 49). Views come in bursts: the median longest gap is 350 days.
- **The map overstates it.** In the 120 pictures read, the site was really in view in 38, partly in 35, not at all in 47 (trees, older buildings, noise walls). A stage could be read in 50, a floor count in 48. Both schools: 0 of 12.
- **Where it works it is earlier than the aerial picture.** On 14 of 21 photo days the street photo showed a later stage than the newest public aerial picture, and never an earlier one. Siltasairaala: hoarding, a crane and formwork on 17 Jun 2018, 3.5 months before the aerial picture of the earthworks went public; 4 floors on 15 Jul 2019; 8 floors and 2 cranes on 18 Jan 2020. Laakso: excavation on 17 Apr 2023, 9 months before the aerial picture showing it went public.
- **Agreement.** Where a street photo and a flight fall within 90 days: same stage in 9 of 14, one step apart in 5.
- **Why no pairs are counted.** Mapillary gives the day a photo was taken, not the day it was uploaded. KartaView does give an upload day: median 0 days after capture, but the slowest tenth took 759 days or more. So 17 candidate pairs (6 buildings, median 165 days) are kept apart in `W/street/pairs.csv` and not counted.
- 2 of 120 pictures carried an impossible date (a finished library under a 2016 date).
- Pictures: `W/sheets/eyes_siltasairaala.png`, `W/sheets/eyes_oodi.png`, `W/sheets/eyes_lastensairaala.png` (street photos, yearly aerial stage, press milestones and tenders on one time axis).

## Worked cases

### Case 1. Siltasairaala (Bridge Hospital), Helsinki. Sheets: `W/sheets/sheet_siltasairaala.png`, `W/sheets/eyes_siltasairaala.png`
- **What we saw.** Picture flown 7 to 8 May 2018, public 1 Oct 2018: plot cleared, earthworks, no cranes. Picture flown 13 to 18 Sep 2020, public 11 Dec 2020: roof closing, 1 crane left.
- **What we predicted.** Earthworks at a hospital: built-in equipment and the first scanner suite within a year. Roof closing: imaging, pharmacy automation and furniture next; loose devices after the cranes go.
- **What happened.** After the 2018 picture: CT and imaging suite call 3 Jun 2019 (TED 258352-2019, 245 days), fixed equipment lots 1 and 2 call 3 Jul 2019 (TED 310044-2019, 275 days). After the 2020 picture: fixed equipment lot 4 on 14 Apr 2021 (124 days), protective cabinets 23 Apr 2021 (133 days), MRI 26 May 2021 (TED 263238-2021, 166 days), office furniture 4 Jun 2021 (175 days). After the 2021 picture (fit-out, public 8 Dec 2021): angiography 23 Dec 2021 (15 days), lab automation line 16 Jan 2022 (39 days). 13 pairs on this one building.

### Case 2. New Children's Hospital, Helsinki. Sheet: `W/sheets/sheet_lastensairaala.png`
- **What we saw.** Picture flown spring to summer 2016, public 27 Oct 2016: frame rising, 2 tower cranes.
- **What we predicted.** Frame up at a hospital: built-in equipment and imaging calls within a year.
- **What happened.** Operating tables call 29 Nov 2016 (TED 418898-2016, 33 days). Heart catheter lab and hybrid operating room 21 Feb 2017 (TED 64714-2017, 117 days). Cold-storage devices 20 Apr 2017 (175 days). Two MRI scanners 29 Jun 2017 (TED 246843-2017, 245 days). Loose devices (cots, EEG, scales) followed in 2018 with the roof closed.

### Case 3. Laakso Joint Hospital, Helsinki (still being built). Sheet: `W/sheets/sheet_laakso.png`
- **What we saw.** Picture flown June 2023, public by 10 Jan 2024: excavation. Picture flown 22 to 25 Jun 2024, public by 2 Dec 2024: frame rising, 2 cranes. Independently, a pilot notice of 13 Mar 2025 listed 5 cranes on the same plot. Picture flown May 2025, public by 12 Jan 2026: frame still rising, 2 cranes. Picture flown 14 to 17 Apr 2026, public 16 Oct 2026: roof closing, 1 crane (the topping-out party was 15 Jan 2026).
- **What we predicted.** Frame rising: pharmacy and logistics automation first. Roof closing: imaging and furniture now, loose devices at the next picture.
- **What happened.** Nurse call systems 27 Mar 2024 (TED 184278-2024, 77 days). Dose-box call 3 Apr 2025 (TED 213684-2025): at least 122 days after the picture, 21 days after the crane notice. After the 2025 picture went public: transport robots 1 Apr 2026 (TED 223176-2026, 79 days), psychiatric beds 14 Apr 2026 (TED 252438-2026, 92 days). No imaging call names the hospital yet: by the clock it is next.

### Case 4. Kannelkoti care home, Helsinki. Sheet: `W/sheets/sheet_kannelkoti.png`
- **What we saw.** Picture flown May 2025, public by 12 Jan 2026: old building gone, piling and foundations (model: foundations; second look: earthworks). No tender named the building yet.
- **What we predicted.** A tender naming the building within 12 months.
- **What happened.** Loose furniture call 28 May 2026 (TED 366986-2026), at least 136 days later.

### Case 5. Oulu University Hospital, F-building (crane notice). Source: `W/research/RESULT.md`
- **What we saw.** Pilot notice SUP 003/2022 of 27 Jan 2022: 3 cranes at the hospital's helicopter pad, to stay until 30 Sep 2023.
- **What we predicted.** Fit-out tenders naming the F-building from about 3 months before that end date.
- **What happened.** Sample tube system 21 Apr 2023 (TED 237849-2023, 449 days), loose furniture 27 May 2024 (310149-2024), X-ray fluoroscopy 29 Apr 2025 (277164-2025). The site camera archive shows the neighbouring B-building month by month.

### Case 6. Tammisairaala (Oak Hospital), Helsinki: a miss first, then it worked. Sheet: `W/sheets/sheet_tammisairaala.png`
- **The miss.** The June 2021 flight showed the plot cleared. It went public on 8 Dec 2021. The device request for information (20 Oct 2021) and the first fixed-equipment call (19 Nov 2021) were already out: the picture was 19 to 49 days too late.
- **What happened after.** The same picture came 163 days before the second fixed-equipment call (20 May 2022). The 2022 picture (foundations, 2 cranes): operating-room image system call 1 Sep 2023 (212 days). The 2023 picture (frame rising): eye imaging device 16 Apr 2024 (97 days). The 2024 picture (fit-out): request for information on a double-mask system 25 Apr 2025 (144 days), 17 days before the hospital opened. 8 pairs; 5 of them name the hospital only in the notice text.
- Also: for 2018 and 2019 the model read this plot as "cleared" when it was a gravel storage yard.

### Case 7. Assi hospital, Hämeenlinna (owner's own photos). Sheet: `W/webcam/projector_assi-ahveniston-sairaala-hameenlinna.jpg`
- **What we saw.** Owner's photo of 29 Sep 2023: frame complete, topping-out day.
- **What we predicted.** Imaging within months.
- **What happened.** PET-CT and SPECT-CT call 29 Nov 2023 (TED 725037-2023), 61 days later; 6 imaging calls by 24 Mar 2024.

### Forward calls (no tender yet, checkable later)
- Laakso: roof closing in the April 2026 picture, 1 crane: imaging calls expected within 12 months.
- Lahti central hospital, new RV8 building: the notice of June 2025 said the crane stays until 31 Oct 2026; topping-out was 8 Oct 2026 and the cranes are gone from the November 2026 list. Imaging and ward fit-out tenders expected in 2027.
- Oulu, next building: the camera frame of 15 Nov 2026 shows basement walls and 2 cranes. Fixed equipment first; imaging not before the frame is complete.
- Crane notices still running: Kuopio until 30 Nov 2027, Laakso until 31 Dec 2027, HUS Salvia until 31 Mar 2027.
- From the city-wide scan, sites whose April 2026 picture shows frame, roof closing or fit-out: Kontulan ala-aste (4), Malmin lastenkoti (3), Drumsö lågstadieskola (5), Rusettipuisto kindergarten (5). List: `W/timeline/watchlist_2026.csv`

## False alarms and misses, counted
- Old building read as finished: 4 of 90 pictures. Fixed by the time-order rule.
- Storage yard or gravel lot read as cleared site: 2 of 90, and 1 of 16 in the blind check.
- Renovation of a standing building: the reading flips between "untouched" and "roof closing" from year to year (a school in the city-wide scan; a rooftop extension in Utrecht). The method is for new buildings.
- Work visible, but no tender naming the building in its title within 12 months: 4 of 15 pictures at stage 3 to 5.
- Tender came with nothing visible: 1 of 19 untouched pictures (Tammisairaala).
- Picture public too late: Tammisairaala 2021 (19 to 49 days), LAB42 Amsterdam (50 days), Siltasairaala 2019 (9 days).
- Cranes next door: 4 of 18 crane sites in the pilot notices were not the hospital's. A 150 m distance filter removes all 4.
- Camera pointed at the wrong plot: 1 of 41 camera readings. Street camera not seeing the site: 47 of 120.
- Wrong photo date: 2 of 120 street photos.
- Early preparatory works are not visible from above (Laakso, March 2022).

## What a supplier would do
1. Keep a list of public building sites (the sister lanes give it: plans, works contracts, satellite ground-break).
2. Every 28 days read the pilot crane notice list. A new crane at a hospital pad starts the file; its "valid until" date is the frame-done date.
3. If the owner runs a public site camera, save one frame a month. The month the frame is complete, the imaging specification is being written: the call is 2 to 7 months away.
4. Each autumn, when the city publishes the new aerial layer, read the stage of every site (one request and one model call per site; 519 pictures took 9 minutes).
5. Use the clock: earthworks = talk to the people planning built-in equipment. Frame rising = pharmacy automation and IT. Frame complete = imaging. Roof closed and cranes gone = loose medical devices, lab and furniture calls in the coming months. In use = too late for the opening wave.
6. In between, check a street-level or volunteer photo.

## Ranking: how early x how sure x how few others look (1 to 5 each, our judgement after the tests)

| Rank | Signal | Early | Sure | Few others | Score | Proof |
|---|---|---|---|---|---|---|
| 1 | Pilot crane notices with the "valid until" date | 3 | 4 | 5 | 60 | 12 pairs, 5 buildings, median 344 days |
| 2 | Yearly aerial picture read by a model, with the stage clock | 3 | 4 | 3 | 36 | 39 pairs on 10 buildings in 2 countries; 11 of 15 frame-or-later pictures followed by a named tender, against 1 of 19 untouched |
| 3 | Site camera archive | 4 | 4 | 2 | 32 | 9 pairs; 16 of 16 imaging calls at "frame complete" at 3 hospitals; most cameras are behind a login |
| 4 | Norway land register status | 2 | 4 | 4 | 32 | 5 pairs, 4 to 95 days |
| 5 | Volunteer photos (Wikimedia Commons) | 3 | 3 | 3 | 27 | 14 pairs, 6 buildings |
| 6 | Street-level photos | 4 | 2 | 3 | 24 | ahead of the public aerial picture on 14 of 21 days, but in view in 38 of 120 pictures and no provable public day |
| 7 | OpenStreetMap edit history | 4 | 2 | 3 | 24 | 3 pairs |
| ? | Helsinki excavation notices | 5 | 3 | 5 | (75) | not proven: no archive exists |

None of these is the first sign that a building is coming: the budget, the plan and the works contract are earlier (other lanes). What the pictures add is what Viran asked for: timing. They say which stage is real today, so which tender is next.

## Limits
- One aerial picture a year: a stage is first seen up to 12 months after it began, and public 2 to 9 months after the flight.
- Only tenders that name the building are counted. Framework purchases that never name it are invisible here, so the "followed" rates are a floor.
- 9 buildings carry the Helsinki stage clock and 3 hospitals the camera clock. Siltasairaala alone has 30 of the 61 clock tenders and 13 of the 33 Helsinki aerial pairs. This is a pattern on a handful of hospitals, not a national statistic.
- 12 of the 33 Helsinki aerial pairs use tenders that name the building only in the notice text (marked in the file).
- For the 2022 to 2025 Helsinki pictures the publication day is the first archived sighting, so the true day was earlier and those leads are minimums.
- All "eye" checks are a second look by an AI agent, not by a person. The time-order rules were tuned on the same pictures they are scored on. The camera clock uses a three-frame smoothing that was not tested on other sites.
- The camera readings were compared with notes written by the camera sub-lane, mapped to the stage scale by us.
- Finland outside six cities has no open yearly aerial layer we could reach.
- One Dutch pair (a CT of 2020) may fall after the building opened; the opening day was not checked.

## Where paid data would do better
- Daily 3 m and tasked 50 cm satellite pictures (Planet, Maxar, Airbus): a stage reading every month instead of every year, and crane counts anywhere, not only in open-data cities.
- Paid aerial subscriptions with several flights a year (not sold for Finland today).
- The camera companies' own archives (the same players that now ask for a login): daily frames for most hospital sites.
- Paid street-level pictures with upload dates and regular drives.
- Paid project databases (Hubexo and similar) have the planning stage by phone research; they do not read the site itself.

## How to rerun
- `W/scripts/ortho_fetch.py` fetches a picture for a site and a year. `W/scripts/vq.py` asks the fixed questions (aerial or ground). `merge_extra.py`, `build_timeline.py`, `lags.py`, `final_tables.py`, `pairs.py`, `verify.py`, `final_pairs.py` build the tables and pairs. `sheet.py <site>` draws a contact sheet. `eyes_sheet.py` draws the three-eyes sheets. `webcam_clock.py`, `webcam_chart.py` build the camera clock. `city_eval.py` scores the city-wide scan. `street_fetch.py` lists and fetches street-level photos.
- Contact sheets, Helsinki region and Finland (16 buildings; image, flight date, stage, eye check, tender dates): `W/sheets/sheet_<site>.png` for siltasairaala, laakso, lastensairaala, tammisairaala, oodi, svk, stadinao_roihupelto, kannelkoti, myllypuro_thk, jorvi, majakka_t3, tyks_psyk, kuopio_psyk, varastokirjasto, vantaa_poliisi, nova.
- Contact sheets, Netherlands (4): `W/abroad/sheets/sheet_<site>.png` for vumc_ic, pmc, feringa, lab42.
- Camera sheets (6): `W/webcam/projector_<site>.jpg` for oys-oulu-tulevaisuuden-sairaala, drammen-nytt-sykehus, stavanger-nye-sus, laakso-yhteissairaala-helsinki, assi-ahveniston-sairaala-hameenlinna, vasteras-nytt-akutsjukhus.
- Charts: `W/sheets/stage_clock.png`, `W/sheets/webcam_clock.png`, `W/sheets/model_vs_eye.png`, `W/sheets/eyes_<site>.png`.
- Tables: `W/timeline/` (images.csv, tenders_all.csv, tender_stage.csv, tables.md, rule_eval.csv, milestone_check.csv, blind_sample_checked.csv, street_vs_aerial.csv, city_sites_eval.csv, watchlist_2026.csv), `W/webcam/` (model_stages.csv, webcam_tender_stage.csv, first_call_vs_stage.csv).
- Sub-reports: `W/research/RESULT.md` (crane notices, volunteer photos, 40 ideas kept or killed), `W/street/RESULT.md`, `W/webcam/RESULT.md`, `W/abroad/RESULT.md`, `W/tenders/RESULT.md` (1,653 tender notices at 30 sites, 92 dated milestones).

# Orbit, state of the art: reading the PHASE of a building site, not just its start

Status: IN PROGRESS (lane started 28 Nov 2026 16:55 UTC; this file is rewritten as results land). Numbers are only what has been measured so far. One case is called one case.

## The claim under test
A works tender says THAT a building is coming. The equipment, furniture, IT and kitchen tenders come years later, and the gap between works award and fit-out varies by years (delays, phasing). The building itself keeps the real clock: cleared ground, structure rising, roof closed, scaffolding gone, lawns sown. If free satellites can read that phase, a supplier knows WHEN the fit-out tenders are due, building by building, without anyone publishing a schedule.

## Idea list (verdicts filled in as each is measured)

| # | Idea | Free data | Verdict so far |
|---|---|---|---|
| 1 | Radar backscatter curve per orbit (Sentinel-1): earthworks step, structure step, then "radar goes quiet" when cranes and scaffolding leave | Planetary Computer sentinel-1-rtc, no login | first case measured (Assi), 88 more sites downloading |
| 2 | Height from shadow length in Sentinel-2 (low Nordic sun makes long shadows; snow makes them black on white) | Element84 earth-search sentinel-2-l2a, no login | first case measured (Assi): grows through 2023, flat from 2024; metres not yet calibrated |
| 3 | Height from radar parallax: the bright return shifts west in ascending passes and east in descending passes, by about 1.2 x height | same Sentinel-1 cubes | first case: the two centroids separate by 4 to 5 pixels (40 to 50 m) at Assi from mid-2023 and then lock |
| 4 | Roof texture and re-greening of the plot (landscaping) in Sentinel-2 | same Sentinel-2 cubes | being measured |
| 5 | Open national aerial photos (5 to 50 cm), several dated flights per site, read by a vision model | Helsinki city WMS, Finnish NLS via Paituli, Estonian Land Board | sub-lane running |
| 6 | Foundation-model embeddings (AlphaEarth, TESSERA, Clay, Prithvi) as a phase fingerprint | to be confirmed | sub-lane running |
| 7 | Reverse search: every dated site in a region that entered a phase in 2026 and has no fit-out tender yet | sister lane's 817 dated sites + this lane's phase reader | queued |

Already measured dead by the sister lane (w3-satellite-wide.md), not repeated: night lights (one usable reading a year at Nordic latitudes), car-park fill at 10 m.

## First case: Assi hospital, Hämeenlinna (one building, measured today)
Diagnostic chart (all scenes, no smoothing): /bulk2/runs/prompthack-viran/work/w3-orbit-sota/pics/_diag_assi.png . Winter chips: /bulk2/runs/prompthack-viran/work/w3-orbit-sota/pics/_assi_winter_sheet.png
- 594 Sentinel-2 scenes (358 clear over the site) and 1,433 Sentinel-1 scenes, 2016 to Nov 2026, cut to the same 10 m grid.
- What the orbit shows: vegetation gone Aug 2021; radar +10 dB by early 2022 (earthworks, rock); shadow index starts climbing in 2023 and is flat from spring 2024; a second radar step in mid-2023 on the ascending passes, where the bright centroid then locks to a fixed pixel; all four orbits quiet from 2025.
- Tenders that name the building (from satellite-construction.md): imaging prior notice 2022-04-22; PET/CT and MRI/CT calls 2023-11-29/30; X-ray 2024-01-15; mammography 2024-03-06; loose furniture award 2025-04-18; opening March 2026.
- Reading: the imaging calls came while the frame was rising (shadow index at about half its final value); furniture came after the shadow index had been flat for a year and as the radar went quiet. To be tested on the other buildings before it is called a rule.

(sections below are added as results land)

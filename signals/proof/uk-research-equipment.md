# UK research equipment grants (UKRI Gateway to Research) → university instrument tenders

Written 2026-11-28 by the uk-research-equipment researcher. Everything was checked on 2026-11-28 unless it says "not checked".

## Verdict
**PARTIAL.** The pairs are real and tightly linked: 16 grant-to-tender pairs, several tenders quote the grant number or the funding scheme, and one award equals the grant to the pound. But it is a weak *early* signal. The tender comes a median of **~76 days after the grant start date**, often within days, and GtR shows a grant only after it starts. In all 8 Wayback checks the first capture of the GtR page came after the tender. Use it as a watchlist with a short fuse, not as months of warning.

## Rule
1. A UKRI grant of £100k or more appears on GtR with an instrument noun in its title (microscope, spectrometer, NMR, cytometer, diffractometer, FIB, MBE, CT…). Expect a tender or award notice from the same university, for that instrument, within 0–10 months of the grant start (median ~2.5 months).
2. Contact the facility manager or principal investigator in the department GtR names (`leadOrganisationDepartment`) and the university's central procurement team. Contact them **before** the start date: specs and quotes are often fixed while the grant is being decided. Six of the 14 dated tender or award notices came within 30 days of the start date, and two pipeline or tender notices came before it.

## Sources
- **Signal: UKRI Gateway to Research API** `https://gtr.ukri.org/gtr/api/projects?q=<term>&f=pro.t&p=<n>&s=100` (open, no key). Fields used: `identifiers` (grant ref), `title`, `leadFunder`, `leadOrganisationDepartment`, the LEAD_ORG link (org name), and the FUND link (`start`, `valuePounds`). The **date is the fund start date, not a publication date**; GtR has no first-published field. The `created` field gets rewritten (2026 values on 2018 grants).
- **Public-date check: Wayback CDX** `https://web.archive.org/cdx/search/cdx?url=gtr.ukri.org/projects?ref=<REF>`. First captures: BB/X019799/1 2024-06-14; BB/X019411/1 2024-11-02; EP/X014606/1 2024-10-13; EP/W036576/1 2023-06-01; EP/T01136X/1 2026-02-17; EP/V007580/1 2023-06-08; EP/W021463/1 2024-07-16; EP/W006340/1 2025-04-23. All of them come after the matching tender, so the archive cannot prove the signal was public first. Better dated sources exist but were **not checked**: EPSRC strategic and core equipment panel outcome documents on ukri.org, and BBSRC ALERT and MRC mid-range equipment outcome lists.
- **Tenders: Contracts Finder API** `POST https://www.contractsfinder.service.gov.uk/api/rest/2/search_notices/json` with keyword, publishedFrom and publishedTo, size 1000 (open). 57 instrument keywords × 2018–2026 gave **46,813 notices, 16,671 from research buyers**. The tender date is `publishedDate`. A notice with status "Closed" is the opportunity notice; one with status "Awarded" is the award notice, so the tender came earlier.
- **Find a Tender OCDS** `https://www.find-tender.service.gov.uk/api/1.0/ocdsReleasePackages`. It rate-limits hard (HTTP 429 with Retry-After 120). A polite crawl got through 2025-02-24 to about 2025-06 before I stopped it, so FTS was **not used** for matching. After Feb 2025 (Procurement Act) new university notices move to FTS, so Contracts Finder thins out (research-buyer notices: 2,388 in 2024, 1,816 in 2025, 1,378 in 2026).
- TED does not help: the UK left TED on 2021-01-01, and the local TED mirror starts in 2023.

## Measured numbers
- GtR pull: 5,199 projects whose titles match equipment terms. **176** are instrument-named grants of £100k or more since 2017 from EPSRC, BBSRC, MRC, NERC, STFC, AHRC or the Infrastructure Fund.
- Automatic match (same normalised buyer, a shared instrument keyword, a Contracts Finder notice between −120 and +900 days of the start): **56 of 176 grants (32%)** have at least one candidate. These were not hand-verified; roughly half look like false matches by eye (for example "fib" matching a school drainage contract). The hand-checked true pairs are below.
- Hand-checked pairs (n=16 with a grant start date): days from grant start to the first tender or award notice: 7, 7, 8, 19, 20, 29, 74, 79, 107, 207, 230, 263, 286, 321. **Median 76.5 days.** 6 of 14 are within 30 days. In 2 cases a notice came *before* the start date (UKRI875 Sheffield MBE pipeline notice 2024-11-13 against a 2025-09-01 start; the Warwick cryo-EM tender citing EP/R019428/1).
- Tenders that cite the funder: 207 research-buyer instrument notices on Contracts Finder name EPSRC, BBSRC, MRC, Wellcome, ALERT, Strategic or Core Equipment. Only **6** quote an actual grant reference (regex `(EP|BB|MR|NE|ST)/[A-Z0-9]{5,7}/\d`). So the funder is often named but the identifier rarely is.
- Misses: 120 of the 176 grants (68%) have no matched Contracts Finder notice. Likely reasons: purchases under £~100k through frameworks or quotes, notices only on FTS or university portals (In-Tend, Delta), or the money pooled in block "Core Equipment" awards. Not quantified.

## Cases
| # | Signal date (GtR fund start) | Signal URL | Tender / award date | Tender URL | Days | Link type |
|---|---|---|---|---|---|---|
| 1 | 2021-12-01 | https://gtr.ukri.org/projects?ref=EP/W006340/1 (Newcastle, NE Ultrafast Transient Absorption Spectroscopy Facility) | 2022-10-18, award £628,633, Ultrafast Systems | https://www.contractsfinder.service.gov.uk/notice/e56b653f-28e9-4537-837f-3162a119c8e4 | 321 | **exact shared identifier** (the notice quotes EP/W006340/1) |
| 2 | 2022-10-31 | https://gtr.ukri.org/projects?ref=MC_PC_MR/X012077/1 (Sheffield, MRC, Airyscan 2 confocal, £555,758) | 2022-11-08, award £555,758, Carl Zeiss | https://www.contractsfinder.service.gov.uk/notice/3e6ec67f-02d0-41d2-94f6-45c3e6d0b6dc | 8 | same buyer + same object + **identical value** |
| 3 | 2023-07-31 | https://gtr.ukri.org/projects?ref=BB/X019799/1 (Bristol, BBSRC, multi-purpose TEM) | 2023-10-13 tender (£697,686) | https://www.contractsfinder.service.gov.uk/notice/94643a5c-d1bf-440f-b361-12ef187c45cc | 74 | tender text names the scheme (BBSRC ALERT) + same object |
| 4 | 2023-07-31 | https://gtr.ukri.org/projects?ref=BB/X019411/1 (Warwick, Imaging Flow Cytometry Instrument) | 2023-08-07 tender | https://www.contractsfinder.service.gov.uk/notice/c628a75d-400c-4679-95fb-59256d1f6213 | 7 | same buyer + same object |
| 5 | 2023-01-01 | https://gtr.ukri.org/projects?ref=EP/X014606/1 (Warwick, National Electron Diffraction Facility) | 2023-01-30 award £1,259,786, Rigaku | https://www.contractsfinder.service.gov.uk/notice/17ce2b6c-4cb5-433e-b7fd-c847d4ce36ae | 29 (award) | same buyer + same object |
| 6 | 2022-08-31 | https://gtr.ukri.org/projects?ref=EP/W036576/1 (Bristol, Plasma FIB facility) | 2022-12-16 award £1.79m, FEI UK | https://www.contractsfinder.service.gov.uk/notice/909e8c59-7da0-4b6c-8eba-410f2bda59f5 | 107 (award) | same buyer + same object |
| 7 | 2019-11-01 | https://gtr.ukri.org/projects?ref=EP/T01136X/1 (Lancaster, AMS-UK) | 2019-11-20 tender, £2.3m Compact AMS | https://www.contractsfinder.service.gov.uk/notice/33c03053-7c51-4c32-bef8-51b64fa4fed0 | 19 | same buyer + same object |
| 8 | 2020-12-01 | https://gtr.ukri.org/projects?ref=EP/V007580/1 (Manchester, high-pressure NMR) | 2021-09-13 tender "High Field NMR" | https://www.contractsfinder.service.gov.uk/notice/c04bc4fb-3ca2-46da-906a-3be921b0224c | 286 | same buyer + same object |
| 9 | 2022-04-30 | https://gtr.ukri.org/projects?ref=EP/W021463/1 (Manchester, DNP-MAS NMR facility) | 2022-12-16 tender "NMR Spectrometer" | https://www.contractsfinder.service.gov.uk/notice/99a5fd78-f438-4416-b950-4e329a49e435 | 230 | inferred (same buyer, generic title) |
| 10 | 2017-07-31 | https://gtr.ukri.org/projects?ref=BB/R000352/1 (Leeds, multi-user flow cytometry) | 2018-02-23 award £300k, BD and Beckman | https://www.contractsfinder.service.gov.uk/notice/734feffe-8625-4193-89cf-93cbbd3f4099 | 207 (award) | same buyer + same object |
| 11 | 2020-02-13 | https://gtr.ukri.org/projects?ref=EP/T02433X/1 (Huddersfield, coherence scanning interferometer) | 2020-03-04 tender "Optical Interferometer Microscope" | https://www.contractsfinder.service.gov.uk/notice/d64caa65-23bc-44db-8f17-815487a99004 | 20 | same buyer + same object |
| 12 | 2020-11-06 | https://gtr.ukri.org/projects?ref=EP/V034014/1 (UEA, Raman microscopy facility) | 2021-07-27 tender "PURCON 923 Confocal Raman Microscope" | https://www.contractsfinder.service.gov.uk/notice/7a5bee69-8f96-4990-a223-2c5789486a0a | 263 | same buyer + same object |
| 13 | 2021-07-12 | https://gtr.ukri.org/projects?ref=BB/V019368/1 (Sheffield, spinning disk microscope) | 2021-07-19 award £449,952, Nikon | https://www.contractsfinder.service.gov.uk/notice/6c511126-4b16-4f80-82c4-120551688cf7 | 7 (award) | same buyer + same object |
| 14 | 2023-01-01 | https://gtr.ukri.org/projects?ref=EP/X019640/1 (Warwick, 1.2 GHz NMR) | 2023-03-21 tender for MAS NMR probes | https://www.contractsfinder.service.gov.uk/notice/7e80f315-3798-4b42-b64c-eee55dbe695d | 79 | inferred (accessory to the same facility) |
| 15 | 2025-09-01 | https://gtr.ukri.org/projects?ref=UKRI875 (Sheffield, MBE cluster system) | pipeline notice 2024-11-13 (names EPSRC/UKRI); award 2025-10-20 £4,878,210, DCA Instruments | https://www.contractsfinder.service.gov.uk/notice/8f83ca07-3195-4dda-825e-be1447b0acae | −292 (pipeline) / +49 (award) | same buyer + same object; the signal came **after** the market notice |
| 16 | not checked | https://gtr.ukri.org/projects?ref=EP/R019428/1 (Warwick) | 2022-07-15 tender, ultra-stable cryo-EM item, award 2023-01-17 Gatan | https://www.contractsfinder.service.gov.uk/notice/c8d1836a-d8db-4f74-b92d-0161bebee90f | n/a | exact shared identifier |

Every Contracts Finder URL has the form https://www.contractsfinder.service.gov.uk/notice/<id>.

## Open predictions (grant started, no notice found on Contracts Finder; FTS **not checked** after 2025-06)
- MRC UKRI5141, Royal Veterinary College, light sheet fluorescence microscope, £789,680, start 2026-05-31. Expected window: now to 2026-12.
- MRC UKRI5135, University of Cambridge, large-sample light sheet microscope, £463,010, start 2026-06-30. Expected window: now to 2027-01.
- MRC UKRI3615, MRC Laboratory of Molecular Biology, point-scanning confocal, £753,959, start 2025-12-01. Probably already bought; check FTS.
- MRC UKRI2684, University of Edinburgh, replacement interventional/diagnostic CT for the large-animal imaging facility, £800,000, start 2025-08-14. Check FTS.
- BBSRC UKRI2253, Imperial College, mass spectrometry instrumentation, £465,324, start 2025-07-31. Check FTS.
That makes 5 open, all from GtR `grants.json`. Contracts Finder coverage after Feb 2025 is thin, so these need an FTS check before anyone acts on them.

## Other countries
Same shape (a public grant register naming the instrument, then a university tender): Germany (DFG Großgeräte, GEPRIS), Ireland (SFI Infrastructure), Netherlands (NWO Groot), Sweden (VR infrastructure), Finland (Academy of Finland FIRI), US (NSF MRI awards on nsf.gov awards API with start dates; NIH S10 on RePORTER), Japan (KAKEN). Not checked here; see the sibling proof folders (dfg-instruments, nordic-research-infra, us-japan-identifiers).

## NHS
**Not checked** (time box). NHS diagnostic and CDC equipment is mostly bought through NHS Supply Chain frameworks (call-offs without an open notice), so expect few visible tenders.

## Limits
- The signal date is the grant start, which is not proven public before the tender. The Wayback first captures are later. Panel outcome documents (dated) are the right signal and were not checked.
- Contracts Finder only. University notices on FTS, on their own portals, or under thresholds are missed. After Feb 2025, coverage drops.
- Title-only GtR search misses grants whose titles don't name the instrument (many BBSRC ALERT and EPSRC strategic equipment grants).
- Matching is by keyword and buyer name; only the 16 rows above were checked by hand.

## How to rerun
```
S=/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/uk-research-equipment
W=/bulk2/runs/prompthack-viran/work/uk-research-equipment
cd /tmp
python3 -I $S/gtr_dl.py $W/gtr                       # GtR grants -> $W/gtr/grants.json (~2 min)
python3 -I $S/cf_dl.py  $W/cf                        # Contracts Finder keyword pulls (~30 min)
python3 -I $S/match.py  $W/cf $W/gtr/grants.json $S  # -> pairs.json, cf_fundmention.json, instrument_grants.json
python3 -I $S/cases.py  $W/cf $S/pairs.json $S/cf_fundmention.json $S/cases.json <comma-separated refs>
python3 -I $S/fts_dl.py $W/fts/all 2025-02-24 2026-11-29   # FTS OCDS, single thread, ~1 req/s, honours Retry-After
```

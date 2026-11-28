# Outside Europe: grant and plan identifiers before a purchase (US, Japan, South-East Asia)

Researcher: us-japan-identifiers. Written 2026-11-28. Everything checked today unless marked "not checked".

## Verdict
PARTIAL. Japan PROVEN and measured (291 dated signal→tender pairs, 2026 national register); US NIH S10 signal is real and dated but 0 tender pairs found in public portals; Indonesia, Vietnam, Philippines not checked (portals blocked from our IPs).

Honest caveat for Japan: the upstream records are the 資料提供招請 (request for materials) and 意見招請 (call for comments on draft spec). They are Japan's mandatory pre-tender steps, which sit in the "RFI" family Viran says they already know. Their value here is the global answer: same rule, one national register (JETRO), measured lead times, short-lead open predictions in medtech.

## Rule
Japan: when a national university, NHO hospital or national research body publishes a 資料提供招請 for a medical or scientific item (JETRO classes 22/31/24), expect the 入札公告 for the same item name from the same buyer in about 4 months (median 131 days, IQR 115–148); when it publishes the 意見招請, expect the tender in about 8 weeks (median 56, IQR 47–70). Contact the procurement office named in the notice (e.g. 病院事務部 経営管理課 調達係) before the comment deadline; the spec is still open then.

US (unproven): an NIH S10 award names the institution and usually the exact instrument model (e.g. "Orbitrap Astral", "Lumicks C-Trap Edge 350"); the purchase must follow within the grant year. Contact the core facility / PI organisation and the university procurement office right after the award notice date.

## Sources
- JETRO 政府公共調達データベース (Japan, all central government, national universities, independent agencies). Full JSON behind the search page: https://www.jetro.go.jp/XiProcurementSearch/xi_proc_central_ja.json (31,714 notices, 2026-01-05 to 2026-11-27). Fields: xid, aid, title, date (公示日), agency, location (prefecture), cats (品目分類), deadline, type (01 入札公告, 04 資料提供招請, 05 意見招請, 06 落札, 07 入札予定の公示 ...). Notice URL: https://www.jetro.go.jp/gov_procurement/national/articles/{xid}/{aid}.html. Date = 公示日 printed on the notice (the same notice is in 官報). Verified by opening e.g. Tokyo Univ CT tender 2026-08-03 (第33号) and Yamaguchi Univ MRI tender 2026-10-01 (第13号).
- Same notices on the buyers' own sites, e.g. Niigata Univ 資料提供招請 CT撮影装置システム３, dated 令和7年10月1日, https://www.niigata-u.ac.jp/wp-content/uploads/2025/10/20251001_siryousyousei.pdf (states 導入予定時期 令和8年度第3四半期以降); Miyazaki Univ hybrid OR: 資料提供招請 2026-02-24 https://www.miyazaki-u.ac.jp/administration/20260224_koukoku01.pdf and 意見招請 2026-04-21 https://www.miyazaki-u.ac.jp/administration/20260421_koukoku01.pdf; Gifu Univ CT 意見招請 2026-08-12 https://www.gifu-u.ac.jp/about/financial_affairs/procurement/4ad31f2e5382dd23abe041f51e468d36.pdf (photon-counting CT, lease).
- NIH RePORTER API (US): POST https://api.reporter.nih.gov/v2/projects/search with activity_codes ["S10"], fiscal_years 2023–2026. 578 awards. Fields: project_num, project_title (names instrument, often model), organization, award_amount, award_notice_date (date public), project_start_date.
- NSF awards API: https://api.nsf.gov/services/v1/awards.json?keyword="MRI: Acquisition" (MRI instrument awards, award date).

## Measured numbers (Japan, JETRO register, items in classes 22/31/24)
Matching: same agency code + same prefecture + same normalised item title (spaces, 一式 etc. removed; one title contained in the other), tender published after the signal.
| Signal | Signals | Followed by tender | Old enough (signal ≤ 2026-08-15) | Followed | Median days | IQR |
|---|---|---|---|---|---|---|
| 資料提供招請 (04) | 107 | 64 | 82 | 64 (78%) | 131.5 | 115–148 |
| 意見招請 (05) | 276 | 227 | 221 | 201 (91%) | 56 | 47–70 |
Misses (tenders without a matched prior signal, tenders published 2026-04-01 or later): medical (class 22) 117 of 583 had a prior signal (20%); scientific instruments only (class 24) 90 of 939 (10%); all 208 of 1,551. So most Japanese tenders above threshold have no such early record in this register (the voluntary medtech measures only cover large items; title matching misses renamed lots; the register starts 2026-01-05 so early-2026 tenders' signals are outside it). Treat the rate as a floor.

US: 578 S10 awards FY2023–26 (125 with award notice since 2026-06-01). Tender side: about 40 targeted searches across state portals (SC SCBO, CO BidNet, OR, WA WEBS, UT, IL CPO-HE, MD eMMA, university bid pages) found 0 public notice for any S10 instrument. Several portals block our IPs (Utah CloudFront 403, SCBO refused). Not a negative proof; not a result.

## Cases (Japan, all from JETRO; link type: same buyer + same item name)
| Signal date | Signal URL | Tender date | Tender URL | Days | Item / buyer |
|---|---|---|---|---|---|
| 2026-01-05 (04) | https://www.jetro.go.jp/gov_procurement/national/articles/377168/2026010500940001.html | 2026-05-18 | https://www.jetro.go.jp/gov_procurement/national/articles/392030/2026051800230001.html | 133 | neurosurgery navigation system, national univ (Fukui pref) |
| 2026-02-16 (04) | https://www.jetro.go.jp/gov_procurement/national/articles/382241/2026021600430001.html | 2026-06-26 | https://www.jetro.go.jp/gov_procurement/national/articles/396836/2026062600460001.html | 130 | angiography system, national univ (Fukui) |
| 2026-03-05 (05) | https://www.jetro.go.jp/gov_procurement/national/articles/384011/2026030500250000.html | 2026-07-01 | https://www.jetro.go.jp/gov_procurement/national/articles/397007/2026070100360000.html | 118 | high-precision imaging diagnosis system, national univ (Hokkaido) |
| 2026-04-03 (05) | https://www.jetro.go.jp/gov_procurement/national/articles/387048/2026040300200001.html | 2026-05-28 | https://www.jetro.go.jp/gov_procurement/national/articles/393291/2026052800210001.html | 55 | radiotherapy system, NHO hospital (Ibaraki) |
| 2026-02-24 (04) / 2026-04-21 (05) | https://www.jetro.go.jp/gov_procurement/national/articles/388241/2026042100530001.html | 2026-06-11 | https://www.jetro.go.jp/gov_procurement/national/articles/394820/2026061100540001.html | 107 / 51 | hybrid OR system, Miyazaki Univ (pref 45) |
| 2026-05-07 (05) | https://www.jetro.go.jp/gov_procurement/national/articles/390899/2026050700270001.html | 2026-06-26 | https://www.jetro.go.jp/gov_procurement/national/articles/396834/2026062600440001.html | 50 | patient monitoring system, national univ (Niigata pref) |
| 2026-06-08 (05) | https://www.jetro.go.jp/gov_procurement/national/articles/394608/2026060800620001.html | 2026-08-21 | https://www.jetro.go.jp/gov_procurement/national/articles/400817/2026082100430001.html | 74 | brachytherapy system, national univ (Nagasaki pref) |
| 2026-07-01 (04) | https://www.jetro.go.jp/gov_procurement/national/articles/397073/2026070100800001.html | 2026-10-13 | https://www.jetro.go.jp/gov_procurement/national/articles/405039/2026101300410001.html | 104 | advanced surgical support system, national univ (Fukuoka) |
| 2026-07-13 (05) | https://www.jetro.go.jp/gov_procurement/national/articles/397987/2026071300850001.html | 2026-09-16 | https://www.jetro.go.jp/gov_procurement/national/articles/402918/2026091600370001.html | 65 | urology fluoroscopy x2, national univ (Hyogo) |
| 2026-07-27 (05) | https://www.jetro.go.jp/gov_procurement/national/articles/399111/2026072700660001.html | 2026-09-24 | https://www.jetro.go.jp/gov_procurement/national/articles/403156/2026092400410001.html | 59 | CT system, national univ (Tokushima pref) |
| 2025-10-01 (04, buyer site) | https://www.niigata-u.ac.jp/wp-content/uploads/2025/10/20251001_siryousyousei.pdf | 2026-03-23 (inferred match) | https://www.jetro.go.jp/en/database/procurement/national/articles/385344/2026032300250001.html | 173 | Niigata Univ hospital CT; tender title "X-ray CT scanner system" – inferred |
Full list: hackathon/signals/proof/us-japan-identifiers/out/jp_pairs.csv (291 pairs, 181 medical). Titles/dates per row come from the register. Opened by hand today: Tokyo Univ CT tender, Yamaguchi Univ MRI tender, Niigata CT (EN page and buyer PDF), Miyazaki hybrid OR (two buyer PDFs), Gifu CT (buyer PDF). The other rows were not opened one by one.

## Open predictions (Japan, signal public, no tender yet as of 2026-11-27)
92 open rows in out/jp_open.csv. Medtech, short lead (expected tender window = signal + IQR):
- 2026-11-26 資料提供招請 MRI system, national univ (Shizuoka) https://www.jetro.go.jp/gov_procurement/national/articles/409260/2026112600500001.html → tender expected ~2027-03-21 to 2027-04-23.
- 2026-11-26 資料提供招請 high-precision radiotherapy, national univ (Hokkaido) https://www.jetro.go.jp/gov_procurement/national/articles/409259/2026112600490000.html → ~Mar–Apr 2027.
- 2026-11-24 資料提供招請 cardiovascular angiography + mobile C-arm, national univ (Shimane) https://www.jetro.go.jp/gov_procurement/national/articles/408808/2026112400710001.html → ~Mar 2027.
- 2026-11-24 資料提供招請 next-gen ultra-high-resolution mass spectrometer, national univ (Okayama) https://www.jetro.go.jp/gov_procurement/national/articles/408809/2026112400720001.html → ~Mar–Apr 2027 (scientific instrument).
- 2026-11-24 意見招請 heart-lung machine, NHO (Mie) https://www.jetro.go.jp/gov_procurement/national/articles/408821/2026112400840001.html → ~2027-01-10 to 2027-02-02.
- 2026-11-11 意見招請 endoscopic surgery robot, NHO (Hyogo) https://www.jetro.go.jp/gov_procurement/national/articles/407659/2026111100620001.html → ~late Dec 2026 to mid Jan 2027.
- 2026-11-06 意見招請 whole-body X-ray CT system 1, national univ (Niigata pref) https://www.jetro.go.jp/gov_procurement/national/articles/407418/2026110600500001.html → ~2026-12-23 to 2027-01-15.
- 2026-11-02 資料提供招請 mammography, national univ (Aichi) https://www.jetro.go.jp/gov_procurement/national/articles/406627/2026110200860001.html → ~Feb–Mar 2027.
- 2026-10-20 意見招請 X-ray CT (room 5), National Cancer Center https://www.jetro.go.jp/gov_procurement/national/articles/405678/2026102000320001.html → ~2026-12-06 to 2026-12-29 (days away).
- 2026-10-20 意見招請 knee replacement robot, national univ (Kagoshima) https://www.jetro.go.jp/gov_procurement/national/articles/405679/2026102000330001.html → ~Dec 2026.
- 2026-10-21 意見招請 integrated imaging management system, national univ (Tokushima) https://www.jetro.go.jp/gov_procurement/national/articles/405778/2026102100860001.html → ~Dec 2026.
- 2026-09-24 意見招請 ultrasound diagnosis system, national univ (Shizuoka) https://www.jetro.go.jp/gov_procurement/national/articles/403186/2026092400680001.html → overdue vs IQR (due by ~2026-12-03).
(Prefecture names from JETRO location codes, checked against the JSON master list.)

US watchlist (unproven conversion): 125 NIH S10 awards with award notice since 2026-06-01, list in /bulk2/runs/prompthack-viran/work/us-japan-identifiers/nih/s10_all.json. Examples (award notice date, org, instrument):
- 2026-09-17 UCLA, Coherent Raman Scattering microscope, $1.80m (1S10OD040079-01)
- 2026-09-14 Case Western, 7.0T preclinical MRI upgrade, $1.90m (1S10OD040144-01)
- 2026-09-10 Univ of Arizona, Glacios 2 cryo-EM, $2.0m (1S10OD040083-01)
- 2026-09-10 CU Denver, Lumicks C-Trap, $0.995m (1S10OD040134-01)
- 2026-09-07 Univ of Florida, 129Xe hyperpolarizer for lung MRI, $0.75m (1S10OD040232-01)
- 2026-08-25 Wayne State, 600 MHz NMR, $1.46m (1S10OD038206-01A1)
RePORTER page: https://reporter.nih.gov/ (search the project number).

## Other countries
- Japan: works now, one national JSON register (JETRO), plus each university's 入札公告 page. Also type 07 入札公告の予定の公示 exists (717 rows), not analysed.
- US: S10 (NIH) and NSF MRI give dated, instrument-named awards nationally; the buying side is scattered over ~50 state portals and university pages, mostly sole source, often not indexed. A working pipeline would need per-state scrapers (SC SCBO, CO BidNet, OR OregonBuys, WA WEBS, MD eMMA, TX ESBD; TX ESBD and MD eMMA answered HTTP 200 from our box).
- Indonesia: SiRUP plan packages carry a kode RUP that the LPSE tender quotes (exact shared identifier, by design). Not checked: sirup.lkpp.go.id timed out, spse.inaproc.id and data.inaproc.id returned 403 from our box. Needs an Indonesian/home IP.
- Vietnam: contractor-selection plan code (KHLCNT, e.g. "PL2600206313-00") is referenced by the tender notice (exact shared identifier). Not checked: muasamcong.mof.gov.vn answers 200 but its search API needs reverse-engineering; aggregator dauthau.asia/.net 403.
- Philippines: APP → PhilGEPS, no shared identifier known. Not checked.

## Limits
- Japan signals are RFI/spec-consultation steps (Viran: RFIs known). Novelty is the measured, country-wide mapping and the lead-time rule, not the source type.
- Title matching only; renamed or bundled lots ("A ... B ...") are partly caught by containment, some missed; a few false matches possible with generic titles. Register covers 2026-01-05 → 2026-11-27 only, so early-2026 tenders look signal-less.
- US: zero verified pairs. No claim that S10 awards lead to public tenders.
- Many buyer PDFs (Tokyo, NCC, Kumamoto) 404/302 from our IP; JETRO copies used instead.

## How to rerun
```
mkdir -p /bulk2/runs/prompthack-viran/work/us-japan-identifiers/jp/jetro
curl -s https://www.jetro.go.jp/XiProcurementSearch/xi_proc_central_ja.json -o /bulk2/runs/prompthack-viran/work/us-japan-identifiers/jp/jetro/central.json
/bulk2/runs/prompthack-viran/venv/bin/python -I /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/us-japan-identifiers/jetro_match.py /bulk2/runs/prompthack-viran/work/us-japan-identifiers/jp/jetro/central.json /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/us-japan-identifiers/out
# US S10 list
curl -s -X POST https://api.reporter.nih.gov/v2/projects/search -H 'Content-Type: application/json' -d '{"criteria":{"activity_codes":["S10"],"fiscal_years":[2023,2024,2025,2026]},"offset":0,"limit":500}'
```

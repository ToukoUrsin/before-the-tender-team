# PARTIAL: Vietnam: planned competitive package with planned quarter -> invitation to bid around that quarter

**Idea.** The plan lists every package of a project with its method and planned quarter; each package planned for open bidding comes out as an invitation to bid carrying the same plan number and package name.
**Rule.** If a published contractor-selection plan lists a package planned for a competitive method with a planned start quarter or month, expect the invitation to bid with the same plan number and package name within 60 days of the middle of that period.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Vietnam National E-Procurement System, contractor-selection plans (KHLCNT)

**Verdict: PARTIAL.** fails: lead time (median 9.0 days (need 30))

| | |
|---|---|
| Signals | 960 in the file, 931 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 77%: 721 of 931 (95% interval 75% to 80%) |
| Baseline 1: same organisations, random days away from the signal's own window | 64% (organisation level; after the signal: 96%; n=931) |
| Baseline 2: matched organisations without the signal | 76% (277 control organisations) |
| Same organisations, same length of time just before the signal | 81% |
| Lift over random days | 1.48 (95% interval 1.41 to 1.56) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.26 (95% interval 1.21 to 1.31) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 77 of 860 codes ever seen in a notice |
| Lead time (signal to tender) | median 9.0 days; middle half 3.0 to 16.0; 10% at least 30 days ahead (n=721) |
| Real tenders in scope | 32781; caught 740 (2.3%); missed 32041 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how far from the middle of the planned period we accept
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-45, 45] | 931 | 75% (696) | 2.2% (709 of 32781) | 1.54 |
| balanced | 60 | 931 | 77% (721) | 2.3% (740 of 32781) | 1.48 |
| wide | 120 | 919 | 81% (746) | 2.4% (793 of 32781) | 1.34 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 931 scoreable signals (need 30)
- PASS **hit rate**: 77%, 95% interval 75% to 80% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 77 of 857 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.48 (95% interval 1.41 to 1.56) over a baseline of 64%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 9.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 9.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-24: before 77% (501 of 652), after 79% (220 of 279)

## Leakage
- Signals with any linked tender: 857. Tender on or before the signal (and none after): 77. Same procedure as the signal: 0. Share not ahead: 9.0%.
- Hits inside 7 days: 267 (37%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 860; already in a notice on or before the signal date: 77; only ever in awards, direct awards or prior notices (no call): 3.

## Out of time
- cut 2026-03-24: before 77% (501 of 652), after 79% (220 of 279). Holds.

## Organisations
- 502 organisations in the signals, 502 found as buyers in the corpus (501 exact name, 0 by name inside name, 1 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-03-10: CHI NHÁNH TỔNG CÔNG TY ĐIỆN LỰC THÀNH PHỐ HỒ CHÍ MINH TNHH - CÔNG TY ĐIỆN LỰC THỦ ĐỨC, Gói thầu 16 - Cáp nhôm bọc trung hạ thế [DTRR, HH] (PL2600052427#6BBF0ABC). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=218d4180-4109-47e6-8916-7ccd4293d859)  
  **Predicted** If a published contractor-selection plan lists a package planned for a competitive method with a planned start quarter or month, expect the invitation to bid with the same plan number and package name within 60 days of the middle of that period. Window closes 2026-07-15.  
  **Happened** 2026-03-19, 9 days later: CHI NHÁNH TỔNG CÔNG TY ĐIỆN LỰC THÀNH PHỐ HỒ CHÍ MINH TNHH - CÔNG TY ĐIỆN LỰC THỦ ĐỨC, gói thầu 16 - cáp nhôm bọc trung hạ thế. [vn:IB2600095723](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=40e0b884-98a2-4428-b603-a9a7edbe9a8e&notifyId=40e0b884-98a2-4428-b603-a9a7edbe9a8e&inputResultId=1f123f0e-8983-4665-be85-262510668ced&bidId=35d45bca-e09d-458d-a62e-9d65e9907495&techReqId=undefined&isInternet=1)
- **Saw** 2026-03-10: TRUNG TÂM CÔNG NGHỆ CAO MOBIFONE - CHI NHÁNH TỔNG CÔNG TY VIỄN THÔNG MOBIFONE, Thuê dịch vụ sửa chữa thiết bị RAN 3G Nokia năm 2026 [DTRR, PTV] (PL2600051850#CEADF1C1). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=19736c26-6bba-4af0-9515-c841ddcddbcc)  
  **Predicted** If a published contractor-selection plan lists a package planned for a competitive method with a planned start quarter or month, expect the invitation to bid with the same plan number and package name within 60 days of the middle of that period. Window closes 2026-04-15.  
  **Happened** 2026-03-26, 16 days later: TRUNG TÂM CÔNG NGHỆ CAO MOBIFONE - CHI NHÁNH TỔNG CÔNG TY VIỄN THÔNG MOBIFONE, thuê dịch vụ sửa chữa thiết bị ran 3g nokia năm 2026. [vn:IB2600116847](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=c0e3f9e5-9d18-4447-864c-c8c7652e8422&notifyId=c0e3f9e5-9d18-4447-864c-c8c7652e8422&inputResultId=7ccfbd25-ef37-4b19-a70c-d6e38865f97b&bidId=0de92794-3288-49ec-a05f-5c3cfa26b762&techReqId=undefined&isInternet=1)
- **Saw** 2026-04-07: CÔNG TY TNHH MỘT THÀNH VIÊN CAO SU DẦU TIẾNG, Trang bị mới 08 xe Ô tô tải 4,2 tấn cho 08 đội sản xuất- Công ty TNHH MTV Cao su Dầu Tiếng - Kế hoạch năm 2026. [CHCT, HH] (PL2600082463#82BB13D8). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=6d7ebdbd-3fef-43d4-98d2-869ade5e4d5c)  
  **Predicted** If a published contractor-selection plan lists a package planned for a competitive method with a planned start quarter or month, expect the invitation to bid with the same plan number and package name within 60 days of the middle of that period. Window closes 2026-07-15.  
  **Happened** 2026-05-07, 30 days later: CÔNG TY TNHH MỘT THÀNH VIÊN CAO SU DẦU TIẾNG, trang bị mới 08 xe ô tô tải 4,2 tấn cho 08 đội sản xuất- công ty tnhh mtv cao su dầu tiếng - kế hoạch năm 2026.. [vn:IB2600150531](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=c16410ec-f269-4340-beaf-0ceebb19428a&notifyId=c16410ec-f269-4340-beaf-0ceebb19428a&inputResultId=df032f50-f836-4fce-9d82-cbe9a9cda531&bidId=7bea787b-1e1e-4c05-b6f4-b89a048db0ca&techReqId=undefined&isInternet=1)
- **Saw** 2026-05-12: Ban quản lý dự án đầu tư - hạ tầng xã Quảng Oai, Gói thầu số 03: Toàn bộ hệ thống PCCC [DTRR, XL] (PL2600120999#BB30D133). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=ebab7cc9-373a-441d-b7b8-4c4008fcc804)  
  **Predicted** If a published contractor-selection plan lists a package planned for a competitive method with a planned start quarter or month, expect the invitation to bid with the same plan number and package name within 60 days of the middle of that period. Window closes 2026-07-15.  
  **Happened** 2026-05-15, 3 days later: Ban quản lý dự án đầu tư - hạ tầng xã Quảng Oai, gói thầu số 03: toàn bộ hệ thống pccc. [vn:IB2600211902](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=f654abdb-6fde-470b-924d-b3535c7de826&notifyId=f654abdb-6fde-470b-924d-b3535c7de826&inputResultId=c67bbf86-9ce5-41c6-b0b7-794a6ba5d427&bidId=b1641969-c3e2-448e-a267-fe21a13b1f05&techReqId=undefined&isInternet=1)
- **Saw** 2026-05-12: Uỷ ban nhân dân xã Đồng Lộc, Gói thầu số 01.XL: Thi công xây dựng công trình [DTRR, XL] (PL2600121893#B6585576). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=6c47aeb6-c2de-4b4c-9caa-bec739bb9519)  
  **Predicted** If a published contractor-selection plan lists a package planned for a competitive method with a planned start quarter or month, expect the invitation to bid with the same plan number and package name within 60 days of the middle of that period. Window closes 2026-07-15.  
  **Happened** 2026-05-13, 1 days later: Uỷ ban nhân dân xã Đồng Lộc, gói thầu số 01.xl: thi công xây dựng công trình. [vn:IB2600204081](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=502b4b4c-8bbb-43b3-bd4f-f899cf620b13&notifyId=502b4b4c-8bbb-43b3-bd4f-f899cf620b13&inputResultId=cb4130e6-2752-4b39-b142-5c01d4db74f1&bidId=60189cfb-80ff-4d3a-a3bc-09a03ca24bd4&techReqId=undefined&isInternet=1)

Signals with no tender (false alarms): 2026-03-10 LỮ ĐOÀN 249 - BINH CHỦNG CÔNG BINH (PL2600052681#DBF538E1); 2026-02-09 Bệnh viện Bưu Điện (PL2600033852#E413DCC0); 2026-01-20 Sở Nông nghiệp và Môi trường Nghệ An (PL2600012622#9B234BD2).
Tenders with no signal (misses): [vn:IB2600598533](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=fb9b5835-bb4c-4a69-8789-9f5c58506a2e&notifyId=fb9b5835-bb4c-4a69-8789-9f5c58506a2e&inputResultId=undefined&bidId=9658aa28-6f77-4535-892b-8390afd80029&techReqId=undefined&isInternet=1) 2026-11-28; [vn:IB2600608188](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=0bc1abeb-0f3e-4980-8c7d-66056da8b8df&notifyId=0bc1abeb-0f3e-4980-8c7d-66056da8b8df&inputResultId=undefined&bidId=ff0926dc-39ae-440b-9e5f-f4c101c4b030&techReqId=undefined&isInternet=1) 2026-11-28; [vn:IB2600611391](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=17ad7d1c-ac18-4399-9fe2-0757345644e2&notifyId=17ad7d1c-ac18-4399-9fe2-0757345644e2&inputResultId=undefined&bidId=f5fc6670-d58e-4db7-aa6e-95ad5af6b0d8&techReqId=undefined&isInternet=1) 2026-11-28.

## Earlier claim
- {"where": "lab/cards/vn-contractor-selection-plans-medical-equipment.md", "n_signals": 89, "hit_rate": 0.78, "median_lead_days": 5, "baseline": null, "verdict": "PARTIAL", "text": "78% of 89 medical-equipment plans followed, median lead 5 days, no baseline"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-21 to 2026-11-28; plus lab/corpus_extra/w4pw-vn-notices.jsonl (191935 tenders). Thresholds: lab/bench.py, top of file.

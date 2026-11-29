# PARTIAL: Vietnam: package planned for competitive bidding in a contractor-selection plan -> invitation to bid

**Idea.** The plan lists every package of a project with its method and planned quarter; each package planned for open bidding comes out as an invitation to bid carrying the same plan number and package name.
**Rule.** If a published contractor-selection plan lists a package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Vietnam National E-Procurement System, contractor-selection plans (KHLCNT)

**Verdict: PARTIAL.** fails: lead time (median 9.0 days (need 30))

| | |
|---|---|
| Signals | 960 in the file, 960 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 78%: 751 of 960 (95% interval 76% to 81%) |
| Baseline 1: same organisations, random days away from the signal's own window | 70% (organisation level; after the signal: 98%; n=960) |
| Baseline 2: matched organisations without the signal | 85% (277 control organisations) |
| Same organisations, same length of time just before the signal | 77% |
| Lift over random days | 1.41 (95% interval 1.35 to 1.47) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.15 (95% interval 1.12 to 1.19) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 77 of 860 codes ever seen in a notice |
| Lead time (signal to tender) | median 9.0 days; middle half 3.0 to 17.0; 12% at least 30 days ahead (n=751) |
| Real tenders in scope | 32781; caught 786 (2.4%); missed 31995 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the invitation to bid
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 960 | 69% (665) | 2.1% (675 of 32781) | 1.75 |
| balanced | 90 | 960 | 78% (751) | 2.4% (786 of 32781) | 1.41 |
| wide | 180 | 960 | 80% (765) | 2.5% (805 of 32781) | 1.25 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 960 scoreable signals (need 30)
- PASS **hit rate**: 78%, 95% interval 76% to 81% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 77 of 857 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.41 (95% interval 1.35 to 1.47) over a baseline of 70%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 9.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 9.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-30: before 78% (525 of 672), after 78% (226 of 288)

## Leakage
- Signals with any linked tender: 857. Tender on or before the signal (and none after): 77. Same procedure as the signal: 0. Share not ahead: 9.0%.
- Hits inside 7 days: 275 (37%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 860; already in a notice on or before the signal date: 77; only ever in awards, direct awards or prior notices (no call): 3.

## Out of time
- cut 2026-03-30: before 78% (525 of 672), after 78% (226 of 288). Holds.

## Organisations
- 502 organisations in the signals, 502 found as buyers in the corpus (501 exact name, 0 by name inside name, 1 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-30: Cục Thông tin, Thống kê, Thuê đường truyền kết nối Internet (200 Mbps quốc tế và 1.000 Mbps trong nước) [DTRR, HH] (PL2600024549#D6F47432). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=8adeff5f-ef68-4acb-9d00-653e4b0a2410)  
  **Predicted** If a published contractor-selection plan lists a package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-04-30.  
  **Happened** 2026-03-06, 35 days later: Cục Thông tin, Thống kê, thuê đường truyền kết nối internet (200 mbps quốc tế và 1.000 mbps trong nước). [vn:IB2600072424](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=34bd17d8-7174-45b4-be33-72e343cc3c8b&notifyId=34bd17d8-7174-45b4-be33-72e343cc3c8b&inputResultId=undefined&bidId=97a3fcdc-43cd-4f35-9ee7-10018419d95d&techReqId=undefined&isInternet=1)
- **Saw** 2026-03-09: PHÒNG KINH TẾ XÃ TÂN HÒA, Gói thầu: Thực hiện dịch vụ công ích đô thị 03 năm (từ năm 2026 - 2028) trên địa bàn xã Tân Hòa [DTRR, PTV] (PL2600051057#8CA88CCF). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=67f58c9a-2deb-4790-b2d1-7d76fb2fa604)  
  **Predicted** If a published contractor-selection plan lists a package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-06-07.  
  **Happened** 2026-03-18, 9 days later: PHÒNG KINH TẾ XÃ TÂN HÒA, gói thầu: thực hiện dịch vụ công ích đô thị 03 năm (từ năm 2026 - 2028) trên địa bàn xã tân hòa. [vn:IB2600100530](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=2f6b02a8-38cc-40f7-946d-c42f23d911d6&notifyId=2f6b02a8-38cc-40f7-946d-c42f23d911d6&inputResultId=0484fce3-0487-4e9f-85ee-77f95443c027&bidId=9decec66-b3be-4a5c-b887-1fb179704279&techReqId=undefined&isInternet=1)
- **Saw** 2026-03-10: BỆNH VIỆN MẮT NAM ĐỊNH, Gói thầu số 6: Thủy tinh thể kéo dài tiêu cự, bổ sung tầm nhìn gần [DTRR, HH] (PL2600051462#5E3F13F4). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=abce3dcb-b51e-4b43-847b-9109b82e3506)  
  **Predicted** If a published contractor-selection plan lists a package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-06-08.  
  **Happened** 2026-03-27, 17 days later: BỆNH VIỆN MẮT NAM ĐỊNH, gói thầu số 6: thủy tinh thể kéo dài tiêu cự, bổ sung tầm nhìn gần. [vn:IB2600116061](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=d34467f7-c303-4eb3-9770-5102f0941e9c&notifyId=d34467f7-c303-4eb3-9770-5102f0941e9c&inputResultId=ff6cd6d6-8a34-49fa-b8f4-3a941f22e261&bidId=24d8613c-5c91-4c35-8728-4d130064100e&techReqId=undefined&isInternet=1)
- **Saw** 2026-05-12: Ban Quản lý dự án và Phát triển quỹ đất xã Anh Dũng, Gói thầu số 06: Thi công xây dựng + dự phòng [CHCT, XL] (PL2600121577#1081886A). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=fab95edb-6259-445a-ac9e-cc6e46312108)  
  **Predicted** If a published contractor-selection plan lists a package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-08-10.  
  **Happened** 2026-05-15, 3 days later: Ban Quản lý dự án và Phát triển quỹ đất xã Anh Dũng, gói thầu số 06: thi công xây dựng + dự phòng. [vn:IB2600214288](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=ea57e3c3-0d5c-4b34-a4fd-cd408f4611cd&notifyId=ea57e3c3-0d5c-4b34-a4fd-cd408f4611cd&inputResultId=5171b2cd-c19d-4a72-adbc-4ff7154fe821&bidId=e62803a7-cc3f-40a0-8ac9-bd44454a52ea&techReqId=undefined&isInternet=1)
- **Saw** 2026-05-12: Uỷ ban nhân dân xã Đồng Lộc, Gói thầu số 01.XL: Thi công xây dựng công trình [DTRR, XL] (PL2600121893#B6585576). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=6c47aeb6-c2de-4b4c-9caa-bec739bb9519)  
  **Predicted** If a published contractor-selection plan lists a package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-08-10.  
  **Happened** 2026-05-13, 1 days later: Uỷ ban nhân dân xã Đồng Lộc, gói thầu số 01.xl: thi công xây dựng công trình. [vn:IB2600204081](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=502b4b4c-8bbb-43b3-bd4f-f899cf620b13&notifyId=502b4b4c-8bbb-43b3-bd4f-f899cf620b13&inputResultId=cb4130e6-2752-4b39-b142-5c01d4db74f1&bidId=60189cfb-80ff-4d3a-a3bc-09a03ca24bd4&techReqId=undefined&isInternet=1)

Signals with no tender (false alarms): 2026-03-10 LỮ ĐOÀN 249 - BINH CHỦNG CÔNG BINH (PL2600052681#DBF538E1); 2026-02-09 Bệnh viện Bưu Điện (PL2600033852#E413DCC0); 2026-01-20 Sở Nông nghiệp và Môi trường Nghệ An (PL2600012622#9B234BD2).
Tenders with no signal (misses): [vn:IB2600598533](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=fb9b5835-bb4c-4a69-8789-9f5c58506a2e&notifyId=fb9b5835-bb4c-4a69-8789-9f5c58506a2e&inputResultId=undefined&bidId=9658aa28-6f77-4535-892b-8390afd80029&techReqId=undefined&isInternet=1) 2026-11-28; [vn:IB2600608188](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=0bc1abeb-0f3e-4980-8c7d-66056da8b8df&notifyId=0bc1abeb-0f3e-4980-8c7d-66056da8b8df&inputResultId=undefined&bidId=ff0926dc-39ae-440b-9e5f-f4c101c4b030&techReqId=undefined&isInternet=1) 2026-11-28; [vn:IB2600611391](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=17ad7d1c-ac18-4399-9fe2-0757345644e2&notifyId=17ad7d1c-ac18-4399-9fe2-0757345644e2&inputResultId=undefined&bidId=f5fc6670-d58e-4db7-aa6e-95ad5af6b0d8&techReqId=undefined&isInternet=1) 2026-11-28.

## Earlier claim
- {"where": "lab/cards/vn-contractor-selection-plans-medical-equipment.md", "n_signals": 89, "hit_rate": 0.78, "median_lead_days": 5, "baseline": null, "verdict": "PARTIAL", "text": "78% of 89 medical-equipment plans followed, median lead 5 days, no baseline"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-21 to 2026-11-28; plus lab/corpus_extra/w4pw-vn-notices.jsonl (191935 tenders). Thresholds: lab/bench.py, top of file.

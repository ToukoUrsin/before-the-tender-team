# PARTIAL: Vietnam: first notice of a plan -> the remaining competitive packages of the same plan

**Idea.** The plan lists every package of a project with its method and planned quarter; each package planned for open bidding comes out as an invitation to bid carrying the same plan number and package name.
**Rule.** When the first notice of a contractor-selection plan appears, expect the invitation to bid for each remaining package planned for a competitive method (same plan number and package name) within 90 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Vietnam National E-Procurement System, contractor-selection plans (KHLCNT)

**Verdict: PARTIAL.** fails: lead time (median 7.0 days (need 30))

| | |
|---|---|
| Signals | 296 in the file, 285 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 85%: 241 of 285 (95% interval 80% to 88%) |
| Baseline 1: same organisations, random days away from the signal's own window | 61% (organisation level; after the signal: 99%; n=285) |
| Baseline 2: matched organisations without the signal | 83% (311 control organisations) |
| Same organisations, same length of time just before the signal | 72% |
| Lift over random days | 1.60 (95% interval 1.46 to 1.76) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.18 (95% interval 1.12 to 1.25) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 254 codes ever seen in a notice |
| Lead time (signal to tender) | median 7.0 days; middle half 3.0 to 15.0; 11% at least 30 days ahead (n=241) |
| Real tenders in scope | 15409; caught 253 (1.6%); missed 15156 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the invitation to bid
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 290 | 74% (215) | 1.4% (219 of 15409) | 2.06 |
| balanced | 90 | 285 | 85% (241) | 1.6% (253 of 15409) | 1.60 |
| wide | 180 | 275 | 88% (242) | 1.7% (265 of 15409) | 1.38 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 285 scoreable signals (need 30)
- PASS **hit rate**: 85%, 95% interval 80% to 88% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 254 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.60 (95% interval 1.46 to 1.76) over a baseline of 61%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 7.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-16: before 88% (175 of 200), after 78% (66 of 85)

## Leakage
- Signals with any linked tender: 254. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 105 (44%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 254; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-04-16: before 88% (175 of 200), after 78% (66 of 85). Holds.

## Organisations
- 185 organisations in the signals, 185 found as buyers in the corpus (185 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-09-22: Ban Quản lý dự án giao thông tỉnh Vĩnh Long, Gói thầu số 12: Giám sát thi công xây dựng công trình [DTRR, TV] (PL2500223560#C4FC847C). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=c5b51902-e7eb-49de-8259-af3e49545a83)  
  **Predicted** When the first notice of a contractor-selection plan appears, expect the invitation to bid for each remaining package planned for a competitive method (same plan number and package name) within 90 days. Window closes 2025-12-21.  
  **Happened** 2025-10-07, 15 days later: Ban Quản lý dự án giao thông tỉnh Vĩnh Long, gói thầu số 12: giám sát thi công xây dựng công trình. [vn:IB2500435156](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=3d098e8f-e086-4fb5-a56b-0b84f4f9c323&notifyId=3d098e8f-e086-4fb5-a56b-0b84f4f9c323&inputResultId=6ed5a8af-3700-4cdc-8a1d-671c2814e05a&bidId=250e6e37-b0fa-4ec6-bb2b-0d9b6beaac64&techReqId=b5485d4e-d75b-47bf-b3ef-10a70034ba8a&isInternet=1)
- **Saw** 2026-04-15: Trung tâm dịch vụ sự nghiệp công xã Hoàng Cương, Gói thầu số 05: Thi công xây dựng [CHCT, XL] (PL2600091040#94656A7F). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=e714d07f-e5a3-4796-b7e5-a6aeba4c5ba3)  
  **Predicted** When the first notice of a contractor-selection plan appears, expect the invitation to bid for each remaining package planned for a competitive method (same plan number and package name) within 90 days. Window closes 2026-07-14.  
  **Happened** 2026-04-22, 7 days later: Trung tâm dịch vụ sự nghiệp công xã Hoàng Cương, gói thầu số 05: thi công xây dựng. [vn:IB2600154102](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=64d27af0-0f90-47f4-98c5-14dff8f82054&notifyId=64d27af0-0f90-47f4-98c5-14dff8f82054&inputResultId=9c986cf0-4cf5-4ca0-b6bc-215a76f52d25&bidId=7f376cd0-b8d0-4d39-b999-59643861f9b4&techReqId=undefined&isInternet=1)
- **Saw** 2026-05-19: Trung tâm Cung ứng dịch vụ sự nghiệp công xã Phú Ninh, Xây lắp [DTRR, XL] (PL2600122606#DD3BA2DA). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=ca290359-9100-45b6-bfbe-06745d1bb2e5)  
  **Predicted** When the first notice of a contractor-selection plan appears, expect the invitation to bid for each remaining package planned for a competitive method (same plan number and package name) within 90 days. Window closes 2026-08-17.  
  **Happened** 2026-05-22, 3 days later: Trung tâm Cung ứng dịch vụ sự nghiệp công xã Phú Ninh, xây lắp. [vn:IB2600220467](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=3176f135-4b92-4382-bea9-be4c766d1631&notifyId=3176f135-4b92-4382-bea9-be4c766d1631&inputResultId=3c2b2259-4016-438f-bf87-e3fcd8d9bc2c&bidId=eed1981a-fd31-44ee-b8cb-537468ae97f0&techReqId=undefined&isInternet=1)
- **Saw** 2026-05-27: Ban Quản lý dự án Đầu tư xây dựng xã Quỳnh Phụ, Gói thầu số 17: Tư vấn giám sát thi công xây dựng công trình [DTRR, TV] (PL2600121382#60AC7071). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=1b7d61af-ffd1-4614-8df1-057c6f9d3957)  
  **Predicted** When the first notice of a contractor-selection plan appears, expect the invitation to bid for each remaining package planned for a competitive method (same plan number and package name) within 90 days. Window closes 2026-08-25.  
  **Happened** 2026-05-28, 1 days later: Ban Quản lý dự án Đầu tư xây dựng xã Quỳnh Phụ, gói thầu số 17: tư vấn giám sát thi công xây dựng công trình. [vn:IB2600244099](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=4fa9f324-7c50-45b2-b6fb-5002f005d2e1&notifyId=4fa9f324-7c50-45b2-b6fb-5002f005d2e1&inputResultId=b1b6ddec-2a60-441e-8e4f-a3f37176d319&bidId=34ed6e59-b118-4a91-98dd-e516873bd7b3&techReqId=ee3daa6e-9023-4f3f-b985-08016f621305&isInternet=1)
- **Saw** 2026-06-11: Ban Quản lý dự án đầu tư xây dựng xã Long Điền, Gói thầu số 04 (Xây lắp) [DTRR, XL] (PL2600122789#0B656FA5). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=3ea5b23d-9f2f-4a23-b025-afbd15fd6bbc)  
  **Predicted** When the first notice of a contractor-selection plan appears, expect the invitation to bid for each remaining package planned for a competitive method (same plan number and package name) within 90 days. Window closes 2026-09-09.  
  **Happened** 2026-07-16, 35 days later: Ban Quản lý dự án đầu tư xây dựng xã Long Điền, gói thầu số 04 (xây lắp). [vn:IB2600350419](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=18268ab0-c7d9-4fd5-b88c-d3b2d55b6e49&notifyId=18268ab0-c7d9-4fd5-b88c-d3b2d55b6e49&inputResultId=af2e2f23-4119-48d7-aec3-3c4b2cbb84d2&bidId=6036f625-4e86-4ffe-a1d5-7be1796bf092&techReqId=undefined&isInternet=1)

Signals with no tender (false alarms): 2025-12-18 TỔNG CÔNG TY ĐIỆN LỰC MIỀN NAM TNHH (PL2500223092#F6EF6894); 2025-10-06 Ban Quản lý dự án đầu tư xây dựng công trình giao thông tỉnh Bình Dương (PL2500223571#F0B2E335); 2026-01-21 Trung tâm Giáo dục nghề nghiệp Giao thông vận tải Hải Phòng (PL2600012803#B5FDE67B).
Tenders with no signal (misses): [vn:IB2600608188](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=0bc1abeb-0f3e-4980-8c7d-66056da8b8df&notifyId=0bc1abeb-0f3e-4980-8c7d-66056da8b8df&inputResultId=undefined&bidId=ff0926dc-39ae-440b-9e5f-f4c101c4b030&techReqId=undefined&isInternet=1) 2026-11-28; [vn:IB2600611391](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=17ad7d1c-ac18-4399-9fe2-0757345644e2&notifyId=17ad7d1c-ac18-4399-9fe2-0757345644e2&inputResultId=undefined&bidId=f5fc6670-d58e-4db7-aa6e-95ad5af6b0d8&techReqId=undefined&isInternet=1) 2026-11-28; [vn:IB2600613936](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=0809643a-6d4a-471b-9138-29f6a9ddf4f5&notifyId=0809643a-6d4a-471b-9138-29f6a9ddf4f5&inputResultId=undefined&bidId=da66df88-592c-475c-8ce2-9e817807107b&techReqId=undefined&isInternet=1) 2026-11-28.

## Earlier claim
- {"where": "lab/cards/vn-contractor-selection-plans-medical-equipment.md", "n_signals": 89, "hit_rate": 0.78, "median_lead_days": 5, "baseline": null, "verdict": "PARTIAL", "text": "78% of 89 medical-equipment plans followed, median lead 5 days, no baseline"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-21 to 2026-11-28; plus lab/corpus_extra/w4pw-vn-notices.jsonl (191935 tenders). Thresholds: lab/bench.py, top of file.

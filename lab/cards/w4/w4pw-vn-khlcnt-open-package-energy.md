# PARTIAL: Vietnam: planned competitive package -> invitation to bid (energy)

**Idea.** The plan lists every package of a project with its method and planned quarter; each package planned for open bidding comes out as an invitation to bid carrying the same plan number and package name.
**Rule.** If a published contractor-selection plan lists a energy package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Vietnam National E-Procurement System, contractor-selection plans (KHLCNT)

**Verdict: PARTIAL.** fails: lead time (median 9.5 days (need 30))

| | |
|---|---|
| Signals | 119 in the file, 119 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 74%: 88 of 119 (95% interval 65% to 81%) |
| Baseline 1: same organisations, random days away from the signal's own window | 95% (organisation level; after the signal: 100%; n=119) |
| Baseline 2: matched organisations without the signal | 98% (88 control organisations) |
| Same organisations, same length of time just before the signal | 97% |
| Lift over random days | 1.05 (95% interval 1.01 to 1.10) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.02 (95% interval 0.99 to 1.04) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 2 of 98 codes ever seen in a notice |
| Lead time (signal to tender) | median 9.5 days; middle half 6.0 to 21.0; 19% at least 30 days ahead (n=88) |
| Real tenders in scope | 10911; caught 93 (0.9%); missed 10818 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the invitation to bid
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 119 | 60% (72) | 0.7% (73 of 10911) | 1.18 |
| balanced | 90 | 119 | 74% (88) | 0.9% (93 of 10911) | 1.05 |
| wide | 180 | 119 | 76% (91) | 0.9% (96 of 10911) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 119 scoreable signals (need 30)
- PASS **hit rate**: 74%, 95% interval 65% to 81% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 98 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.05 (95% interval 1.01 to 1.10) over a baseline of 95%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 9.5 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-14: before 77% (73 of 95), after 62% (15 of 24)

## Leakage
- Signals with any linked tender: 98. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 2.0%.
- Hits inside 7 days: 25 (28%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 98; already in a notice on or before the signal date: 2; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-04-14: before 77% (73 of 95), after 62% (15 of 24). Holds.

## Organisations
- 50 organisations in the signals, 50 found as buyers in the corpus (50 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-11-13: CÔNG TY ĐIỆN LỰC THƯỜNG TÍN, Gói thầu 03MSDC2026: Mua sắm dây và cáp điện [DTRR, HH] (PL2500291251#C430C1FC). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=ece98f12-8450-4071-99eb-365aaac19fa8)  
  **Predicted** If a published contractor-selection plan lists a energy package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-02-11.  
  **Happened** 2025-12-30, 47 days later: CÔNG TY ĐIỆN LỰC THƯỜNG TÍN, gói thầu 03msdc2026: mua sắm dây và cáp điện. [vn:IB2500625240](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=f12c3b78-dce5-4a70-aba7-5b6a83bbfc7e&notifyId=f12c3b78-dce5-4a70-aba7-5b6a83bbfc7e&inputResultId=undefined&bidId=6b2c0a9f-4316-42ef-9bb9-cdef0975e4d0&techReqId=undefined&isInternet=1)
- **Saw** 2026-03-10: CHI NHÁNH TỔNG CÔNG TY ĐIỆN LỰC THÀNH PHỐ HỒ CHÍ MINH TNHH - CÔNG TY ĐIỆN LỰC THUẬN AN, VTTB06-2026-Phụ kiện điện các loại [DTRR, HH] (PL2600051546#08DF18F2). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=cd7ac714-acfc-4045-aab0-b8dda2e943bf)  
  **Predicted** If a published contractor-selection plan lists a energy package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-06-08.  
  **Happened** 2026-03-16, 6 days later: CHI NHÁNH TỔNG CÔNG TY ĐIỆN LỰC THÀNH PHỐ HỒ CHÍ MINH TNHH - CÔNG TY ĐIỆN LỰC THUẬN AN, vttb06-2026-phụ kiện điện các loại. [vn:IB2600087701](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=7d7af18a-5ec7-4511-9a63-3b17bcc752da&notifyId=7d7af18a-5ec7-4511-9a63-3b17bcc752da&inputResultId=f01e5353-8d22-48e3-8fa1-8776d41cf8b9&bidId=98380303-b015-4149-a138-9c54339afa6f&techReqId=undefined&isInternet=1)
- **Saw** 2026-03-10: CÔNG TY ĐIỆN LỰC HÀ ĐÔNG, Gói thầu số 01/2026-TVTK.14-ĐTXD: Tư vấn lập Báo cáo kinh tế kỹ thuật [DTRR, TV] (PL2600052363#5D1A5C89). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=e6400246-156d-436c-a040-d73869e7ad47)  
  **Predicted** If a published contractor-selection plan lists a energy package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-06-08.  
  **Happened** 2026-03-31, 21 days later: CÔNG TY ĐIỆN LỰC HÀ ĐÔNG, gói thầu số 01/2026-tvtk.14-đtxd: tư vấn lập báo cáo kinh tế kỹ thuật. [vn:IB2600121028](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=7fb4771a-2b3f-4a71-8f47-694b628fa102&notifyId=7fb4771a-2b3f-4a71-8f47-694b628fa102&inputResultId=c845fcc4-78a9-46b1-85eb-36cfe4ae548f&bidId=3a0604fb-ed16-443b-8c8f-17d5676b8505&techReqId=2dcf1bb4-38f9-4358-9254-697c3f218c39&isInternet=1)
- **Saw** 2026-03-10: CHI NHÁNH PHÁT ĐIỆN DẦU KHÍ - TẬP ĐOÀN CÔNG NGHIỆP - NĂNG LƯỢNG QUỐC GIA VIỆT NAM, Thuê nhân công thực hiện công tác BDSC định kỳ, BDSC thường xuyên và phục vụ công việc thường xuyên khác của NMĐ Sông Hậu 1 [DTRR, PTV] (PL2600051693#978C632B). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=4415e7ad-ac8c-4bbd-9384-d755abff33b8)  
  **Predicted** If a published contractor-selection plan lists a energy package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-06-08.  
  **Happened** 2026-03-13, 3 days later: CHI NHÁNH PHÁT ĐIỆN DẦU KHÍ - TẬP ĐOÀN CÔNG NGHIỆP - NĂNG LƯỢNG QUỐC GIA VIỆT NAM, thuê nhân công thực hiện công tác bdsc định kỳ, bdsc thường xuyên và phục vụ công việc thường xuyên khác của nmđ sông hậu 1. [vn:IB2600094550](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=10d10f69-6c9a-42be-ad88-22df1a31782f&notifyId=10d10f69-6c9a-42be-ad88-22df1a31782f&inputResultId=36cbdd0e-fddf-4c17-88e3-1cfece294052&bidId=172444e8-fc6e-4a08-a1c3-903355b1fef4&techReqId=undefined&isInternet=1)
- **Saw** 2026-05-12: CÔNG TY ĐIỆN LỰC THANH HOÁ - CHI NHÁNH TỔNG CÔNG TY ĐIỆN LỰC MIỀN BẮC, Cung cấp hàng hóa và xây lắp [DTRR, HON_HOP] (PL2600121964#D8DC7D04). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=3853cb48-7006-46ad-8e46-52b27405c1cf)  
  **Predicted** If a published contractor-selection plan lists a energy package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-08-10.  
  **Happened** 2026-05-21, 9 days later: CÔNG TY ĐIỆN LỰC THANH HOÁ - CHI NHÁNH TỔNG CÔNG TY ĐIỆN LỰC MIỀN BẮC, cung cấp hàng hóa và xây lắp. [vn:IB2600216254](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=b02980e5-4a71-4269-9859-d9144d90a69b&notifyId=b02980e5-4a71-4269-9859-d9144d90a69b&inputResultId=ba35621f-c5a1-4e81-96b4-9b315f6432fc&bidId=3547af03-4e22-4aab-b14e-421c3caeef12&techReqId=undefined&isInternet=1)

Signals with no tender (false alarms): 2026-02-27 CÔNG TY ĐIỆN LỰC HƯNG YÊN - CHI NHÁNH TỔNG CÔNG TY ĐIỆN LỰC MIỀN BẮC (PL2600043020#0F8B9664); 2026-01-20 TỔNG CÔNG TY ĐIỆN LỰC MIỀN BẮC (PL2600014022#55A00389); 2026-04-14 TỔNG CÔNG TY TRUYỀN TẢI ĐIỆN QUỐC GIA (PL2600090240#84845455).
Tenders with no signal (misses): [vn:IB2600598533](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=fb9b5835-bb4c-4a69-8789-9f5c58506a2e&notifyId=fb9b5835-bb4c-4a69-8789-9f5c58506a2e&inputResultId=undefined&bidId=9658aa28-6f77-4535-892b-8390afd80029&techReqId=undefined&isInternet=1) 2026-11-28; [vn:IB2600608188](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=0bc1abeb-0f3e-4980-8c7d-66056da8b8df&notifyId=0bc1abeb-0f3e-4980-8c7d-66056da8b8df&inputResultId=undefined&bidId=ff0926dc-39ae-440b-9e5f-f4c101c4b030&techReqId=undefined&isInternet=1) 2026-11-28; [vn:IB2600611391](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=17ad7d1c-ac18-4399-9fe2-0757345644e2&notifyId=17ad7d1c-ac18-4399-9fe2-0757345644e2&inputResultId=undefined&bidId=f5fc6670-d58e-4db7-aa6e-95ad5af6b0d8&techReqId=undefined&isInternet=1) 2026-11-28.

## Earlier claim
- {"where": "lab/cards/vn-contractor-selection-plans-medical-equipment.md", "n_signals": 89, "hit_rate": 0.78, "median_lead_days": 5, "baseline": null, "verdict": "PARTIAL", "text": "78% of 89 medical-equipment plans followed, median lead 5 days, no baseline"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-21 to 2026-11-28; plus lab/corpus_extra/w4pw-vn-notices.jsonl (191935 tenders). Thresholds: lab/bench.py, top of file.

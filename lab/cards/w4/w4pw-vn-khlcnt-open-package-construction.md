# PARTIAL: Vietnam: planned competitive package -> invitation to bid (construction)

**Idea.** The plan lists every package of a project with its method and planned quarter; each package planned for open bidding comes out as an invitation to bid carrying the same plan number and package name.
**Rule.** If a published contractor-selection plan lists a construction package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Vietnam National E-Procurement System, contractor-selection plans (KHLCNT)

**Verdict: PARTIAL.** fails: lead time (median 8.0 days (need 30))

| | |
|---|---|
| Signals | 486 in the file, 486 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 80%: 390 of 486 (95% interval 76% to 84%) |
| Baseline 1: same organisations, random days away from the signal's own window | 61% (organisation level; after the signal: 98%; n=486) |
| Baseline 2: matched organisations without the signal | 86% (315 control organisations) |
| Same organisations, same length of time just before the signal | 73% |
| Lift over random days | 1.59 (95% interval 1.48 to 1.71) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.14 (95% interval 1.10 to 1.19) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 28 of 433 codes ever seen in a notice |
| Lead time (signal to tender) | median 8.0 days; middle half 3.0 to 12.8; 9.5% at least 30 days ahead (n=390) |
| Real tenders in scope | 20226; caught 405 (2.0%); missed 19821 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the invitation to bid
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 486 | 73% (357) | 1.8% (364 of 20226) | 2.03 |
| balanced | 90 | 486 | 80% (390) | 2.0% (405 of 20226) | 1.59 |
| wide | 180 | 486 | 82% (397) | 2.1% (416 of 20226) | 1.36 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 486 scoreable signals (need 30)
- PASS **hit rate**: 80%, 95% interval 76% to 84% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 28 of 431 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.59 (95% interval 1.48 to 1.71) over a baseline of 61%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 6.5% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 8.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-04-14: before 79% (271 of 344), after 84% (119 of 142)

## Leakage
- Signals with any linked tender: 431. Tender on or before the signal (and none after): 28. Same procedure as the signal: 0. Share not ahead: 6.5%.
- Hits inside 7 days: 159 (41%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 433; already in a notice on or before the signal date: 28; only ever in awards, direct awards or prior notices (no call): 2.

## Out of time
- cut 2026-04-14: before 79% (271 of 344), after 84% (119 of 142). Holds.

## Organisations
- 265 organisations in the signals, 265 found as buyers in the corpus (264 exact name, 0 by name inside name, 1 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-09-16: Ban Quản lý dự án đầu tư xây dựng khu vực 2, Gói thầu dịch vụ tư vấn số 01: Lập hồ sơ thiết kế bản vẽ thi công và dự toán [DTRR, TV] (PL2500223356#CC0D69AA). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=fcbaa0f0-ac3b-424f-aadf-75f64451710f)  
  **Predicted** If a published contractor-selection plan lists a construction package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2025-12-15.  
  **Happened** 2025-10-14, 28 days later: Ban Quản lý dự án đầu tư xây dựng khu vực 2, gói thầu dịch vụ tư vấn số 01: lập hồ sơ thiết kế bản vẽ thi công và dự toán. [vn:IB2500450460](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=f9f5faaa-a575-4b49-8702-31d3c507c9a9&notifyId=f9f5faaa-a575-4b49-8702-31d3c507c9a9&inputResultId=89debbf0-ca51-4760-8998-9084ec252d2a&bidId=ea3603fd-5cb3-446f-9469-36c04e691f96&techReqId=0182709f-3f44-4f15-996c-a0ebe05d626a&isInternet=1)
- **Saw** 2026-03-10: CÔNG TY TRUYỀN TẢI ĐIỆN 1 - CHI NHÁNH TỔNG CÔNG TY TRUYỀN TẢI ĐIỆN QUỐC GIA, Gói thầu 21.TB2.26: Sửa chữa mái taluy dương sạt lở do mưa lũ và sữa chữa sân trụ sở đội TTĐ Tuần Giáo [DTRR, XL] (PL2600052599#36624BA7). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=9fa017e6-02d8-430e-a054-ae0849ca9d6a)  
  **Predicted** If a published contractor-selection plan lists a construction package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-06-08.  
  **Happened** 2026-03-22, 12 days later: CÔNG TY TRUYỀN TẢI ĐIỆN 1 - CHI NHÁNH TỔNG CÔNG TY TRUYỀN TẢI ĐIỆN QUỐC GIA, gói thầu 21.tb2.26: sửa chữa mái taluy dương sạt lở do mưa lũ và sữa chữa sân trụ sở đội ttđ tuần giáo. [vn:IB2600108142](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=b53bdf9f-f1e3-476f-b9d8-1a50771f87fa&notifyId=b53bdf9f-f1e3-476f-b9d8-1a50771f87fa&inputResultId=278ed613-4ac2-4f57-b1e2-1925bba10ad7&bidId=e7dcf4e8-e53e-4c5a-98b1-4eb617688c5a&techReqId=undefined&isInternet=1)
- **Saw** 2026-04-14: Ban quản lý dự án đầu tư xây dựng phường Việt Trì, tỉnh Phú Thọ, Gói thầu số 03: Thi công xây lắp công trình [DTRR, XL] (PL2600090029#4E0A54A6). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=1aad0fb7-5bc9-4fdc-b64b-cfb099fa9c49)  
  **Predicted** If a published contractor-selection plan lists a construction package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-07-13.  
  **Happened** 2026-04-17, 3 days later: Ban quản lý dự án đầu tư xây dựng phường Việt Trì, tỉnh Phú Thọ, gói thầu số 03: thi công xây lắp công trình. [vn:IB2600154390](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-2-kqmt&id=3e885ac5-545e-4cc1-b289-b3c3389185a9&notifyId=3e885ac5-545e-4cc1-b289-b3c3389185a9&inputResultId=undefined&bidId=44fa7fbe-f355-43fc-adb1-b3cd8e461221&techReqId=undefined&isInternet=1)
- **Saw** 2026-05-12: Trung tâm Cung ứng dịch vụ sự nghiệp công xã Phước Trà, Thi công xây dựng [DTRR, XL] (PL2600122711#7B373EB7). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=63ce83aa-7ef3-4184-8bdf-60cbe34f1b1c)  
  **Predicted** If a published contractor-selection plan lists a construction package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-08-10.  
  **Happened** 2026-05-20, 8 days later: Trung tâm Cung ứng dịch vụ sự nghiệp công xã Phước Trà, thi công xây dựng. [vn:IB2600222750](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=308bae76-0c0f-4bd8-ad6f-20516b32d7eb&notifyId=308bae76-0c0f-4bd8-ad6f-20516b32d7eb&inputResultId=2f79870f-b97c-4e86-815d-6bb14bb10fa4&bidId=2da8d245-8e1b-4698-b2e9-cb17502c8c60&techReqId=undefined&isInternet=1)
- **Saw** 2026-05-12: Phòng Kinh tế, Hạ tầng và Đô thị phường Vị Thanh, Thi công xây dựng [CHCT, XL] (PL2600039684#6D79952A). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=1fe4ca11-4f8f-4bc7-a7ac-57cdd93c5a13)  
  **Predicted** If a published contractor-selection plan lists a construction package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-08-10.  
  **Happened** 2026-05-13, 1 days later: Phòng Kinh tế, Hạ tầng và Đô thị phường Vị Thanh, thi công xây dựng. [vn:IB2600205295](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=789e0322-390e-4cec-b288-f7f14a3bb8fa&notifyId=789e0322-390e-4cec-b288-f7f14a3bb8fa&inputResultId=faa27a95-396a-4f23-88f9-168dd52955c5&bidId=24fd803a-50c5-4589-8cf4-3c6f17b195aa&techReqId=undefined&isInternet=1)

Signals with no tender (false alarms): 2026-03-10 Sở Nông nghiệp và Môi trường thành phố Hà Nội (PL2600052354#58343B0C); 2025-09-16 CÔNG TY TNHH MỘT THÀNH VIÊN CAO SU PHÚ RIỀNG (PL2500222788#3D6C66DF); 2026-04-14 Văn phòng HĐND và UBND xã Long Thuận (PL2600091365#F013E9A0).
Tenders with no signal (misses): [vn:IB2600608188](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=0bc1abeb-0f3e-4980-8c7d-66056da8b8df&notifyId=0bc1abeb-0f3e-4980-8c7d-66056da8b8df&inputResultId=undefined&bidId=ff0926dc-39ae-440b-9e5f-f4c101c4b030&techReqId=undefined&isInternet=1) 2026-11-28; [vn:IB2600613936](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=0809643a-6d4a-471b-9138-29f6a9ddf4f5&notifyId=0809643a-6d4a-471b-9138-29f6a9ddf4f5&inputResultId=undefined&bidId=da66df88-592c-475c-8ce2-9e817807107b&techReqId=undefined&isInternet=1) 2026-11-28; [vn:IB2600616908](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=f8c06ee8-473d-4a63-af76-9386029bf1ab&notifyId=f8c06ee8-473d-4a63-af76-9386029bf1ab&inputResultId=undefined&bidId=3dc4a5d3-d4e7-489c-9bc1-7a2129a68515&techReqId=undefined&isInternet=1) 2026-11-28.

## Earlier claim
- {"where": "lab/cards/vn-contractor-selection-plans-medical-equipment.md", "n_signals": 89, "hit_rate": 0.78, "median_lead_days": 5, "baseline": null, "verdict": "PARTIAL", "text": "78% of 89 medical-equipment plans followed, median lead 5 days, no baseline"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-21 to 2026-11-28; plus lab/corpus_extra/w4pw-vn-notices.jsonl (191935 tenders). Thresholds: lab/bench.py, top of file.

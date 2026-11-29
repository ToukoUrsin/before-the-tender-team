# PARTIAL: Vietnam: planned competitive package -> invitation to bid (other)

**Idea.** The plan lists every package of a project with its method and planned quarter; each package planned for open bidding comes out as an invitation to bid carrying the same plan number and package name.
**Rule.** If a published contractor-selection plan lists a other package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Vietnam National E-Procurement System, contractor-selection plans (KHLCNT)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (25 of 165 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.42 (95% interval 1.29 to 1.57) over a baseline of 69%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (15% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: lead time (median 9.0 days (need 30))

| | |
|---|---|
| Signals | 183 in the file, 183 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 73%: 133 of 183 (95% interval 66% to 79%) |
| Baseline 1: same organisations, random days away from the signal's own window | 69% (organisation level; after the signal: 98%; n=183) |
| Baseline 2: matched organisations without the signal | 84% (314 control organisations) |
| Same organisations, same length of time just before the signal | 75% |
| Lift over random days | 1.42 (95% interval 1.29 to 1.57) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.17 (95% interval 1.10 to 1.25) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 25 of 166 codes ever seen in a notice |
| Lead time (signal to tender) | median 9.0 days; middle half 3.0 to 17.0; 9.0% at least 30 days ahead (n=133) |
| Real tenders in scope | 11435; caught 143 (1.2%); missed 11292 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the invitation to bid
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 183 | 67% (123) | 1.1% (124 of 11435) | 1.80 |
| balanced | 90 | 183 | 73% (133) | 1.2% (143 of 11435) | 1.42 |
| wide | 180 | 183 | 75% (137) | 1.3% (148 of 11435) | 1.27 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 183 scoreable signals (need 30)
- PASS **hit rate**: 73%, 95% interval 66% to 79% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 25 of 165 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.42 (95% interval 1.29 to 1.57) over a baseline of 69%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 15% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 9.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-10: before 71% (112 of 158), after 84% (21 of 25)

## Leakage
- Signals with any linked tender: 165. Tender on or before the signal (and none after): 25. Same procedure as the signal: 0. Share not ahead: 15%.
- Hits inside 7 days: 48 (36%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 166; already in a notice on or before the signal date: 25; only ever in awards, direct awards or prior notices (no call): 1.

## Out of time
- cut 2026-03-10: before 71% (112 of 158), after 84% (21 of 25). Holds.

## Organisations
- 127 organisations in the signals, 127 found as buyers in the corpus (127 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-01-20: Ban Quản lý dự án đầu tư xây dựng các công trình giao thông và nông nghiệp Đà Nẵng, Tư vấn lập hồ sơ thiết kế bản vẽ thi công, dự toán [DTRR, TV] (PL2600013823#B4C4830C). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=630c2a30-006c-4e08-b105-ff9ff4138e2b)  
  **Predicted** If a published contractor-selection plan lists a other package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-04-20.  
  **Happened** 2026-02-06, 17 days later: Ban Quản lý dự án đầu tư xây dựng các công trình giao thông và nông nghiệp Đà Nẵng, tư vấn lập hồ sơ thiết kế bản vẽ thi công, dự toán. [vn:IB2600041134](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=18be7c4c-b0e1-4eb3-9c4f-ab0ed934ab5d&notifyId=18be7c4c-b0e1-4eb3-9c4f-ab0ed934ab5d&inputResultId=ceba421c-cc8c-4cbe-9122-83c423ec97b5&bidId=19b4877f-3ecb-46bd-92e7-54b04659ac6f&techReqId=a1b7a71d-1686-40f8-913d-77f4d6a9a389&isInternet=1)
- **Saw** 2026-03-03: Ban Quản lý dự án Đầu tư xây dựng Công trình dân dụng tỉnh Tây Ninh, Tư vấn khảo sát, lập báo cáo nghiên cứu khả thi [DTRR, TV] (PL2600046136#C644F6C2). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=5a054375-e58f-4e67-b6c8-d6aa9f927763)  
  **Predicted** If a published contractor-selection plan lists a other package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-06-01.  
  **Happened** 2026-03-30, 27 days later: Ban Quản lý dự án Đầu tư xây dựng Công trình dân dụng tỉnh Tây Ninh, tư vấn khảo sát, lập báo cáo nghiên cứu khả thi. [vn:IB2600091641](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=2cbd68c0-150f-4d72-bbe1-08be3cb108a6&notifyId=2cbd68c0-150f-4d72-bbe1-08be3cb108a6&inputResultId=undefined&bidId=508c0517-165f-49c5-ac23-90c264646bbc&techReqId=undefined&isInternet=1)
- **Saw** 2026-03-09: PHÒNG KINH TẾ XÃ TÂN HÒA, Gói thầu: Thực hiện dịch vụ công ích đô thị 03 năm (từ năm 2026 - 2028) trên địa bàn xã Tân Hòa [DTRR, PTV] (PL2600051057#8CA88CCF). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=67f58c9a-2deb-4790-b2d1-7d76fb2fa604)  
  **Predicted** If a published contractor-selection plan lists a other package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-06-07.  
  **Happened** 2026-03-18, 9 days later: PHÒNG KINH TẾ XÃ TÂN HÒA, gói thầu: thực hiện dịch vụ công ích đô thị 03 năm (từ năm 2026 - 2028) trên địa bàn xã tân hòa. [vn:IB2600100530](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=2f6b02a8-38cc-40f7-946d-c42f23d911d6&notifyId=2f6b02a8-38cc-40f7-946d-c42f23d911d6&inputResultId=0484fce3-0487-4e9f-85ee-77f95443c027&bidId=9decec66-b3be-4a5c-b887-1fb179704279&techReqId=undefined&isInternet=1)
- **Saw** 2026-03-10: CÔNG TY CỔ PHẦN CAO SU ĐẮK LẮK, Gói thầu số 03: Cung ứng phân lân nung chảy [CHCT, HH] (PL2600051517#2B4FB00D). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=d49cc4c7-3af2-4d8d-8938-7fdb4a465822)  
  **Predicted** If a published contractor-selection plan lists a other package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-06-08.  
  **Happened** 2026-03-13, 3 days later: CÔNG TY CỔ PHẦN CAO SU ĐẮK LẮK, gói thầu số 03: cung ứng phân lân nung chảy. [vn:IB2600087657](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=5977dc73-3b69-466c-a5cf-36913e062d9e&notifyId=5977dc73-3b69-466c-a5cf-36913e062d9e&inputResultId=29e84c3a-eb48-40a4-97e7-e37743726ce6&bidId=e0616ece-8efa-44ac-b300-10c5b0f8149e&techReqId=undefined&isInternet=1)
- **Saw** 2026-05-12: Văn phòng HĐND- UBND xã Chi Lăng, Gói thầu số 5: Tư vấn Quản lý dự án [DTRR, TV] (PL2600122854#0EBE71EF). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=a4ec64eb-95cb-4639-9fdd-455b57017a7f)  
  **Predicted** If a published contractor-selection plan lists a other package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-08-10.  
  **Happened** 2026-05-13, 1 days later: Văn phòng HĐND- UBND xã Chi Lăng, gói thầu số 5: tư vấn quản lý dự án. [vn:IB2600205693](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=bbfdc8a9-f5b3-480d-9de8-cba80bc8f066&notifyId=bbfdc8a9-f5b3-480d-9de8-cba80bc8f066&inputResultId=333924cf-60aa-4e0f-b844-6ca84ebaa12e&bidId=aa17c2e9-5173-4844-80d4-ea66e5fce511&techReqId=88b08f5f-123d-4ae8-8f47-a81378470e17&isInternet=1)

Signals with no tender (false alarms): 2026-03-10 LỮ ĐOÀN 249 - BINH CHỦNG CÔNG BINH (PL2600052681#DBF538E1); 2026-03-10 CHI NHÁNH TỔNG CÔNG TY KHÍ VIỆT NAM CÔNG TY CỔ PHẦN - CÔNG TY DỊCH VỤ KHÍ (PL2600052146#94BC513B); 2025-09-16 Ban Quản lý dự án đầu tư xây dựng công trình giao thông tỉnh Bình Dương (PL2500223571#F0B2E335).
Tenders with no signal (misses): [vn:IB2600613936](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=0809643a-6d4a-471b-9138-29f6a9ddf4f5&notifyId=0809643a-6d4a-471b-9138-29f6a9ddf4f5&inputResultId=undefined&bidId=da66df88-592c-475c-8ce2-9e817807107b&techReqId=undefined&isInternet=1) 2026-11-28; [vn:IB2600618651](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=06cc09ff-16eb-4451-b173-d4ce0b8b2cf9&notifyId=06cc09ff-16eb-4451-b173-d4ce0b8b2cf9&inputResultId=undefined&bidId=90d8659b-a49a-4c60-afe1-fa3edcb13e20&techReqId=undefined&isInternet=1) 2026-11-28; [vn:IB2600622121](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=621250d4-e217-48c9-944d-8d9e1ea251b2&notifyId=621250d4-e217-48c9-944d-8d9e1ea251b2&inputResultId=undefined&bidId=28671cd2-ff43-4e5d-b37a-a371ec302452&techReqId=undefined&isInternet=1) 2026-11-28.

## Earlier claim
- {"where": "lab/cards/vn-contractor-selection-plans-medical-equipment.md", "n_signals": 89, "hit_rate": 0.78, "median_lead_days": 5, "baseline": null, "verdict": "PARTIAL", "text": "78% of 89 medical-equipment plans followed, median lead 5 days, no baseline"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-21 to 2026-11-28; plus lab/corpus_extra/w4pw-vn-notices.jsonl (191935 tenders). Thresholds: lab/bench.py, top of file.

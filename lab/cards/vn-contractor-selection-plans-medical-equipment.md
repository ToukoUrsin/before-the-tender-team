# PARTIAL: Vietnam: contractor-selection plans for medical equipment

**Idea.** A Vietnamese hospital must publish its contractor-selection plan with every package before it may tender; the tender notice carries the same plan number.
**Rule.** If a health body publishes a contractor-selection plan for medical equipment, expect a notice (invitation to bid or result of a short procedure) with the same plan number within 27 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Vietnam national e-procurement system (muasamcong.mof.gov.vn), contractor-selection plans

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: the code is not in tenders before the signal (19 of 83 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: signal really ahead of the tender (13% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: lead time (median 5.0 days (need 30))

| | |
|---|---|
| Signals | 89 in the file, 89 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 78%: 69 of 89 (95% interval 68% to 85%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 19 of 83 codes ever seen in a notice |
| Lead time (signal to tender) | median 5.0 days; middle half 2.0 to 12.0; 0% at least 30 days ahead (n=69) |
| Real tenders in scope | 109; caught 86 (79%); missed 23 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 7 | 89 | 52% (46) | 50% (54 of 109) | n/a |
| balanced | 27 | 89 | 78% (69) | 79% (86 of 109) | n/a |
| wide | 30 | 40 | 82% (33) | 82% (89 of 109) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 89 scoreable signals (need 30)
- PASS **hit rate**: 78%, 95% interval 68% to 85% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 19 of 83 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 13% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 5.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-10-29: before 75% (47 of 63), after 85% (22 of 26)

## Leakage
- Signals with any linked tender: 83. Tender on or before the signal (and none after): 11. Same procedure as the signal: 0. Share not ahead: 13%.
- Hits inside 7 days: 44 (64%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 83; already in a notice on or before the signal date: 19; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-10-29: before 75% (47 of 63), after 85% (22 of 26). Holds.

## Organisations
- 80 organisations in the signals, 78 found as buyers in the corpus (76 exact name, 0 by name inside name, 2 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-10-28: TRUNG TÂM Y TẾ KHU VỰC BÌNH XUYÊN, Thuê dịch vụ sửa chữa thiết bị y tế hỏng của các khoa, phòng | packages: Thuê dịch vụ sửa chữa thiết bị y tế hỏng của các khoa, phòng (PL2600358266). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=d523059c-9c75-4d8a-8504-6d51ca17b721)  
  **Predicted** If a health body publishes a contractor-selection plan for medical equipment, expect a notice (invitation to bid or result of a short procedure) with the same plan number within 27 days. Window closes 2026-11-24.  
  **Happened** 2026-10-30, 2 days later: TRUNG TÂM Y TẾ KHU VỰC BÌNH XUYÊN, Thuê dịch vụ sửa chữa thiết bị y tế hỏng của các khoa, phòng. [VN-DC2600087326](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&id=DC2600087326)
- **Saw** 2026-10-29: BỆNH VIỆN ĐA KHOA HÀ GIANG TỈNH TUYÊN QUANG, Sửa chữa thiết bị y tế bổ sung lần 2 năm 2026 | packages: Sửa chữa thiết bị y tế bổ sung lần 2 năm 2026 (PL2600377047). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=c7fb23b8-6120-4b36-91a1-c8d975f5eb83)  
  **Predicted** If a health body publishes a contractor-selection plan for medical equipment, expect a notice (invitation to bid or result of a short procedure) with the same plan number within 27 days. Window closes 2026-11-25.  
  **Happened** 2026-10-30, 1 days later: BỆNH VIỆN ĐA KHOA HÀ GIANG TỈNH TUYÊN QUANG, Sửa chữa thiết bị y tế bổ sung lần 2 năm 2026. [VN-IB2600594330](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&id=b5cfd5af-88e0-49a2-af90-800e23d88d4d)
- **Saw** 2026-10-29: BỆNH VIỆN ĐA KHOA HÒE NHAI, Kế hoạch lựa chọn nhà thầu Gói thầu: Mua sắm thiết bị y tế năm 2026 bằng nguồn tự chủ của Bệnh viện đa khoa Hòe Nhai | packages: Mua sắm thiết bị y tế năm 2026 bằng nguồn tự chủ của Bệnh viện đa khoa Hòe Nhai (PL2600284198). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=e9d17e2e-1abe-4a2d-bc05-fc9fdf7fb255)  
  **Predicted** If a health body publishes a contractor-selection plan for medical equipment, expect a notice (invitation to bid or result of a short procedure) with the same plan number within 27 days. Window closes 2026-11-25.  
  **Happened** 2026-11-17, 19 days later: BỆNH VIỆN ĐA KHOA HÒE NHAI, Mua sắm thiết bị y tế năm 2026 bằng nguồn tự chủ của Bệnh viện đa khoa Hòe Nhai. [VN-IB2600605482](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&id=8c237d49-f60a-45b9-a823-fdf970113224)
- **Saw** 2026-10-30: TRUNG TÂM Y TẾ KHU VỰC MAI CHÂU, sửa chữa thiết bị y tế cho các khoa phòng thuộc TTYT khu vực Mai Châu | packages: Sửa chữa thiết bị y tế cho các khoa/phòng thuộc Trung tâm Y tế khu vực Mai Châu (PL2600380268). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=0f9b2483-3ebc-440a-abcc-cf67af8e0fec)  
  **Predicted** If a health body publishes a contractor-selection plan for medical equipment, expect a notice (invitation to bid or result of a short procedure) with the same plan number within 27 days. Window closes 2026-11-26.  
  **Happened** 2026-11-04, 5 days later: TRUNG TÂM Y TẾ KHU VỰC MAI CHÂU, Sửa chữa thiết bị y tế cho các khoa/phòng thuộc Trung tâm Y tế khu vực Mai Châu. [VN-IB2600600406](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&id=IB2600600406)
- **Saw** 2026-10-31: Ban quản lý dự án đầu tư – Hạ tầng phường Long Biên, Cải tạo, sửa chữa Trạm y tế và các điểm trạm phường Long Biên | packages: Gói thầu số 17: Thi công xây dựng toàn bộ công trình; Gói thầu số 14: Bảo hiểm công trình; Gói thầu số 16: Cung cấp và lắp đặt thiết bị hành chính - văn phòng, thiết bị PCCC, thang máy y tế - thang máy văn phòng, thiết bị y tế (PL2600182951). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=addbabcf-b712-4c91-aada-af5db750c6ab)  
  **Predicted** If a health body publishes a contractor-selection plan for medical equipment, expect a notice (invitation to bid or result of a short procedure) with the same plan number within 27 days. Window closes 2026-11-27.  
  **Happened** 2026-11-12, 12 days later: Ban quản lý dự án đầu tư – Hạ tầng phường Long Biên, Gói thầu số 17: Thi công xây dựng toàn bộ công trình. [VN-IB2600603280](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&id=f3b38081-9f3d-4f95-a73e-3df6bf272deb)

Signals with no tender (false alarms): 2026-10-26 Bệnh viện Phổi Quảng Ninh (PL2600371030); 2026-10-28 Trung Tâm Y Tế khu vực Cẩm Mỹ (PL2600372989); 2026-10-29 Bệnh viện Đa khoa Quan Hóa (PL2600376627).
Tenders with no signal (misses): [VN-IB2600618465](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&id=3fe27e11-61c4-43d1-92b1-78e0bea9e68e) 2026-11-27; [VN-IB2600618194](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&id=6ef98b18-21a3-4d61-8396-7d4fbc2e2a93) 2026-11-26; [VN-IB2600614097](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&id=a2ee62de-5c43-4028-a63f-4b77b5c06fd8) 2026-11-25.

## Earlier claim
- {"where": "signals/proof/plans-latam-asia.md; signals_summary.csv row plans-latam-asia", "n_signals": 89, "hit_rate": 0.93, "median_lead_days": 3, "baseline": null, "verdict": "PROVEN (Vietnam), PARTIAL (Brazil)", "text": "83 of 89 checked October plans (93%) had at least one notice with the same plan number by 28 Nov 2026; 122 pairs, median lead 3.0 days (p75 10.3): a days-ahead signal"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/vn-tender-notices-matched-plans.jsonl (122 tenders). Thresholds: lab/bench.py, top of file.

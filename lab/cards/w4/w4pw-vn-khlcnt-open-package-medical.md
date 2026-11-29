# PARTIAL: Vietnam: planned competitive package -> invitation to bid (medical)

**Idea.** The plan lists every package of a project with its method and planned quarter; each package planned for open bidding comes out as an invitation to bid carrying the same plan number and package name.
**Rule.** If a published contractor-selection plan lists a medical package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Vietnam National E-Procurement System, contractor-selection plans (KHLCNT)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (13 of 81 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.14 (95% interval 1.05 to 1.24) over a baseline of 88%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (16% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: lead time (median 17.0 days (need 30))

| | |
|---|---|
| Signals | 85 in the file, 85 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 80%: 68 of 85 (95% interval 70% to 87%) |
| Baseline 1: same organisations, random days away from the signal's own window | 88% (organisation level; after the signal: 100%; n=85) |
| Baseline 2: matched organisations without the signal | 87% (195 control organisations) |
| Same organisations, same length of time just before the signal | 88% |
| Lift over random days | 1.14 (95% interval 1.05 to 1.24) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.15 (95% interval 1.05 to 1.25) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 13 of 81 codes ever seen in a notice |
| Lead time (signal to tender) | median 17.0 days; middle half 6.0 to 27.2; 22% at least 30 days ahead (n=68) |
| Real tenders in scope | 2381; caught 70 (2.9%); missed 2311 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the invitation to bid
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 85 | 62% (53) | 2.3% (54 of 2381) | 1.48 |
| balanced | 90 | 85 | 80% (68) | 2.9% (70 of 2381) | 1.14 |
| wide | 180 | 85 | 80% (68) | 2.9% (70 of 2381) | 1.06 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 85 scoreable signals (need 30)
- PASS **hit rate**: 80%, 95% interval 70% to 87% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 13 of 81 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.14 (95% interval 1.05 to 1.24) over a baseline of 88%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 16% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 17.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-09: before 75% (12 of 16), after 81% (56 of 69)

## Leakage
- Signals with any linked tender: 81. Tender on or before the signal (and none after): 13. Same procedure as the signal: 0. Share not ahead: 16%.
- Hits inside 7 days: 20 (29%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 81; already in a notice on or before the signal date: 13; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-03-09: before 75% (12 of 16), after 81% (56 of 69). Holds.

## Organisations
- 51 organisations in the signals, 51 found as buyers in the corpus (51 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2026-02-03: Trạm y tế xã Hồng Vân, Mua thuốc phục vụ công tác khám chữa bệnh [CGTTRG, HH] (PL2600028357#6715D29C). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=0aa0e7be-f8f6-41c5-950e-60461ad201a4)  
  **Predicted** If a published contractor-selection plan lists a medical package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-05-04.  
  **Happened** 2026-03-02, 27 days later: Trạm y tế xã Hồng Vân, mua thuốc phục vụ công tác khám chữa bệnh. [vn:IB2600051652](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=reoffer-price-step-1&id=065151eb-7431-49a1-b2d6-dbdf8d149f74&notifyId=065151eb-7431-49a1-b2d6-dbdf8d149f74&inputResultId=undefined&bidId=9dd4a25e-d255-4a51-8c9f-1cc2eac32b2b&techReqId=undefined&isInternet=1)
- **Saw** 2026-03-10: Trung tâm Y tế Khu vực Tuy Phong, Gói thầu số 1: Mua sắm hóa chất dùng cho các máy xét nghiệm năm 2026 [DTRR, HH] (PL2600051679#6D21C457). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=a72e8d17-f3a0-4839-b0a5-e6f21b862d54)  
  **Predicted** If a published contractor-selection plan lists a medical package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-06-08.  
  **Happened** 2026-03-27, 17 days later: Trung tâm Y tế Khu vực Tuy Phong, gói thầu số 1: mua sắm hóa chất dùng cho các máy xét nghiệm năm 2026. [vn:IB2600106378](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=6262489d-5824-4097-ae79-84f752538d61&notifyId=6262489d-5824-4097-ae79-84f752538d61&inputResultId=7838fb64-9b49-4e6a-b2d8-b6364328ad3c&bidId=f87288a1-a02d-459a-b3fe-54b7bf9d9678&techReqId=undefined&isInternet=1)
- **Saw** 2026-03-10: Bệnh viện II Lâm Đồng, Gói thầu số 02: Mua sắm Vật tư chấn thương chỉnh hình, hóa chất xét nghiệm [DTRR, HH] (PL2600052222#7C31E441). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=0e3e56e3-8a93-482c-999a-ea075b1dd211)  
  **Predicted** If a published contractor-selection plan lists a medical package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-06-08.  
  **Happened** 2026-03-16, 6 days later: Bệnh viện II Lâm Đồng, gói thầu số 02: mua sắm vật tư chấn thương chỉnh hình, hóa chất xét nghiệm. [vn:IB2600092623](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=add1790a-120c-433f-bca6-96b434238305&notifyId=add1790a-120c-433f-bca6-96b434238305&inputResultId=27ead232-902a-44a1-9da9-a39a4ad2e789&bidId=4649f9f1-7ab5-4db3-bb79-a079379d82d3&techReqId=undefined&isInternet=1)
- **Saw** 2026-03-10: Bệnh viện Đại học Y Hà Nội, HC56G5 Cung cấp hóa chất, sinh phẩm, thuốc thử, vật tư y tế tiêu hao phục vụ hoạt động chuyên môn sử dụng nguồn thu dịch vụ khám bệnh, chữa bệnh [CGTTRG, HH] (PL2600051552#1C7F8DB7). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=75d1698d-7c7d-44ee-9c99-5edbc933a8bc)  
  **Predicted** If a published contractor-selection plan lists a medical package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-06-08.  
  **Happened** 2026-03-11, 1 days later: Bệnh viện Đại học Y Hà Nội, hc56g5 cung cấp hóa chất, sinh phẩm, thuốc thử, vật tư y tế tiêu hao phục vụ hoạt động chuyên môn sử dụng nguồn thu dịch vụ khám bệnh, chữa bệnh. [vn:IB2600089879](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=172695cd-6906-4599-b49b-a66fc41f1c45&notifyId=172695cd-6906-4599-b49b-a66fc41f1c45&inputResultId=955cc3d5-2dd1-4f81-9bd8-a260736b087a&bidId=0d6b9957-d7ca-45f8-8c9a-0917c6e61939&techReqId=undefined&isInternet=1)
- **Saw** 2026-03-10: Bệnh viện Da liễu Trung ương, Cung cấp máy giải trình tự gen [DTRR, HH] (PL2600052213#B72CEB37). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=7f2579a9-23dc-4390-b501-bc56c2a9de0a)  
  **Predicted** If a published contractor-selection plan lists a medical package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-06-08.  
  **Happened** 2026-05-13, 64 days later: Bệnh viện Da liễu Trung ương, cung cấp máy giải trình tự gen. [vn:IB2600164966](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=f192c283-2075-4b5b-a1b4-744ded3d303d&notifyId=f192c283-2075-4b5b-a1b4-744ded3d303d&inputResultId=0706ec7d-3d95-40b6-a8f9-69b3a16e0a1d&bidId=5d747786-294c-4261-a104-f6f45a3ed195&techReqId=undefined&isInternet=1)

Signals with no tender (false alarms): 2026-03-10 Bệnh Viện Trưng Vương (PL2600052433#4D16E437); 2026-03-10 Bệnh viện Nhi Đồng 2 (PL2600051779#AF53C0D1); 2026-02-09 Bệnh viện Bưu Điện (PL2600033852#A6111D41).
Tenders with no signal (misses): [vn:IB2600622506](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=reoffer-price-step-1&id=7648060d-b0fa-43d1-b21f-b4f9e8a3cacf&notifyId=7648060d-b0fa-43d1-b21f-b4f9e8a3cacf&inputResultId=undefined&bidId=b7fb109e-a6c9-4a87-a115-66974dc2d7de&techReqId=undefined&isInternet=1) 2026-11-28; [vn:IB2600622780](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=7becfabd-d8b1-443d-a14d-0fa9ea0f8054&notifyId=7becfabd-d8b1-443d-a14d-0fa9ea0f8054&inputResultId=undefined&bidId=66e0a65f-f064-4ff8-9dc1-700a79bff3c7&techReqId=undefined&isInternet=1) 2026-11-28; [vn:IB2600617418](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=reoffer-price-step-1&id=04499d90-a3d2-42c1-ac8b-3e12b04d9185&notifyId=04499d90-a3d2-42c1-ac8b-3e12b04d9185&inputResultId=undefined&bidId=b07a9162-1140-4d4b-a43a-3b894101670f&techReqId=undefined&isInternet=1) 2026-11-27.

## Earlier claim
- {"where": "lab/cards/vn-contractor-selection-plans-medical-equipment.md", "n_signals": 89, "hit_rate": 0.78, "median_lead_days": 5, "baseline": null, "verdict": "PARTIAL", "text": "78% of 89 medical-equipment plans followed, median lead 5 days, no baseline"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-21 to 2026-11-28; plus lab/corpus_extra/w4pw-vn-notices.jsonl (191935 tenders). Thresholds: lab/bench.py, top of file.

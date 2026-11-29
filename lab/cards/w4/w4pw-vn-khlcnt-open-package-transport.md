# PARTIAL: Vietnam: planned competitive package -> invitation to bid (transport)

**Idea.** The plan lists every package of a project with its method and planned quarter; each package planned for open bidding comes out as an invitation to bid carrying the same plan number and package name.
**Rule.** If a published contractor-selection plan lists a transport package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Vietnam National E-Procurement System, contractor-selection plans (KHLCNT)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (7 of 45 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.38 (95% interval 1.14 to 1.67) over a baseline of 71%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (16% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: lead time (median 11.5 days (need 30))

| | |
|---|---|
| Signals | 47 in the file, 47 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 81%: 38 of 47 (95% interval 67% to 90%) |
| Baseline 1: same organisations, random days away from the signal's own window | 71% (organisation level; after the signal: 98%; n=47) |
| Baseline 2: matched organisations without the signal | 82% (110 control organisations) |
| Same organisations, same length of time just before the signal | 83% |
| Lift over random days | 1.38 (95% interval 1.14 to 1.67) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.20 (95% interval 1.03 to 1.38) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 7 of 45 codes ever seen in a notice |
| Lead time (signal to tender) | median 11.5 days; middle half 2.0 to 17.0; 18% at least 30 days ahead (n=38) |
| Real tenders in scope | 4817; caught 39 (0.8%); missed 4778 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the invitation to bid
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 47 | 68% (32) | 0.7% (32 of 4817) | 1.73 |
| balanced | 90 | 47 | 81% (38) | 0.8% (39 of 4817) | 1.38 |
| wide | 180 | 47 | 81% (38) | 0.8% (39 of 4817) | 1.24 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 47 scoreable signals (need 30)
- PASS **hit rate**: 81%, 95% interval 67% to 90% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 7 of 45 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.38 (95% interval 1.14 to 1.67) over a baseline of 71%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 16% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 11.5 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-09: before 80% (16 of 20), after 81% (22 of 27)

## Leakage
- Signals with any linked tender: 45. Tender on or before the signal (and none after): 7. Same procedure as the signal: 0. Share not ahead: 16%.
- Hits inside 7 days: 14 (37%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 45; already in a notice on or before the signal date: 7; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-03-09: before 80% (16 of 20), after 81% (22 of 27). Holds.

## Organisations
- 30 organisations in the signals, 30 found as buyers in the corpus (30 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-09-16: Binh đoàn 12 - Tổng công ty Xây dựng Trường Sơn, Gói thầu số 37: Đầu tư xe ô tô đầu kéo và sơ mi rơ moóc, mới 100%. [CHCT, HH] (PL2500222761#EC68C868). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=cd8afb42-a963-4584-8502-559973b46db2)  
  **Predicted** If a published contractor-selection plan lists a transport package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2025-12-15.  
  **Happened** 2025-09-25, 9 days later: Binh đoàn 12 - Tổng công ty Xây dựng Trường Sơn, gói thầu số 37: đầu tư xe ô tô đầu kéo và sơ mi rơ moóc, mới 100%.. [vn:IB2500400169](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=6e48d3bb-b237-4c1f-bfec-357443d07f6f&notifyId=6e48d3bb-b237-4c1f-bfec-357443d07f6f&inputResultId=8561044a-bcde-4cb7-aa82-680af47a4c7e&bidId=c8f25f5f-2b11-4bbb-85e6-7ff4fbd1db02&techReqId=undefined&isInternet=1)
- **Saw** 2025-09-16: Binh đoàn 12 - Tổng công ty Xây dựng Trường Sơn, Gói thầu số 36: Đầu tư xe ô tô xi téc phun nước, mới 100%. [CHCT, HH] (PL2500222761#F3586560). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=cd8afb42-a963-4584-8502-559973b46db2)  
  **Predicted** If a published contractor-selection plan lists a transport package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2025-12-15.  
  **Happened** 2025-11-19, 64 days later: Binh đoàn 12 - Tổng công ty Xây dựng Trường Sơn, gói thầu số 36: đầu tư xe ô tô xi téc phun nước, mới 100%.. [vn:IB2500461388](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=555ee715-bcd7-402a-a9b7-d72688473e21&notifyId=555ee715-bcd7-402a-a9b7-d72688473e21&inputResultId=2a3d047b-135f-4729-8a31-d9c2acf602de&bidId=604583e0-cc94-4e02-b139-3ab8d91f0e22&techReqId=undefined&isInternet=1)
- **Saw** 2026-03-10: CÔNG TY TNHH MỘT THÀNH VIÊN ĐƯỜNG SẮT HÀ NỘI, Mua sắm vật tư tiêu hao Đội công trình phục vụ bảo trì thường xuyên kết cấu hạ tầng đường sắt đô thị tuyến 2A: Cát Linh - Hà Đông năm 2026 [DTRR, HH] (PL2600051915#0A1E080B). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=2b803fa0-018a-430c-99d0-676fe68985c2)  
  **Predicted** If a published contractor-selection plan lists a transport package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-06-08.  
  **Happened** 2026-03-12, 2 days later: CÔNG TY TNHH MỘT THÀNH VIÊN ĐƯỜNG SẮT HÀ NỘI, mua sắm vật tư tiêu hao đội công trình phục vụ bảo trì thường xuyên kết cấu hạ tầng đường sắt đô thị tuyến 2a: cát linh - hà đông năm 2026. [vn:IB2600089824](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=83486791-e069-443f-8a73-6afe29fb4ba2&notifyId=83486791-e069-443f-8a73-6afe29fb4ba2&inputResultId=22234f5a-ace0-4afe-8e94-d1a8e756b835&bidId=88c27f32-4fcc-42eb-90f0-743056357ec7&techReqId=undefined&isInternet=1)
- **Saw** 2026-03-10: Trung tâm Kỹ thuật tài liệu nghiệp vụ, Gói 03: Mua sắm mực in [CHCT, HH] (PL2600051566#BCC07651). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=cae01fbf-04b6-4896-9a82-978e386b8a89)  
  **Predicted** If a published contractor-selection plan lists a transport package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-06-08.  
  **Happened** 2026-03-27, 17 days later: Trung tâm Kỹ thuật tài liệu nghiệp vụ, gói 03: mua sắm mực in. [vn:IB2600120232](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=5046a818-05f8-4a79-a065-442e6fff3e32&notifyId=5046a818-05f8-4a79-a065-442e6fff3e32&inputResultId=c7f91721-20f4-4810-af17-06d29032ced5&bidId=c3b37e86-724c-443d-bdea-841a368af0d0&techReqId=undefined&isInternet=1)
- **Saw** 2026-03-10: Văn phòng HĐND và UBND xã Phước Trà, Mua xe ô tô [CHCT, HH] (PL2600051678#FCB4412D). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=558a3290-11e9-4c0d-86e2-5ed3f69710ea)  
  **Predicted** If a published contractor-selection plan lists a transport package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-06-08.  
  **Happened** 2026-03-11, 1 days later: Văn phòng HĐND và UBND xã Phước Trà, mua xe ô tô. [vn:IB2600088158](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=588ad5e4-1907-4cd1-a575-87182cff349e&notifyId=588ad5e4-1907-4cd1-a575-87182cff349e&inputResultId=b562d27e-4bb1-41d7-8704-1746a19fc50d&bidId=12b152d4-65c8-476a-be4d-c42e8df0c279&techReqId=undefined&isInternet=1)

Signals with no tender (false alarms): 2026-03-10 Liên doanh Việt-Nga Vietsovpetro (PL2600052143#D8BE65B6); 2026-03-10 ỦY BAN NHÂN DÂN XÃ TRÀ GIANG (PL2600051535#B6ED58F3); 2026-01-20 Binh đoàn 12 - Tổng công ty Xây dựng Trường Sơn (PL2600014810#5BD02226).
Tenders with no signal (misses): [vn:IB2600622618](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=f20db443-88d8-4b3a-91fa-1dfd8e02cc93&notifyId=f20db443-88d8-4b3a-91fa-1dfd8e02cc93&inputResultId=undefined&bidId=62667bf9-81ba-4541-b44d-c4942d4f4bfd&techReqId=undefined&isInternet=1) 2026-11-28; [vn:IB2600618199](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=67675b92-f2db-4078-848d-ec32c8e03fce&notifyId=67675b92-f2db-4078-848d-ec32c8e03fce&inputResultId=undefined&bidId=1fe6e76b-7869-42d0-b6a4-f42cc31522da&techReqId=undefined&isInternet=1) 2026-11-27; [vn:IB2600619888](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=15446519-2621-47af-b93b-97fc7fe3fc0e&notifyId=15446519-2621-47af-b93b-97fc7fe3fc0e&inputResultId=undefined&bidId=ed1bc560-f021-494f-9701-cb61ff4787ab&techReqId=undefined&isInternet=1) 2026-11-27.

## Earlier claim
- {"where": "lab/cards/vn-contractor-selection-plans-medical-equipment.md", "n_signals": 89, "hit_rate": 0.78, "median_lead_days": 5, "baseline": null, "verdict": "PARTIAL", "text": "78% of 89 medical-equipment plans followed, median lead 5 days, no baseline"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-21 to 2026-11-28; plus lab/corpus_extra/w4pw-vn-notices.jsonl (191935 tenders). Thresholds: lab/bench.py, top of file.

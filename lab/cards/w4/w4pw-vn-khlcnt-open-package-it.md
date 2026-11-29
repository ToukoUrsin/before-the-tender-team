# PARTIAL: Vietnam: planned competitive package -> invitation to bid (it)

**Idea.** The plan lists every package of a project with its method and planned quarter; each package planned for open bidding comes out as an invitation to bid carrying the same plan number and package name.
**Rule.** If a published contractor-selection plan lists a it package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Vietnam National E-Procurement System, contractor-selection plans (KHLCNT)

**Verdict: PARTIAL.** fails: lead time (median 8.0 days (need 30))

| | |
|---|---|
| Signals | 36 in the file, 36 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 89%: 32 of 36 (95% interval 75% to 96%) |
| Baseline 1: same organisations, random days away from the signal's own window | 55% (organisation level; after the signal: 97%; n=36) |
| Baseline 2: matched organisations without the signal | 71% (90 control organisations) |
| Same organisations, same length of time just before the signal | 47% |
| Lift over random days | 1.74 (95% interval 1.29 to 2.34) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.37 (95% interval 1.10 to 1.71) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1 of 33 codes ever seen in a notice |
| Lead time (signal to tender) | median 8.0 days; middle half 6.0 to 20.2; 12% at least 30 days ahead (n=32) |
| Real tenders in scope | 743; caught 34 (4.6%); missed 709 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the invitation to bid
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 36 | 78% (28) | 3.8% (28 of 743) | 2.67 |
| balanced | 90 | 36 | 89% (32) | 4.6% (34 of 743) | 1.74 |
| wide | 180 | 36 | 89% (32) | 4.6% (34 of 743) | 1.49 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 36 scoreable signals (need 30)
- PASS **hit rate**: 89%, 95% interval 75% to 96% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 33 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.74 (95% interval 1.29 to 2.34) over a baseline of 55%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 3.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 8.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-06: before 80% (12 of 15), after 95% (20 of 21)

## Leakage
- Signals with any linked tender: 33. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 3.0%.
- Hits inside 7 days: 9 (28%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 33; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-03-06: before 80% (12 of 15), after 95% (20 of 21). Holds.

## Organisations
- 29 organisations in the signals, 29 found as buyers in the corpus (29 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-11-17: CÔNG TY CỔ PHẦN VIETTEL-CHT, Cung cấp và lắp đặt thiết bị máy chủ loại 2 [DTRR, HH] (PL2500296546#DE92AB91). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=b6d6be74-a816-43b6-8b37-0e619ae36476)  
  **Predicted** If a published contractor-selection plan lists a it package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-02-15.  
  **Happened** 2025-11-25, 8 days later: CÔNG TY CỔ PHẦN VIETTEL-CHT, cung cấp và lắp đặt thiết bị máy chủ loại 2. [vn:IB2500533217](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=dfdeff8f-4a71-453c-960c-9055bcbb11fb&notifyId=dfdeff8f-4a71-453c-960c-9055bcbb11fb&inputResultId=7c887f08-cd73-4a11-8cc9-f4d39e4dd976&bidId=27099831-7b24-4de9-b283-3523a56ad169&techReqId=undefined&isInternet=1)
- **Saw** 2026-02-05: CÔNG TY ĐIỆN LỰC QUẢNG TRỊ, Gói thầu số 19: Mua sắm bản quyền thiết bị và phần mềm [DTRR, HH] (PL2600031791#1E77966A). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=13eda5d0-6713-49e8-b69f-a6aa93139fa3)  
  **Predicted** If a published contractor-selection plan lists a it package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-05-06.  
  **Happened** 2026-03-04, 27 days later: CÔNG TY ĐIỆN LỰC QUẢNG TRỊ, gói thầu số 19: mua sắm bản quyền thiết bị và phần mềm. [vn:IB2600071691](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=84b1aff0-eaae-4b43-96fa-06d049b35c6a&notifyId=84b1aff0-eaae-4b43-96fa-06d049b35c6a&inputResultId=fd32d73f-ccf7-4ff2-bc87-1bf376c8ae72&bidId=a80281e5-1d8e-45b7-8aa3-a56c04264b0b&techReqId=undefined&isInternet=1)
- **Saw** 2026-03-10: Bộ Tư lệnh 86 /Bộ Quốc phòng, Mua sắm trang thiết bị nâng cao năng lực bảo đảm kỹ thuật chuyên sâu [DTRR, HH] (PL2600052763#750747A6). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=03179056-cebb-4bc2-b9ba-baeafdb82e4d)  
  **Predicted** If a published contractor-selection plan lists a it package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-06-08.  
  **Happened** 2026-03-16, 6 days later: Bộ Tư lệnh 86 /Bộ Quốc phòng, mua sắm trang thiết bị nâng cao năng lực bảo đảm kỹ thuật chuyên sâu. [vn:IB2600091587](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=c28e1586-de59-4f42-a7bb-ef98a4d0772d&notifyId=c28e1586-de59-4f42-a7bb-ef98a4d0772d&inputResultId=b3ea318e-4913-49a5-97d5-0ad18bc40533&bidId=4c76e463-095c-42ef-b0ea-fd30ee2b9e28&techReqId=undefined&isInternet=1)
- **Saw** 2026-03-10: Ủy ban Mặt trận Tổ quốc Việt Nam phường Diên Hồng, Mua sắm trang bị thiết bị CNTT phục vụ công tác chuyển đổi số [CHCT, HH] (PL2600051817#A4E63C5F). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=f3cd2761-94eb-409d-ba35-19792ecf8432)  
  **Predicted** If a published contractor-selection plan lists a it package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-06-08.  
  **Happened** 2026-03-30, 20 days later: Ủy ban Mặt trận Tổ quốc Việt Nam phường Diên Hồng, mua sắm trang bị thiết bị cntt phục vụ công tác chuyển đổi số. [vn:IB2600117154](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=b0df64e2-8ffa-41a8-a06c-dd0a977e44d2&notifyId=b0df64e2-8ffa-41a8-a06c-dd0a977e44d2&inputResultId=7c0b70eb-3591-4682-be1b-f5a211327309&bidId=948ce6c3-8416-43db-8f31-11ea5a31f611&techReqId=undefined&isInternet=1)
- **Saw** 2026-03-10: Cục Quản lý chất lượng, Thuê dịch vụ công nghệ thông tin, nâng cấp phần mềm phục vụ kỳ thi tốt nghiệp THPT năm 2026 [DTRR, PTV] (PL2600052193#29E3AA7D). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=a6452c11-2522-42c6-a044-470d929eb46b)  
  **Predicted** If a published contractor-selection plan lists a it package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-06-08.  
  **Happened** 2026-03-13, 3 days later: Cục Quản lý chất lượng, thuê dịch vụ công nghệ thông tin, nâng cấp phần mềm phục vụ kỳ thi tốt nghiệp thpt năm 2026. [vn:IB2600089827](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=d610a6d2-06b6-4b5a-bee5-7e170e5bfe5d&notifyId=d610a6d2-06b6-4b5a-bee5-7e170e5bfe5d&inputResultId=9385f476-6eab-498f-a86f-3a6c6d752b2c&bidId=2f09198d-785d-4701-82e0-79ecdf03f414&techReqId=undefined&isInternet=1)

Signals with no tender (false alarms): 2026-03-10 VĂN PHÒNG ĐẢNG UỶ PHƯỜNG TÂN SƠN NHÌ (PL2600051969#B20BB9B7); 2025-09-16 Báo Lao động (PL2500224052#AC937425); 2025-09-16 Báo Lao động (PL2500224052#E197A271).
Tenders with no signal (misses): [vn:IB2600611391](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=17ad7d1c-ac18-4399-9fe2-0757345644e2&notifyId=17ad7d1c-ac18-4399-9fe2-0757345644e2&inputResultId=undefined&bidId=f5fc6670-d58e-4db7-aa6e-95ad5af6b0d8&techReqId=undefined&isInternet=1) 2026-11-28; [vn:IB2600615901](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=bd9505ac-386e-415a-a577-dcb921bc9bba&notifyId=bd9505ac-386e-415a-a577-dcb921bc9bba&inputResultId=undefined&bidId=aec862ae-aca1-4b32-a4db-b05ebe4587ac&techReqId=undefined&isInternet=1) 2026-11-28; [vn:IB2600618918](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=5e6c1fff-38a2-40d2-ac73-2043e348ef5a&notifyId=5e6c1fff-38a2-40d2-ac73-2043e348ef5a&inputResultId=undefined&bidId=cc15ba0a-5476-4550-992a-fceb96f10da6&techReqId=undefined&isInternet=1) 2026-11-28.

## Earlier claim
- {"where": "lab/cards/vn-contractor-selection-plans-medical-equipment.md", "n_signals": 89, "hit_rate": 0.78, "median_lead_days": 5, "baseline": null, "verdict": "PARTIAL", "text": "78% of 89 medical-equipment plans followed, median lead 5 days, no baseline"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-21 to 2026-11-28; plus lab/corpus_extra/w4pw-vn-notices.jsonl (191935 tenders). Thresholds: lab/bench.py, top of file.

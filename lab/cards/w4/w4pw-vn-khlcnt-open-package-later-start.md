# PARTIAL: Vietnam: planned competitive package whose planned start is 30 days or more ahead -> invitation to bid

**Idea.** The plan lists every package of a project with its method and planned quarter; each package planned for open bidding comes out as an invitation to bid carrying the same plan number and package name.
**Rule.** If a published contractor-selection plan lists a package planned for a competitive method and gives a planned start of contractor selection (first day of the planned month or quarter) at least 30 days after the day the line was published, expect the invitation to bid with the same plan number and package name within 120 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Vietnam National E-Procurement System, contractor-selection plans (KHLCNT)

**Verdict: PARTIAL.** fails: hit rate (15%, 95% interval 7.6% to 26% (lower end must reach 10%))

| | |
|---|---|
| Signals | 55 in the file, 55 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 8 of 55 (95% interval 7.6% to 26%) |
| Baseline 1: same organisations, random days away from the signal's own window | 86% (organisation level; after the signal: 95%; n=55) |
| Baseline 2: matched organisations without the signal | 88% (95 control organisations) |
| Same organisations, same length of time just before the signal | 89% |
| Lift over random days | 1.10 (95% interval 0.97 to 1.25) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.07 (95% interval 0.95 to 1.21) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 21 codes ever seen in a notice |
| Lead time (signal to tender) | median 64.5 days; middle half 21.5 to 76.5; 62% at least 30 days ahead (n=8) |
| Real tenders in scope | 5352; caught 9 (0.2%); missed 5343 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the invitation to bid
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 55 | 13% (7) | 0.1% (8 of 5352) | 1.13 |
| balanced | 120 | 55 | 15% (8) | 0.2% (9 of 5352) | 1.10 |
| wide | 180 | 55 | 18% (10) | 0.2% (11 of 5352) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 55 scoreable signals (need 30)
- FAIL **hit rate**: 15%, 95% interval 7.6% to 26% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 21 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.10 (95% interval 0.97 to 1.25) over a baseline of 86%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 64.5 days (need 30)
- PASS **holds after the cut date**: cut 2026-03-10: before 10% (4 of 40), after 27% (4 of 15)

## Leakage
- Signals with any linked tender: 21. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (12%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 21; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-03-10: before 10% (4 of 40), after 27% (4 of 15). Holds.

## Organisations
- 22 organisations in the signals, 22 found as buyers in the corpus (21 exact name, 0 by name inside name, 1 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-11-04: Ban Quản lý dự án đầu tư xây dựng công trình hạ tầng kỹ thuật và nông nghiệp thành phố Hà Nội, Gói thầu số 24: Bảo hiểm xây dựng và thiết bị [CHCT, PTV] (PL2500279807#F5B747C0). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=83db3a95-6e8a-45b3-adbb-4eb0a79e04ac)  
  **Predicted** If a published contractor-selection plan lists a package planned for a competitive method and gives a planned start of contractor selection (first day of the planned month or quarter) at least 30 days after the day the line was published, expect the invitation to bid with the same plan number and package name within 120 days. Window closes 2026-03-04.  
  **Happened** 2026-01-27, 84 days later: Ban Quản lý dự án đầu tư xây dựng công trình hạ tầng kỹ thuật và nông nghiệp thành phố Hà Nội, gói thầu số 24: bảo hiểm xây dựng và thiết bị. [vn:IB2600025768](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=6579b4af-ac48-42c8-9a96-70258df644e0&notifyId=6579b4af-ac48-42c8-9a96-70258df644e0&inputResultId=aa8bda27-7891-400f-beb3-d2e7fc9851a2&bidId=5463bf92-995f-4236-aa0f-f557ef971602&techReqId=undefined&isInternet=1)
- **Saw** 2026-02-27: Trung tâm cung ứng dịch vụ xã Quảng Đức, Gói thầu số 05: Thi công xây dựng công trình [DTRR, XL] (PL2600043603#5D4B1BFC). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=664df9cc-aba6-43a2-8f4a-0d2894633c3a)  
  **Predicted** If a published contractor-selection plan lists a package planned for a competitive method and gives a planned start of contractor selection (first day of the planned month or quarter) at least 30 days after the day the line was published, expect the invitation to bid with the same plan number and package name within 120 days. Window closes 2026-06-27.  
  **Happened** 2026-05-12, 74 days later: Trung tâm cung ứng dịch vụ xã Quảng Đức, gói thầu số 05: thi công xây dựng công trình. [vn:IB2600202614](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=b5b2fd51-60d4-48ac-b4ec-df6a5241b07d&notifyId=b5b2fd51-60d4-48ac-b4ec-df6a5241b07d&inputResultId=63474cf1-f22e-4b73-a550-299441c7ae98&bidId=77e4a033-6700-45bf-9621-e118bcec4dcc&techReqId=undefined&isInternet=1)
- **Saw** 2026-05-12: CÔNG TY CỔ PHẦN CẢNG NGHỆ TĨNH, XL-05: Thi công xây dựng công trình [DTRR, XL] (PL2600122776#8B58DCCD). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=a4112b05-cebf-458a-9189-991de98daafa)  
  **Predicted** If a published contractor-selection plan lists a package planned for a competitive method and gives a planned start of contractor selection (first day of the planned month or quarter) at least 30 days after the day the line was published, expect the invitation to bid with the same plan number and package name within 120 days. Window closes 2026-09-09.  
  **Happened** 2026-07-15, 64 days later: CÔNG TY CỔ PHẦN CẢNG NGHỆ TĨNH, xl-05: thi công xây dựng công trình. [vn:IB2600371852](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=751a52a4-d376-4ce5-97e1-fb42268642f5&notifyId=751a52a4-d376-4ce5-97e1-fb42268642f5&inputResultId=f1fd61b3-d555-4842-8e4c-d2b55e2762d6&bidId=6586281a-ad43-4ff5-b0b5-72aea9b60d76&techReqId=undefined&isInternet=1)
- **Saw** 2026-05-12: Phòng Kinh tế, Hạ tầng và Đô thị phường Tân Châu, Gói thầu số 08: Thi công xây dựng công trình [DTRR, XL] (PL2600121727#F33CC9B1). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=5966c6eb-f5fe-4367-999d-7c1d8d6ef7dd)  
  **Predicted** If a published contractor-selection plan lists a package planned for a competitive method and gives a planned start of contractor selection (first day of the planned month or quarter) at least 30 days after the day the line was published, expect the invitation to bid with the same plan number and package name within 120 days. Window closes 2026-09-09.  
  **Happened** 2026-05-20, 8 days later: Phòng Kinh tế, Hạ tầng và Đô thị phường Tân Châu, gói thầu số 08: thi công xây dựng công trình. [vn:IB2600219005](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-2-kqmt&id=50196351-44d0-4bb5-a549-05dbeec769c1&notifyId=50196351-44d0-4bb5-a549-05dbeec769c1&inputResultId=undefined&bidId=61bf80c1-aa13-446d-b746-052b068d4f3e&techReqId=undefined&isInternet=1)
- **Saw** 2026-05-12: Phòng Kinh tế, Hạ tầng và Đô thị phường Tân Châu, Gói thầu số 09: Thi công xây dựng công trình [DTRR, XL] (PL2600121603#6202EAFA). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=17167383-8cfe-4f98-9b33-e02ef8bd0ff6)  
  **Predicted** If a published contractor-selection plan lists a package planned for a competitive method and gives a planned start of contractor selection (first day of the planned month or quarter) at least 30 days after the day the line was published, expect the invitation to bid with the same plan number and package name within 120 days. Window closes 2026-09-09.  
  **Happened** 2026-05-14, 2 days later: Phòng Kinh tế, Hạ tầng và Đô thị phường Tân Châu, gói thầu số 09: thi công xây dựng công trình. [vn:IB2600210109](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=58cde2f9-d556-4a7d-a2d9-5f768cbc6362&notifyId=58cde2f9-d556-4a7d-a2d9-5f768cbc6362&inputResultId=cc902a56-0baa-4b8e-8a5a-efdbfb5a7ebb&bidId=fe864dfe-86c9-428e-9794-e621a577e7f2&techReqId=undefined&isInternet=1)

Signals with no tender (false alarms): 2025-09-16 TỔNG CÔNG TY ĐIỆN LỰC MIỀN NAM TNHH (PL2500223092#F6EF6894); 2025-08-21 Ban Quản lý phường An Nhơn (PL2500183769#954CE65E); 2026-01-20 Sở Nông nghiệp và Môi trường Nghệ An (PL2600012622#16C04DD1).
Tenders with no signal (misses): [vn:IB2600608188](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=0bc1abeb-0f3e-4980-8c7d-66056da8b8df&notifyId=0bc1abeb-0f3e-4980-8c7d-66056da8b8df&inputResultId=undefined&bidId=ff0926dc-39ae-440b-9e5f-f4c101c4b030&techReqId=undefined&isInternet=1) 2026-11-28; [vn:IB2600617825](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=236173da-387b-43dd-a86e-ccf6c315982c&notifyId=236173da-387b-43dd-a86e-ccf6c315982c&inputResultId=undefined&bidId=15f012a2-140f-400c-93cb-23fabffda9ff&techReqId=undefined&isInternet=1) 2026-11-28; [vn:IB2600621400](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=6faa24ef-e619-43a7-8aa5-7be234e39346&notifyId=6faa24ef-e619-43a7-8aa5-7be234e39346&inputResultId=undefined&bidId=1c091e05-5da9-4de1-a759-bc8cf2e6aa03&techReqId=undefined&isInternet=1) 2026-11-28.

## Earlier claim
- {"where": "lab/cards/vn-contractor-selection-plans-medical-equipment.md", "n_signals": 89, "hit_rate": 0.78, "median_lead_days": 5, "baseline": null, "verdict": "PARTIAL", "text": "78% of 89 medical-equipment plans followed, median lead 5 days, no baseline"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-21 to 2026-11-28; plus lab/corpus_extra/w4pw-vn-notices.jsonl (191935 tenders). Thresholds: lab/bench.py, top of file.

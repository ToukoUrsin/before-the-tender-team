# PARTIAL: Vietnam: planned competitive package -> invitation to bid (lab)

**Idea.** The plan lists every package of a project with its method and planned quarter; each package planned for open bidding comes out as an invitation to bid carrying the same plan number and package name.
**Rule.** If a published contractor-selection plan lists a lab package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** Vietnam National E-Procurement System, contractor-selection plans (KHLCNT)

**Verdict: PARTIAL.** fails: enough signals (4 scoreable signals (need 30)); fails: the code is not in tenders before the signal (1 of 4 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.14 (95% interval 0.67 to 1.96) over a baseline of 86%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (25% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: holds after the cut date (cut 2026-03-10: before 50% (2 of 4), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))

| | |
|---|---|
| Signals | 4 in the file, 4 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 50%: 2 of 4 (95% interval 15% to 85%) |
| Baseline 1: same organisations, random days away from the signal's own window | 86% (organisation level; after the signal: 100%; n=4) |
| Baseline 2: matched organisations without the signal | 95% (15 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.14 (95% interval 0.67 to 1.96) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.05 (95% interval 0.66 to 1.66) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1 of 4 codes ever seen in a notice |
| Lead time (signal to tender) | median 69.0 days; middle half 60.5 to 77.5; 100% at least 30 days ahead (n=2) |
| Real tenders in scope | 185; caught 2 (1.1%); missed 183 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the invitation to bid
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 4 | 0% (0) | 0% (0 of 185) | 1.31 |
| balanced | 90 | 4 | 50% (2) | 1.1% (2 of 185) | 1.14 |
| wide | 180 | 4 | 50% (2) | 1.1% (2 of 185) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 4 scoreable signals (need 30)
- PASS **hit rate**: 50%, 95% interval 15% to 85% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 1 of 4 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.14 (95% interval 0.67 to 1.96) over a baseline of 86%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 25% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 69.0 days (need 30)
- FAIL **holds after the cut date**: cut 2026-03-10: before 50% (2 of 4), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

## Leakage
- Signals with any linked tender: 4. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 25%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 4; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2026-03-10: before 50% (2 of 4), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published). Not enough signals to say.

## Organisations
- 3 organisations in the signals, 3 found as buyers in the corpus (3 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-12-02: Ban Quản lý các dự án đầu tư cơ sở hạ tầng ưu tiên thành phố Đà Nẵng, 06-ĐKN-TNC: Thí nghiệm cọc khoan nhồi [DTRR, TV] (PL2500318050#B17DC1D3). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=698ce525-1b6a-4df5-8695-6652a02cd201)  
  **Predicted** If a published contractor-selection plan lists a lab package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-03-02.  
  **Happened** 2026-01-23, 52 days later: Ban Quản lý các dự án đầu tư cơ sở hạ tầng ưu tiên thành phố Đà Nẵng, 06-đkn-tnc: thí nghiệm cọc khoan nhồi. [vn:IB2600027949](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=73c91d41-e952-4f00-b740-9a306ab7afaa&notifyId=73c91d41-e952-4f00-b740-9a306ab7afaa&inputResultId=d5554b05-f8bc-42d2-aea6-072b5d45ad61&bidId=e600556c-bd0e-493f-815a-8d8b6c916694&techReqId=96e9d30c-e6c9-45fa-82a5-3f55a34665c1&isInternet=1)
- **Saw** 2026-03-10: Tổng công ty Hạ tầng mạng, Thí nghiệm cọc và kiểm tra chất lượng cọc đại trà [DTRR, PTV] (PL2600051959#8139A8BA). [source](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-plan-project-p&id=9bdb1f14-1e1f-428f-a7c3-68fc69f1a764)  
  **Predicted** If a published contractor-selection plan lists a lab package planned for a competitive method, expect the invitation to bid with the same plan number and package name within 90 days. Window closes 2026-06-08.  
  **Happened** 2026-06-04, 86 days later: Tổng công ty Hạ tầng mạng, thí nghiệm cọc và kiểm tra chất lượng cọc đại trà. [vn:IB2600192916](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-4-kqlcnt&id=010be070-3f7c-4313-a930-4bcd534e460d&notifyId=010be070-3f7c-4313-a930-4bcd534e460d&inputResultId=8e23c806-db45-4e96-887e-2f028e5fc100&bidId=4de7b7b3-5e53-49e2-acdb-afea56bbfee0&techReqId=undefined&isInternet=1)

Signals with no tender (false alarms): 2026-03-10 Tổng công ty Hạ tầng mạng (PL2600051959#3D510B09); 2026-03-10 Vườn quốc gia Xuân Thuỷ (PL2600051704#86A643D5).
Tenders with no signal (misses): [vn:IB2600592831](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=02122063-670d-481b-accb-bba2444f18e1&notifyId=02122063-670d-481b-accb-bba2444f18e1&inputResultId=undefined&bidId=ee9f1da3-aee4-4f2f-b898-79daa5b5d971&techReqId=undefined&isInternet=1) 2026-11-27; [vn:IB2600607619](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=3c2dcd2d-b4a0-4421-9be0-70cfab917f4a&notifyId=3c2dcd2d-b4a0-4421-9be0-70cfab917f4a&inputResultId=undefined&bidId=e11977b9-e904-4d1c-b03f-97440826c431&techReqId=undefined&isInternet=1) 2026-11-26; [vn:IB2600618287](https://muasamcong.mof.gov.vn/web/guest/contractor-selection?p_p_id=egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2&p_p_lifecycle=0&p_p_state=normal&p_p_mode=view&_egpportalcontractorselectionv2_WAR_egpportalcontractorselectionv2_render=detail-v2&type=es-notify-contractor&stepCode=notify-contractor-step-1-tbmt&id=5a9570cc-1b6d-4b19-bd26-4f7325e33cb2&notifyId=5a9570cc-1b6d-4b19-bd26-4f7325e33cb2&inputResultId=undefined&bidId=cf23db4e-92e8-4413-8fff-2fcc22fda75b&techReqId=undefined&isInternet=0) 2026-11-23.

## Earlier claim
- {"where": "lab/cards/vn-contractor-selection-plans-medical-equipment.md", "n_signals": 89, "hit_rate": 0.78, "median_lead_days": 5, "baseline": null, "verdict": "PARTIAL", "text": "78% of 89 medical-equipment plans followed, median lead 5 days, no baseline"}

Corpus: 4,720,359 notices (2,120,847 calls), 2025-04-21 to 2026-11-28; plus lab/corpus_extra/w4pw-vn-notices.jsonl (191935 tenders). Thresholds: lab/bench.py, top of file.

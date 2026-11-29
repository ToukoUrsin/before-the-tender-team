# PARTIAL: Rwanda: procurement-plan line on Umucyo, then the Umucyo tender with the same plan number and description

**Idea.** Every Rwandan public buyer files its yearly procurement plan in Umucyo; the public plan list shows the plan lines, and each tender record carries the plan-line number.
**Rule.** If a line appears on the public Umucyo procurement-plan list, expect an Umucyo tender with the same plan number, financial year and description within 180 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** RPPA Umucyo e-procurement, public procurement-plan list (Wayback Machine captures)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (21 of 150 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.13 (95% interval 1.05 to 1.21) over a baseline of 89%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (13% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: lead time (median 26.0 days (need 30))

| | |
|---|---|
| Signals | 310 in the file, 270 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 113 of 270 (95% interval 36% to 48%) |
| Baseline 1: same organisations, random days away from the signal's own window | 89% (organisation level; after the signal: 100%; n=108) |
| Baseline 2: matched organisations without the signal | 94% (90 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.13 (95% interval 1.05 to 1.21) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.06 (95% interval 1.01 to 1.12) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 21 of 150 codes ever seen in a notice |
| Lead time (signal to tender) | median 26.0 days; middle half 9.0 to 74.0; 47% at least 30 days ahead (n=113) |
| Real tenders in scope | 4822; caught 55 (1.1%); missed 4767 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 280 | 33% (92) | 0.9% (43 of 4822) | 1.19 |
| balanced | 180 | 270 | 42% (113) | 1.1% (55 of 4822) | 1.13 |
| wide | 365 | 230 | 46% (106) | 1.3% (62 of 4822) | 1.05 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 270 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 36% to 48% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 21 of 150 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.13 (95% interval 1.05 to 1.21) over a baseline of 89%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 13% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 26.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-04-21: before 42% (79 of 190), after 42% (34 of 80)

## Leakage
- Signals with any linked tender: 150. Tender on or before the signal (and none after): 20. Same procedure as the signal: 0. Share not ahead: 13%.
- Hits inside 7 days: 21 (19%). Signals dated by an archive copy or an estimate: 310. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 150; already in a notice on or before the signal date: 21; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-04-21: before 42% (79 of 190), after 42% (34 of 80). Holds.

## Organisations
- 76 organisations in the signals, 28 found as buyers in the corpus (14 exact name, 2 by name inside name, 12 by key words, 0 by national id); 48 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-10-21: REAF, P000023/2021/2022/REAF: Provision of supply and installation office furniture (RW-PLAN-P000023/2021/2022-5F3B9F1254AA). [source](https://web.archive.org/web/20211021051803/https://www.umucyo.gov.rw/eb/bpp/selectPageProcurementPlan.do?menuId=EB01010100&leftTopFlag=l)  
  **Predicted** If a line appears on the public Umucyo procurement-plan list, expect an Umucyo tender with the same plan number, financial year and description within 180 days. Window closes 2022-04-19.  
  **Happened** 2021-11-16, 26 days later: Rwanda Elders Advisory Forum (REAF), SUPPLY AND INSTALLATION OFFICE FURNITURE. [umucyo:000005/G/NCB/2021/2022/0109000000](https://www.umucyo.gov.rw/eb/bav/getInvitInfoForGeneralUser.do?tendReferNo=000005%2FG%2FNCB%2F2021%2F2022%2F0109000000&tendStageCd=O)
- **Saw** 2022-05-17: RTDA, P000042/2021/2022/RTDA: Supervision for Upgrading works of Base-Butaro-Kidaho (63Km) road project (RW-PLAN-P000042/2021/2022-8590C1582835). [source](https://web.archive.org/web/20220517045821/https://www.umucyo.gov.rw/eb/bpp/selectPageProcurementPlan.do?menuId=EB01010100&leftTopFlag=t)  
  **Predicted** If a line appears on the public Umucyo procurement-plan list, expect an Umucyo tender with the same plan number, financial year and description within 180 days. Window closes 2022-11-13.  
  **Happened** 2022-05-26, 9 days later: Rwanda Transport Development Agency (RTDA), Consultancy services for supervision of Upgrading works for Base-Butaro-Kidaho road (63Km) project. [umucyo:000005/C/IRT/2021/2022/1802000000](https://www.umucyo.gov.rw/eb/bav/getInvitInfoForGeneralUser.do?tendReferNo=000005%2FC%2FIRT%2F2021%2F2022%2F1802000000&tendStageCd=O)
- **Saw** 2023-02-05: RBC, P000153/2022/2023/RBC: Maintenance And Repairs Anesthesia Machines (RW-PLAN-P000153/2022/2023-2E2AAE3C33AD). [source](https://web.archive.org/web/20230205143539/https://www.umucyo.gov.rw/eb/bpp/selectPageProcurementPlan.do?menuId=EB01010100&leftTopFlag=t)  
  **Predicted** If a line appears on the public Umucyo procurement-plan list, expect an Umucyo tender with the same plan number, financial year and description within 180 days. Window closes 2023-08-04.  
  **Happened** 2023-05-29, 113 days later: RWANDA BIO-MEDICAL CENTER(RBC), COMPREHENSIVE MAINTENANCE AND REPAIR OF ANAESTHESIA MACHINES IN DIFFERENT PUBLIC HEALTH FACILITIES. [umucyo:000018/NC/NCB/2022/2023/1605000000](https://www.umucyo.gov.rw/eb/bav/getInvitInfoForGeneralUser.do?tendReferNo=000018%2FNC%2FNCB%2F2022%2F2023%2F1605000000&tendStageCd=O)
- **Saw** 2024-04-21: RAB, P000111/2023/2024/RAB: Purchase of small agricultural machine/mini power tiller and accessories (RW-PLAN-P000111/2023/2024-3F53139126B1). [source](https://web.archive.org/web/20240421094416/https://www.umucyo.gov.rw/eb/bpp/selectPageProcurementPlan.do?menuId=EB01010100&leftTopFlag=t)  
  **Predicted** If a line appears on the public Umucyo procurement-plan list, expect an Umucyo tender with the same plan number, financial year and description within 180 days. Window closes 2024-10-18.  
  **Happened** 2024-04-25, 4 days later: Rwanda Agricultural and Animal Development Board (RAB), Purchase of small agricultural machine/mini power tiller and accessories. [umucyo:000043/G/NCB/2023/2024/0901000000](https://www.umucyo.gov.rw/eb/bav/getInvitInfoForGeneralUser.do?tendReferNo=000043%2FG%2FNCB%2F2023%2F2024%2F0901000000&tendStageCd=O)
- **Saw** 2024-06-10: rcs, P000127/2024/2025/rcs: Acquisition of Cement for RCS HQS and correctional facilities (RW-PLAN-P000127/2024/2025-FA859B07E504). [source](https://web.archive.org/web/20240610064450/https://www.umucyo.gov.rw/eb/bpp/selectPageProcurementPlan.do)  
  **Predicted** If a line appears on the public Umucyo procurement-plan list, expect an Umucyo tender with the same plan number, financial year and description within 180 days. Window closes 2024-12-07.  
  **Happened** 2024-08-23, 74 days later: Rwanda Correctional Services (RCS), Acquisition of Cement for RCS HQS and correctional facilities. [umucyo:000033/G/NCB/2024/2025/0702000000](https://www.umucyo.gov.rw/eb/bav/getInvitInfoForGeneralUser.do?tendReferNo=000033%2FG%2FNCB%2F2024%2F2025%2F0702000000&tendStageCd=O)

Signals with no tender (false alarms): 2020-10-01 MINAFFET (RW-PLAN-P000039/2020/2021-FC49A018ED11); 2022-06-21 rcs (RW-PLAN-P000467/2022/2023-D346C782C873); 2023-12-07 RDB (RW-PLAN-P000146/2023/2024-DF27E4B94ED6).
Tenders with no signal (misses): [umucyo:000003/G/NCB/2025/2026/0106000000](https://www.umucyo.gov.rw/eb/bav/getInvitInfoForGeneralUser.do?tendReferNo=000003%2FG%2FNCB%2F2025%2F2026%2F0106000000&tendStageCd=O) 2026-04-30; [umucyo:000004/NC/NCB/2025/2026/0900000000](https://www.umucyo.gov.rw/eb/bav/getInvitInfoForGeneralUser.do?tendReferNo=000004%2FNC%2FNCB%2F2025%2F2026%2F0900000000&tendStageCd=O) 2026-04-30; [umucyo:000006/NC/NCB/2025/2026/0106000000](https://www.umucyo.gov.rw/eb/bav/getInvitInfoForGeneralUser.do?tendReferNo=000006%2FNC%2FNCB%2F2025%2F2026%2F0106000000&tendStageCd=O) 2026-04-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-07-18 to 2026-05-01; plus lab/corpus_extra/w4ca-rw-umucyo-plan.jsonl (41804 tenders). Thresholds: lab/bench.py, top of file.

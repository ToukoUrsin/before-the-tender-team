# PARTIAL: UK: fire safety enforcement, prohibition or alterations notice on a public body or social landlord -> fire safety notice from the same body

**Idea.** When a fire and rescue service serves a statutory fire safety notice on a council, NHS body, university, school trust or housing association, that body has to fix the building, so a fire safety tender (fire doors, compartmentation, alarms, risk assessments) should follow.
**Rule.** If a fire and rescue service serves a fire safety notice on a public body or social landlord, expect a notice (open call, planning notice or award) from that body whose title names fire doors, alarms, compartmentation, fire stopping, fire safety, fire risk assessments, sprinklers or emergency lighting within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** NFCC national enforcement register (9,220 notices of 45 fire and rescue services, read 28 Nov 2026)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 0.96 (95% interval 0.54 to 1.69) over a baseline of 34%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 69 in the file, 46 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 15 of 46 (95% interval 21% to 47%) |
| Baseline 1: same organisations, random days away from the signal's own window | 34% (organisation level; after the signal: 33%; n=46) |
| Baseline 2: matched organisations without the signal | 0% (15 control organisations) |
| Same organisations, same length of time just before the signal | 35% |
| Lift over random days | 0.96 (95% interval 0.54 to 1.69) |
| Lift over matched organisations | 31.00 (95% interval 1.91 to 503.22) |
| Lead time (signal to tender) | median 52.0 days; middle half 33.0 to 131.0; 80% at least 30 days ahead (n=15) |
| Real tenders in scope | 256; caught 62 (24%); missed 194 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 52 | 23% (12) | 11% (29 of 256) | 1.18 |
| balanced | 365 | 46 | 33% (15) | 24% (62 of 256) | 0.96 |
| wide | 540 | 34 | 41% (14) | 31% (79 of 256) | 0.88 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 46 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 21% to 47% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.96 (95% interval 0.54 to 1.69) over a baseline of 34%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 31.00 (95% interval 1.91 to 503.22) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 52.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-01: before 31% (10 of 32), after 36% (5 of 14)

## Leakage
- Signals with any linked tender: 22. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (20%). Signals dated by an archive copy or an estimate: 69. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-05-01: before 31% (10 of 32), after 36% (5 of 14). Holds.

## Organisations
- 50 organisations in the signals, 39 found as buyers in the corpus (34 exact name, 1 by name inside name, 4 by key words, 0 by national id); 11 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-05-09: Flagship Housing Group Ltd, Enforcement notice under the Fire Safety Order, purpose built flats >= 4 floors, GOSFORD HEIGHTS, 47, GOSFORD ROAD, BECCLES, SUFFOLK, NR34 9SP (Suffolk Fire and Rescue Service); issued 2023-04-11; 1 notice(s) to this body that day. [source](https://nfcc.org.uk/our-services/enforcement-register/)  
  **Predicted** If a fire and rescue service serves a fire safety notice on a public body or social landlord, expect a notice (open call, planning notice or award) from that body whose title names fire doors, alarms, compartmentation, fire stopping, fire safety, fire risk assessments, sprinklers or emergency lighting within 365 days. Window closes 2024-05-08.  
  **Happened** 2023-05-12, 3 days later: Flagship Housing Group Ltd, Maintenance Service and Repairs for Fire Safety Systems, Door Entry, Warden Call and CCTV. [cf:ocds-b5fd17-c7b351db-4258-4ab5-ac7a-c891cca7b987](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-c7b351db-4258-4ab5-ac7a-c891cca7b987)
- **Saw** 2024-09-30: Powys County Council, Alterations notice under the Fire Safety Order, school, YSGOL ROBERT OWEN (CEDEWAIN), PLANTATION LANE, NEWTOWN, SY16 1LH (Mid and West Wales Fire and Rescue Service); issued 2024-09-02; 1 notice(s) to this body that day. [source](https://nfcc.org.uk/our-services/enforcement-register/)  
  **Predicted** If a fire and rescue service serves a fire safety notice on a public body or social landlord, expect a notice (open call, planning notice or award) from that body whose title names fire doors, alarms, compartmentation, fire stopping, fire safety, fire risk assessments, sprinklers or emergency lighting within 365 days. Window closes 2025-09-30.  
  **Happened** 2025-01-16, 108 days later: Powys County Council, Fire Safety Compliance Inspection, Servicing and Remedials for Corporate Buildings across the County of Powys. [wales:ocds-kuma6s-135682](https://www.sell2wales.gov.wales/search/show/search_view.aspx?ID=FEB466116)
- **Saw** 2025-04-01: Pembrokeshire County Council, Enforcement notice under the Fire Safety Order, care home, HILLSIDE CARE HOME, TROED-Y-RHIW, GOODWICK, SA64 0AU (Mid and West Wales Fire and Rescue Service); issued 2025-03-04; 1 notice(s) to this body that day. [source](https://nfcc.org.uk/our-services/enforcement-register/)  
  **Predicted** If a fire and rescue service serves a fire safety notice on a public body or social landlord, expect a notice (open call, planning notice or award) from that body whose title names fire doors, alarms, compartmentation, fire stopping, fire safety, fire risk assessments, sprinklers or emergency lighting within 365 days. Window closes 2026-04-01.  
  **Happened** 2025-05-23, 52 days later: Pembrokeshire County Council, Servicing of Alarms, Emergency Lighting, Access Control &CCTV. [fts:ocds-h6vhtk-05224a](https://www.find-tender.service.gov.uk/Notice/026249-2025)
- **Saw** 2025-07-15: ClwydAlyn Housing Limited, Alterations notice under the Fire Safety Order, hmo, NEUADD MALDWYN, SEVERN ROAD, WELSHPOOL, POWYS, SY21 7AS (Mid and West Wales Fire and Rescue Service); issued 2025-06-17; 1 notice(s) to this body that day. [source](https://nfcc.org.uk/our-services/enforcement-register/)  
  **Predicted** If a fire and rescue service serves a fire safety notice on a public body or social landlord, expect a notice (open call, planning notice or award) from that body whose title names fire doors, alarms, compartmentation, fire stopping, fire safety, fire risk assessments, sprinklers or emergency lighting within 365 days. Window closes 2026-07-15.  
  **Happened** 2026-03-06, 234 days later: ClwydAlyn Housing Limited, Fire Suppression Servicing and Repairs. [fts:ocds-h6vhtk-060398](https://www.find-tender.service.gov.uk/Notice/020588-2026)
- **Saw** 2025-10-07: Southampton City Council, Enforcement notice under the Fire Safety Order, purpose built flats >= 4 floors, Wyndham Court Commercial Road Southampton, SO15 1GT (Hampshire and Isle of Wight Fire and Rescue Service); issued 2025-09-09; 2 notice(s) to this body that day. [source](https://nfcc.org.uk/our-services/enforcement-register/)  
  **Predicted** If a fire and rescue service serves a fire safety notice on a public body or social landlord, expect a notice (open call, planning notice or award) from that body whose title names fire doors, alarms, compartmentation, fire stopping, fire safety, fire risk assessments, sprinklers or emergency lighting within 365 days. Window closes 2026-10-07.  
  **Happened** 2025-11-07, 31 days later: Southampton City Council, Fire Risk Assessments. [cf:ocds-b5fd17-7a206802-cb5b-4d5f-977f-d307a3132d96](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-7a206802-cb5b-4d5f-977f-d307a3132d96)

Signals with no tender (false alarms): 2023-04-01 Harlow District Council; 2024-07-31 Onward Group Ltd; 2025-02-25 Kent Community Health NHS Foundation Trust.
Tenders with no signal (misses): [fts:ocds-h6vhtk-05fea6](https://www.find-tender.service.gov.uk/Notice/069359-2026) 2026-11-25; [fts:ocds-h6vhtk-06ee10](https://www.find-tender.service.gov.uk/Notice/111353-2026) 2026-11-24; [fts:ocds-h6vhtk-07b5ee](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-07b5ee) 2026-11-05.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-12-25 to 2026-11-25; plus lab/corpus_extra/w4sa-uk-nfcc-bodies-fire-notices.jsonl (281 tenders). Thresholds: lab/bench.py, top of file.

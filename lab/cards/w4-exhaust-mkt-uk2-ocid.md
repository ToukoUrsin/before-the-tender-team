# PROVEN: UK: preliminary market engagement notices (Find a Tender UK2), same procurement

**Idea.** A UK buyer that wants to talk to the market before buying publishes a preliminary market engagement notice; the tender notice later appears under the same procurement identifier. It is the same procurement, like a prior notice, but it is outside TED.
**Rule.** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender, OCDS bulk files of the Open Contracting Data Registry (publication 41); the same data is in the Find a Tender OCDS API (no key, Open Government Licence v3.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 12887 in the file, 5437 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 2257 of 5437 (95% interval 40% to 43%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 81% (180 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.20 (95% interval 1.18 to 1.21) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1619 of 5740 codes ever seen in a notice |
| Lead time (signal to tender) | median 99.0 days; middle half 50.0 to 173.0; 87% at least 30 days ahead (n=2257) |
| Real tenders in scope | 21456; caught 4190 (20%); missed 17266 |
| Of those in Viran's dataset | 155 in scope, 7 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 8997 | 31% (2826) | 16% (3472 of 21456) | 1.06 |
| balanced | 365 | 5437 | 42% (2257) | 20% (4190 of 21456) | n/a |
| wide | 540 | 1818 | 44% (803) | 20% (4281 of 21456) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5437 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 40% to 43% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 97 of 4443 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 99.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-10: before 43% (1633 of 3836), after 39% (624 of 1601)

## Leakage
- Signals with any linked tender: 4443. Tender on or before the signal (and none after): 97. Same procedure as the signal: 0. Share not ahead: 2.2%.
- Hits inside 7 days: 46 (2.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 5740; already in a notice on or before the signal date: 1619; only ever in awards, direct awards or prior notices (no call): 1297.

## Out of time
- cut 2025-09-10: before 43% (1633 of 3836), after 39% (624 of 1601). Holds.

## Organisations
- 1746 organisations in the signals, 1745 found as buyers in the corpus (1745 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-04-22: Cyngor Gwynedd, Supported Living Tender for an Individual with Physical Disability within the Caernarfon Area | CPV 85000000 (OCDS-H6VHTK-05058E). [source](https://www.find-tender.service.gov.uk/Notice/016207-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-04-22.  
  **Happened** 2025-05-16, 24 days later: Cyngor Gwynedd, Supported Living Tender for an Individual with Physical Disability within the Caernarfon Area. [FTS-022022-2025](https://www.find-tender.service.gov.uk/Notice/022022-2025)
- **Saw** 2025-05-28: LEIDOS SUPPLY, LIMITED, LSL/DC/0204 - The Supply of Hearing Protection - Tender Notice | CPV 33185000 33185100 35113000 35820000 37320000 35000000 (OCDS-H6VHTK-0527E8). [source](https://www.find-tender.service.gov.uk/Notice/028091-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-05-28.  
  **Happened** 2026-02-06, 254 days later: LEIDOS SUPPLY, LIMITED, LSL/DC/0204 - The Supply of Hearing Protection - Tender Notice. [FTS-011037-2026](https://www.find-tender.service.gov.uk/Notice/011037-2026)
- **Saw** 2025-06-10: LEIDOS SUPPLY, LIMITED, The Development & Supply of Knee Mounted Service Boots | CPV 18815000 (OCDS-H6VHTK-054630). [source](https://www.find-tender.service.gov.uk/Notice/031320-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-06-10.  
  **Happened** 2025-07-30, 50 days later: LEIDOS SUPPLY, LIMITED, The Development & Supply of Knee Mounted Service Boots. [FTS-044351-2025](https://www.find-tender.service.gov.uk/Notice/044351-2025)
- **Saw** 2025-06-11: HERTS FOR LEARNING LIMITED, HFL Education - IT Hardware, Equipment, Peripherals, and End of Life Disposal Services Framework | CPV 30200000 (OCDS-H6VHTK-0546FF). [source](https://www.find-tender.service.gov.uk/Notice/031650-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-06-11.  
  **Happened** 2025-12-01, 173 days later: HERTS FOR LEARNING LIMITED, HFL Education - IT Hardware, Equipment, Peripherals, and End of Life Disposal Services Framework. [FTS-078481-2025](https://www.find-tender.service.gov.uk/Notice/078481-2025)
- **Saw** 2025-07-24: Norfolk County Council, Housing with Care Transformation Norfolk | CPV 85310000 (OCDS-H6VHTK-05650D). [source](https://www.find-tender.service.gov.uk/Notice/042578-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-07-24.  
  **Happened** 2025-10-31, 99 days later: Norfolk County Council, Housing with Care Transformation Norfolk. [FTS-070019-2025](https://www.find-tender.service.gov.uk/Notice/070019-2025)

Signals with no tender (false alarms): 2025-02-24 Kent County Council (OCDS-H6VHTK-04E799); 2025-06-05 Leicester City Council (OCDS-H6VHTK-054395); 2025-09-03 Caerphilly County Borough Council (OCDS-H6VHTK-059384).
Tenders with no signal (misses): [FTS-112273-2026](https://www.find-tender.service.gov.uk/Notice/112273-2026) 2026-11-26; [FTS-112171-2026](https://www.find-tender.service.gov.uk/Notice/112171-2026) 2026-11-26; [FTS-112198-2026](https://www.find-tender.service.gov.uk/Notice/112198-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/w4-exhaust-mkt-uk-fts.jsonl (77378 tenders). Thresholds: lab/bench.py, top of file.

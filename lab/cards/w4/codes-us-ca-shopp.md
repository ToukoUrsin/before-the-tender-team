# PARTIAL: California: SHOPP project EA number, then the Caltrans advertisement under the same contract number

**Idea.** California prints every programmed highway repair project in the SHOPP book with its district and EA number; the construction contract is advertised under district-EA plus the digit 4.
**Rule.** If a project is printed in the adopted SHOPP with its district and EA, expect the Caltrans advertisement numbered district-EA + "4" within 730 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** California SHOPP documents 2022 and 2024 (California Transportation Commission, PDF)

**Verdict: PARTIAL.** fails: holds after the cut date (cut 2022-04-03: before 26% (177 of 689), after 10% (35 of 350))

| | |
|---|---|
| Signals | 1039 in the file, 1039 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 20%: 212 of 1039 (95% interval 18% to 23%) |
| Baseline 1: same organisations, random days away from the signal's own window | 100% (organisation level; after the signal: 100%; n=999) |
| Baseline 2: matched organisations without the signal | 53% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 1.00 to 1.00) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.88 (95% interval 1.77 to 1.99) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 523 codes ever seen in a notice |
| Lead time (signal to tender) | median 498.0 days; middle half 435.0 to 603.0; 100% at least 30 days ahead (n=212) |
| Real tenders in scope | 545; caught 212 (39%); missed 333 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1039 | 3.1% (32) | 5.9% (32 of 545) | 1.00 |
| balanced | 730 | 1039 | 20% (212) | 39% (212 of 545) | 1.00 |
| wide | 1095 | 689 | 42% (290) | 65% (354 of 545) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1039 scoreable signals (need 30)
- PASS **hit rate**: 20%, 95% interval 18% to 23% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 523 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.00 (95% interval 1.00 to 1.00) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 498.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-04-03: before 26% (177 of 689), after 10% (35 of 350)

## Leakage
- Signals with any linked tender: 523. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 1039. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 523; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2022-04-03: before 26% (177 of 689), after 10% (35 of 350). Does not hold.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-03: California Department of Transportation, Route 111, Imperial County: In and near Brawley, from Jasper Road to Niland Creek Bridge; also on Route 78 from 8th Street to Ben Hulse Highway (PM R12.9/15.5). Install upgrade facilities to Americans (CALTRANS-EA-11-43030). [source](https://web.archive.org/web/20220403104759/https://catc.ca.gov/-/media/ctc-media/documents/programs/shopp/2022-shopp-document-final-epost-20220329.pdf#page=155)  
  **Predicted** If a project is printed in the adopted SHOPP with its district and EA, expect the Caltrans advertisement numbered district-EA + "4" within 730 days. Window closes 2024-04-02.  
  **Happened** 2023-08-14, 498 days later: California Department of Transportation, 11-430304 Install rumble strips, upgrade guardrail and facilities.. [caltrans:11-430304](https://cdotprod.service-now.com/des?id=cc_advertisement_details&ad_id=11-430304)
- **Saw** 2022-04-03: California Department of Transportation, Route 201, Tulare County: Near Kingsburg, from east of Madsen Avenue to Road 56. Install centerline rumble strips, replace Transportation Management System (TMS) elements markings, and roadside signs. (CALTRANS-EA-06-1A540). [source](https://web.archive.org/web/20220403104759/https://catc.ca.gov/-/media/ctc-media/documents/programs/shopp/2022-shopp-document-final-epost-20220329.pdf#page=473)  
  **Predicted** If a project is printed in the adopted SHOPP with its district and EA, expect the Caltrans advertisement numbered district-EA + "4" within 730 days. Window closes 2024-04-02.  
  **Happened** 2023-06-12, 435 days later: California Department of Transportation, 06-1A5404 Install rumble strip, pavement delineation and TMS system.. [caltrans:06-1A5404](https://cdotprod.service-now.com/des?id=cc_advertisement_details&ad_id=06-1A5404)
- **Saw** 2022-04-03: California Department of Transportation, Route 280, San Mateo County: In and near Woodside, South San locations. Apply polyester concrete overlay to bridge decks. (Bridge Deck Preservation) (CALTRANS-EA-04-3W550). [source](https://web.archive.org/web/20220403104759/https://catc.ca.gov/-/media/ctc-media/documents/programs/shopp/2022-shopp-document-final-epost-20220329.pdf#page=402)  
  **Predicted** If a project is printed in the adopted SHOPP with its district and EA, expect the Caltrans advertisement numbered district-EA + "4" within 730 days. Window closes 2024-04-02.  
  **Happened** 2023-11-27, 603 days later: California Department of Transportation, 04-3W5504 Polyester concrete overlay and replace joint seals.. [caltrans:04-3W5504](https://cdotprod.service-now.com/des?id=cc_advertisement_details&ad_id=04-3W5504)
- **Saw** 2022-04-03: California Department of Transportation, Route 101, Mendocino County: Near Laytonville, Legget, and Piercy, from 0.8 mile south of Old Sherwood Road to 0.7 mile north of Piercy Separation (Route 271). Replace and (CALTRANS-EA-01-48400). [source](https://web.archive.org/web/20220403104759/https://catc.ca.gov/-/media/ctc-media/documents/programs/shopp/2022-shopp-document-final-epost-20220329.pdf#page=250)  
  **Predicted** If a project is printed in the adopted SHOPP with its district and EA, expect the Caltrans advertisement numbered district-EA + "4" within 730 days. Window closes 2024-04-02.  
  **Happened** 2023-02-13, 316 days later: California Department of Transportation, 01-484004 Trenchless WSP culvert, RSP and CSP.. [caltrans:01-484004](https://cdotprod.service-now.com/des?id=cc_advertisement_details&ad_id=01-484004)
- **Saw** 2022-04-03: California Department of Transportation, Route 395, Inyo County: Near Independence, at the Independence Maintenance Station 2022-23 (655 North Edwards Street). Construct new equipment canopy, water tank, improvements. (CALTRANS-EA-09-37950). [source](https://web.archive.org/web/20220403104759/https://catc.ca.gov/-/media/ctc-media/documents/programs/shopp/2022-shopp-document-final-epost-20220329.pdf#page=159)  
  **Predicted** If a project is printed in the adopted SHOPP with its district and EA, expect the Caltrans advertisement numbered district-EA + "4" within 730 days. Window closes 2024-04-02.  
  **Happened** 2024-01-16, 653 days later: California Department of Transportation, 09-379504 Construct building and place HMA.. [caltrans:09-379504](https://cdotprod.service-now.com/des?id=cc_advertisement_details&ad_id=09-379504)

Signals with no tender (false alarms): 2022-04-03 California Department of Transportation (CALTRANS-EA-01-0A111); 2022-04-03 California Department of Transportation (CALTRANS-EA-06-0Y150); 2024-05-25 California Department of Transportation (CALTRANS-EA-02-0J710).
Tenders with no signal (misses): [caltrans:10-1Q5204](https://cdotprod.service-now.com/des?id=cc_advertisement_details&ad_id=10-1Q5204) 2026-11-23; [caltrans:01-0M1204](https://cdotprod.service-now.com/des?id=cc_advertisement_details&ad_id=01-0M1204) 2026-11-16; [caltrans:02-0J5404](https://cdotprod.service-now.com/des?id=cc_advertisement_details&ad_id=02-0J5404) 2026-11-16.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-06-18 to 2026-11-23; plus lab/corpus_extra/w4ca-us-ca-shopp.jsonl (679 tenders). Thresholds: lab/bench.py, top of file.

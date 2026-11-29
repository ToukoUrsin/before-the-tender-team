# PROVEN: UK: preliminary market engagement notices (Find a Tender UK2), same procurement (it only)

**Idea.** A UK buyer that wants to talk to the market before buying publishes a preliminary market engagement notice; the tender notice later appears under the same procurement identifier. It is the same procurement, like a prior notice, but it is outside TED.
**Rule.** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Find a Tender, OCDS bulk files of the Open Contracting Data Registry (publication 41); the same data is in the Find a Tender OCDS API (no key, Open Government Licence v3.0)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1883 in the file, 717 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 24%: 174 of 717 (95% interval 21% to 28%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 77% (319 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 1.24 (95% interval 1.19 to 1.29) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 164 of 516 codes ever seen in a notice |
| Lead time (signal to tender) | median 108.0 days; middle half 54.2 to 206.8; 88% at least 30 days ahead (n=174) |
| Real tenders in scope | 13160; caught 322 (2.5%); missed 12838 |
| Of those in Viran's dataset | 97 in scope, 0 caught |

## What to tune: how long we wait for the tender notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1240 | 16% (203) | 1.9% (250 of 13160) | 1.04 |
| balanced | 365 | 717 | 24% (174) | 2.5% (322 of 13160) | n/a |
| wide | 540 | 234 | 29% (68) | 2.5% (330 of 13160) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 717 scoreable signals (need 30)
- PASS **hit rate**: 24%, 95% interval 21% to 28% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 14 of 350 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 4.0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 108.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-08: before 27% (135 of 503), after 18% (39 of 214)

## Leakage
- Signals with any linked tender: 350. Tender on or before the signal (and none after): 14. Same procedure as the signal: 0. Share not ahead: 4.0%.
- Hits inside 7 days: 4 (2.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 516; already in a notice on or before the signal date: 164; only ever in awards, direct awards or prior notices (no call): 166.

## Out of time
- cut 2025-09-08: before 27% (135 of 503), after 18% (39 of 214). Holds.

## Organisations
- 665 organisations in the signals, 664 found as buyers in the corpus (664 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-06: Hampshire County Council, SUPPLY, INSTALLATION, COMMISSIONING AND MAINTENANCE OF REAL TIME PASSENGER INFORMATION (RTPI) SYSTEMS TO HAMPSHIRE COUNTY COUNCIL AND OTHER PARTICIPATING AUTHORITIES | CPV 48813200 45233293 45316210 48800000 50000000 (OCDS-H6VHTK-04EA09). [source](https://www.find-tender.service.gov.uk/Notice/008166-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-03-06.  
  **Happened** 2025-04-29, 54 days later: Hampshire County Council, SUPPLY, INSTALLATION, COMMISSIONING AND MAINTENANCE OF REAL TIME PASSENGER INFORMATION (RTPI) SYSTEMS TO HAMPSHIRE COUNTY COUNCIL AND OTHER PARTICIPATING AUTHORITIES. [FTS-017708-2025](https://www.find-tender.service.gov.uk/Notice/017708-2025)
- **Saw** 2025-03-18: HM Treasury, Provision of Services for HM Treasury for a Pilot Digital Gilt Instrument (DIGIT) issuance | CPV 48000000 66150000 72000000 (OCDS-H6VHTK-04EE43). [source](https://www.find-tender.service.gov.uk/Notice/009813-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-03-18.  
  **Happened** 2025-10-07, 203 days later: HM Treasury, Provision of Services for HM Treasury for a Pilot Digital Gilt Instrument (DIGIT) issuance. [FTS-062967-2025](https://www.find-tender.service.gov.uk/Notice/062967-2025)
- **Saw** 2025-04-01: NHS GLOUCESTERSHIRE INTEGRATED CARE BOARD, All-Age Continuing Care (AACC) Digital System to NHS Gloucestershire Integrated Care Board | CPV 72000000 (OCDS-H6VHTK-04FB9A). [source](https://www.find-tender.service.gov.uk/Notice/012365-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-04-01.  
  **Happened** 2025-07-18, 108 days later: NHS GLOUCESTERSHIRE INTEGRATED CARE BOARD, All-Age Continuing Care (AACC) Digital System to NHS Gloucestershire Integrated Care Board. [FTS-041286-2025](https://www.find-tender.service.gov.uk/Notice/041286-2025)
- **Saw** 2025-05-29: Nuclear Restoration Services Limited, Enterprise Asset Management (EAM) -  System | CPV 72000000 72322000 (OCDS-H6VHTK-0519F9). [source](https://www.find-tender.service.gov.uk/Notice/028569-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-05-29.  
  **Happened** 2025-06-26, 28 days later: Nuclear Restoration Services Limited, Enterprise Asset Management (EAM) -  System. [FTS-035383-2025](https://www.find-tender.service.gov.uk/Notice/035383-2025)
- **Saw** 2025-06-26: Durham County Council, Choice Based Lettings (CBL), Housing Register and Homelessness System | CPV 48100000 (OCDS-H6VHTK-055453). [source](https://www.find-tender.service.gov.uk/Notice/035468-2025)  
  **Predicted** If a UK buyer publishes a preliminary market engagement notice (UK2), expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days. Window closes 2026-06-26.  
  **Happened** 2026-03-09, 256 days later: Durham County Council, Choice Based Lettings (CBL), Housing Register and Homelessness System. [FTS-020692-2026](https://www.find-tender.service.gov.uk/Notice/020692-2026)

Signals with no tender (false alarms): 2025-03-04 Department for Energy Security & Net Zero (OCDS-H6VHTK-04E929); 2025-06-09 ORDNANCE SURVEY LIMITED (OCDS-H6VHTK-05459E); 2025-09-04 Knowsley Council (OCDS-H6VHTK-05945B).
Tenders with no signal (misses): [FTS-112273-2026](https://www.find-tender.service.gov.uk/Notice/112273-2026) 2026-11-26; [FTS-112188-2026](https://www.find-tender.service.gov.uk/Notice/112188-2026) 2026-11-26; [FTS-112244-2026](https://www.find-tender.service.gov.uk/Notice/112244-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2025-02-24 to 2026-11-26; plus lab/corpus_extra/w4-exhaust-mkt-uk-fts.jsonl (77378 tenders). Thresholds: lab/bench.py, top of file.

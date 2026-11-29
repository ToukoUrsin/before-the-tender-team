# PARTIAL: UK: the buyer advertises for a design team or adviser for a named project, then the works or supply call

**Idea.** The call for the adviser is the earliest public trace: the buyer is still looking for its design team.
**Rule.** If a UK buyer publishes a CALL for an adviser contract (design team, project or cost manager, study, procurement or legal adviser) whose title names a project, expect a works or supply call from the same buyer whose title repeats the project name within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Contracts Finder (UK national low-value register), OCDS

**Verdict: PARTIAL.** fails: hit rate (8.2%, 95% interval 6.8% to 10.0% (lower end must reach 10%)); fails: holds after the cut date (cut 2022-01-01: before 10% (75 of 742), after 4.7% (19 of 401))

| | |
|---|---|
| Signals | 1867 in the file, 1143 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 8.2%: 94 of 1143 (95% interval 6.8% to 10.0%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.3% (organisation level; after the signal: 8.2%; n=1143) |
| Baseline 2: matched organisations without the signal | 0% (533 control organisations) |
| Same organisations, same length of time just before the signal | 4.1% |
| Lift over random days | 3.59 (95% interval 2.35 to 5.48) |
| Lift over matched organisations | 189.00 (95% interval 11.75 to 3040.33) |
| Lead time (signal to tender) | median 299.0 days; middle half 182.2 to 442.5; 97% at least 30 days ahead (n=94) |
| Real tenders in scope | 51158; caught 144 (0.3%); missed 51014 |
| Of those in Viran's dataset | 32 in scope, 0 caught |

## What to tune: how specific the project name must be (score of its rare words: 1, 2 or 3+)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 518 | 7.3% (38) | 0.1% (62 of 51158) | 5.93 |
| balanced | 0.66 | 1143 | 8.2% (94) | 0.3% (144 of 51158) | 3.59 |
| wide | 0.33 | 1747 | 10% (176) | 0.5% (268 of 51158) | 3.16 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1143 scoreable signals (need 30)
- FAIL **hit rate**: 8.2%, 95% interval 6.8% to 10.0% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.59 (95% interval 2.35 to 5.48) over a baseline of 2.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 189.00 (95% interval 11.75 to 3040.33) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 299.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-01-01: before 10% (75 of 742), after 4.7% (19 of 401)

## Leakage
- Signals with any linked tender: 177. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (1.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-01-01: before 10% (75 of 742), after 4.7% (19 of 401). Does not hold.

## Organisations
- 726 organisations in the signals, 693 found as buyers in the corpus (681 exact name, 10 by name inside name, 2 by key words, 0 by national id); 33 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2017-03-31: Royal Armouries, 'Wayfinder' Project - Design Consultancy (CF:DBF4063C-566F-40DB-B99C-00F227F57632). [source](https://www.contractsfinder.service.gov.uk/Notice/dbf4063c-566f-40db-b99c-00f227f57632)  
  **Predicted** If a UK buyer publishes a CALL for an adviser contract (design team, project or cost manager, study, procurement or legal adviser) whose title names a project, expect a works or supply call from the same buyer whose title repeats the project name within 730 days. Window closes 2019-03-31.  
  **Happened** 2017-09-28, 181 days later: Royal Armouries, WAYFINDER - MAIN WELCOME AREA FIT OUT. [cf:fb97d95d-d0e7-4cac-a134-5a697e163848](https://www.contractsfinder.service.gov.uk/Notice/fb97d95d-d0e7-4cac-a134-5a697e163848)
- **Saw** 2018-08-24: Bath and Northeast Somerset, Swindon and Wiltshire STP, ITT_29736 - R&D Wolfson Development Quantity Surveyor (CF:64363B8C-F15C-4CE5-9ECE-71CE1B77DB33). [source](https://www.contractsfinder.service.gov.uk/Notice/64363b8c-f15c-4ce5-9ece-71ce1b77db33)  
  **Predicted** If a UK buyer publishes a CALL for an adviser contract (design team, project or cost manager, study, procurement or legal adviser) whose title names a project, expect a works or supply call from the same buyer whose title repeats the project name within 730 days. Window closes 2020-08-23.  
  **Happened** 2018-11-15, 83 days later: Bath and Northeast Somerset, Swindon and Wiltshire STP, ITT_29922 Wolfson Modular Tender. [cf:8cc93cfa-f14e-4ff4-abce-e851b88be2ea](https://www.contractsfinder.service.gov.uk/Notice/8cc93cfa-f14e-4ff4-abce-e851b88be2ea)
- **Saw** 2018-08-31: SE Shared Services, WAV-MC: appointment of planning consultant - site A Ockford Ridge, Godalming, GU7 2NL (CF:52D9F781-CBCD-48FF-94CC-3A7FD512A524). [source](https://www.contractsfinder.service.gov.uk/Notice/52d9f781-cbcd-48ff-94cc-3a7fd512a524)  
  **Predicted** If a UK buyer publishes a CALL for an adviser contract (design team, project or cost manager, study, procurement or legal adviser) whose title names a project, expect a works or supply call from the same buyer whose title repeats the project name within 730 days. Window closes 2020-08-30.  
  **Happened** 2019-11-15, 441 days later: SE Shared Services, WAV PT  Construction of 17 units at Site B - Ockford Ridge. [cf:76b8a664-1bd1-41ca-be83-03e81f219138](https://www.contractsfinder.service.gov.uk/Notice/76b8a664-1bd1-41ca-be83-03e81f219138)
- **Saw** 2021-07-13: Salford City Council, Owners Engineer - Charlestown Weir - UCEGM (ERDF) (CF:7D4A5BDC-FA22-4A0E-B2A8-70170C9763F2). [source](https://www.contractsfinder.service.gov.uk/Notice/7d4a5bdc-fa22-4a0e-b2a8-70170c9763f2)  
  **Predicted** If a UK buyer publishes a CALL for an adviser contract (design team, project or cost manager, study, procurement or legal adviser) whose title names a project, expect a works or supply call from the same buyer whose title repeats the project name within 730 days. Window closes 2023-07-13.  
  **Happened** 2022-05-06, 297 days later: Salford City Council, Delivery of a Hydro Electric Scheme at Charlestown Weir, Salford. [cf:e5881b9c-bf9b-4e35-8b08-0581fbc0269d](https://www.contractsfinder.service.gov.uk/Notice/e5881b9c-bf9b-4e35-8b08-0581fbc0269d)
- **Saw** 2023-07-03: Northern Trains Limited, Neville Hill Staff Welfare Office Space Accommodation (WOSA) Phase 3-6 Detailed Design (GRIP 4-5) (CF:9140D0FD-3F99-49AD-98F3-521393282005). [source](https://www.contractsfinder.service.gov.uk/Notice/9140d0fd-3f99-49ad-98f3-521393282005)  
  **Predicted** If a UK buyer publishes a CALL for an adviser contract (design team, project or cost manager, study, procurement or legal adviser) whose title names a project, expect a works or supply call from the same buyer whose title repeats the project name within 730 days. Window closes 2025-07-02.  
  **Happened** 2025-01-31, 578 days later: Northern Trains Limited, GB-York: Neville Hill WOSA Phase 2. [cf:7cc9bfc6-de1f-4151-bccf-651c8eb99a6b](https://www.contractsfinder.service.gov.uk/Notice/7cc9bfc6-de1f-4151-bccf-651c8eb99a6b)

Signals with no tender (false alarms): 2017-05-11 Ministry of Justice (CF:7E112D3D-18E0-4291-990A-8D41E906F0A4); 2019-01-25 Coventry - Solihull - Warwickshire (CF:AB8DD1BC-ED98-40D5-9E42-98A94349682F); 2022-11-17 CPI (Centre for Process Innovation) (CF:7072BE11-2064-4A91-8681-ADE0E947BB9A).
Tenders with no signal (misses): [fts:ocds-h6vhtk-07c3d7](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-07c3d7) 2026-11-25; [v:uk_find_a_tender:GB:108528-2026](None) 2026-11-16; [fts:ocds-h6vhtk-07b64c](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-07b64c) 2026-11-06.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-01-06 to 2026-11-26; plus lab/corpus_extra/w4-precursors-uk-main-calls.jsonl (243323 tenders). Thresholds: lab/bench.py, top of file.

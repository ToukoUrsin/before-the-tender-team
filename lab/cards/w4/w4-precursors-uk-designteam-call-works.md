# PARTIAL: UK: the buyer advertises for a design team, project manager or cost consultant for a named building, then the works call

**Idea.** Narrow version of the adviser-call rule: only design-team and project-team calls for a construction object.
**Rule.** If a UK buyer publishes a CALL for a design team, architect, project manager, employer's agent or cost consultant whose title names a building or site, expect a works or supply call from the same buyer whose title repeats that name within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Contracts Finder (UK national low-value register), OCDS

**Verdict: PARTIAL.** fails: hit rate (12%, 95% interval 9.5% to 16% (lower end must reach 10%))

| | |
|---|---|
| Signals | 686 in the file, 458 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 56 of 458 (95% interval 9.5% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.6% (organisation level; after the signal: 12%; n=458) |
| Baseline 2: matched organisations without the signal | 0% (547 control organisations) |
| Same organisations, same length of time just before the signal | 6.3% |
| Lift over random days | 4.48 (95% interval 2.47 to 8.13) |
| Lift over matched organisations | 113.00 (95% interval 7.00 to 1823.43) |
| Lead time (signal to tender) | median 294.0 days; middle half 184.0 to 442.0; 96% at least 30 days ahead (n=56) |
| Real tenders in scope | 33424; caught 79 (0.2%); missed 33345 |
| Of those in Viran's dataset | 27 in scope, 0 caught |

## What to tune: how specific the project name must be (score of its rare words: 1, 2 or 3+)
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 1.0 | 191 | 11% (21) | 0.1% (26 of 33424) | 5.20 |
| balanced | 0.66 | 458 | 12% (56) | 0.2% (79 of 33424) | 4.48 |
| wide | 0.33 | 639 | 15% (94) | 0.4% (124 of 33424) | 4.35 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 458 scoreable signals (need 30)
- FAIL **hit rate**: 12%, 95% interval 9.5% to 16% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.48 (95% interval 2.47 to 8.13) over a baseline of 2.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 113.00 (95% interval 7.00 to 1823.43) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 294.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-01-01: before 14% (45 of 316), after 7.8% (11 of 142)

## Leakage
- Signals with any linked tender: 94. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-01-01: before 14% (45 of 316), after 7.8% (11 of 142). Holds.

## Organisations
- 339 organisations in the signals, 322 found as buyers in the corpus (317 exact name, 4 by name inside name, 1 by key words, 0 by national id); 17 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2018-08-24: Bath and Northeast Somerset, Swindon and Wiltshire STP, ITT_29736 - R&D Wolfson Development Quantity Surveyor (CF:64363B8C-F15C-4CE5-9ECE-71CE1B77DB33). [source](https://www.contractsfinder.service.gov.uk/Notice/64363b8c-f15c-4ce5-9ece-71ce1b77db33)  
  **Predicted** If a UK buyer publishes a CALL for a design team, architect, project manager, employer's agent or cost consultant whose title names a building or site, expect a works or supply call from the same buyer whose title repeats that name within 730 days. Window closes 2020-08-23.  
  **Happened** 2018-11-15, 83 days later: Bath and Northeast Somerset, Swindon and Wiltshire STP, ITT_29922 Wolfson Modular Tender. [cf:8cc93cfa-f14e-4ff4-abce-e851b88be2ea](https://www.contractsfinder.service.gov.uk/Notice/8cc93cfa-f14e-4ff4-abce-e851b88be2ea)
- **Saw** 2018-08-31: SE Shared Services, WAV-MC: appointment of planning consultant - site A Ockford Ridge, Godalming, GU7 2NL (CF:52D9F781-CBCD-48FF-94CC-3A7FD512A524). [source](https://www.contractsfinder.service.gov.uk/Notice/52d9f781-cbcd-48ff-94cc-3a7fd512a524)  
  **Predicted** If a UK buyer publishes a CALL for a design team, architect, project manager, employer's agent or cost consultant whose title names a building or site, expect a works or supply call from the same buyer whose title repeats that name within 730 days. Window closes 2020-08-30.  
  **Happened** 2019-11-15, 441 days later: SE Shared Services, WAV PT  Construction of 17 units at Site B - Ockford Ridge. [cf:76b8a664-1bd1-41ca-be83-03e81f219138](https://www.contractsfinder.service.gov.uk/Notice/76b8a664-1bd1-41ca-be83-03e81f219138)
- **Saw** 2019-05-24: Coventry - Solihull - Warwickshire, COV - President Kennedy Lead Architect (CF:49DF5F9D-FD93-4C80-92E0-3AA97DE738F0). [source](https://www.contractsfinder.service.gov.uk/Notice/49df5f9d-fd93-4c80-92e0-3aa97de738f0)  
  **Predicted** If a UK buyer publishes a CALL for a design team, architect, project manager, employer's agent or cost consultant whose title names a building or site, expect a works or supply call from the same buyer whose title repeats that name within 730 days. Window closes 2021-05-23.  
  **Happened** 2019-11-18, 178 days later: Coventry - Solihull - Warwickshire, COV - President Kennedy 6th Form Building. [cf:9b65285d-b098-4087-a6a6-b2ee290db2f0](https://www.contractsfinder.service.gov.uk/Notice/9b65285d-b098-4087-a6a6-b2ee290db2f0)
- **Saw** 2020-06-04: South Somerset District Council, Chard High Street Heritage Action Zone: Public Realm Detailed Design (CF:7AD4F65E-B10C-4772-8D48-D1B5349FC830). [source](https://www.contractsfinder.service.gov.uk/Notice/7ad4f65e-b10c-4772-8d48-d1b5349fc830)  
  **Predicted** If a UK buyer publishes a CALL for a design team, architect, project manager, employer's agent or cost consultant whose title names a building or site, expect a works or supply call from the same buyer whose title repeats that name within 730 days. Window closes 2022-06-04.  
  **Happened** 2021-03-22, 291 days later: South Somerset District Council, Play Area at Jarman Way, Chard. [cf:b2e5af51-26c7-4c87-99a1-2f425ee0dca7](https://www.contractsfinder.service.gov.uk/Notice/b2e5af51-26c7-4c87-99a1-2f425ee0dca7)
- **Saw** 2023-07-03: Northern Trains Limited, Neville Hill Staff Welfare Office Space Accommodation (WOSA) Phase 3-6 Detailed Design (GRIP 4-5) (CF:9140D0FD-3F99-49AD-98F3-521393282005). [source](https://www.contractsfinder.service.gov.uk/Notice/9140d0fd-3f99-49ad-98f3-521393282005)  
  **Predicted** If a UK buyer publishes a CALL for a design team, architect, project manager, employer's agent or cost consultant whose title names a building or site, expect a works or supply call from the same buyer whose title repeats that name within 730 days. Window closes 2025-07-02.  
  **Happened** 2025-01-31, 578 days later: Northern Trains Limited, GB-York: Neville Hill WOSA Phase 2. [cf:7cc9bfc6-de1f-4151-bccf-651c8eb99a6b](https://www.contractsfinder.service.gov.uk/Notice/7cc9bfc6-de1f-4151-bccf-651c8eb99a6b)

Signals with no tender (false alarms): 2017-11-13 South Somerset District Council (CF:FA433477-0C4D-4204-9C55-1F56F389D1DF); 2019-10-21 Satellite Applications Catapult (CF:AB2FD8E9-CFF8-40F2-9BE7-25560BDB077F); 2022-05-31 THE PIRBRIGHT INSTITUTE (CF:54EB15A0-F37E-4A2C-A901-06BBB48330DA).
Tenders with no signal (misses): [v:uk_find_a_tender:GB:108528-2026](None) 2026-11-16; [cf:3396ec81-113a-4cfd-9282-2cabdcd653c7](https://www.contractsfinder.service.gov.uk/Notice/3396ec81-113a-4cfd-9282-2cabdcd653c7) 2026-11-02; [fts:ocds-h6vhtk-079454](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-079454) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2015-01-06 to 2026-11-26; plus lab/corpus_extra/w4-precursors-uk-main-calls.jsonl (243323 tenders). Thresholds: lab/bench.py, top of file.

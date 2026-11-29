# PROVEN: England: council Forward Plans, key decisions to start a procurement

**Idea.** When a council puts "approval to procure / procurement strategy / commissioning of X" on its statutory forward plan of key decisions, the tender for X follows.
**Rule.** If an English council lists a key decision to procure, tender or commission a named service or works on its forward plan, expect a tender notice from that council naming the same object within 365 days of the day the item first appeared.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Statutory Forward Plans of key decisions on council Modern.gov sites (29 English councils)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1385 in the file, 738 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 18%: 132 of 738 (95% interval 15% to 21%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.6% (organisation level; after the signal: 18%; n=738) |
| Baseline 2: matched organisations without the signal | 1.2% (24 control organisations) |
| Same organisations, same length of time just before the signal | 4.6% |
| Lift over random days | 4.89 (95% interval 3.28 to 7.30) |
| Lift over matched organisations | 13.66 (95% interval 7.17 to 26.01) |
| Lead time (signal to tender) | median 112.0 days; middle half 56.8 to 181.2; 88% at least 30 days ahead (n=132) |
| Real tenders in scope | 5679; caught 184 (3.2%); missed 5495 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: which forward-plan items count: service area and how explicit the title is
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["procure/care", "procure+award/care", "commission/care"] | 243 | 28% (69) | 1.8% (101 of 5679) | 4.00 |
| balanced | ["procure/care", "procure+award/care", "commission/care", "procure", "procure+award", "commission"] | 738 | 18% (132) | 3.2% (184 of 5679) | 4.89 |
| wide | ["procure/care", "procure+award/care", "commission/care", "procure", "procure+award", "commission", "contract-unspecified/care", "contract-unspecified"] | 1092 | 16% (172) | 4.0% (225 of 5679) | 4.59 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 738 scoreable signals (need 30)
- PASS **hit rate**: 18%, 95% interval 15% to 21% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.89 (95% interval 3.28 to 7.30) over a baseline of 3.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 13.66 (95% interval 7.17 to 26.01) over a baseline of 1.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 112.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-08: before 18% (93 of 516), after 18% (39 of 222)

## Leakage
- Signals with any linked tender: 197. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 3 (2.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-08: before 18% (93 of 516), after 18% (39 of 222). Holds.

## Organisations
- 28 organisations in the signals, 28 found as buyers in the corpus (28 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-11: Medway Council, Gateway 1 Procurement Commencement - Medway Adult Substance Support and Treatment Service (MEDWAY:33482). [source](https://democracy.medway.gov.uk/mgIssueHistoryHome.aspx?IId=33482)  
  **Predicted** If an English council lists a key decision to procure, tender or commission a named service or works on its forward plan, expect a tender notice from that council naming the same object within 365 days of the day the item first appeared. Window closes 2023-04-11.  
  **Happened** 2022-08-01, 112 days later: Medway Council, Provision of a Medway Adult Substance Treatment, Harm Reduction and Recovery Service. [cf:6b9e4c3a-8fa2-4ed7-847e-0240b0cc8045](https://www.contractsfinder.service.gov.uk/Notice/64f05af8-a61d-4e66-ad4a-ae34af9cab08)
- **Saw** 2022-09-13: Kent County Council, 22/00090 - Procurement of Interpreting and Communication Services for People who are D/deaf and Deafblind (KENT:61978). [source](https://democracy.kent.gov.uk/mgIssueHistoryHome.aspx?IId=61978)  
  **Predicted** If an English council lists a key decision to procure, tender or commission a named service or works on its forward plan, expect a tender notice from that council naming the same object within 365 days of the day the item first appeared. Window closes 2023-09-13.  
  **Happened** 2022-11-08, 56 days later: Kent County Council, SC220248: Interpreting and Communication Services for People who are d/Deaf and Deafblind. [cf:cf5f3929-6d79-4a74-b21e-eedbe7d0c522](https://www.contractsfinder.service.gov.uk/Notice/aae0ace9-b9fc-44ae-b76a-49458716411d)
- **Saw** 2023-06-28: Medway Council, Gateway 1 Procurement Commencement: Health Visiting and School Nursing (MEDWAY:36425). [source](https://democracy.medway.gov.uk/mgIssueHistoryHome.aspx?IId=36425)  
  **Predicted** If an English council lists a key decision to procure, tender or commission a named service or works on its forward plan, expect a tender notice from that council naming the same object within 365 days of the day the item first appeared. Window closes 2024-06-27.  
  **Happened** 2023-07-20, 22 days later: Medway Council, Provision of Health Visiting and School Nursing Services. [cf:f6dab4cd-d532-494c-be0c-02ae793862e2](https://www.contractsfinder.service.gov.uk/Notice/33f4b561-ec9e-40c8-98d4-5345f3e5adb1)
- **Saw** 2024-10-31: Sefton Council, Healthwatch Procurement (SEFTON:77100). [source](https://modgov.sefton.gov.uk/mgIssueHistoryHome.aspx?IId=77100)  
  **Predicted** If an English council lists a key decision to procure, tender or commission a named service or works on its forward plan, expect a tender notice from that council naming the same object within 365 days of the day the item first appeared. Window closes 2025-10-31.  
  **Happened** 2025-04-29, 180 days later: Sefton Council, The Provision of Healthwatch Sefton. [FTS-017759-2025](https://www.find-tender.service.gov.uk/Notice/017759-2025)
- **Saw** 2025-05-02: Medway Council, Gateway 1 Procurement Commencement: Adult Social Care Provision of Residential and Nursing Care for Older People (65+) (MEDWAY:41548). [source](https://democracy.medway.gov.uk/mgIssueHistoryHome.aspx?IId=41548)  
  **Predicted** If an English council lists a key decision to procure, tender or commission a named service or works on its forward plan, expect a tender notice from that council naming the same object within 365 days of the day the item first appeared. Window closes 2026-05-02.  
  **Happened** 2026-01-16, 259 days later: Medway Council, Provision of Residential and Nursing Care for Older People (Aged 65+). [FTS-003924-2026](https://www.find-tender.service.gov.uk/Notice/003924-2026)

Signals with no tender (false alarms): 2022-10-06 Blackpool Council (BLACKPOOL:42796); 2025-11-04 London Borough of Haringey (HARINGEY:92553); 2023-06-30 London Borough of Southwark (SOUTHWARK:50032685).
Tenders with no signal (misses): [FTS-112161-2026](https://www.find-tender.service.gov.uk/Notice/112161-2026) 2026-11-26; [FTS-112289-2026](https://www.find-tender.service.gov.uk/Notice/112289-2026) 2026-11-26; [FTS-112090-2026](https://www.find-tender.service.gov.uk/Notice/112090-2026) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-04 to 2026-11-26; plus lab/corpus_extra/w4dt-uk-council-notices.jsonl (18411 tenders). Thresholds: lab/bench.py, top of file.

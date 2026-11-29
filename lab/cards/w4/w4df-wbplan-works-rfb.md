# PROVEN: World Bank procurement plans: new works lines under Request for Bids, by estimated value

**Idea.** A works contract shows up as a new line in a project's published procurement plan before it is advertised; larger contracts are advertised later and more often internationally.
**Rule.** If a works line under Request for Bids with an estimate of at least EUR 184,000 (USD 200,000) first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports API v3, procurement plans (STEP exports)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 8643 in the file, 3744 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 37%: 1399 of 3744 (95% interval 36% to 39%) |
| Baseline 1: same organisations, random days away from the signal's own window | 16% (organisation level; after the signal: 87%; n=3719) |
| Baseline 2: matched organisations without the signal | 23% (532 control organisations) |
| Same organisations, same length of time just before the signal | 70% |
| Lift over random days | 5.42 (95% interval 5.03 to 5.84) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.74 (95% interval 3.52 to 3.97) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 65 of 3461 codes ever seen in a notice |
| Lead time (signal to tender) | median 33.0 days; middle half 14.0 to 91.0; 53% at least 30 days ahead (n=1399) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: smallest estimated contract value in the plan line (EUR)
Fewer false alarms: raise the minimum value: keep only large signals. Fewer misses: lower the minimum value: let smaller signals through.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 920000 | 1999 | 43% (859) | n/a (0 of 0) | 5.75 |
| balanced | 184000 | 3744 | 37% (1399) | n/a (0 of 0) | 5.42 |
| wide | 0 | 6507 | 39% (2532) | n/a (0 of 0) | 5.38 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 3744 scoreable signals (need 30)
- PASS **hit rate**: 37%, 95% interval 36% to 39% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 65 of 3461 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 5.42 (95% interval 5.03 to 5.84) over a baseline of 16%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.7% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 33.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-19: before 37% (977 of 2622), after 38% (422 of 1122)

## Leakage
- Signals with any linked tender: 3461. Tender on or before the signal (and none after): 59. Same procedure as the signal: 0. Share not ahead: 1.7%.
- Hits inside 7 days: 122 (8.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 3461; already in a notice on or before the signal date: 65; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-02-19: before 37% (977 of 2622), after 38% (422 of 1122). Holds.

## Organisations
- 684 organisations in the signals, 663 found as buyers in the corpus (539 exact name, 0 by name inside name, 124 by key words, 0 by national id); 21 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-10-08: World Bank project P158364 (Nepal), Command Area Development Works of Tertiary Canals and Water Courses (CAD-2) in Rani Irrigation System (Package 1) | RFB | Open - National | est USD 750000.0 | planned notice 2023-10-19 | agency: Department of Irrigation-MRJKIP (NP-DOI-MRJKIP-340074-CW-RFB). [source](https://documents.worldbank.org/curated/en/099100823173527894)  
  **Predicted** If a works line under Request for Bids with an estimate of at least EUR 184,000 (USD 200,000) first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days. Window closes 2024-10-07.  
  **Happened** 2023-11-10, 33 days later: World Bank project P158364 (Nepal), Command Area Development Works of Tertiary  Canals and Water Courses (CAD-2) in Rani Irrigation System (Package 1). [OP00256984](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00256984)
- **Saw** 2024-09-05: World Bank project P166309 (Pakistan), Procurement of Civil Works in district Peshawar (Package17) Phase - II | RFB | Open - National | est USD 644429.0 | planned notice 2024-09-16 | agency: Project Management Unit of Education Department (PK-EDUPMU-434281-CW-RFB). [source](https://documents.worldbank.org/curated/en/099090524065078541)  
  **Predicted** If a works line under Request for Bids with an estimate of at least EUR 184,000 (USD 200,000) first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days. Window closes 2025-09-05.  
  **Happened** 2024-09-12, 7 days later: World Bank project P166309 (Pakistan), Procurement of Civil Works in district Peshawar (Package 17) Phase - II. [OP00310282](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00310282)
- **Saw** 2024-09-08: World Bank project P179981 (Pakistan), Rehabilitation of Larkana-Sehwan (LS) Bund Mile 55 to 58,Mile 91 to 97.7, Constructionof Village Ring Bund (4 RDs). | RFB | Open - National | est USD 2484879.4 | planned notice 2024-09-11 | agency: Province of Sindh Irrigation Department (PK-POSID-449097-CW-RFB). [source](https://documents.worldbank.org/curated/en/099090824143034362)  
  **Predicted** If a works line under Request for Bids with an estimate of at least EUR 184,000 (USD 200,000) first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days. Window closes 2025-09-08.  
  **Happened** 2025-03-19, 192 days later: World Bank project P179981 (Pakistan), Rehabilitation of Larkana-Sehwan (LS) Bund Mile 55 to 58, Mile 91 to 97.7, Construction of Village Ring Bund (4 RDs).. [OP00346616](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00346616)
- **Saw** 2025-06-03: World Bank project P160865 (Nigeria), CONSTRUCTION OF3NOS ARTIFICIAL INSEMINATION CENTERS, UPGRADING OF VETERINARY CLINICS TO REFERRAL VETERINARY HOSPITALS AND PROVISION OF COLD CHAIN FACI | RFB | Open - National | est USD 863336.0 | planned notice 2025-06-28 | agency: Borno L-PRES (NG-BORNOL-PRES-490865-CW-RFB). [source](https://documents.worldbank.org/curated/en/099060325151033630)  
  **Predicted** If a works line under Request for Bids with an estimate of at least EUR 184,000 (USD 200,000) first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days. Window closes 2026-06-03.  
  **Happened** 2025-09-02, 91 days later: World Bank project P160865 (Nigeria), CONSTRUCTION OF 3NOS ARTIFICIAL INSEMINATION CENTERS, UPGRADING OF VETERINARY CLINICS TO REFERRAL VETERINARY HOSPITALS AND PROVISION OF COLD CHAIN FACILITIES AND UPGRADING OF MILK COLLECTION CENTERS AT MAFA, GUBIO AND ASKIRA/UBA LGAs OF BORNO STATE. [OP00376486](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00376486)
- **Saw** 2025-07-22: World Bank project P174867 (Eastern and Southern Africa), -LOT 1 / Construction of Abdigamey, Adamasejida, Athibohol, Barmish, Garse Qoftu, Hadado and Noorgows Water Supply Schemes in Wajir County | RFB | Open - National | est USD 4000000.0 | planned notice 2025-07-22 | agency: WSTF Wajir County Sub-PIU (KE-WAJIR-503204-CW-RFB-LOT1). [source](https://documents.worldbank.org/curated/en/099072225054016015)  
  **Predicted** If a works line under Request for Bids with an estimate of at least EUR 184,000 (USD 200,000) first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference within 365 days. Window closes 2026-07-22.  
  **Happened** 2025-08-05, 14 days later: World Bank project P174867 (Eastern and Southern Africa), Construction of Abdigamey, Adamasejida, Athibohol, Barmish, Garse Qoftu, Hadado and Noorgows Water Supply Schemes in Wajir County. [OP00371752](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00371752)

Signals with no tender (false alarms): 2025-04-24 World Bank project P126498 (Rwanda) (RW-RTDA-485547-CW-RFB); 2025-06-27 World Bank project P160865 (Nigeria) (NG-YOBEL-PRES-499764-CW-RFB); 2025-06-30 World Bank project P178566 (Eastern and Southern Africa) (ET-EIARFSRP-496352-CW-RFB).

Corpus: 4,720,359 notices (2,120,847 calls), 2011-03-03 to 2026-11-27; plus lab/corpus_extra/w4df-wb-works-notices.jsonl (16562 tenders). Thresholds: lab/bench.py, top of file.

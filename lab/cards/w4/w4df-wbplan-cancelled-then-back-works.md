# PROVEN: World Bank procurement plans: a works line is cancelled after its notice was published, then comes back under a new number

**Idea.** A works tender that failed is cancelled in the plan and often re-entered as a new line with a new STEP number and nearly the same description; that new line is then advertised.
**Rule.** If a works line under Request for Bids that already had a published notice is marked Cancelled in a new version of a World Bank procurement plan, expect a new invitation for bids, under a new reference, for a works line of the same project with nearly the same description within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports API v3, procurement plans (STEP exports), successive versions compared

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1002 in the file, 866 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 128 of 866 (95% interval 13% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 29% (organisation level; after the signal: 78%; n=866) |
| Baseline 2: matched organisations without the signal | 22% (400 control organisations) |
| Same organisations, same length of time just before the signal | 95% |
| Lift over random days | 2.69 (95% interval 2.41 to 3.01) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.53 (95% interval 3.10 to 4.02) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 12 of 170 codes ever seen in a notice |
| Lead time (signal to tender) | median 92.0 days; middle half 17.8 to 208.0; 67% at least 30 days ahead (n=128) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the invitation for bids
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 936 | 11% (101) | n/a (0 of 0) | 3.19 |
| balanced | 365 | 866 | 15% (128) | n/a (0 of 0) | 2.69 |
| wide | 540 | 777 | 14% (111) | n/a (0 of 0) | 2.50 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 866 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 13% to 17% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 12 of 170 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.69 (95% interval 2.41 to 3.01) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 7.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 92.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-27: before 15% (90 of 606), after 15% (38 of 260)

## Leakage
- Signals with any linked tender: 170. Tender on or before the signal (and none after): 12. Same procedure as the signal: 0. Share not ahead: 7.1%.
- Hits inside 7 days: 14 (11%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 170; already in a notice on or before the signal date: 12; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-12-27: before 15% (90 of 606), after 15% (38 of 260). Holds.

## Organisations
- 179 organisations in the signals, 179 found as buyers in the corpus (178 exact name, 0 by name inside name, 1 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-07: World Bank project P148775 (India), Fairway Maintenance on performance-based dredging in Katwa – Tribeni (152 km) Stretchof National Waterway -1 (River Ganga) | cancelled (had notice OP00210701 of 2023-01-27) | new line: IN-IWAI-400749-CW-RFB (IN-IWAI-400749-CW-RFB). [source](https://documents.worldbank.org/curated/en/099020624230515631)  
  **Predicted** If a works line under Request for Bids that already had a published notice is marked Cancelled in a new version of a World Bank procurement plan, expect a new invitation for bids, under a new reference, for a works line of the same project with nearly the same description within 365 days. Window closes 2025-02-06.  
  **Happened** 2024-02-13, 6 days later: World Bank project P148775 (India), Fairway Maintenance on performance-based dredging in Katwa – Tribeni (152 km) Stretch of National Waterway-1 (River Ganga). [OP00273431](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00273431)
- **Saw** 2024-02-29: World Bank project P148775 (India), Construction of Onshore Facilities at 08 Locations in Bihar under JMVP-II | cancelled (had notice OP00273934 of 2024-02-15) | new line: IN-IWAI-449811-CW-RFB (IN-IWAI-449811-CW-RFB). [source](https://documents.worldbank.org/curated/en/099022824225519797)  
  **Predicted** If a works line under Request for Bids that already had a published notice is marked Cancelled in a new version of a World Bank procurement plan, expect a new invitation for bids, under a new reference, for a works line of the same project with nearly the same description within 365 days. Window closes 2025-02-28.  
  **Happened** 2024-09-24, 208 days later: World Bank project P148775 (India), Construction of Onshore Facilities at 08 Locations in West Bengal under JMVP-II. [OP00311965](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00311965)
- **Saw** 2024-03-19: World Bank project P148775 (India), Engineering, Procurement, Construction (EPC) Contract ForRenovation and Modernization of Existing Navigational Lock at Farakka, We | cancelled (had notice OP00260894 of 2023-12-01) | new line: IN-IWAI-425101-CW-RFB (IN-IWAI-425101-CW-RFB). [source](https://documents.worldbank.org/curated/en/099031924073024644)  
  **Predicted** If a works line under Request for Bids that already had a published notice is marked Cancelled in a new version of a World Bank procurement plan, expect a new invitation for bids, under a new reference, for a works line of the same project with nearly the same description within 365 days. Window closes 2025-03-19.  
  **Happened** 2024-06-19, 92 days later: World Bank project P148775 (India), Engineering, Procurement and Construction (EPC) Contract For Renovation and Modernization of Existing Navigational Lock at Farakka, West Bengal. [OP00296437](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00296437)
- **Saw** 2024-09-30: World Bank project P169071 (Pakistan), Procurement of Civil Works,South-III, Tehsil Rojhan (ROJ-02) | cancelled (had notice OP00231608 of 2023-07-11) | new line: PK-LG& CD-500064-CW-RFB (PK-LG&CD-500064-CW-RFB). [source](https://documents.worldbank.org/curated/en/099093024051518887)  
  **Predicted** If a works line under Request for Bids that already had a published notice is marked Cancelled in a new version of a World Bank procurement plan, expect a new invitation for bids, under a new reference, for a works line of the same project with nearly the same description within 365 days. Window closes 2025-09-30.  
  **Happened** 2025-07-26, 299 days later: World Bank project P169071 (Pakistan), Procurement of Civil Works, South-III, Tehsil Rojhan (ROJ-02). [OP00370434](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00370434)
- **Saw** 2025-08-18: World Bank project P178418 (India), “Strengthening & Improvement of Roads Under World Bank Aided Project TRESP In Mungiakami Block Under Teliamura Division, PWD(R&B)G | cancelled (had notice OP00295849 of 2024-06-15) | new line: IN-PWD (R & B)-510279-CW-RFB (IN-PWD(R&B)-510279-CW-RFB). [source](https://documents.worldbank.org/curated/en/099081825171580052)  
  **Predicted** If a works line under Request for Bids that already had a published notice is marked Cancelled in a new version of a World Bank procurement plan, expect a new invitation for bids, under a new reference, for a works line of the same project with nearly the same description within 365 days. Window closes 2026-08-18.  
  **Happened** 2025-09-04, 17 days later: World Bank project P178418 (India), STRENGTHENING & IMPROVEMENT OF ROADS UNDER WORLD BANK AIDED PROJECT TRESP IN MUNGIAKAMI BLOCK UNDER TELIAMURA DIVISION, PWD (R&B), GR - II.. [OP00376903](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00376903)

Signals with no tender (false alarms): 2025-02-28 World Bank project P131324 (Pakistan) (NO NEW LINE FOUND FOR PK-AFOF SBIP -396852-CW-RFB); 2024-05-24 World Bank project P148775 (India) (NO NEW LINE FOUND FOR IN-IWAI-336102-CW-RFB); 2024-02-22 World Bank project P167794 (Ethiopia) (NO NEW LINE FOUND FOR ET-AMHARA WIEDB-231262-CW-RFB).

Corpus: 4,720,359 notices (2,120,847 calls), 2011-03-03 to 2026-11-27; plus lab/corpus_extra/w4df-wb-works-notices.jsonl (16562 tenders). Thresholds: lab/bench.py, top of file.

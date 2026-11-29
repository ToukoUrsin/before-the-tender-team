# PROVEN: World Bank procurement plans: a line is cancelled after its notice was published, then comes back under a new number

**Idea.** A tender that failed is cancelled in the plan and often re-entered as a new line with a new STEP number and nearly the same description; that new line is then advertised.
**Rule.** If a Request for Bids line that already had a published notice is marked Cancelled in a new version of a World Bank procurement plan, expect a new invitation for bids, under a new reference, for a line of the same project with nearly the same description within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports API v3, procurement plans (STEP exports), successive versions compared

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2495 in the file, 2030 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 233 of 2030 (95% interval 10% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 85%; n=2030) |
| Baseline 2: matched organisations without the signal | 23% (921 control organisations) |
| Same organisations, same length of time just before the signal | 96% |
| Lift over random days | 4.11 (95% interval 3.77 to 4.49) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.65 (95% interval 3.36 to 3.96) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 18 of 326 codes ever seen in a notice |
| Lead time (signal to tender) | median 64.0 days; middle half 21.0 to 141.0; 67% at least 30 days ahead (n=233) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the invitation for bids
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2281 | 9.8% (224) | n/a (0 of 0) | 4.54 |
| balanced | 365 | 2030 | 11% (233) | n/a (0 of 0) | 4.11 |
| wide | 540 | 1800 | 11% (197) | n/a (0 of 0) | 3.90 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2030 scoreable signals (need 30)
- PASS **hit rate**: 11%, 95% interval 10% to 13% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 18 of 326 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 4.11 (95% interval 3.77 to 4.49) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 5.5% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 64.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-12: before 11% (160 of 1421), after 12% (73 of 609)

## Leakage
- Signals with any linked tender: 326. Tender on or before the signal (and none after): 18. Same procedure as the signal: 0. Share not ahead: 5.5%.
- Hits inside 7 days: 25 (11%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 326; already in a notice on or before the signal date: 18; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-12-12: before 11% (160 of 1421), after 12% (73 of 609). Holds.

## Organisations
- 444 organisations in the signals, 444 found as buyers in the corpus (444 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-28: World Bank project P151072 (India), Hyper Spectral Radiometer ( 350 - 2500 nm ) | cancelled (had notice OP00143506 of 2022-08-17) | new line: IN-JNKVV - JABALPUR-366963-GO-RFB (IN-JNKVV-JABALPUR-366963-GO-RFB). [source](https://documents.worldbank.org/curated/en/099062823064555435)  
  **Predicted** If a Request for Bids line that already had a published notice is marked Cancelled in a new version of a World Bank procurement plan, expect a new invitation for bids, under a new reference, for a line of the same project with nearly the same description within 365 days. Window closes 2024-06-27.  
  **Happened** 2023-08-31, 64 days later: World Bank project P151072 (India), Hyper Spectral Radiometer ( 350 - 2500 nm ). [OP00244994](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00244994)
- **Saw** 2024-02-07: World Bank project P148775 (India), Fairway Maintenance on performance-based dredging in Katwa – Tribeni (152 km) Stretchof National Waterway -1 (River Ganga) | cancelled (had notice OP00210701 of 2023-01-27) | new line: IN-IWAI-400749-CW-RFB (IN-IWAI-400749-CW-RFB). [source](https://documents.worldbank.org/curated/en/099020624230515631)  
  **Predicted** If a Request for Bids line that already had a published notice is marked Cancelled in a new version of a World Bank procurement plan, expect a new invitation for bids, under a new reference, for a line of the same project with nearly the same description within 365 days. Window closes 2025-02-06.  
  **Happened** 2024-02-13, 6 days later: World Bank project P148775 (India), Fairway Maintenance on performance-based dredging in Katwa – Tribeni (152 km) Stretch of National Waterway-1 (River Ganga). [OP00273431](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00273431)
- **Saw** 2024-05-06: World Bank project P148775 (India), Construction of Onshore Facilities at 08 Locations in Bihar under JMVP-II | cancelled (had notice OP00273934 of 2024-02-15) | new line: IN-IWAI-449811-CW-RFB (IN-IWAI-449811-CW-RFB). [source](https://documents.worldbank.org/curated/en/099050524235542438)  
  **Predicted** If a Request for Bids line that already had a published notice is marked Cancelled in a new version of a World Bank procurement plan, expect a new invitation for bids, under a new reference, for a line of the same project with nearly the same description within 365 days. Window closes 2025-05-06.  
  **Happened** 2024-09-24, 141 days later: World Bank project P148775 (India), Construction of Onshore Facilities at 08 Locations in West Bengal under JMVP-II. [OP00311965](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00311965)
- **Saw** 2024-09-30: World Bank project P169071 (Pakistan), Procurement of Civil Works,North, Tehsil Noorpur Thal (N | cancelled (had notice OP00240564 of 2023-08-05) | new line: PK-LG& CD-479232-CW-RFB (PK-LG&CD-479232-CW-RFB). [source](https://documents.worldbank.org/curated/en/099093024051518887)  
  **Predicted** If a Request for Bids line that already had a published notice is marked Cancelled in a new version of a World Bank procurement plan, expect a new invitation for bids, under a new reference, for a line of the same project with nearly the same description within 365 days. Window closes 2025-09-30.  
  **Happened** 2025-06-21, 264 days later: World Bank project P169071 (Pakistan), Procurement of Civil Works, North, Tehsil Noorpur Thal (NPT-03). [OP00365049](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00365049)
- **Saw** 2025-01-28: World Bank project P148775 (India), Procurement and Services forWater Level and Discharge Monitoring Stations on National Waterway No. 1 (River Ganga) | cancelled (had notice OP00187218 of 2022-07-14) | new line: IN-IWAI-473567-NC-RFB (IN-IWAI-473567-NC-RFB). [source](https://documents.worldbank.org/curated/en/099012725212031759)  
  **Predicted** If a Request for Bids line that already had a published notice is marked Cancelled in a new version of a World Bank procurement plan, expect a new invitation for bids, under a new reference, for a line of the same project with nearly the same description within 365 days. Window closes 2026-01-28.  
  **Happened** 2025-02-18, 21 days later: World Bank project P148775 (India), Procurement and Services for Water Level and Discharge Monitoring Stations on National Waterway No. 1 (River Ganga). [OP00340205](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00340205)

Signals with no tender (false alarms): 2025-02-28 World Bank project P131324 (Pakistan) (NO NEW LINE FOUND FOR PK-AFOF SBIP -396852-CW-RFB); 2025-05-09 World Bank project P148775 (India) (NO NEW LINE FOUND FOR IN-IWAI-458965-CW-RFB); 2023-08-18 World Bank project P175043 (Western and Central Africa) (NO NEW LINE FOUND FOR GH-MLGDRD-348829-CW-RFB).

Corpus: 4,720,359 notices (2,120,847 calls), 2005-08-30 to 2026-11-27; plus lab/corpus_extra/w4df-wb-notices.jsonl (46431 tenders). Thresholds: lab/bench.py, top of file.

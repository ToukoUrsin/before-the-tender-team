# PROVEN: World Bank procurement plans: new goods lines under Request for Bids

**Idea.** A goods purchase shows up as a new line in a project's published procurement plan before it is advertised; the invitation for bids later quotes the same reference.
**Rule.** If a goods line under Request for Bids with an open market approach (international or national) first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference on the World Bank notice list within 365 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports API v3, procurement plans (STEP exports)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 8239 in the file, 5794 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 40%: 2321 of 5794 (95% interval 39% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 16% (organisation level; after the signal: 84%; n=5662) |
| Baseline 2: matched organisations without the signal | 26% (770 control organisations) |
| Same organisations, same length of time just before the signal | 68% |
| Lift over random days | 5.32 (95% interval 5.01 to 5.66) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.19 (95% interval 3.05 to 3.34) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 29 of 3214 codes ever seen in a notice |
| Lead time (signal to tender) | median 54.0 days; middle half 19.0 to 115.0; 64% at least 30 days ahead (n=2321) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which market approach the plan line carries
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["Open - International"] | 1106 | 50% (555) | n/a (0 of 0) | 7.13 |
| balanced | ["Open - International", "Open - National"] | 5794 | 40% (2321) | n/a (0 of 0) | 5.32 |
| wide | ["Open - International", "Open - National", "Limited", "Direct", "not read"] | 6284 | 37% (2324) | n/a (0 of 0) | 5.20 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5794 scoreable signals (need 30)
- PASS **hit rate**: 40%, 95% interval 39% to 41% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 29 of 3214 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 5.32 (95% interval 5.01 to 5.66) over a baseline of 16%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.9% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 54.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-06: before 40% (1609 of 4059), after 41% (712 of 1735)

## Leakage
- Signals with any linked tender: 3214. Tender on or before the signal (and none after): 29. Same procedure as the signal: 0. Share not ahead: 0.9%.
- Hits inside 7 days: 206 (8.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 3214; already in a notice on or before the signal date: 29; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-01-06: before 40% (1609 of 4059), after 41% (712 of 1735). Holds.

## Organisations
- 934 organisations in the signals, 888 found as buyers in the corpus (777 exact name, 0 by name inside name, 111 by key words, 0 by national id); 46 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-12-22: World Bank project P180811 (Indonesia), Procurement of Surgery Equipment (79 units) - 5 Lots (contracts) | RFB | Open - International | est USD 20475514.62 | planned notice 2024-01-12 | agency: Directorate General of Health Services, Ministry of Health,  (ID-PMUSIHREN-395539-GO-RFB). [source](https://documents.worldbank.org/curated/en/099122223121553104)  
  **Predicted** If a goods line under Request for Bids with an open market approach (international or national) first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference on the World Bank notice list within 365 days. Window closes 2024-12-21.  
  **Happened** 2024-07-16, 207 days later: World Bank project P180811 (Indonesia), Procurement of Surgery Equipment (82 units) - 5 Lots (contracts). [OP00300591](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00300591)
- **Saw** 2024-05-13: World Bank project P131324 (Pakistan), Replacement of Batteries, for Solar System, servicesof Solar Panels and associated works at Kotri Barrage | RFB | Open - National | est USD 210000.0 | planned notice 2024-05-13 | agency: AF of SBIP (PK-AFOFSBIP-422114-GO-RFB). [source](https://documents.worldbank.org/curated/en/099051324063056114)  
  **Predicted** If a goods line under Request for Bids with an open market approach (international or national) first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference on the World Bank notice list within 365 days. Window closes 2025-05-13.  
  **Happened** 2024-09-05, 115 days later: World Bank project P131324 (Pakistan), Replacement of Batteries, for Solar System, services of Solar Panels and associated works at Kotri Barrage. [OP00309394](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00309394)
- **Saw** 2024-05-20: World Bank project P166308 (Pakistan), Solarization of BHU's and RHC's in focused Districts of BHCIP | RFB | Open - National | est USD 0.0 | planned notice 2024-06-01 | agency: Health Department Government of Balochistan (PK-HD-GOB-427662-GO-RFB). [source](https://documents.worldbank.org/curated/en/099052024001093841)  
  **Predicted** If a goods line under Request for Bids with an open market approach (international or national) first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference on the World Bank notice list within 365 days. Window closes 2025-05-20.  
  **Happened** 2024-05-27, 7 days later: World Bank project P166308 (Pakistan), Solarization of BHU's and RHC's in focused Districts of BHCIP. [OP00292131](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00292131)
- **Saw** 2025-02-19: World Bank project P158570 (Zambia), Supply and delivery of homeeconomics equipment for 120 secondary schools | RFB | Open - National | est USD 1800000.0 | planned notice 2025-04-05 | agency: Ministry of General Education (ZM-MOGE-476141-GO-RFB). [source](https://documents.worldbank.org/curated/en/099021925103542165)  
  **Predicted** If a goods line under Request for Bids with an open market approach (international or national) first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference on the World Bank notice list within 365 days. Window closes 2026-02-19.  
  **Happened** 2025-04-14, 54 days later: World Bank project P158570 (Zambia), Supply and delivery of home economics equipment for 120 secondary schools. [OP00351872](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00351872)
- **Saw** 2025-10-08: World Bank project P172945 (Pakistan), Procurement of Hight Resolution Satellite / Aerial Imagery for Phase 1 Districts | RFB | Open - National | est USD 850000.0 | planned notice 2025-10-28 | agency: Punjab Land Records Authority (PK-PLRA-516784-GO-RFB). [source](https://documents.worldbank.org/curated/en/099100825041518122)  
  **Predicted** If a goods line under Request for Bids with an open market approach (international or national) first appears as not yet launched in a published World Bank procurement plan, expect an invitation for bids quoting the same reference on the World Bank notice list within 365 days. Window closes 2026-10-08.  
  **Happened** 2025-10-27, 19 days later: World Bank project P172945 (Pakistan), Procurement of Hight Resolution Satellite / Aerial Imagery for Phase 1 Districts. [OP00404236](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00404236)

Signals with no tender (false alarms): 2023-07-11 World Bank project P127702 (Jordan) (JO-MOENV-370903-GO-RFB); 2024-05-09 World Bank project P164845 (Rwanda) (RW-RBC-397516-GO-RFB); 2024-02-26 World Bank project P152698 (India) (IN-MAHARASHTRASW-346534-GO-RFB).

Corpus: 4,720,359 notices (2,120,847 calls), 2011-01-07 to 2026-11-27; plus lab/corpus_extra/w4df-wb-goods-notices.jsonl (18280 tenders). Thresholds: lab/bench.py, top of file.

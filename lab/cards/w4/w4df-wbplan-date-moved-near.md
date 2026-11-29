# PROVEN: World Bank procurement plans: planned notice date re-set to within 60 days

**Idea.** When a borrower edits the planned notice date of a pending line to a date in the next two months, the launch is being prepared.
**Rule.** If the planned notice date of a pending Request for Bids line is changed, in a new version of a World Bank procurement plan, to a date 0 to 60 days after that version, expect an invitation for bids quoting the same reference within 180 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports API v3, procurement plans (STEP exports), successive versions compared

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1593 in the file, 1421 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 508 of 1421 (95% interval 33% to 38%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 79%; n=1360) |
| Baseline 2: matched organisations without the signal | 25% (1011 control organisations) |
| Same organisations, same length of time just before the signal | 65% |
| Lift over random days | 7.27 (95% interval 6.23 to 8.49) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.17 (95% interval 2.88 to 3.49) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 642 codes ever seen in a notice |
| Lead time (signal to tender) | median 39.0 days; middle half 12.0 to 88.2; 56% at least 30 days ahead (n=508) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the invitation for bids
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 1533 | 27% (409) | n/a (0 of 0) | 7.75 |
| balanced | 180 | 1421 | 36% (508) | n/a (0 of 0) | 7.27 |
| wide | 365 | 1218 | 40% (488) | n/a (0 of 0) | 7.60 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1421 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 33% to 38% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 642 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 7.27 (95% interval 6.23 to 8.49) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 39.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-12: before 35% (349 of 994), after 37% (159 of 427)

## Leakage
- Signals with any linked tender: 642. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 77 (15%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 642; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-06-12: before 35% (349 of 994), after 37% (159 of 427). Holds.

## Organisations
- 389 organisations in the signals, 378 found as buyers in the corpus (372 exact name, 0 by name inside name, 6 by key words, 0 by national id); 11 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-04-28: World Bank project P169267 (Burkina Faso), Fourniture, installation et configuration d’équipements (serveurs, logiciels ou licence ,etc..) pour la mise en place d'un centre de données | planned notice date moved 2023-05-10 -> 2023-06-20 | Open - International | est USD 0.0 (BF-FONCIER-352247-GO-RFB). [source](https://documents.worldbank.org/curated/en/099042823023537387)  
  **Predicted** If the planned notice date of a pending Request for Bids line is changed, in a new version of a World Bank procurement plan, to a date 0 to 60 days after that version, expect an invitation for bids quoting the same reference within 180 days. Window closes 2023-10-25.  
  **Happened** 2023-06-06, 39 days later: World Bank project P169267 (Burkina Faso), Fourniture, installation et configuration d’équipements (serveurs, logiciels ou licence , etc..) pour la mise en place d'un centre de données de réplication au profit de la Direction Générale des Services Informatiques ( DGSI).. [OP00231040](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00231040)
- **Saw** 2024-02-07: World Bank project P163353 (Nigeria), Backlog Maintenance/Rehabilitation of 60.03km of Rural Roads in Plateau State (Lots 1-2) | planned notice date moved 2022-12-06 -> 2024-02-20 | Open - National | est USD 5640000.0 (NG-PLATEAURAAMP-230792-CW-RFB). [source](https://documents.worldbank.org/curated/en/099020724114040105)  
  **Predicted** If the planned notice date of a pending Request for Bids line is changed, in a new version of a World Bank procurement plan, to a date 0 to 60 days after that version, expect an invitation for bids quoting the same reference within 180 days. Window closes 2024-08-05.  
  **Happened** 2024-02-19, 12 days later: World Bank project P163353 (Nigeria), Backlog Maintenance/Rehabilitation of 60.03km of Rural Roads in Plateau State (Lots 1-2). [OP00274319](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00274319)
- **Saw** 2025-01-14: World Bank project P173088 (Somalia), Plant, Design, installs test and commissions of Hybrid /offgrid Solar Photovoltaic Plantswith Battery Energy StorageSystem for 28 education  | planned notice date moved 2024-10-02 -> 2025-01-22 | Open - International | est USD 549000.0 (SO-MOEM-445081-CW-RFB). [source](https://documents.worldbank.org/curated/en/099011425090030577)  
  **Predicted** If the planned notice date of a pending Request for Bids line is changed, in a new version of a World Bank procurement plan, to a date 0 to 60 days after that version, expect an invitation for bids quoting the same reference within 180 days. Window closes 2025-07-13.  
  **Happened** 2025-01-18, 4 days later: World Bank project P173088 (Somalia), Plant, Design, installs test and commissions of Hybrid /off grid Solar Photovoltaic Plants with Battery Energy Storage System for 28  education facilities in Marodijeeh and Awdal regions of Somaliland with two years  O&M service.. [OP00334354](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00334354)
- **Saw** 2025-06-09: World Bank project P175830 (Senegal), Travaux de reprofilage et d'aménagement de Marigot deMbao et de réalisation de l'exutoire duBV de Mbao | planned notice date moved 2025-03-05 -> 2025-07-05 | Open - National | est USD 0.0 (SN-ADM-462273-CW-RFB). [source](https://documents.worldbank.org/curated/en/099060925102038390)  
  **Predicted** If the planned notice date of a pending Request for Bids line is changed, in a new version of a World Bank procurement plan, to a date 0 to 60 days after that version, expect an invitation for bids quoting the same reference within 180 days. Window closes 2025-12-06.  
  **Happened** 2025-10-21, 134 days later: World Bank project P175830 (Senegal), Travaux de reprofilage et d'aménagement de Marigot de Mbao et de réalisation de l'exutoire duBV de Mbao. [OP00401955](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00401955)
- **Saw** 2025-11-03: World Bank project P502464 (Malawi), Supply and Delivery of Motorcycles | planned notice date moved 2025-10-19 -> 2025-11-21 | Open - National | est USD 250000.0 (MW-ESCOM-513395-GO-RFB). [source](https://documents.worldbank.org/curated/en/099110325074028379)  
  **Predicted** If the planned notice date of a pending Request for Bids line is changed, in a new version of a World Bank procurement plan, to a date 0 to 60 days after that version, expect an invitation for bids quoting the same reference within 180 days. Window closes 2026-05-02.  
  **Happened** 2026-01-30, 88 days later: World Bank project P502464 (Malawi), Supply and Delivery of Motorcycles. [OP00423682](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00423682)

Signals with no tender (false alarms): 2024-05-13 World Bank project P131324 (Pakistan) (PK-AFOFSBIP-98657-CW-RFB); 2025-07-15 World Bank project P172615 (Pakistan) (PK-NHSPFEDERAL-483474-GO-RFB); 2024-04-29 World Bank project P166328 (Dominica) (DM-MAF-362242-GO-RFB).

Corpus: 4,720,359 notices (2,120,847 calls), 2005-08-30 to 2026-11-27; plus lab/corpus_extra/w4df-wb-notices.jsonl (46431 tenders). Thresholds: lab/bench.py, top of file.

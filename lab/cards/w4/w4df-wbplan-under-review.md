# PROVEN: World Bank procurement plans: a line turns Under Review before any notice

**Idea.** In STEP the bidding documents of a line go to the Bank for review just before the notice is published; the status change shows in the next plan version.
**Rule.** If a works, goods or non-consulting line under Request for Bids changes from Pending Implementation to Under Review in a new version of a World Bank procurement plan, expect an invitation for bids quoting the same reference within 180 days.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports API v3, procurement plans (STEP exports), successive versions compared

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 715 in the file, 590 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 58%: 344 of 590 (95% interval 54% to 62%) |
| Baseline 1: same organisations, random days away from the signal's own window | 11% (organisation level; after the signal: 91%; n=588) |
| Baseline 2: matched organisations without the signal | 23% (839 control organisations) |
| Same organisations, same length of time just before the signal | 70% |
| Lift over random days | 8.22 (95% interval 6.53 to 10.35) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.91 (95% interval 3.37 to 4.54) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 442 codes ever seen in a notice |
| Lead time (signal to tender) | median 34.0 days; middle half 15.0 to 69.0; 55% at least 30 days ahead (n=344) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the invitation for bids
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 658 | 49% (324) | n/a (0 of 0) | 9.82 |
| balanced | 180 | 590 | 58% (344) | n/a (0 of 0) | 8.22 |
| wide | 365 | 493 | 63% (311) | n/a (0 of 0) | 8.02 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 590 scoreable signals (need 30)
- PASS **hit rate**: 58%, 95% interval 54% to 62% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 442 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 8.22 (95% interval 6.53 to 10.35) over a baseline of 11%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 34.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-07-14: before 59% (244 of 413), after 56% (100 of 177)

## Leakage
- Signals with any linked tender: 442. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 38 (11%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 442; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2025-07-14: before 59% (244 of 413), after 56% (100 of 177). Holds.

## Organisations
- 276 organisations in the signals, 272 found as buyers in the corpus (271 exact name, 0 by name inside name, 1 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-08-06: World Bank project P173315 (Somalia), Rehabilitation of Bulo Bartire Irrigation Canal in Kismayo, Jubaland State | status now Under Review | Open - National | est USD 0.0 (SO-MOF-369642-CW-RFB). [source](https://documents.worldbank.org/curated/en/099080623132565563)  
  **Predicted** If a works, goods or non-consulting line under Request for Bids changes from Pending Implementation to Under Review in a new version of a World Bank procurement plan, expect an invitation for bids quoting the same reference within 180 days. Window closes 2024-02-02.  
  **Happened** 2023-08-21, 15 days later: World Bank project P173315 (Somalia), Rehabilitation of Bulo Bartire Irrigation Canal in Kismayo, Jubaland State. [OP00243119](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00243119)
- **Saw** 2024-10-29: World Bank project P170941 (Kenya), Provision of Internet CapacityLOT 1: Primary Internet Capacity (Internet Protocol Transit) for One Government NetworkLOT 2: Secondary Internet Capacity (Interne | status now Under Review | Open - International | est USD 10000000.0 (KE-ICTA-443118-NC-RFB). [source](https://documents.worldbank.org/curated/en/099102924131014481)  
  **Predicted** If a works, goods or non-consulting line under Request for Bids changes from Pending Implementation to Under Review in a new version of a World Bank procurement plan, expect an invitation for bids quoting the same reference within 180 days. Window closes 2025-04-27.  
  **Happened** 2025-02-20, 114 days later: World Bank project P170941 (Kenya), Provision of Internet Capacity  
LOT 1: Primary Internet Capacity (Internet Protocol Transit) for One Government Network  
LOT 2: Secondary Internet Capacity (Internet Protocol Transit) for One Government Network. [OP00341021](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00341021)
- **Saw** 2025-01-22: World Bank project P175237 (Nigeria), Construction of Storm Water Drainage Structures for Mokwa and Babban Rami Gully Erosion Sitesin Niger State | status now Under Review | Open - National | est USD 0.0 (NG-NIGERSTATEACRESAL-423336-CW-RFB). [source](https://documents.worldbank.org/curated/en/099012225021540043)  
  **Predicted** If a works, goods or non-consulting line under Request for Bids changes from Pending Implementation to Under Review in a new version of a World Bank procurement plan, expect an invitation for bids quoting the same reference within 180 days. Window closes 2025-07-21.  
  **Happened** 2025-04-01, 69 days later: World Bank project P175237 (Nigeria), Construction of Storm Water Drainage Structures for  Mokwa and Babban Rami Gully Erosion Sites in Niger State. [OP00349152](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00349152)
- **Saw** 2025-01-28: World Bank project P178701 (Madagascar), Fourniture des Pièces de Rechange (PR) pour lescentrales hydroélectriques RIA et régions réparties en trois lots :- Lot 1 : PR - Equipements Electriques- Lot 2  | status now Under Review | Open - International | est USD 3500000.0 (MG-DECIM-P178701-471002-GO-RFB). [source](https://documents.worldbank.org/curated/en/099012825082017818)  
  **Predicted** If a works, goods or non-consulting line under Request for Bids changes from Pending Implementation to Under Review in a new version of a World Bank procurement plan, expect an invitation for bids quoting the same reference within 180 days. Window closes 2025-07-27.  
  **Happened** 2025-02-03, 6 days later: World Bank project P178701 (Madagascar), Fourniture des Pièces de Rechange (PR) pour les centrales hydroélectriques RIA et régions réparties en trois lots :
- Lot 1 : PR - Equipements Electriques 
- Lot 2 : PR- Equipements Mécaniques 
- Lot 3: Lubrifiants, Outillages et Quincailleries. [OP00337160](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00337160)
- **Saw** 2026-03-19: World Bank project P176731 (Ethiopia), Procurement of: Lot-1; Supply ofTransformers & associated bay equipment for Gelan, Legetafo & Sululta SubstationLot-2, Supply of Transformers & associated bay e | status now Under Review | Open - International | est USD 57545088.98 (ET-EEP-533130-GO-RFB). [source](https://documents.worldbank.org/curated/en/099031926112510198)  
  **Predicted** If a works, goods or non-consulting line under Request for Bids changes from Pending Implementation to Under Review in a new version of a World Bank procurement plan, expect an invitation for bids quoting the same reference within 180 days. Window closes 2026-09-15.  
  **Happened** 2026-04-22, 34 days later: World Bank project P176731 (Ethiopia), Procurement of: Lot-1; Supply of Transformers & associated bay equipment for Gelan, Legetafo & Sululta Substation
Lot-2,  Supply of Transformers & associated bay equipment for Addis West, Gefersa, Cotobie, Kaliti II, Mekanissa, Torhayiloch & Sebeta-I  Sub. [OP00439432](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00439432)

Signals with no tender (false alarms): 2023-02-23 World Bank project P157929 (India) (IN-IWT-338275-CW-RFB); 2023-03-29 World Bank project P170466 (Uganda) (UG-MWE-340127-NC-RFB); 2024-01-16 World Bank project P165982 (Pakistan) (PK-FBR-391428-GO-RFB).

Corpus: 4,720,359 notices (2,120,847 calls), 2005-08-30 to 2026-11-27; plus lab/corpus_extra/w4df-wb-notices.jsonl (46431 tenders). Thresholds: lab/bench.py, top of file.

# PARTIAL: World Bank: medical and lab goods lines in borrowers' published procurement plans

**Idea.** Every World Bank project publishes a procurement plan listing each contract with a reference number before it is tendered; the bid invitation later quotes the same reference.
**Rule.** If a published plan lists a medical goods line that has not been launched, expect a World Bank bid invitation quoting the same reference within 540 days of the plan.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports, procurement plans (STEP exports)

**Verdict: PARTIAL.** fails: hit rate (5.8%, 95% interval 3.9% to 8.8% (lower end must reach 10%)); fails: the code is not in tenders before the signal (18 of 48 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.64 (95% interval 1.39 to 1.93) over a baseline of 35%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (38% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 499 in the file, 360 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 5.8%: 21 of 360 (95% interval 3.9% to 8.8%) |
| Baseline 1: same organisations, random days away from the signal's own window | 35% (organisation level; after the signal: 58%; n=360) |
| Baseline 2: matched organisations without the signal | 39% (698 control organisations) |
| Same organisations, same length of time just before the signal | 82% |
| Lift over random days | 1.64 (95% interval 1.39 to 1.93) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.50 (95% interval 1.28 to 1.75) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 38 of 195 codes ever seen in a notice |
| Lead time (signal to tender) | median 70.0 days; middle half 38.0 to 161.0; 76% at least 30 days ahead (n=21) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the bid invitation
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 499 | 5.4% (27) | n/a (0 of 0) | 1.92 |
| balanced | 540 | 360 | 5.8% (21) | n/a (0 of 0) | 1.64 |
| wide | 730 | 119 | 2.5% (3) | n/a (0 of 0) | 1.19 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 360 scoreable signals (need 30)
- FAIL **hit rate**: 5.8%, 95% interval 3.9% to 8.8% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 18 of 48 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.64 (95% interval 1.39 to 1.93) over a baseline of 35%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 38% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 70.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-30: before 5.1% (13 of 253), after 7.5% (8 of 107)

## Leakage
- Signals with any linked tender: 48. Tender on or before the signal (and none after): 18. Same procedure as the signal: 0. Share not ahead: 38%.
- Hits inside 7 days: 2 (9.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 195; already in a notice on or before the signal date: 38; only ever in awards, direct awards or prior notices (no call): 147.

## Out of time
- cut 2024-12-30: before 5.1% (13 of 253), after 7.5% (8 of 107). Holds.

## Organisations
- 173 organisations in the signals, 173 found as buyers in the corpus (173 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-12-02: World Bank project P166020 (India), / Procurement of Life Saving and Firefighting appliances for Vessels & Jetties NON CONSULTING SERVICES Activity Reference No. / Description CONSULTING FIRMS Activity Reference No. | method RFB | status PendingImplementation (IN-WBTIDCL-442951-GO-RFB). [source](http://documents.worldbank.org/curated/en/099120224090031869)  
  **Predicted** If a published plan lists a medical goods line that has not been launched, expect a World Bank bid invitation quoting the same reference within 540 days of the plan. Window closes 2026-05-26.  
  **Happened** 2025-12-30, 393 days later: World Bank project P166020 (India), Procurement of Life Saving and Firefighting appliances for Vessels & Jetties. [OP00418541](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00418541)
- **Saw** 2024-12-09: World Bank project P175382 (Burkina Faso), Q / Fourniture de matériels médico-technique pour les hangars et salle d'hospitali sation construites dans le c adre des normalisations sa nitaires du PUDTR | method RFQ | status PendingImplementation (BF-PUDTR-463491-GO-RFQ). [source](http://documents.worldbank.org/curated/en/099120924083036265)  
  **Predicted** If a published plan lists a medical goods line that has not been launched, expect a World Bank bid invitation quoting the same reference within 540 days of the plan. Window closes 2026-06-02.  
  **Happened** 2025-01-16, 38 days later: World Bank project P175382 (Burkina Faso), Fourniture de matériels médico-technique pour les hangars et salle d'hospitalisation construites dans le cadre des normalisations sanitaires du PUDTR. [OP00333988](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00333988)
- **Saw** 2024-12-11: World Bank project P173296 (Uganda), Supply of 200 Plant Clinic Kis Under Lots 1 & 2 NON CONSULTING SERVICES Activity Reference No. / Description | method RFB | status PendingImplementation (UG-MAAIF-465713-GO-RFB). [source](http://documents.worldbank.org/curated/en/099121124000022605)  
  **Predicted** If a published plan lists a medical goods line that has not been launched, expect a World Bank bid invitation quoting the same reference within 540 days of the plan. Window closes 2026-06-04.  
  **Happened** 2025-02-19, 70 days later: World Bank project P173296 (Uganda), Supply of 200 Plant Clinic Kits Under Lots 1 & 2. [OP00340767](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00340767)
- **Saw** 2024-12-13: World Bank project P176164 (Sri Lanka), P urchasing of Laboratory of E quipment & Machineries (Tri axial Testing Machine -1 Nos & Odeometer - 1Nos) NON CONSULTING SERVICES Activity Reference No. / Description CONSULTING | method RFB | status PendingImplementation (LK-RDA-461286-GO-RFB). [source](http://documents.worldbank.org/curated/en/099121324052521440)  
  **Predicted** If a published plan lists a medical goods line that has not been launched, expect a World Bank bid invitation quoting the same reference within 540 days of the plan. Window closes 2026-06-06.  
  **Happened** 2025-05-23, 161 days later: World Bank project P176164 (Sri Lanka), Purchasing of Laboratory of Equipment & Machineries (Triaxial Testing Machine -1 Nos & Odeometer - 1Nos). [OP00359447](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00359447)
- **Saw** 2024-12-20: World Bank project P170941 (Kenya), S upply & Delivery of Printers,Scanners, Photocopiers & UP S Lot 1: 50No. Type 1 Printer, 50No. Type 2 Printer & 5No. Type 3 Printer Lot 2: 100No. Type 1 Scanne r & 1No. Type 2 Sca | method RFB | status PendingImplementation (KE-ICTA-466783-GO-RFB). [source](http://documents.worldbank.org/curated/en/099122024040570945)  
  **Predicted** If a published plan lists a medical goods line that has not been launched, expect a World Bank bid invitation quoting the same reference within 540 days of the plan. Window closes 2026-06-13.  
  **Happened** 2025-01-06, 17 days later: World Bank project P170941 (Kenya), Supply & Delivery of Printers, Scanners, Photocopiers & UPS Lot 1: 50No. Type 1 Printer, 150No. Type 2 Printer & 5No. Type 3 Printer Lot 2: 100No. Type 1 Scanner & 1No. Type 2 Scanner Lot 3: 30No Type 1 Photocopier, 53No. Type 2 & 500No. UPS. [OP00331895](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00331895)

Signals with no tender (false alarms): 2024-12-30 World Bank project P174185 (Zambia) (ZM-MOH-286553-GO-RFQ); 2024-12-03 World Bank project P173373 (Rwanda) (RW-RISA-309742-GO-RFB); 2024-10-22 World Bank project P165870 (Haiti) (HT-UCP/MICT-262570-GO-RF).

## Earlier claim
- {"where": "signals/proof/devbank-plans.md (forward table); signals_summary.csv row devbank-plans", "n_signals": null, "hit_rate": 0.27, "median_lead_days": 44, "baseline": null, "verdict": "PROVEN (backward), forward modest", "text": "forward: 18 to 36% of not-yet-launched medical goods lines under RFB led to a notice on the World Bank site within 12 to 18 months; backward: 722 of 1,092 medical goods tenders quoted a reference already printed in a plan, median 44 days earlier"}

Corpus: 4,720,359 notices (2,120,847 calls), 2015-01-01 to 2026-11-27; plus lab/corpus_extra/wb-procurement-notices-all.jsonl (398912 tenders). Thresholds: lab/bench.py, top of file.

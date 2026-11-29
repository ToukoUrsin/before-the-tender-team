# PARTIAL: World Bank: not-yet-launched plan lines under an open market approach, all sectors (joined on the STEP activity number)

**Idea.** A World Bank procurement plan says for each planned contract whether it will be advertised openly; the open ones later appear on the World Bank notice list under the same STEP activity number.
**Rule.** If a published plan lists a not-yet-launched line under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports, procurement plans (STEP exports)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (310 of 1805 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.82 (95% interval 2.71 to 2.94) over a baseline of 30%; need 1.5 with the lower end above 1.2); fails: signal really ahead of the tender (17% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 15895 in the file, 5539 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 1077 of 5539 (95% interval 18% to 21%) |
| Baseline 1: same organisations, random days away from the signal's own window | 30% (organisation level; after the signal: 84%; n=5527) |
| Baseline 2: matched organisations without the signal | 28% (1508 control organisations) |
| Same organisations, same length of time just before the signal | 84% |
| Lift over random days | 2.82 (95% interval 2.71 to 2.94) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.04 (95% interval 2.91 to 3.17) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 492 of 5656 codes ever seen in a notice |
| Lead time (signal to tender) | median 86.0 days; middle half 38.0 to 197.0; 78% at least 30 days ahead (n=1077) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which market approach on the plan line counts
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["open international"] | 1356 | 26% (349) | n/a (0 of 0) | 2.81 |
| balanced | ["open international", "open national"] | 5539 | 19% (1077) | n/a (0 of 0) | 2.82 |
| wide | ["open international", "open national", "limited", "market approach not stated"] | 11633 | 9.3% (1086) | n/a (0 of 0) | 2.39 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5539 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 18% to 21% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 310 of 1805 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.82 (95% interval 2.71 to 2.94) over a baseline of 30%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 17% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 86.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-04: before 20% (764 of 3891), after 19% (313 of 1648)

## Leakage
- Signals with any linked tender: 1805. Tender on or before the signal (and none after): 306. Same procedure as the signal: 0. Share not ahead: 17%.
- Hits inside 7 days: 67 (6.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 5656; already in a notice on or before the signal date: 492; only ever in awards, direct awards or prior notices (no call): 3851.

## Out of time
- cut 2025-04-04: before 20% (764 of 3891), after 19% (313 of 1648). Holds.

## Organisations
- 895 organisations in the signals, 891 found as buyers in the corpus (891 exact name, 0 by name inside name, 0 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-10-21: World Bank project P173070 (Gambia, The), GM-CPCU-454615-GO-RFB |  Procurement of 1000 Seeder s and Shine hoes  | method RFB | status PendingImplementation (STEP-454615-GO). [source](http://documents.worldbank.org/curated/en/099102124092037663)  
  **Predicted** If a published plan lists a not-yet-launched line under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-04-14.  
  **Happened** 2025-05-06, 197 days later: World Bank project P173070 (Gambia, The), Procurement of 1000 Seeders and Shine hoes. [OP00355961](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00355961)
- **Saw** 2024-12-09: World Bank project P175382 (Burkina Faso), BF-PUDTR-463491-GO-RFQ |  Q / Fourniture de matérielsmédico-technique pour les hangars et salle d'hospitali sation construites dans le cadre des normalisations sanitaires du PUDTR | method RFQ | status PendingImplementation (STEP-463491-GO). [source](http://documents.worldbank.org/curated/en/099120924083036265)  
  **Predicted** If a published plan lists a not-yet-launched line under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-06-02.  
  **Happened** 2025-01-16, 38 days later: World Bank project P175382 (Burkina Faso), Fourniture de matériels médico-technique pour les hangars et salle d'hospitalisation construites dans le cadre des normalisations sanitaires du PUDTR. [OP00333988](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00333988)
- **Saw** 2024-12-17: World Bank project P178161 (Rwanda), RW-MOE-447724-CS-QCBS |  International consultancy tocarryout feasibility study, pliminary Design, Detailed En gineering Design for flood control measures in Volcano Region and Vunga corridor | method QCBS | status UnderReview (STEP-447724-CS). [source](http://documents.worldbank.org/curated/en/099121724115030429)  
  **Predicted** If a published plan lists a not-yet-launched line under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-06-10.  
  **Happened** 2025-03-13, 86 days later: World Bank project P178161 (Rwanda), International consultancy to carryout feasibility study, preliminary Design, Detailed Engineering Design for flood control measures in Volcano Region and Vunga corridor. [OP00345343](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00345343)
- **Saw** 2024-12-17: World Bank project P175298 (Mozambique), MZ-MISAU-458764-GO-RFB |  Acquisition of Cell Phones foPASP, PSSB-SC and PASD-PE Beneficiares. 100.000 units for Cabo Delgado, Nampula and NiassaNON CONSULTING SERVICESActivity Reference No. / Description  | method RFB | status PendingImplementation (STEP-458764-GO). [source](http://documents.worldbank.org/curated/en/099121724061577389)  
  **Predicted** If a published plan lists a not-yet-launched line under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-06-10.  
  **Happened** 2025-12-04, 352 days later: World Bank project P175298 (Mozambique), Acquisition of Cell Phones for PASP, PSSB-SC and PASD-PE Beneficiares. 100.000 units for Cabo Delgado, Nampula and Niassa. [OP00339408](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00339408)
- **Saw** 2024-12-20: World Bank project P155875 (Albania), AL-ADF-467721-CS-QCBS | C onsultant Service for: “Product Development & Municipal support– package 3INDIVIDUAL CONSULTANTSActivity Reference No. / Description  | method QCBS | status PendingImplementation (STEP-467721-CS). [source](http://documents.worldbank.org/curated/en/099122024122041747)  
  **Predicted** If a published plan lists a not-yet-launched line under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-06-13.  
  **Happened** 2024-12-30, 10 days later: World Bank project P155875 (Albania), Consultant Service for: “Product Development & Municipal support– package 3. [OP00330953](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00330953)

Signals with no tender (false alarms): 2024-12-17 World Bank project P179507 (Zambia) (STEP-460026-CS); 2024-10-28 World Bank project P156210 (Cameroon) (STEP-451330-CS); 2024-12-16 World Bank project P166100 (Mozambique) (STEP-463764-NC).

Corpus: 4,720,359 notices (2,120,847 calls), 2015-01-01 to 2026-11-27; plus lab/corpus_extra/wb-procurement-notices-all.jsonl (398912 tenders). Thresholds: lab/bench.py, top of file.

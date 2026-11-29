# PROVEN: World Bank: plan lines with status Pending Implementation under an open market approach, all sectors (joined on the STEP activity number); only notices with at least 7 days left on the day they were posted; one event per activity number, dated by the earliest plan that holds it

**Idea.** A World Bank procurement plan says for each planned contract whether it will be advertised openly; the open ones later appear on the World Bank notice list under the same STEP activity number.
**Rule.** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports, procurement plans (STEP exports)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 12654 in the file, 4663 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 746 of 4663 (95% interval 15% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 28% (organisation level; after the signal: 79%; n=4654) |
| Baseline 2: matched organisations without the signal | 26% (1532 control organisations) |
| Same organisations, same length of time just before the signal | 80% |
| Lift over random days | 2.83 (95% interval 2.70 to 2.97) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.02 (95% interval 2.87 to 3.18) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 202 of 4710 codes ever seen in a notice |
| Lead time (signal to tender) | median 76.0 days; middle half 35.0 to 175.8; 76% at least 30 days ahead (n=746) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which market approach on the plan line counts
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["open international"] | 1105 | 25% (271) | n/a (0 of 0) | 2.97 |
| balanced | ["open international", "open national"] | 4663 | 16% (746) | n/a (0 of 0) | 2.83 |
| wide | ["open international", "open national", "limited", "market approach not stated"] | 9879 | 7.6% (752) | n/a (0 of 0) | 2.42 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4663 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 15% to 17% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 92 of 1102 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.83 (95% interval 2.70 to 2.97) over a baseline of 28%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 8.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 76.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-20: before 16% (511 of 3281), after 17% (235 of 1382)

## Leakage
- Signals with any linked tender: 1102. Tender on or before the signal (and none after): 89. Same procedure as the signal: 0. Share not ahead: 8.1%.
- Hits inside 7 days: 45 (6.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 4710; already in a notice on or before the signal date: 202; only ever in awards, direct awards or prior notices (no call): 3608.

## Out of time
- cut 2024-12-20: before 16% (511 of 3281), after 17% (235 of 1382). Holds.

## Organisations
- 894 organisations in the signals, 890 found as buyers in the corpus (890 exact name, 0 by name inside name, 0 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-10-07: World Bank project P180266 (Mauritius), MU-AML-454763-CS-INDV | R ecruitment of Communicatio IBns Specialist  | method INDV | status PendingImplementation (STEP-454763-CS). [source](http://documents.worldbank.org/curated/en/099100724093510613)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-03-31.  
  **Happened** 2024-10-16, 9 days later: World Bank project P180266 (Mauritius), Recruitment of Communications Specialist. [OP00316121](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00316121)
- **Saw** 2024-11-21: World Bank project P178891 (South Sudan), SS-MOED-462843-CS-INDV |  Distribution, Planning and Design Engineer | method INDV | status PendingImplementation (STEP-462843-CS). [source](http://documents.worldbank.org/curated/en/099112124015520164)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-05-15.  
  **Happened** 2025-02-05, 76 days later: World Bank project P178891 (South Sudan), Distribution, Planning and Design Engineer. [OP00337724](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00337724)
- **Saw** 2024-12-02: World Bank project P176404 (India), IN-CWDA-435312-GO-RFB | P urchase of assessment and therapy equipments for 14 Sub Division OSCs 6 Pilot Distrts of Mayiladuthurai-2, Naga pattinam-2, Tiruppur-3, Villuuram-3, Tiruvarur-2 and Kallakuruchi- | method RFB | status PendingImplementation (STEP-435312-GO). [source](http://documents.worldbank.org/curated/en/099120224084025001)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-05-26.  
  **Happened** 2025-10-30, 332 days later: World Bank project P176404 (India), Purchase of assessment and therapy equipments for 13 Sub Division OSCs 6 Pilot Districts of Mayiladuthurai-2, Nagapattinam-2, Tiruppur-3, Villupuram-2, Tiruvarur-2 and Kallakuruchi-2 to equip with appropriate equipments, materials, etc.. [OP00405267](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00405267)
- **Saw** 2024-12-09: World Bank project P166309 (Pakistan), PK-EDUPMU-462582-GO-RFQ |  / Procurement of Video Confe rence System for E&SED Con ference Room.NON CONSULTING SERVICESActivity Reference No. / Description CONSULTING FIRMSActivity Reference No. / Descripti | method RFQ | status PendingImplementation (STEP-462582-GO). [source](http://documents.worldbank.org/curated/en/099120924081520773)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-06-02.  
  **Happened** 2025-01-13, 35 days later: World Bank project P166309 (Pakistan), Procurement of Video Conference System for E&SED Conference Room.. [OP00330029](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00330029)
- **Saw** 2024-12-23: World Bank project P180931 (World), DJ-MCPT-454598-GO-RFB | A cquisition des équipements p our l'université de djibouti | method RFB | status PendingImplementation (STEP-454598-GO). [source](http://documents.worldbank.org/curated/en/099122324060536491)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-06-16.  
  **Happened** 2025-06-16, 175 days later: World Bank project P180931 (Eastern and Southern Africa), Acquisition des équipements pour l'université de djibouti. [OP00344626](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00344626)

Signals with no tender (false alarms): 2024-10-01 World Bank project P175846 (Cameroon) (STEP-432297-GO); 2024-12-02 World Bank project P176404 (India) (STEP-436096-GO); 2024-12-20 World Bank project P172627 (Malawi) (STEP-313487-GO).

Corpus: 4,720,359 notices (2,120,847 calls), 2015-01-01 to 2026-11-27; plus lab/corpus_extra/wb-procurement-notices-all-open-a-week-when-posted.jsonl (398912 tenders). Thresholds: lab/bench.py, top of file.

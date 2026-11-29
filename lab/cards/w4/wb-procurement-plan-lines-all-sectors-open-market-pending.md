# PROVEN: World Bank: plan lines with status Pending Implementation under an open market approach, all sectors (joined on the STEP activity number)

**Idea.** A World Bank procurement plan says for each planned contract whether it will be advertised openly; the open ones later appear on the World Bank notice list under the same STEP activity number.
**Rule.** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports, procurement plans (STEP exports)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 15194 in the file, 5236 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 996 of 5236 (95% interval 18% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 30% (organisation level; after the signal: 84%; n=5224) |
| Baseline 2: matched organisations without the signal | 28% (1508 control organisations) |
| Same organisations, same length of time just before the signal | 83% |
| Lift over random days | 2.83 (95% interval 2.71 to 2.96) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.04 (95% interval 2.90 to 3.18) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 259 of 5198 codes ever seen in a notice |
| Lead time (signal to tender) | median 92.0 days; middle half 40.0 to 204.0; 79% at least 30 days ahead (n=996) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which market approach on the plan line counts
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["open international"] | 1213 | 26% (310) | n/a (0 of 0) | 3.01 |
| balanced | ["open international", "open national"] | 5236 | 19% (996) | n/a (0 of 0) | 2.83 |
| wide | ["open international", "open national", "limited", "market approach not stated"] | 11139 | 9.0% (1002) | n/a (0 of 0) | 2.38 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5236 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 18% to 20% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 129 of 1512 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.83 (95% interval 2.71 to 2.96) over a baseline of 30%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 8.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 92.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-04: before 19% (695 of 3685), after 19% (301 of 1551)

## Leakage
- Signals with any linked tender: 1512. Tender on or before the signal (and none after): 125. Same procedure as the signal: 0. Share not ahead: 8.3%.
- Hits inside 7 days: 52 (5.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 5198; already in a notice on or before the signal date: 259; only ever in awards, direct awards or prior notices (no call): 3686.

## Out of time
- cut 2025-04-04: before 19% (695 of 3685), after 19% (301 of 1551). Holds.

## Organisations
- 894 organisations in the signals, 890 found as buyers in the corpus (890 exact name, 0 by name inside name, 0 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-10-22: World Bank project P176867 (Kenya), KE-MOE-427412-GO-RFB | Pr ocurement of Project vehicle sNON CONSULTING SERVICESActivity Reference No. / Description  | method RFB | status PendingImplementation (STEP-427412-GO). [source](http://documents.worldbank.org/curated/en/099102224115026960)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-04-15.  
  **Happened** 2025-01-22, 92 days later: World Bank project P176867 (Kenya), Procurement of Project vehicles. [OP00334943](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00334943)
- **Saw** 2024-12-19: World Bank project P176898 (Somalia), SO-MOECHE-467612-CS-IND |  V / M&E Specialist  | method IND | status PendingImplementation (STEP-467612-CS). [source](http://documents.worldbank.org/curated/en/099121924045041017)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-06-12.  
  **Happened** 2025-01-28, 40 days later: World Bank project P176898 (Somalia), M&E Specialist. [OP00335893](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00335893)
- **Saw** 2025-04-09: World Bank project P169548 (Indonesia), ID-DGLT-448740-CS-INDV | S enior Procurement Specialist  | method INDV | status PendingImplementation (STEP-448740-CS). [source](http://documents.worldbank.org/curated/en/099040925005520422)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-10-01.  
  **Happened** 2026-03-28, 353 days later: World Bank project P169548 (Indonesia), Senior Procurement Specialist. [OP00435003](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00435003)
- **Saw** 2025-05-14: World Bank project P507220 (Eastern and Southern Africa), KM-PREMCH-485524-CS-LCS |  / Recrutement de cabinet d’A udit PPA | method LCS | status PendingImplementation (STEP-485524-CS). [source](http://documents.worldbank.org/curated/en/099051425120520930)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-11-05.  
  **Happened** 2025-12-04, 204 days later: World Bank project P507220 (Comoros), Recrutement de cabinet d’Audit PPA. [OP00413586](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00413586)
- **Saw** 2025-06-01: World Bank project P178633 (Eastern and Southern Africa), ET-AUC-486000-CS-INDV | Hi re a individual consultant todevelop Africa CDC staff Han dbook | method INDV | status PendingImplementation (STEP-486000-CS). [source](http://documents.worldbank.org/curated/en/099060125155037228)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-11-23.  
  **Happened** 2025-06-12, 11 days later: World Bank project P178633 (Eastern and Southern Africa), Hire a individual consultant to develop Africa CDC staff Handbook. [OP00361966](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00361966)

Signals with no tender (false alarms): 2024-12-17 World Bank project P179507 (Zambia) (STEP-460026-CS); 2024-11-21 World Bank project P171967 (Eastern and Southern Africa) (STEP-458402-CS); 2024-12-16 World Bank project P166100 (Mozambique) (STEP-463753-NC).

Corpus: 4,720,359 notices (2,120,847 calls), 2015-01-01 to 2026-11-27; plus lab/corpus_extra/wb-procurement-notices-all.jsonl (398912 tenders). Thresholds: lab/bench.py, top of file.

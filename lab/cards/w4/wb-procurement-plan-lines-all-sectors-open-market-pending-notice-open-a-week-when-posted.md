# PROVEN: World Bank: plan lines with status Pending Implementation under an open market approach, all sectors (joined on the STEP activity number); only notices with at least 7 days left on the day they were posted

**Idea.** A World Bank procurement plan says for each planned contract whether it will be advertised openly; the open ones later appear on the World Bank notice list under the same STEP activity number.
**Rule.** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports, procurement plans (STEP exports)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 15194 in the file, 5236 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 15%: 788 of 5236 (95% interval 14% to 16%) |
| Baseline 1: same organisations, random days away from the signal's own window | 28% (organisation level; after the signal: 79%; n=5223) |
| Baseline 2: matched organisations without the signal | 26% (1532 control organisations) |
| Same organisations, same length of time just before the signal | 81% |
| Lift over random days | 2.80 (95% interval 2.68 to 2.93) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.00 (95% interval 2.86 to 3.15) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 259 of 5198 codes ever seen in a notice |
| Lead time (signal to tender) | median 78.0 days; middle half 36.0 to 184.2; 77% at least 30 days ahead (n=788) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which market approach on the plan line counts
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["open international"] | 1213 | 23% (281) | n/a (0 of 0) | 3.07 |
| balanced | ["open international", "open national"] | 5236 | 15% (788) | n/a (0 of 0) | 2.80 |
| wide | ["open international", "open national", "limited", "market approach not stated"] | 11139 | 7.1% (794) | n/a (0 of 0) | 2.39 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5236 scoreable signals (need 30)
- PASS **hit rate**: 15%, 95% interval 14% to 16% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 112 of 1203 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.80 (95% interval 2.68 to 2.93) over a baseline of 28%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 9.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 78.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-04: before 15% (556 of 3685), after 15% (232 of 1551)

## Leakage
- Signals with any linked tender: 1203. Tender on or before the signal (and none after): 109. Same procedure as the signal: 0. Share not ahead: 9.1%.
- Hits inside 7 days: 45 (5.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 5198; already in a notice on or before the signal date: 259; only ever in awards, direct awards or prior notices (no call): 3995.

## Out of time
- cut 2025-04-04: before 15% (556 of 3685), after 15% (232 of 1551). Holds.

## Organisations
- 894 organisations in the signals, 890 found as buyers in the corpus (890 exact name, 0 by name inside name, 0 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-10-07: World Bank project P180723 (Solomon Islands), SB-OAG-412125-CS-INDV | C IDommunications Advisor  | method INDV | status PendingImplementation (STEP-412125-CS). [source](http://documents.worldbank.org/curated/en/099100724182036250)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-03-31.  
  **Happened** 2025-04-09, 184 days later: World Bank project P180723 (Solomon Islands), Communications Advisor. [OP00351166](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00351166)
- **Saw** 2024-10-07: World Bank project P180266 (Mauritius), MU-AML-454765-CS-INDV | R ecruitment of Fisheries Specialist  | method INDV | status PendingImplementation (STEP-454765-CS). [source](http://documents.worldbank.org/curated/en/099100724093510613)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-03-31.  
  **Happened** 2024-10-16, 9 days later: World Bank project P180266 (Mauritius), Recruitment of Fisheries Specialist. [OP00316098](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00316098)
- **Saw** 2024-12-02: World Bank project P176404 (India), IN-CWDA-435312-GO-RFB | P urchase of assessment and therapy equipments for 14 Sub Division OSCs 6 Pilot Distrts of Mayiladuthurai-2, Naga pattinam-2, Tiruppur-3, Villuuram-3, Tiruvarur-2 and Kallakuruchi- | method RFB | status PendingImplementation (STEP-435312-GO). [source](http://documents.worldbank.org/curated/en/099120224084025001)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-05-26.  
  **Happened** 2025-10-30, 332 days later: World Bank project P176404 (India), Purchase of assessment and therapy equipments for 13 Sub Division OSCs 6 Pilot Districts of Mayiladuthurai-2, Nagapattinam-2, Tiruppur-3, Villupuram-2, Tiruvarur-2 and Kallakuruchi-2 to equip with appropriate equipments, materials, etc.. [OP00405267](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00405267)
- **Saw** 2025-04-16: World Bank project P174594 (Papua New Guinea), PG-DOT-487737-CS-INDV | C IDommunications Specialist  | method INDV | status PendingImplementation (STEP-487737-CS). [source](http://documents.worldbank.org/curated/en/099041625010085103)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-10-08.  
  **Happened** 2025-05-22, 36 days later: World Bank project P174594 (Papua New Guinea), Communications Specialist. [OP00359331](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00359331)
- **Saw** 2025-05-28: World Bank project P504531 (Burundi), BI-MOH-494802-CS-INDV | R ecrutement d'un administrat eur du système informatique | method INDV | status PendingImplementation (STEP-494802-CS). [source](http://documents.worldbank.org/curated/en/099052825123536165)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-11-19.  
  **Happened** 2025-08-14, 78 days later: World Bank project P504531 (Burundi), Recrutement d'un informaticien de maintenance. [OP00373349](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00373349)

Signals with no tender (false alarms): 2024-12-17 World Bank project P179507 (Zambia) (STEP-460026-CS); 2024-12-13 World Bank project P173114 (Comoros) (STEP-428917-CW); 2024-12-16 World Bank project P166100 (Mozambique) (STEP-463759-NC).

Corpus: 4,720,359 notices (2,120,847 calls), 2015-01-01 to 2026-11-27; plus lab/corpus_extra/wb-procurement-notices-all-open-a-week-when-posted.jsonl (398912 tenders). Thresholds: lab/bench.py, top of file.

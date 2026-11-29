# PROVEN: World Bank: plan lines Pending Implementation under an open market approach that have no notice yet, all sectors (joined on the STEP activity number)

**Idea.** A World Bank procurement plan says for each planned contract whether it will be advertised openly; the open ones later appear on the World Bank notice list under the same STEP activity number.
**Rule.** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), and no World Bank notice carries its STEP activity number yet, expect a World Bank notice (bid invitation or request for expressions of interest) with that activity number within 540 days of the plan.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports, procurement plans (STEP exports)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 14935 in the file, 5123 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 991 of 5123 (95% interval 18% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 29% (organisation level; after the signal: 84%; n=5110) |
| Baseline 2: matched organisations without the signal | 28% (1488 control organisations) |
| Same organisations, same length of time just before the signal | 83% |
| Lift over random days | 2.89 (95% interval 2.77 to 3.02) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.01 (95% interval 2.88 to 3.15) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 0 of 4939 codes ever seen in a notice |
| Lead time (signal to tender) | median 92.0 days; middle half 40.5 to 204.0; 79% at least 30 days ahead (n=991) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which market approach on the plan line counts
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["open international"] | 1158 | 27% (307) | n/a (0 of 0) | 3.05 |
| balanced | ["open international", "open national"] | 5123 | 19% (991) | n/a (0 of 0) | 2.89 |
| wide | ["open international", "open national", "limited", "market approach not stated"] | 10958 | 9.1% (996) | n/a (0 of 0) | 2.40 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5123 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 18% to 20% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 1381 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.89 (95% interval 2.77 to 3.02) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 92.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-04: before 19% (691 of 3601), after 20% (300 of 1522)

## Leakage
- Signals with any linked tender: 1381. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 52 (5.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 4939; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 3558.

## Out of time
- cut 2025-04-04: before 19% (691 of 3601), after 20% (300 of 1522). Holds.

## Organisations
- 873 organisations in the signals, 869 found as buyers in the corpus (869 exact name, 0 by name inside name, 0 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-11-21: World Bank project P171967 (Eastern and Southern Africa), KE-TDB-462677-CS-QCBS | C onsultancy for the provisionof annual Environmental, Soc ial Health & Safety (ESHS) review of TDB portfolio under RIFFINDIVIDUAL CONSULTANTSActivity Reference No. / Description  | method QCBS | status PendingImplementation (STEP-462677-CS). [source](http://documents.worldbank.org/curated/en/099112124023017117)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), and no World Bank notice carries its STEP activity number yet, expect a World Bank notice (bid invitation or request for expressions of interest) with that activity number within 540 days of the plan. Window closes 2026-05-15.  
  **Happened** 2025-02-21, 92 days later: World Bank project P171967 (Eastern and Southern Africa), Consultancy for the provision of annual Environmental, Social Health & Safety (ESHS) review of TDB portfolio under RIFF. [OP00341256](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00341256)
- **Saw** 2024-11-29: World Bank project P173845 (Burundi), BI-MOH-388004-GO-RFB | Fo urniture des équipements informatique en faveur de PROGISA, DSNIS, EPM et 20 CDS IDde GITEGA et CIBITOKE , installation du câblage réseau pour digitaliser le dossier médical du  | method RFB | status PendingImplementation (STEP-388004-GO). [source](http://documents.worldbank.org/curated/en/099112924023038725)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), and no World Bank notice carries its STEP activity number yet, expect a World Bank notice (bid invitation or request for expressions of interest) with that activity number within 540 days of the plan. Window closes 2026-05-23.  
  **Happened** 2025-01-08, 40 days later: World Bank project P173845 (Burundi), Fourniture des équipements informatique en faveur de PROGISA, DSNIS, EPM et 20 CDS de GITEGA et CIBITOKE , installation du câblage réseau pour digitaliser le dossier médical du patient. [OP00328844](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00328844)
- **Saw** 2024-12-18: World Bank project P171449 (Mozambique), MZ-CMM-432836-CS-CQS |  Works Supervision for Constr uction of 6 Community PostsINDIVIDUAL CONSULTANTSActivity Reference No. / Description  | method CQS | status PendingImplementation (STEP-432836-CS). [source](http://documents.worldbank.org/curated/en/099121824112528497)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), and no World Bank notice carries its STEP activity number yet, expect a World Bank notice (bid invitation or request for expressions of interest) with that activity number within 540 days of the plan. Window closes 2026-06-11.  
  **Happened** 2025-12-09, 356 days later: World Bank project P171449 (Mozambique), Works Supervision for Construction of 3 Community Posts. [OP00414665](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00414665)
- **Saw** 2025-05-14: World Bank project P507220 (Eastern and Southern Africa), KM-PREMCH-485524-CS-LCS |  / Recrutement de cabinet d’A udit PPA | method LCS | status PendingImplementation (STEP-485524-CS). [source](http://documents.worldbank.org/curated/en/099051425120520930)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), and no World Bank notice carries its STEP activity number yet, expect a World Bank notice (bid invitation or request for expressions of interest) with that activity number within 540 days of the plan. Window closes 2026-11-05.  
  **Happened** 2025-12-04, 204 days later: World Bank project P507220 (Comoros), Recrutement de cabinet d’Audit PPA. [OP00413586](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00413586)
- **Saw** 2025-06-01: World Bank project P178633 (Eastern and Southern Africa), ET-AUC-486000-CS-INDV | Hi re a individual consultant todevelop Africa CDC staff Han dbook | method INDV | status PendingImplementation (STEP-486000-CS). [source](http://documents.worldbank.org/curated/en/099060125155037228)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), and no World Bank notice carries its STEP activity number yet, expect a World Bank notice (bid invitation or request for expressions of interest) with that activity number within 540 days of the plan. Window closes 2026-11-23.  
  **Happened** 2025-06-12, 11 days later: World Bank project P178633 (Eastern and Southern Africa), Hire a individual consultant to develop Africa CDC staff Handbook. [OP00361966](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00361966)

Signals with no tender (false alarms): 2024-12-17 World Bank project P179507 (Zambia) (STEP-460026-CS); 2024-12-22 World Bank project P177031 (Sierra Leone) (STEP-352571-CS); 2024-12-16 World Bank project P166100 (Mozambique) (STEP-463753-NC).

Corpus: 4,720,359 notices (2,120,847 calls), 2015-01-01 to 2026-11-27; plus lab/corpus_extra/wb-procurement-notices-all.jsonl (398912 tenders). Thresholds: lab/bench.py, top of file.

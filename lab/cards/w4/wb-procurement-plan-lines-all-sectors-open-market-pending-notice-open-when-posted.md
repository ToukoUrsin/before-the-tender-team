# PROVEN: World Bank: plan lines with status Pending Implementation under an open market approach, all sectors (joined on the STEP activity number); only notices still open on the day they were posted

**Idea.** A World Bank procurement plan says for each planned contract whether it will be advertised openly; the open ones later appear on the World Bank notice list under the same STEP activity number.
**Rule.** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan.
**Kind of demand.** new demand. **Join.** exact identifier. **Source.** World Bank Documents and Reports, procurement plans (STEP exports)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 15194 in the file, 5236 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 16%: 856 of 5236 (95% interval 15% to 17%) |
| Baseline 1: same organisations, random days away from the signal's own window | 29% (organisation level; after the signal: 82%; n=5223) |
| Baseline 2: matched organisations without the signal | 26% (1504 control organisations) |
| Same organisations, same length of time just before the signal | 83% |
| Lift over random days | 2.86 (95% interval 2.73 to 2.99) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 3.17 (95% interval 3.02 to 3.32) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 259 of 5198 codes ever seen in a notice |
| Lead time (signal to tender) | median 80.0 days; middle half 36.0 to 185.0; 77% at least 30 days ahead (n=856) |
| Real tenders in scope | 0; caught 0 (n/a); missed 0 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: which market approach on the plan line counts
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["open international"] | 1213 | 24% (294) | n/a (0 of 0) | 3.01 |
| balanced | ["open international", "open national"] | 5236 | 16% (856) | n/a (0 of 0) | 2.86 |
| wide | ["open international", "open national", "limited", "market approach not stated"] | 11139 | 7.7% (862) | n/a (0 of 0) | 2.42 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 5236 scoreable signals (need 30)
- PASS **hit rate**: 16%, 95% interval 15% to 17% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 118 of 1294 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.86 (95% interval 2.73 to 2.99) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 8.9% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 80.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-04: before 16% (605 of 3685), after 16% (251 of 1551)

## Leakage
- Signals with any linked tender: 1294. Tender on or before the signal (and none after): 115. Same procedure as the signal: 0. Share not ahead: 8.9%.
- Hits inside 7 days: 47 (5.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 5198; already in a notice on or before the signal date: 259; only ever in awards, direct awards or prior notices (no call): 3904.

## Out of time
- cut 2025-04-04: before 16% (605 of 3685), after 16% (251 of 1551). Holds.

## Organisations
- 894 organisations in the signals, 890 found as buyers in the corpus (890 exact name, 0 by name inside name, 0 by key words, 0 by national id); 4 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-12-20: World Bank project P170941 (Kenya), KE-ICTA-411692-CS-QCBS |  Vulnerability Assessment for National ICT Cyber Security Risk and Critical Information frastructure | method QCBS | status PendingImplementation (STEP-411692-CS). [source](http://documents.worldbank.org/curated/en/099122024040570945)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-06-13.  
  **Happened** 2025-03-10, 80 days later: World Bank project P170941 (Kenya), Vulnerability Assessment for National ICT Cyber Security Risk and Critical Information Infrastructure. [OP00344535](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00344535)
- **Saw** 2024-12-20: World Bank project P155875 (Albania), AL-ADF-467721-CS-QCBS | C onsultant Service for: “Product Development & Municipal support– package 3INDIVIDUAL CONSULTANTSActivity Reference No. / Description  | method QCBS | status PendingImplementation (STEP-467721-CS). [source](http://documents.worldbank.org/curated/en/099122024122041747)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-06-13.  
  **Happened** 2024-12-30, 10 days later: World Bank project P155875 (Albania), Consultant Service for: “Product Development & Municipal support– package 3. [OP00330953](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00330953)
- **Saw** 2025-04-28: World Bank project P176763 (Benin), BJ-USMEF-484873-CS-CQS |  Elaboration de la Politique Ntionale des Achats Publics Durables en République du Béni n au profit de l'Autorité de gulation des Marchés Publics(ARMP) | method CQS | status PendingImplementation (STEP-484873-CS). [source](http://documents.worldbank.org/curated/en/099042825143532741)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-10-20.  
  **Happened** 2025-10-30, 185 days later: World Bank project P176763 (Benin), Recrutement d'un consultant pour l'élaboration de la Politique Nationale des Achats Publics Durables en République du Bénin au profit de l'Autorité de Régulation des Marchés Publics (ARMP). [OP00405378](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00405378)
- **Saw** 2025-06-02: World Bank project P179291 (Comoros), KM-PFSS-RRC-495135-CS-IN |  DV / Recrutement d’un Assist ant en Passation des Marché s à temps partiel au Bureau Régional de Mwali | method IN | status PendingImplementation (STEP-495135-CS). [source](http://documents.worldbank.org/curated/en/099060225050517746)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-11-24.  
  **Happened** 2025-07-08, 36 days later: World Bank project P179291 (Comoros), Recrutement d’un Assistant en Passation des Marchés à temps partiel au Bureau Régional de Mwali. [OP00367078](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00367078)
- **Saw** 2025-06-02: World Bank project P179291 (Comoros), KM-PFSS-RRC-495131-GO-RF |  Q / Acquisition des matérielsde communication (ordinateu Irs, trépieds, micros, protectns, imprimantes Photos) | method RF | status PendingImplementation (STEP-495131-GO). [source](http://documents.worldbank.org/curated/en/099060225050517746)  
  **Predicted** If a published plan lists a line with status Pending Implementation under an open market approach (international or national), expect a World Bank notice (bid invitation or request for expressions of interest) with the same STEP activity number within 540 days of the plan. Window closes 2026-11-24.  
  **Happened** 2026-05-08, 340 days later: World Bank project P179291 (Comoros), Acquisition des matériels de communication (ordinateurs, trépieds, micros, protections, imprimantes Photos). [OP00443788](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00443788)

Signals with no tender (false alarms): 2024-12-17 World Bank project P179507 (Zambia) (STEP-460026-CS); 2024-10-28 World Bank project P502685 (Indonesia) (STEP-454748-CS); 2024-12-16 World Bank project P166100 (Mozambique) (STEP-463765-NC).

Corpus: 4,720,359 notices (2,120,847 calls), 2015-01-01 to 2026-11-27; plus lab/corpus_extra/wb-procurement-notices-all-open-when-posted.jsonl (398912 tenders). Thresholds: lab/bench.py, top of file.
